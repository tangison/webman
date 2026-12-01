# Webman Skill and Tool Stack

Verify every repository, install command, release, licence, and compatibility from its primary source immediately before installation. Install verified skills at project scope automatically when the harness permits a safe, reversible change. Ask only for global, privileged, destructive, licence-sensitive, uncertain, or harness-blocked installation. Prove every installation and invocation in `PROOF.md`.

## Portable skill infrastructure

### Agent Skills specification

- Source: `https://agentskills.io`
- Purpose: portable `SKILL.md` structure and progressive disclosure.

### Skills CLI and `find-skills`

- Source: `https://github.com/vercel-labs/skills` (pinned in `skills-lock.json`)
- Install name: `find-skills`
- Purpose: discover, install, list, update, remove, and target skills across supported harnesses, plus vetted discovery for specialized tasks.
- Typical commands:

```bash
npx skills add OWNER/REPOSITORY --list
npx skills add OWNER/REPOSITORY --skill SKILL_NAME
npx skills find "react performance"
npx skills list
```

Use only the current harness and project scope by default. Do not add `--global`, target unrelated harnesses, or modify shared configuration without explicit authority.

## Webman foundation

### Webman

- Source: `https://github.com/tangison/webman`
- Install: `npx skills add tangison/webman`
- Purpose: Tangison planning, content, web experience, creation, audit, deployment, documents, magazines, tendering, email deliverability, client handover, brand/photo studio, flyers, research, scraping, and gauntlet prompts.
- Proof: all 17 skills are visible in `npx skills list` and one routing check succeeds.

### Superpowers

- Source: `https://github.com/obra/superpowers` (pinned in `skills-lock.json`)
- Purpose: brainstorming, writing plans, test-driven development, systematic debugging, code review, and verification before completion.
- Setup: use the repository's current official method for the active harness because its hooks and plugin behaviour may extend beyond plain skill files.
- Proof: installed commit, active bootstrap, and evidence that the relevant Superpowers phase ran.

### Ponytail

- Source: `https://github.com/dietrichgebert/ponytail` (pinned in `skills-lock.json`)
- Install names: `ponytail`, `ponytail-audit`
- Purpose: YAGNI, reuse, standard library and native platform preference, dependency restraint, and complexity reduction.
- Proof: installed commit and measurable code or dependency reduction.

### Full-output enforcement (Webman built-in)

- Owner: built natively into `tangison-web-create` and `SUPER_PROMPT.md` (with `validate.py` enforcing banned omission markers across the repo).
- Purpose: require complete files, routes, components, states, and tests without TODOs, omitted code, placeholder comments, skeletons, or "rest follows the same pattern" shortcuts.

## Design and interface direction

Choose one skill as art-direction owner. Others may critique, study references, or audit. Do not blend competing visual rules silently.

### Impeccable

- Source: `https://github.com/pbakaus/impeccable` (pinned in `skills-lock.json`)
- Purpose: design vocabulary, context gathering, typography, colour, spatial design, motion, responsive behaviour, UX writing, anti-pattern detection, critique, hardening, and polish.
- Required use: establish design context before implementation, harden edge states, adapt responsive layouts, critique before release, then polish.
- Proof: context output, detector or audit result, command result, and before-and-after screenshots.

### Taste Skill

- Source: `https://github.com/leonxlnx/taste-skill` (pinned in `skills-lock.json`)
- Install name: `design-taste-frontend`
- Install: `npx skills add https://github.com/leonxlnx/taste-skill --skill design-taste-frontend`
- Purpose: infer the brief and set layout variance, motion intensity, visual density, design-system mapping, and anti-slop preflight.
- Proof: recorded dials, chosen design map, preflight result, and representative renders.

### Hallmark by Together AI

- Source: `https://github.com/nutlope/hallmark` (pinned in `skills-lock.json`)
- Install name: `hallmark`
- Install: `npx skills add https://github.com/nutlope/hallmark --skill hallmark`
- Purpose: build, audit, redesign, or study interface structure while rejecting generic AI patterns.
- Required use: `hallmark study` for approved references when useful, Hallmark as art-direction owner when selected, structural pre-emit critique during creation, and `hallmark audit` as an independent final anti-slop gate.
- Proof: selected macrostructure or study output, slop-test result, and before-and-after render evidence.

### Anthropic official skills

- Source: `https://github.com/anthropics/skills` (pinned in `skills-lock.json`)
- Install names: `frontend-design`, `pdf`, `docx`, `brand-guidelines`
- Purpose: production-grade frontend aesthetic direction (`frontend-design` as one named role or omitted, never stacked as a fourth simultaneous art director), plus authoritative PDF and DOCX document processing for `tangison-documents` and `tangison-client-handover`.

## Engineering, React, Next.js, and Vercel platform skills

### Vercel Agent Skills

- Source: `https://github.com/vercel-labs/agent-skills` (pinned in `skills-lock.json`)
- Install names: `vercel-react-best-practices`, `vercel-composition-patterns`, `web-design-guidelines`, `deploy-to-vercel`
- Purpose: Vercel Engineering rules for React/Next.js performance, component composition, web interface compliance, and preview-first Vercel deployment.

### Cloudflare Skills

- Source: `https://github.com/cloudflare/skills` (pinned in `skills-lock.json`)
- Install name: `cloudflare-email-service`
- Purpose: official Cloudflare Email Service and edge configuration patterns when a project uses Cloudflare DNS, Workers, or Email Routing.

## Motion and scroll

Motion is a required design-system decision, but runtime dependencies remain subject to Ponytail. Use one primary runtime engine unless a measured requirement justifies more.

### Anime.js

- Source: `https://github.com/freshtechbro/claudedesignskills` (pinned in `skills-lock.json`)
- Install name: `animejs`
- Install: `npx skills add https://github.com/freshtechbro/claudedesignskills --skill animejs`
- Purpose: framework-neutral timelines, staggers, keyframes, SVG drawing and morphing, and deliberate interaction choreography.

### GSAP ScrollTrigger

- Source: `https://github.com/freshtechbro/claudedesignskills` (pinned in `skills-lock.json`)
- Install name: `gsap-scrolltrigger`
- Install: `npx skills add https://github.com/freshtechbro/claudedesignskills --skill gsap-scrolltrigger`
- Purpose: advanced scroll-driven storytelling, pinning, scrubbing, parallax, and SVG/Canvas integration when CSS and IntersectionObserver are insufficient.

## Design-system implementation candidates (evaluate, not required installs)

Evaluate component libraries against `BRAND.md`, accessibility, bundle cost, framework fit, ownership, and maintainability:

- **Astryx by Meta** (`facebook/astryx`, `astryx.atmeta.com`): beta React design system candidate for component-heavy product interfaces, internal tools, and dashboards; verify current release and bundle cost before adoption.
- **StyleX** (`facebook/stylex`): optional compile-time styling system when justified by scale.
- **shadcn/ui** (`shadcn-ui/ui`): open-code React primitives when full source ownership is preferred.

## Marketing and content

### Marketing Skills by Corey Haines

- Source: `https://github.com/coreyhaines31/marketingskills` (pinned in `skills-lock.json`)
- Install: `npx skills add https://github.com/coreyhaines31/marketingskills`
- Purpose: product marketing context, customer research, competitor analysis, positioning, copywriting, content strategy, SEO, CRO, analytics, launches, pricing, and growth.
- Webman ownership: Webman preserves facts, brand, route architecture, content approval, and anti-AI writing. Marketing Skills supplies channel and conversion depth.

## Audit and quality tools

Run multiple independent tools because no single audit covers everything.

### Squirrelscan

- Source: `https://github.com/squirrelscan/skills` (pinned in `skills-lock.json`)
- Install: `npx skills add https://github.com/squirrelscan/skills --skill audit-website`
- Purpose: broad website crawling, issue classification, coverage progression, regression comparisons, and repeat audit loops.

### SEOJuice skills

- Source: `https://github.com/calm-north/seojuice-skills` (pinned in `skills-lock.json`)
- Purpose: layered technical, on-page, content, link, and competitive SEO audit when required data exists.

### SlopMonster

- Source: `https://github.com/itsssssjack/slopmonster` (pinned in `skills-lock.json`)
- Install name: `slopmonster`
- Install: `npx skills add https://github.com/itsssssjack/slopmonster --skill slopmonster`
- Purpose: deterministic anti-AI-slop copy checker (`python3 tools/deslop.py`), editorial rewrite discipline, and cross-model editing pass for websites, READMEs, and marketing copy.
- Webman ownership: run `tools/deslop.py` on generated page copy (`CONTENT_PLAN.md` and rendered HTML) during `tangison-web-content` and `tangison-web-audit`, reviewing every match in context rather than gaming the score.

### Core technical CLI tools (non-skill binaries/packages)

- Lighthouse (`GoogleChrome/lighthouse`), axe-core (`dequelabs/axe-core`), Pa11y (`pa11y/pa11y`), Playwright (`microsoft/playwright`), Gitleaks (`gitleaks/gitleaks`), TruffleHog (`trufflesecurity/trufflehog`), OWASP ZAP (`zaproxy/zaproxy`), and ecosystem dependency audit tools.

## Conflict order

1. User's explicit instructions and permissions.
2. Verified facts, law, security, privacy, accessibility, and production safety.
3. Approved `PRODUCT.md`, `BRAND.md`, `BUILD_PLAN.md`, and `CONTENT_PLAN.md`.
4. Webman phase rules and acceptance gates.
5. Superpowers engineering workflow.
6. Ponytail complexity restraint.
7. The named art-direction owner (`Taste`, `Hallmark`, or `Impeccable`) and `tangison-web-experience` tokens/protections underneath it.
8. Supporting marketing, design critique, and audit tools.

Record every conflict, chosen rule, reason, and proof in `PROOF.md`. Never average contradictory guidance into a vague compromise.
