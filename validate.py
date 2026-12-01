#!/usr/bin/env python3
"""Webman validation gate.

Executable enforcement for the Webman skill suite. Verifies that every shipped
skill is structurally valid (SKILL.md frontmatter + agents/openai.yaml), every
local reference resolves, zero banned placeholders, em dashes, or secret-shaped
strings exist, the PDF preflight script compiles cleanly, README.md covers all
shipped skills, and external skill repositories in SUPER_PROMPT.md,
harness-setup.md, and skill-stack.md match pinned commits in skills-lock.json.

Run locally:
    python3 validate.py

Run with remote pin and skill-name verification (network required, uses
GITHUB_TOKEN when present to avoid rate limits):
    python3 validate.py --check-remotes

Exit codes: 0 = all checks passed, 1 = one or more checks failed.
"""
from __future__ import annotations

import argparse
import ast
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
SKILLS_DIR = os.path.join(ROOT, "skills")
LOCK_PATH = os.path.join(ROOT, "skills-lock.json")
SUPER_PROMPT = os.path.join(ROOT, "SUPER_PROMPT.md")
HARNESS_SETUP = os.path.join(SKILLS_DIR, "tangison-web-loop", "references", "harness-setup.md")
SKILL_STACK = os.path.join(SKILLS_DIR, "tangison-web-loop", "references", "skill-stack.md")
README = os.path.join(ROOT, "README.md")

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", re.S)
GITHUB_URL_RE = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")
NPX_SKILL_RE = re.compile(
    r"npx\s+skills\s+add\s+(?:https://github\.com/)?([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)\s+--skill\s+([A-Za-z0-9_.-]+)"
)
RELATIVE_REF_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])(?:\./)?((?:agents|references|scripts|assets)/[A-Za-z0-9_./-]+\.[A-Za-z0-9]+)"
)
REPO_SKILL_REF_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])(skills/[A-Za-z0-9_-]+/(?:agents|references|scripts|assets)/[A-Za-z0-9_./-]+\.[A-Za-z0-9]+)"
)

EXPECTED_SKILLS = [
    "tangison-brand-photo-studio",
    "tangison-client-handover",
    "tangison-documents",
    "tangison-email-deliverability",
    "tangison-flyer",
    "tangison-gauntlet-loop",
    "tangison-magazine",
    "tangison-research",
    "tangison-scraping",
    "tangison-tendering",
    "tangison-web-audit",
    "tangison-web-content",
    "tangison-web-create",
    "tangison-web-deploy",
    "tangison-web-experience",
    "tangison-web-loop",
    "tangison-web-plan",
]

BANNED_PATTERNS = [
    "// TODO",
    "TODO:",
    "// ...",
    "/* ... */",
    "<!-- rest of sections -->",
    "rest of code",
    "implement here",
    "for brevity",
    "the rest follows the same pattern",
    "I can add more if needed",
]

SECRET_PATTERNS = [
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "GitHub fine-grained PAT"),
    (re.compile(r"\bghp_[A-Za-z0-9]{30,}\b"), "GitHub classic PAT"),
    (re.compile(r"\bgho_[A-Za-z0-9]{30,}\b"), "GitHub OAuth token"),
    (re.compile(r"\bghs_[A-Za-z0-9]{30,}\b"), "GitHub server token"),
    (re.compile(r"\bghr_[A-Za-z0-9]{30,}\b"), "GitHub refresh token"),
    (re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}"), "Anthropic API key"),
    (re.compile(r"sk-proj-[A-Za-z0-9_-]{20,}"), "OpenAI project API key"),
    (re.compile(r"\bxkeysib-[A-Za-z0-9-]{20,}\b"), "Brevo API key"),
    (re.compile(r"\b(?:sk|rk)_live_[A-Za-z0-9]{20,}\b"), "Stripe live key"),
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"), "Slack token"),
    (re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"), "Google API key"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key ID"),
    (re.compile(r"\bre_[A-Za-z0-9]{25,}\b"), "Resend API key"),
    (re.compile(r"\bvcp_[A-Za-z0-9]{40,}\b"), "Vercel token"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key block"),
]

TEXT_EXTENSIONS = (
    ".md", ".json", ".yaml", ".yml", ".txt", ".py", ".sh", ".toml", ".cfg",
    ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".svg",
)

QUOTE_PAIRS = [
    ('"', '"'),
    ("'", "'"),
    ("`", "`"),
    ("\u201c", "\u201d"),
    ("\u2018", "\u2019"),
]


class FindingCollector:
    def __init__(self) -> None:
        self.items: list[tuple[str, str, str]] = []

    def fail(self, location: str, message: str) -> None:
        self.items.append(("FAIL", location, message))

    def warn(self, location: str, message: str) -> None:
        self.items.append(("WARN", location, message))

    def info(self, location: str, message: str) -> None:
        self.items.append(("INFO", location, message))


def read_text(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def parse_frontmatter(block: str) -> dict[str, str]:
    """Parse top-level YAML frontmatter fields including folded/literal multiline blocks."""
    fields: dict[str, str] = {}
    lines = block.splitlines()
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        if not line.strip() or line.lstrip().startswith("#"):
            idx += 1
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            idx += 1
            continue
        key, raw_val = m.group(1), m.group(2).strip()
        if raw_val in (">", ">-", "|", "|-"):
            collected: list[str] = []
            idx += 1
            while idx < len(lines):
                nxt = lines[idx]
                if nxt and not nxt[0].isspace():
                    break
                collected.append(nxt.strip())
                idx += 1
            joiner = " " if raw_val.startswith(">") else "\n"
            fields[key] = joiner.join(part for part in collected if part).strip()
            continue
        if (
            len(raw_val) >= 2
            and ((raw_val[0] == '"' and raw_val[-1] == '"') or (raw_val[0] == "'" and raw_val[-1] == "'"))
        ):
            raw_val = raw_val[1:-1]
        fields[key] = raw_val
        idx += 1
    return fields


def iter_text_files(base: str):
    for root, dirs, files in os.walk(base):
        dirs[:] = [
            d for d in sorted(dirs)
            if d not in (".git", "node_modules", "__pycache__", ".venv", ".pytest_cache")
        ]
        for fn in sorted(files):
            path = os.path.join(root, fn)
            ext = os.path.splitext(fn)[1].lower()
            if ext in TEXT_EXTENSIONS or fn.startswith(".env"):
                yield path


def discover_skill_dirs(skills_dir: str) -> list[str]:
    if not os.path.isdir(skills_dir):
        return []
    return sorted(
        d for d in os.listdir(skills_dir)
        if os.path.isdir(os.path.join(skills_dir, d)) and not d.startswith(".")
    )


def _is_wrapped_in_quotes(line: str, start: int, end: int) -> bool:
    before = line[:start]
    after = line[end:]
    for left_q, right_q in QUOTE_PAIRS:
        if left_q == right_q:
            if before.count(left_q) % 2 == 1 and right_q in after:
                return True
        else:
            last_open = before.rfind(left_q)
            last_close = before.rfind(right_q)
            if last_open > last_close and right_q in after:
                return True
    return False


def check_openai_yaml(skill_dir: str, out: FindingCollector) -> None:
    yaml_path = os.path.join(skill_dir, "agents", "openai.yaml")
    rel = os.path.relpath(yaml_path, ROOT)
    if not os.path.isfile(yaml_path):
        out.fail(rel, "agents/openai.yaml missing")
        return
    text = read_text(yaml_path)
    required_keys = ("display_name:", "short_description:", "default_prompt:", "allow_implicit_invocation:")
    for key in required_keys:
        if key not in text:
            out.fail(rel, f"missing required field {key[:-1]!r}")


def check_skill_structure(skills_dir: str, out: FindingCollector) -> list[str]:
    if not os.path.isdir(skills_dir):
        out.fail("skills/", "skills directory is missing")
        return []
    actual = discover_skill_dirs(skills_dir)
    for expected in EXPECTED_SKILLS:
        if expected not in actual:
            out.fail("skills/", f"expected skill directory missing: {expected}")
    for name in actual:
        skill_dir = os.path.join(skills_dir, name)
        skill_md = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isfile(skill_md):
            out.fail(f"skills/{name}/", "SKILL.md missing")
            continue
        text = read_text(skill_md)
        m = FRONTMATTER_RE.match(text)
        if not m:
            out.fail(skill_md, "frontmatter block missing or malformed")
            continue
        fields = parse_frontmatter(m.group(1))
        skill_name = fields.get("name", "")
        desc = fields.get("description", "")
        if not skill_name:
            out.fail(skill_md, "frontmatter has no name field")
        elif skill_name != name:
            out.fail(skill_md, f"frontmatter name {skill_name!r} != directory name {name!r}")
        if not desc:
            out.fail(skill_md, "frontmatter has no description field")
        elif len(desc) < 20:
            out.warn(skill_md, "description is very short (<20 chars)")
        check_openai_yaml(skill_dir, out)
        out.info(skill_md, f"frontmatter OK ({len(text.split())} words)")
    return actual


def check_local_references(skills_dir: str, skill_names: list[str], out: FindingCollector) -> None:
    repo_root = os.path.dirname(skills_dir)
    for skill in skill_names:
        skill_dir = os.path.join(skills_dir, skill)
        skill_md = os.path.join(skill_dir, "SKILL.md")
        if os.path.isfile(skill_md):
            text = read_text(skill_md)
            for ref in sorted(set(RELATIVE_REF_RE.findall(text))):
                target = os.path.normpath(os.path.join(skill_dir, ref))
                if not os.path.isfile(target):
                    out.fail(skill_md, f"referenced file does not exist: {ref}")
            for ref in sorted(set(REPO_SKILL_REF_RE.findall(text))):
                target = os.path.normpath(os.path.join(repo_root, ref))
                if not os.path.isfile(target):
                    out.fail(skill_md, f"referenced repo skill asset does not exist: {ref}")
        for path in iter_text_files(skill_dir):
            if path == skill_md:
                continue
            body = read_text(path)
            for ref in sorted(set(RELATIVE_REF_RE.findall(body))):
                candidate_local = os.path.normpath(os.path.join(os.path.dirname(path), ref))
                candidate_skill = os.path.normpath(os.path.join(skill_dir, ref))
                if not (os.path.isfile(candidate_local) or os.path.isfile(candidate_skill)):
                    out.fail(path, f"referenced file does not exist: {ref}")
            for ref in sorted(set(REPO_SKILL_REF_RE.findall(body))):
                target = os.path.normpath(os.path.join(repo_root, ref))
                if not os.path.isfile(target):
                    out.fail(path, f"referenced repo skill asset does not exist: {ref}")


def check_content_hygiene(base_root: str, out: FindingCollector) -> None:
    self_path = os.path.abspath(__file__)
    for path in iter_text_files(base_root):
        if os.path.abspath(path) == self_path:
            continue
        rel = os.path.relpath(path, base_root)
        if rel.startswith(".git"):
            continue
        text = read_text(path)
        for line_no, line in enumerate(text.splitlines(), 1):
            lower_line = line.lower()
            for pattern in BANNED_PATTERNS:
                lower_pat = pattern.lower()
                start = 0
                while True:
                    idx = lower_line.find(lower_pat, start)
                    if idx < 0:
                        break
                    if not _is_wrapped_in_quotes(line, idx, idx + len(pattern)):
                        out.fail(rel, f"banned placeholder pattern present: {pattern!r} (line {line_no})")
                    start = idx + 1
            if "\u2014" in line:
                out.fail(rel, f"em dash at line {line_no} (Tangison rule: avoid em dashes)")
        for rx, label in SECRET_PATTERNS:
            m = rx.search(text)
            if m:
                out.fail(rel, f"secret-shaped string present ({label}): {m.group(0)[:8]}...")


def check_preflight_script(skills_dir: str, out: FindingCollector) -> None:
    script = os.path.join(skills_dir, "tangison-documents", "scripts", "preflight_pdf.py")
    if not os.path.isfile(script):
        out.fail("skills/tangison-documents/scripts/preflight_pdf.py", "preflight script missing")
        return
    source = read_text(script)
    try:
        tree = ast.parse(source, filename=script)
        compile(tree, script, "exec")
        out.info(script, "parses and compiles cleanly")
    except SyntaxError as e:
        out.fail(script, f"Python syntax error: {e}")


def check_lock_file(lock_path: str, out: FindingCollector) -> dict:
    if not os.path.isfile(lock_path):
        out.fail("skills-lock.json", "skills-lock.json missing")
        return {}
    try:
        lock = json.loads(read_text(lock_path))
    except json.JSONDecodeError as e:
        out.fail("skills-lock.json", f"invalid JSON: {e}")
        return {}
    entries = lock.get("pins", {})
    if not entries:
        out.fail("skills-lock.json", "no pins recorded")
        return lock
    for repo, entry in entries.items():
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
            out.fail("skills-lock.json", f"malformed repo key: {repo}")
        commit = entry.get("commit", "")
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            out.fail("skills-lock.json", f"{repo}: commit must be a 40-char SHA, got {commit!r}")
        if not entry.get("purpose"):
            out.warn("skills-lock.json", f"{repo}: no purpose recorded")
    out.info("skills-lock.json", f"{len(entries)} pinned repositories")
    return lock


def extract_github_repos(text: str) -> set[str]:
    repos: set[str] = set()
    for owner, repo in GITHUB_URL_RE.findall(text):
        cleaned_repo = repo.rstrip(".,;:!?)")
        if owner == "tangison" or not cleaned_repo:
            continue
        repos.add(f"{owner}/{cleaned_repo}")
    return repos


def check_prompt_pins(
    lock: dict,
    out: FindingCollector,
    docs: list[str] | None = None,
) -> None:
    target_docs = docs if docs is not None else [SUPER_PROMPT, HARNESS_SETUP, SKILL_STACK]
    referenced_repos: set[str] = set()
    for doc_path in target_docs:
        rel = os.path.relpath(doc_path, ROOT)
        if not os.path.isfile(doc_path):
            out.fail(rel, "missing")
            continue
        repos = extract_github_repos(read_text(doc_path))
        referenced_repos |= repos
        pins = set(lock.get("pins", {}).keys())
        unpinned = repos - pins
        for repo in sorted(unpinned):
            out.fail(rel, f"external skill repo not pinned in skills-lock.json: {repo}")
        if not unpinned:
            out.info(rel, f"all {len(repos)} referenced external repos are pinned")
    unused_pins = set(lock.get("pins", {}).keys()) - referenced_repos
    for repo in sorted(unused_pins):
        out.warn("skills-lock.json", f"pinned repository not referenced in prompt/setup docs: {repo}")


def _github_json(url: str, token: str | None) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def collect_skill_install_targets(docs: list[str]) -> dict[str, set[str]]:
    targets: dict[str, set[str]] = {}
    for doc_path in docs:
        if not os.path.isfile(doc_path):
            continue
        for repo, skill_name in NPX_SKILL_RE.findall(read_text(doc_path)):
            if repo.startswith("tangison/"):
                continue
            targets.setdefault(repo, set()).add(skill_name)
    return targets


def check_remotes(lock: dict, out: FindingCollector, docs: list[str] | None = None) -> None:
    token = os.environ.get("GITHUB_TOKEN")
    skill_targets = collect_skill_install_targets(docs if docs is not None else [HARNESS_SETUP, SKILL_STACK])

    for repo, entry in sorted(lock.get("pins", {}).items()):
        commit = entry.get("commit", "")
        try:
            repo_meta = _github_json(f"https://api.github.com/repos/{repo}", token)
            default_branch = repo_meta.get("default_branch", "main")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                out.fail("skills-lock.json", f"{repo}: repository not found on GitHub")
            elif e.code in (403, 429) and not token:
                out.warn("skills-lock.json", f"{repo}: GitHub API rate-limited (set GITHUB_TOKEN)")
            else:
                out.fail("skills-lock.json", f"{repo}: HTTP {e.code} querying repository metadata")
            continue
        except Exception as e:
            out.warn("skills-lock.json", f"{repo}: could not reach GitHub ({e})")
            continue

        try:
            _github_json(f"https://api.github.com/repos/{repo}/commits/{commit}", token)
        except urllib.error.HTTPError as e:
            if e.code in (404, 422):
                out.fail("skills-lock.json", f"{repo}: pinned commit {commit[:10]} not found on GitHub")
            elif e.code in (403, 429) and not token:
                out.warn("skills-lock.json", f"{repo}: GitHub API rate-limited verifying commit")
            else:
                out.fail("skills-lock.json", f"{repo}: HTTP {e.code} verifying pinned commit")
            continue
        except Exception as e:
            out.warn("skills-lock.json", f"{repo}: could not verify pinned commit ({e})")
            continue

        try:
            head = _github_json(f"https://api.github.com/repos/{repo}/commits/{default_branch}", token).get("sha", "")
        except Exception:
            head = ""
        if head and head != commit:
            out.warn(
                "skills-lock.json",
                f"{repo}: upstream {default_branch} has moved past pinned commit (pin is intentional; update deliberately)",
            )
        else:
            out.info("skills-lock.json", f"{repo}: pin verified at upstream {default_branch}")

        expected_skills = skill_targets.get(repo, set())
        if expected_skills:
            try:
                tree = _github_json(
                    f"https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1",
                    token,
                ).get("tree", [])
                skill_md_paths = [
                    item["path"]
                    for item in tree
                    if item.get("path", "").endswith("SKILL.md") and not item["path"].startswith(".")
                ]
                discovered_names: set[str] = set()
                for sp in skill_md_paths:
                    parts = sp.split("/")
                    if len(parts) >= 2:
                        discovered_names.add(parts[-2])
                    content_obj = _github_json(
                        f"https://api.github.com/repos/{repo}/contents/{sp}?ref={commit}",
                        token,
                    )
                    decoded = base64.b64decode(content_obj.get("content", "")).decode("utf-8", errors="replace")
                    fm = FRONTMATTER_RE.match(decoded)
                    if fm:
                        parsed_name = parse_frontmatter(fm.group(1)).get("name", "")
                        if parsed_name:
                            discovered_names.add(parsed_name)
                for skill_name in sorted(expected_skills):
                    if skill_name not in discovered_names:
                        out.fail(
                            "skills-lock.json",
                            f"{repo}@{commit[:10]}: referenced --skill {skill_name!r} not found upstream",
                        )
                    else:
                        out.info("skills-lock.json", f"{repo}: verified --skill {skill_name}")
            except Exception as e:
                out.warn("skills-lock.json", f"{repo}: could not verify --skill names ({e})")


def check_readme_claims(skill_names: list[str], out: FindingCollector) -> None:
    if not os.path.isfile(README):
        out.fail("README.md", "missing")
        return
    text = read_text(README)
    for needle in ("validate.py", "skills-lock.json", "requirements.txt"):
        if needle not in text:
            out.warn("README.md", f"does not mention {needle} (executable gates should be documented)")
    for skill in skill_names:
        if skill not in text:
            out.fail("README.md", f"shipped skill {skill!r} is not documented in README.md")
    if "LICENSE" not in text and not os.path.isfile(os.path.join(ROOT, "LICENSE")):
        out.warn("README.md", "no LICENSE file and README does not reference a license")


def run_validation(check_remotes_flag: bool = False) -> tuple[int, list[tuple[str, str, str]]]:
    out = FindingCollector()
    skill_names = check_skill_structure(SKILLS_DIR, out)
    check_local_references(SKILLS_DIR, skill_names, out)
    check_content_hygiene(ROOT, out)
    check_preflight_script(SKILLS_DIR, out)
    lock = check_lock_file(LOCK_PATH, out)
    check_prompt_pins(lock, out)
    check_readme_claims(skill_names, out)
    if check_remotes_flag and lock:
        check_remotes(lock, out)
    fails = [f for f in out.items if f[0] == "FAIL"]
    return (1 if fails else 0), out.items


def main() -> int:
    parser = argparse.ArgumentParser(description="Webman validation gate")
    parser.add_argument(
        "--check-remotes",
        action="store_true",
        help="verify pinned commits and --skill names against GitHub (network)",
    )
    args = parser.parse_args()

    print("Webman validation gate")
    print("=" * 60)

    exit_code, items = run_validation(check_remotes_flag=args.check_remotes)
    fails = [f for f in items if f[0] == "FAIL"]
    warns = [f for f in items if f[0] == "WARN"]
    for sev, loc, msg in items:
        print(f"[{sev:<4}] {loc}: {msg}")
    print("=" * 60)
    print(
        f"result: {len(fails)} failures, {len(warns)} warnings, "
        f"{len(items) - len(fails) - len(warns)} checks passed"
    )
    if fails:
        print("VALIDATION FAILED")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
