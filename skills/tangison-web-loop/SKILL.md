---
name: tangison-web-loop
description: Autonomously orchestrate complete Tangison website and digital production work from workspace inspection through research, content, brand definition, experience tokens, creation, audit, fixes, deployment, email deliverability, live verification, and client handover. Default to full-build execution, invoke planning only when explicitly requested or genuinely blocking, and activate demo mode only when the user explicitly says the project is a demo.
---

# Tangison Web Loop

Use specialist skills with clear ownership and preserve their handoffs. Default to autonomous execution, not a ceremonial planning process.

## Universal operating foundation

Webman follows the open Agent Skills format and works across Codex, Claude Code, Kimi Code, Antigravity, Gemini CLI, Cursor, Windsurf, Zed, OpenCode, and other compatible harnesses. Detect the harness and map capabilities by purpose. Never weaken a gate because a command has a different name.

Use tool calling seriously. When a tool can inspect current state, search the web, read a source, calculate, render, test, audit, deploy, or verify more reliably than a prose answer, call the tool. Prefer primary sources and first-party connectors. Use parallel calls only for independent read-only work. Never fabricate output, conceal a failed tool, or call an action complete without proof.

Read [references/operating-foundation.md](references/operating-foundation.md), [references/harness-setup.md](references/harness-setup.md), and [references/skill-stack.md](references/skill-stack.md) before starting a full project.

Treat the user's first prompt, supplied files, and existing repository as the working brief. Ask one concise question only when a missing answer materially changes scope, cost, architecture, legal meaning, production data, or brand direction. Otherwise record a reasonable assumption and continue.

## Skills in the system

### Core web pipeline

1. `tangison-web-plan`: read-only discovery, research, positioning, architecture, scope, route matrix, risks, and acceptance criteria.
2. `tangison-web-content`: evidence gathering, editorial plan, conversion copywriting, exact page copy, interface text, SEO copy, and content approval.
3. `tangison-web-experience`: theme mode (`mono` vs `accent`), design tokens, 20 interface rules, signature scroll/cursor interactions, full site-feature checklist, abuse-proofing limits, and draft launch growth plans.
4. `tangison-web-create`: implementation of every approved route, operational state, integration, responsive layout, media pipeline, motion cleanup, and system page.
5. `tangison-web-audit`: measured technical, security, accessibility, SEO, responsive, design, and complexity audits, safe fix loop, re-audit, and release verdict.
6. `tangison-web-deploy`: GitHub, Vercel, preview or production configuration, subdomain connection, live verification, and rollback.

### Specialist document, brand, marketing, and operational skills

7. `tangison-documents`: transactional and formal business PDFs (quotations, invoices, contracts, NDAs, letters, reports, certificates).
8. `tangison-magazine`: editorial company profiles, annual reports, brochures, lookbooks, HTML/CSS-to-PDF code profiles, and page-image publications.
9. `tangison-tendering`: procurement intelligence, compliance matrices, evidence audits, and evaluator-ready RFP/RFQ/EOI submissions.
10. `tangison-email-deliverability`: SPF, DKIM, and DMARC domain alignment across Cloudflare, Brevo, and Google Workspace.
11. `tangison-client-handover`: post-launch Digital Foundation Pack, signed reference letter, `N$` renewal schedule, and Startup/Refresh marketing guides.
12. `tangison-brand-photo-studio`: logo cleanup/tracing, brand asset packs, photo contact sheets, JSON restyle prompts, and programmatic cropping.
13. `tangison-flyer`: 4:5 promotional flyers, social ads, 3D device breakouts, and 3/5/10-second readability QA.
14. `tangison-research`: deep cited multi-source General Research and auditable Repo Reproduction.
15. `tangison-scraping`: ethical, robots-compliant Scrapling crawlers and structured extraction pipelines.
16. `tangison-gauntlet-loop`: blind-critic iteration prompt generator bound to a named, fetchable reference bar.

External specialist sources and ownership rules are defined in [references/skill-stack.md](references/skill-stack.md). Install verified project-scoped skills automatically when the harness supports safe, reversible installation. Ask only for global, privileged, destructive, uncertain, or licence-sensitive changes. Prove each installation and invocation.

## Routing

- A full website request defaults to a complete full-build sequence (`plan if needed -> content -> experience + create -> audit -> deploy when requested`).
- A clear single-phase request runs only the relevant specialist skill, reading existing handoff files first.
- Run `tangison-web-plan` only when the user explicitly requests planning, the project is genuinely undefined, or implementation cannot safely proceed.
- Activate demo mode only when the user explicitly says `demo`, `client demo`, or equivalent. Never infer demo mode from a client project, preview URL, or incomplete content.
- A company profile can route to `tangison-magazine` (visual or HTML/CSS code-to-PDF) or `tangison-documents` (flow text); ask which fits when unclear.
- Quotations, invoices, contracts, letters, and formal PDFs route to `tangison-documents`.
- Tenders, RFPs, RFQs, and procurement bids route to `tangison-tendering`.
- Custom-domain email/spam issues route to `tangison-email-deliverability`.
- Post-launch closeout packs route to `tangison-client-handover`.

## Full sequence

### Phase 0: Harness and tool bootstrap

1. Detect the active harness and installed skills, plugins, connectors, MCP servers, and CLIs.
2. Read [references/harness-setup.md](references/harness-setup.md).
3. Verify current primary repositories, licences, commits in `skills-lock.json`, installation names, and installation instructions.
4. Install missing project-scoped skills automatically when installation is safe, reversible, and supported (using `vercel-labs/skills` `find-skills` when an unpinned specialty is needed, vetting the full `SKILL.md` before installing).
5. Request approval only when the harness requires it or installation is global, privileged, destructive, licence-sensitive, or from an unverified source.
6. Verify visibility and one real invocation per required capability.
7. Record versions, paths, commands, results, and evidence in `PROOF.md`.

Do not continue with a silently degraded workflow. If a specialist tool is unavailable, state the limitation and use a named, evidence-based fallback.

### Phase 1: Brief or plan

If the user did not request planning and the brief is sufficient, create or update the minimum working `PRODUCT.md`, `BRAND.md`, `BUILD_PLAN.md`, and `CONTENT_PLAN.md` from verified information, then proceed. These are living execution records, not approval rituals.

When planning is explicitly requested or required for safety, run `tangison-web-plan` and produce `PRODUCT.md`, `BRAND.md`, `BUILD_PLAN.md`, approved build mode, route and state matrix, risks, dependencies, and acceptance criteria.

### Phase 2: Content

Run `tangison-web-content` using the approved brief or plan. Produce `CONTENT_PLAN.md` with exact page copy, interface states, metadata, source notes, and unresolved content decisions. Never let layout fabricate content to fill space.

### Phase 3: Experience and create

Run `tangison-web-experience` alongside `tangison-web-create`. Full mode is the default. In explicitly requested demo mode, unlock only the home page and `/brand` (plus any explicitly approved demo routes) and build designed locked states for the rest. In full mode, complete all approved routes, integrations, abuse protections, system pages, and operational states.

The production build, type checker, linter, and applicable tests must pass before audit.

### Phase 4: Audit and fix

Run `tangison-web-audit` (keeping the Quality Audit separate from the optional Complexity Audit). Fix authorised critical/P0 and high/P1 findings, validate the build, and re-run the exact detector. Do not deploy without a pass or an explicit, documented user acceptance of remaining P1 risk.

### Phase 5: Deployment

Run `tangison-web-deploy` only when deployment is requested or already authorised.

- **Client demo mode (explicit only):** GitHub repo prepared safely, Vercel preview connected, approved subdomain attached, `noindex, nofollow` enforced, irreversible integrations disabled or in test mode, only approved routes unlocked, live smoke audit completed.
- **Full build:** deploy the exact audited commit to preview, staging, or production. Never downgrade a full build to a locked demo.

Verify custom-domain DNS and email authentication with `tangison-email-deliverability` whenever forms or transactional emails send from the client domain.

### Phase 6: Feedback and continuation

Record client feedback as decisions, not scattered comments. Update plan and content first when scope changes, then rebuild and re-audit.

### Phase 7: Production deployment and live audit

Run `tangison-web-deploy` against the exact audited commit. Verify domain, TLS, redirects, forms, analytics, consent, indexing, sitemap, metadata, and rollback, then run a focused `tangison-web-audit` against the public URL. Follow up with `tangison-client-handover` when delivering the Digital Foundation Pack.

## Interview rule

Ask one concise question at a time when a critical choice is missing. Do not send a long questionnaire. Continue with safe work between answers when possible. Do not ask for plan approval unless the user explicitly requested planning.

## Specialist orchestration

- **Superpowers (`obra/superpowers`):** engineering-process owner (brainstorming when ambiguous, TDD for non-trivial behaviour, `systematic-debugging` for every failure, code review before release, verification-before-completion).
- **Ponytail (`dietrichgebert/ponytail`):** complexity owner (YAGNI, reuse, platform/stdlib preference, minimum dependencies, root-cause simplification).
- **Art-direction owner:** choose **one** primary art-direction owner (`Taste`, `Hallmark`, or `Impeccable`). `Hallmark` always runs as the structural anti-slop gate and final independent audit. `Impeccable` supplies design context, responsive hardening, critique, and polish. `tangison-web-experience` enforces Studio tokens, site features, and abuse protections underneath `BRAND.md`. Never merge conflicting rules silently.
- **Full-output enforcement (built into Webman):** forbids skipped files, truncated implementations, TODOs, placeholder comments, inactive controls, and "rest follows the same pattern" shortcuts.
- **Vercel & Anthropic platform skills:** use `vercel-labs/agent-skills` (`vercel-react-best-practices`, `web-design-guidelines`, `deploy-to-vercel`) for Next.js/React and Vercel workflows, and `anthropics/skills` (`frontend-design`, `pdf`, `docx`) where specialized artifact generation applies.
- **Motion skills:** CSS transitions and `IntersectionObserver` first; `animejs` for timelines/staggers/SVG; `gsap-scrolltrigger` only for advanced scrollytelling. Use one primary runtime motion engine unless a measured requirement justifies more.

## State and truthfulness

At every phase, report what is approved, complete, simulated, locked, failed, awaiting user authority, and needed next. Never describe a demo as a complete production system, an unmeasured audit as a pass, or a Vercel build as launched until the live domain is verified.

## Evidence ledger

Maintain `PROOF.md` throughout the workflow using Webman's 8-column contract:

`Phase | Action | Target | Command or method | Result | Evidence path or URL | Timestamp | Status`

Acceptable proof includes source links, inspected files, diffs, test output, audit JSON, screenshots, commit SHAs, deployment IDs, DNS lookups, HTTP responses, and live URLs. Redact secrets. A claim without proof remains incomplete.

## Content and design standards

- Use concrete, human copy with zero em dashes.
- Reject "revolutionise", "unlock", "next generation", "cutting edge", "seamless", "game changing", fabricated metrics, and generic testimonials.
- Preserve exact supplied facts and brand assets.
- Add a restrained `Made by Tangison Studio` footer credit linked to `https://studio.tangison.com` on every public web page unless the user explicitly removes it for that project.
- Keep initial mobile page weight under `500 KB` where feasible without sacrificing content completeness.
- Avoid repetitive card grids, arbitrary gradients, excessive pills, decorative dashboards, and generic stock imagery.
- Build every necessary loading, empty, error, offline, maintenance, locked, access, 404, and 500 state.
- Convert suitable raster delivery assets to WebP or AVIF, keep safe fallbacks when required, preserve originals and transparency, retain SVG logos as SVG, declare dimensions, and inspect desktop and mobile crops.

## Stop conditions

Pause and request direction when:

- the next action changes an external system without clear authority;
- a missing decision materially changes scope, architecture, cost, legal meaning, or production data;
- required credentials or brand assets are unavailable;
- a release gate fails;
- no measurable improvement occurs after three audit cycles;
- ten fix cycles have run in one session.

The workflow ends only when the requested output is complete, verified, documented, and, when requested, deployed and live-audited, or when the user intentionally stops at an earlier phase.
