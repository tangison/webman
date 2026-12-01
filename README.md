# Webman by Tangison Studio

Webman is a collection of 17 portable Agent Skills (`SKILL.md`) for building websites, brand systems, business PDFs, editorial profiles, and tender packs.

It works with Codex, Claude Code, Kimi Code, Antigravity, Gemini CLI, Cursor, Windsurf, ZCode, Zed, and OpenCode. Agents inspect the workspace first, install pinned external skills, build complete sites by default, and log command or visual evidence in `PROOF.md`.

## Install

List all available skills:

```bash
npx skills add tangison/webman --list
```

Install the complete collection:

```bash
npx skills add https://github.com/tangison/webman
```

Install an individual skill with `--skill <name>`.

## Included skills (17)

| Skill | Purpose |
|---|---|
| `tangison-web-loop` | Routes a project through the complete workflow and `PROOF.md` contract |
| `tangison-web-plan` | Read-only discovery, route inventory, architecture, stack selection, and acceptance criteria |
| `tangison-web-content` | Evidence gathering, conversion copywriting (AIDA/PAS/BAB/FAB), SEO metadata, and content QA |
| `tangison-web-experience` | Theme mode (`mono` vs `accent`), 20 interface rules, 10 signature interactions, feature checklist, and abuse-proofing |
| `tangison-web-create` | Complete website builds covering approved routes, UI states, integrations, plus media |
| `tangison-web-audit` | Measured quality audit and separate complexity audit pass |
| `tangison-web-deploy` | GitHub and Vercel deployment, DNS, TLS, live verification, and rollback |
| `tangison-documents` | Print-ready business PDFs, entity routing, and rendered visual QA |
| `tangison-magazine` | Editorial profiles, reports, brochures, HTML/CSS code-to-PDF books, and page-image sets |
| `tangison-tendering` | Procurement intelligence, compliance matrices, commercial/legal/evidence audits, and tender packs |
| `tangison-email-deliverability` | Custom-domain SPF, DKIM, and DMARC setup for Cloudflare, Brevo, Gmail, or Google Workspace |
| `tangison-client-handover` | Post-launch Digital Foundation Pack, reference letter, `N$` renewal schedule, and marketing plans |
| `tangison-brand-photo-studio` | Logo cleanup/tracing, brand asset packs, photo contact sheets, JSON restyle prompts, and cropping |
| `tangison-flyer` | 4:5 promotional flyers, social ads, 3D device breakouts, and 3/5/10-second readability QA |
| `tangison-research` | Cited multi-source General Research and auditable Repo Reproduction |
| `tangison-scraping` | Ethical, robots-compliant Scrapling crawlers and structured exports |
| `tangison-gauntlet-loop` | Blind-critic iteration prompt generator anchored to a named, fetchable reference bar |

## Workflow

```text
Inspect and bootstrap (validate pins + find-skills when needed)
Plan only when requested or blocking
Content + anti-slop review
Experience tokens and Brand definition
Create
Audit (Quality + Complexity passes)
Fix and re-audit
Deploy when requested + Email deliverability
Live audit + Client handover
```

Demo mode activates only when the user explicitly requests a demo. Every specialist skill can also run on its own.

## Start a complete project

Copy the master invocation from [`SUPER_PROMPT.md`](SUPER_PROMPT.md). It pairs Webman with `vercel-labs/skills` (`find-skills`), Superpowers, Ponytail, Impeccable, Hallmark, Taste, SlopMonster, Anime.js, GSAP ScrollTrigger, Vercel Agent Skills, Anthropic official skills, Cloudflare Skills, Marketing Skills, Squirrelscan, plus SEOJuice under one `PROOF.md` ledger.

## Verification and limitations

Webman separates executable checks from prompt-only rules. The automated checks in this repository prove structure, references, hygiene, and pin integrity, while agent adherence during a project still relies on the active model following each `SKILL.md` and recording evidence in `PROOF.md`.

| Gate | Command | What it proves |
|---|---|---|
| `validate.py` | `python3 validate.py` | Every skill has valid `SKILL.md` frontmatter and `agents/openai.yaml`, local references resolve, no banned placeholders, em dashes, or secret-shaped strings appear, `preflight_pdf.py` compiles, and external skill repos are pinned in `skills-lock.json` |
| `validate.py --check-remotes` | adds GitHub API checks | Every pinned commit in `skills-lock.json` and every `--skill` target in `harness-setup.md` exists upstream |
| `tests/` | `python3 -m unittest discover -s tests -v` | Automated unit and integration tests for `validate.py` and `preflight_pdf.py` |
| `.github/workflows/validate.yml` | runs on push and PR | Installs PDF runtime deps, runs tests, and runs `validate.py --check-remotes` |
| `skills/tangison-documents/scripts/preflight_pdf.py` | run per PDF | A4/bleed box check, blank-page detection, page renders, and contact-sheet generation |

### PDF preflight dependencies

`skills/tangison-documents/scripts/preflight_pdf.py` requires the Python packages in [`requirements.txt`](requirements.txt) plus the `pdftoppm` binary from `poppler-utils`:

```bash
pip install -r requirements.txt
# Ubuntu/Debian: sudo apt-get install -y poppler-utils
# macOS: brew install poppler
python3 skills/tangison-documents/scripts/preflight_pdf.py OUTPUT.pdf --render-dir RENDERS
```

### Updating `skills-lock.json`

`skills-lock.json` pins each external skill repository referenced by Webman to a 40-character Git commit SHA. To update a pin, review the upstream diff on GitHub, verify referenced `--skill` names still exist at that commit, update `commit` and `verified`, and run `python3 validate.py --check-remotes`.

### Banking and private values

Live bank details and credentials stay outside this public repository (`.gitignore` excludes `.tangison-private/`, `**/banking.private.md`, and `**/*.secret.md`). Copy [`skills/tangison-documents/references/banking.example.md`](skills/tangison-documents/references/banking.example.md) to `.tangison-private/banking.private.md` locally when issuing payment documents.

## License

MIT. See [`LICENSE`](LICENSE).
