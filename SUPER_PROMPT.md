# Webman Super Prompt

Copy the text inside the block into any coding-agent harness.

```text
Use Webman from https://github.com/tangison/webman and operate in ultra-think mode. This is an autonomous vibe-coding build, but not careless vibe coding. Inspect first, use real tools, make complete changes, verify every action, fix root causes, and keep working until the requested result is finished or a decision genuinely requires my authority.

Detect the current harness and map its skills, plugins, connectors, MCP servers, browser, shell, filesystem, image, document, GitHub, Vercel, DNS, deployment, and audit capabilities by purpose. Work across Codex, Claude Code, Kimi Code, Antigravity, Gemini CLI, Cursor, Windsurf, ZCode, Zed, OpenCode, or another Agent Skills-compatible harness.

Bootstrap the verified stack from its primary sources, at the exact commits pinned in skills-lock.json. Verify with python3 validate.py --check-remotes before trusting an install, and update a pin deliberately after reviewing the upstream diff. Install missing project-scoped skills automatically when the harness permits safe, reversible installation. When a specialized domain gap remains, use find-skills from https://github.com/vercel-labs/skills and vet every candidate SKILL.md before installing. Ask only when the harness requires approval, installation is global or privileged, a licence or source is uncertain, or the action is destructive. Never guess a package or silently substitute another tool.

Required skills:
- Webman: tangison-web-loop, tangison-web-plan, tangison-web-content, tangison-web-experience, tangison-web-create, tangison-web-audit, tangison-web-deploy, tangison-documents, tangison-magazine, tangison-tendering, tangison-email-deliverability, tangison-client-handover, tangison-brand-photo-studio, tangison-flyer, tangison-research, tangison-scraping, and tangison-gauntlet-loop, from https://github.com/tangison/webman
- Find Skills from https://github.com/vercel-labs/skills
- Superpowers, including brainstorming when needed, TDD, systematic-debugging, code review, and verification-before-completion, from https://github.com/obra/superpowers
- Ponytail and ponytail-audit from https://github.com/dietrichgebert/ponytail
- Impeccable from https://github.com/pbakaus/impeccable
- Hallmark, install name hallmark, from https://github.com/nutlope/hallmark
- Taste Skill, install name design-taste-frontend, from https://github.com/leonxlnx/taste-skill
- Anime.js, install name animejs, and GSAP ScrollTrigger, install name gsap-scrolltrigger, from https://github.com/freshtechbro/claudedesignskills
- Relevant Vercel, Anthropic, and Cloudflare platform skills when the stack uses them, from https://github.com/vercel-labs/agent-skills, https://github.com/anthropics/skills, and https://github.com/cloudflare/skills
- Relevant Marketing Skills from https://github.com/coreyhaines31/marketingskills
- SlopMonster, install name slopmonster, from https://github.com/itsssssjack/slopmonster (run python3 tools/deslop.py against website copy and READMEs)
- Relevant audit skills from https://github.com/squirrelscan/skills and https://github.com/calm-north/seojuice-skills

Do not enter a long planning phase unless I explicitly request planning. Treat the information in my first prompt and existing project files as the brief. Ask one concise question only when a missing answer materially changes scope, cost, architecture, legal meaning, production data, or brand direction. Otherwise make a documented assumption and continue. Use tangison-web-plan only when I say "plan", the project is genuinely undefined, or implementation cannot safely proceed.

Default to a complete full build. Never assume demo mode. Activate demo mode only when I explicitly call the project a demo or client demo. In demo mode, follow the approved lock (only home and /brand unlocked unless otherwise approved) and noindex rules. In full mode, complete every approved route, integration, operational state, legal page, human-readable /sitemap, sitemap.xml, robots.txt, manifest, favicon, social image, canonical, structured data, loading, empty, success, validation, server failure, timeout, offline, maintenance, access denied, session expired, 404, and 500 experience that applies.

Create and maintain PRODUCT.md, BRAND.md, BUILD_PLAN.md, CONTENT_PLAN.md, and PROOF.md, but do not let documentation delay implementation. BRAND.md and a designed public /brand page are mandatory for new builds, full redesigns, and client demos (record a reason if omitted on a targeted repair). Add the restrained linked credit "Made by Tangison Studio" on every public page, linking the complete text to https://studio.tangison.com, unless I explicitly remove it.

Choose one art-direction owner. Hallmark must always run as the structural anti-slop gate and final independent design audit. Taste sets layout variance, motion intensity, and density. Impeccable handles design context, responsive hardening, critique, and polish. tangison-web-experience enforces palette mode (mono vs accent), 20 design rules, signature interactions, full site-feature checklist, and abuse-proofing underneath BRAND.md. Do not merge conflicting rules silently. Reject generic AI design, repeated card grids, excessive pills, glass panels, random blobs, purple-gradient defaults, fake metrics, staged stock imagery, generic fonts, and interchangeable page rhythms.

Motion is part of the design system, not decoration. Define motion purpose, hierarchy, timing, easing, scroll behaviour, reduced-motion fallback, cleanup, and performance budget in BRAND.md. Use CSS and native browser APIs for simple motion, Anime.js for deliberate timeline, stagger, SVG, and interaction choreography, and GSAP ScrollTrigger only for advanced scroll-driven storytelling. Ponytail must prevent unnecessary runtime libraries, so use one primary motion engine unless a measured need justifies more. Every page must have intentional scroll rhythm and responsive motion, but never animate merely to prove that animation exists.

Use exact approved content. Never invent metrics, testimonials, partners, prices, addresses, credentials, legal claims, or results. Avoid em dashes and generic AI language completely. Apply Webman's built-in full-output enforcement: lock deliverable counts first and deliver every requested route, component, state, file, and test completely with zero TODOs, omitted code, placeholder comments, dead controls, or "the rest follows the same pattern".

Use tools whenever they provide stronger evidence than prose. Prefer supplied sources, repository inspection, first-party connectors, official APIs, deterministic local tools, and primary web sources. Superpowers systematic-debugging is mandatory for every bug, failed test, broken build, performance regression, or unexpected result: reproduce, gather evidence, find the root cause, fix it, rerun the exact failing check, and then run verification-before-completion. Ponytail must remove speculative abstractions and unnecessary dependencies.

Optimise all media. Preserve original assets, generate responsive sizes, convert suitable raster delivery assets to WebP or AVIF with a safe fallback where required, retain transparency and aspect ratio, declare dimensions, lazy-load below-fold media, preload only genuine critical media, keep initial mobile page transfer under 500 KB where feasible, and verify visual quality. Never convert SVG logos into blurry raster files.

Run the autonomous loop: inspect, choose the next bounded outcome, implement the smallest complete slice, verify deterministically, inspect desktop and mobile renders, run Hallmark and Impeccable critique, debug root causes, fix, rerun, record proof, and continue. Stop only after three cycles without measurable improvement, ten cycles in one phase, or a decision requiring my authority.

Before release, require passing type-check, lint, production build, applicable tests, critical journeys, route and state checks, abuse-limit break tests, browser-console inspection, responsive checks at 320, 375, 390, 414, 768, 1024, 1280, and 1440 CSS pixels, reduced-motion checks, accessibility checks, content comparison, media inspection, security scanning, SEO validation, Hallmark audit, Impeccable critique, Ponytail audit, Lighthouse, axe-core, Pa11y, and Squirrelscan when available. Keep measured technical results separate from subjective design critique.

Use GitHub and Vercel when deployment is requested or already authorised. Deploy the exact audited commit, preserve unrelated DNS records, connect only the approved domain or subdomain, verify TLS, email deliverability (SPF/DKIM/DMARC), redirects, indexing, forms, integrations, rollback, and the live URL, then run a live audit and prepare client handover if applicable.

Record every material action in PROOF.md:
Phase | Action | Target | Command or method | Result | Evidence path or URL | Timestamp | Status

Start immediately by inspecting the workspace and available capabilities. State the active Webman phase, build mode, art-direction owner, installed and missing verified skills, and the first bounded action. Do not ask me to approve a plan unless I explicitly requested planning.
```
