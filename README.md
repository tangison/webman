# Webman by Tangison Studio

An evidence-led website, brand, document, and digital delivery system for strategy, copywriting, web experience, engineering, auditing, deployment, email deliverability, tendering, and client handover.

Webman uses portable Agent Skills (`SKILL.md`) and works with Codex, Claude Code, Kimi Code, Antigravity, Gemini CLI, Cursor, Windsurf, ZCode, Zed, OpenCode, and other compatible harnesses. It discovers available tools, installs verified pinned skills, defaults to autonomous full builds, uses planning only when requested or blocking, and requires proof in `PROOF.md` for every completion claim.

## Install

List all available skills:

```bash
npx skills add tangison/webman --list
```

Install the complete collection:

```bash
npx skills add https://github.com/tangison/webman
```

Or install an individual skill with `--skill <name>`.

## Included skills (17)

| Skill | Purpose |
|---|---|
| `tangison-web-loop` | Routes a project through the complete workflow and `PROOF.md` contract |
| `tangison-web-plan` | Read-only discovery, research, architecture, scope, and acceptance criteria |
| `tangison-web-content` | Evidence gathering, conversion copywriting (AIDA/PAS/BAB/FAB), SEO metadata, and content QA |
| `tangison-web-experience` | Theme mode (`mono` vs `accent`), 20 interface rules, 10 signature interactions, feature checklist, and abuse-proofing |
| `tangison-web-create` | Complete full-output website implementation, forgotten routes, media pipeline, and UI states |
| `tangison-web-audit` | Evidence-based quality audit and separate complexity audit pass |
| `tangison-web-deploy` | GitHub, Vercel, DNS, TLS, live verification, and rollback |
| `tangison-documents` | Premium print-ready business PDFs, entity routing, and visual QA |
| `tangison-magazine` | Editorial profiles, reports, brochures, HTML/CSS code-to-PDF books, and page-image sets |
| `tangison-tendering` | Procurement intelligence, compliance matrices, commercial/legal/evidence audits, and tender packs |
| `tangison-email-deliverability` | Custom-domain SPF, DKIM, DMARC alignment across Cloudflare, Brevo, and Google Workspace |
| `tangison-client-handover` | Post-launch Digital Foundation Pack, reference letter, `N$` renewal schedule, and Startup/Refresh plans |
| `tangison-brand-photo-studio` | Logo cleanup/tracing, brand asset packs, photo contact sheets, JSON restyle prompts, and cropping |
| `tangison-flyer` | 4:5 promotional flyers, social ads, 3D device breakouts, and 3/5/10-second readability QA |
| `tangison-research` | Primary-source cited General Research and auditable Repo Reproduction |
| `tangison-scraping` | Ethical, robots-compliant Scrapling fetchers, Spider crawls, and RAG Markdown exports |
| `tangison-gauntlet-loop` | Blind-critic iteration prompt generator anchored to a named, fetchable reference bar |

## Workflow

```text
Inspect and bootstrap (validate pins + find-skills when needed)
Plan only when requested or blocking
Content
Experience tokens and Brand definition
Create
Audit (Quality + Complexity passes)
Fix and re-audit
Deploy when requested + Email deliverability
Live audit + Client handover
```

Demo mode is never assumed. It activates only when the user explicitly requests a demo. Every specialist skill can also be invoked independently.

## Start a complete project

Copy the master invocation from [`SUPER_PROMPT.md`](SUPER_PROMPT.md). It connects Webman with `vercel-labs/skills` (`find-skills`), Superpowers, Ponytail, Impeccable, Hallmark, Taste, Anime.js, GSAP ScrollTrigger, Vercel Agent Skills, Anthropic official skills, Cloudflare Skills, Marketing Skills, Squirrelscan, and SEOJuice while keeping one proof ledger.

## Verification and local setup

Webman separates executable verification from harness instructions. The verification layer lives in this repository and runs locally and in CI:

| Gate | Command | What it proves |
|---|---|---|
| `validate.py` | `python3 validate.py` | Every shipped skill has a `SKILL.md` with valid YAML frontmatter and `agents/openai.yaml`, every local reference resolves, zero banned placeholders, em dashes, or secret-shaped strings exist, the PDF preflight script parses and compiles, and all external skill repos in `SUPER_PROMPT.md`, `harness-setup.md`, and `skill-stack.md` are pinned in `skills-lock.json` |
| `validate.py --check-remotes` | adds GitHub API checks | Every pinned commit in `skills-lock.json` and every `--skill` target in `harness-setup.md` exists upstream on GitHub |
| `tests/` | `python3 -m unittest discover -s tests -v` | Automated unit and integration tests for `validate.py` and `preflight_pdf.py` |
| `.github/workflows/validate.yml` | runs on push and PR | Installs PDF runtime deps, runs tests, and runs `validate.py --check-remotes` |
| `skills/tangison-documents/scripts/preflight_pdf.py` | run per PDF | A4/bleed box check, blank-page detection, page renders, and contact-sheet generation |

### PDF preflight dependencies

`skills/tangison-documents/scripts/preflight_pdf.py` requires Python packages in [`requirements.txt`](requirements.txt) plus the system `pdftoppm` binary (`poppler-utils`):

```bash
pip install -r requirements.txt
# Ubuntu/Debian: sudo apt-get install -y poppler-utils
# macOS: brew install poppler
python3 skills/tangison-documents/scripts/preflight_pdf.py OUTPUT.pdf --render-dir RENDERS
```

### Updating `skills-lock.json`

`skills-lock.json` pins every external skill repository referenced by Webman to an exact 40-character Git commit SHA. Update a pin deliberately: inspect the upstream diff on GitHub, verify referenced `--skill` names still exist at that commit, update `commit` and `verified`, and run `python3 validate.py --check-remotes`.

### Banking and private values

Live bank account details and credentials are excluded from this public repository (`.gitignore` ignores `.tangison-private/`, `**/banking.private.md`, and `**/*.secret.md`). Use [`skills/tangison-documents/references/banking.example.md`](skills/tangison-documents/references/banking.example.md) as the local template for `.tangison-private/banking.private.md`.

## License

MIT. See [`LICENSE`](LICENSE).
