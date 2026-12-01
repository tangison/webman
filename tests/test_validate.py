"""Unit and integration tests for validate.py."""
from __future__ import annotations

import os
import tempfile
import unittest

import validate


class ParseFrontmatterTests(unittest.TestCase):
    def test_parses_single_quoted_and_folded_multiline(self) -> None:
        block = (
            'name: "demo-skill"\n'
            "description: >\n"
            "  First line of folded\n"
            "  description text.\n"
        )
        parsed = validate.parse_frontmatter(block)
        self.assertEqual(parsed["name"], "demo-skill")
        self.assertEqual(parsed["description"], "First line of folded description text.")

    def test_parses_literal_block(self) -> None:
        block = (
            "name: literal-skill\n"
            "description: |\n"
            "  Line one\n"
            "  Line two\n"
        )
        parsed = validate.parse_frontmatter(block)
        self.assertEqual(parsed["description"], "Line one\nLine two")


class ExtractGithubReposTests(unittest.TestCase):
    def test_strips_trailing_punctuation_and_skips_tangison(self) -> None:
        text = (
            "See https://github.com/vercel-labs/skills, "
            "https://github.com/anthropics/skills. "
            "And https://github.com/tangison/webman."
        )
        repos = validate.extract_github_repos(text)
        self.assertEqual(repos, {"vercel-labs/skills", "anthropics/skills"})


class ContentHygieneTests(unittest.TestCase):
    def test_detects_case_insensitive_placeholders_em_dashes_and_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad_md = os.path.join(tmp, "bad.md")
            em_dash = "\u2014"
            todo_comment = "// " + "todo"
            brevo_fake = "xkeysib" + "-" + "a" * 24
            with open(bad_md, "w", encoding="utf-8") as fh:
                fh.write(
                    f"Line one {em_dash} broken\n"
                    f"{todo_comment}\n"
                    f"API_KEY={brevo_fake}\n"
                )
            out = validate.FindingCollector()
            validate.check_content_hygiene(tmp, out)
            messages = [msg for sev, _, msg in out.items if sev == "FAIL"]
            self.assertTrue(any("em dash" in m for m in messages))
            self.assertTrue(any("banned placeholder" in m for m in messages))
            self.assertTrue(any("Brevo API key" in m for m in messages))

    def test_allows_quoted_and_backticked_examples(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ok_md = os.path.join(tmp, "ok.md")
            quoted_pat = '"' + "for " + "brevity" + '"'
            backtick_pat = "`" + "// " + "TODO" + "`"
            with open(ok_md, "w", encoding="utf-8") as fh:
                fh.write(f"Never write {quoted_pat} or {backtick_pat}.\n")
            out = validate.FindingCollector()
            validate.check_content_hygiene(tmp, out)
            fails = [item for item in out.items if item[0] == "FAIL"]
            self.assertEqual(fails, [])


class LocalReferencesTests(unittest.TestCase):
    def test_resolves_local_and_cross_skill_references_and_flags_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skills_dir = os.path.join(tmp, "skills")
            skill_a = os.path.join(skills_dir, "skill-a")
            skill_b = os.path.join(skills_dir, "skill-b")
            os.makedirs(os.path.join(skill_a, "references"))
            os.makedirs(os.path.join(skill_b, "scripts"))
            with open(os.path.join(skill_a, "references", "guide.md"), "w", encoding="utf-8") as fh:
                fh.write("See [other.md](other.md)\n")
            with open(os.path.join(skill_a, "references", "other.md"), "w", encoding="utf-8") as fh:
                fh.write("OK\n")
            with open(os.path.join(skill_b, "scripts", "run.py"), "w", encoding="utf-8") as fh:
                fh.write("print('ok')\n")
            with open(os.path.join(skill_a, "SKILL.md"), "w", encoding="utf-8") as fh:
                fh.write(
                    "Read [references/guide.md](references/guide.md), "
                    "skills/skill-b/scripts/run.py, and references/missing.md.\n"
                )
            out = validate.FindingCollector()
            validate.check_local_references(skills_dir, ["skill-a", "skill-b"], out)
            fails = [msg for sev, _, msg in out.items if sev == "FAIL"]
            self.assertEqual(len(fails), 1)
            self.assertIn("references/missing.md", fails[0])


class PromptPinsTests(unittest.TestCase):
    def test_flags_unpinned_and_warns_on_unused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            doc = os.path.join(tmp, "PROMPT.md")
            with open(doc, "w", encoding="utf-8") as fh:
                fh.write("Use https://github.com/org/unpinned-repo now.\n")
            lock = {
                "pins": {
                    "org/unused-repo": {
                        "commit": "0" * 40,
                        "purpose": "test",
                    }
                }
            }
            out = validate.FindingCollector()
            validate.check_prompt_pins(lock, out, docs=[doc])
            sevs = [(sev, msg) for sev, _, msg in out.items]
            self.assertTrue(any(s == "FAIL" and "org/unpinned-repo" in m for s, m in sevs))
            self.assertTrue(any(s == "WARN" and "org/unused-repo" in m for s, m in sevs))


class RepositoryIntegrationTests(unittest.TestCase):
    def test_live_repository_passes_local_validation(self) -> None:
        code, items = validate.run_validation(check_remotes_flag=False)
        fails = [item for item in items if item[0] == "FAIL"]
        self.assertEqual(code, 0, msg=f"Unexpected failures: {fails}")


if __name__ == "__main__":
    unittest.main()
