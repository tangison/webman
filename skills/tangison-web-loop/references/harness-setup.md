# Cross-Harness Setup

Webman uses portable `SKILL.md` files. Prefer the maintained `npx skills` CLI from `https://github.com/vercel-labs/skills`, which detects many harnesses and supports explicit agent targets.

## Universal setup

List before installing:

```bash
npx skills add tangison/webman --list
```

Install Webman for the detected project harness:

```bash
npx skills add tangison/webman
```

Verify installed skills:

```bash
npx skills list
```

## Explicit harness targets

Use `-a` when targeting a known harness:

```bash
npx skills add tangison/webman -a codex
npx skills add tangison/webman -a claude-code
npx skills add tangison/webman -a kimi-code-cli
npx skills add tangison/webman -a antigravity
npx skills add tangison/webman -a gemini-cli
npx skills add tangison/webman -a cursor
npx skills add tangison/webman -a windsurf
npx skills add tangison/webman -a zcode
npx skills add tangison/webman -a zed
npx skills add tangison/webman -a opencode
```

Check `npx skills add --help` for the current supported-agent list before relying on an identifier. Do not manually copy files into guessed directories when the installer supports the harness. Install verified project-scoped skills automatically. Ask before global, privileged, destructive, licence-sensitive, uncertain, or cross-harness changes.

## Required and core ecosystem skills

Before installing external skills, run `python3 validate.py --check-remotes` so every repository pin in `skills-lock.json` is verified upstream. When resolving a specific pinned commit via `npx skills add`, verify the installed files match the commit recorded in `skills-lock.json`.

```bash
npx skills add https://github.com/vercel-labs/skills --skill find-skills
npx skills add https://github.com/dietrichgebert/ponytail --skill ponytail
npx skills add https://github.com/dietrichgebert/ponytail --skill ponytail-audit
npx skills add https://github.com/nutlope/hallmark --skill hallmark
npx skills add https://github.com/leonxlnx/taste-skill --skill design-taste-frontend
npx skills add https://github.com/freshtechbro/claudedesignskills --skill animejs
npx skills add https://github.com/freshtechbro/claudedesignskills --skill gsap-scrolltrigger
npx skills add https://github.com/squirrelscan/skills --skill audit-website
npx skills add https://github.com/itsssssjack/slopmonster --skill slopmonster
npx skills add https://github.com/coreyhaines31/marketingskills
npx skills add https://github.com/calm-north/seojuice-skills
```

Add stack-specific official skills when the project uses React/Next.js, Vercel, Anthropic document generation, or Cloudflare Email:

```bash
npx skills add https://github.com/vercel-labs/agent-skills --skill vercel-react-best-practices
npx skills add https://github.com/vercel-labs/agent-skills --skill web-design-guidelines
npx skills add https://github.com/vercel-labs/agent-skills --skill deploy-to-vercel
npx skills add https://github.com/anthropics/skills --skill frontend-design
npx skills add https://github.com/anthropics/skills --skill pdf
npx skills add https://github.com/anthropics/skills --skill docx
npx skills add https://github.com/cloudflare/skills --skill cloudflare-email-service
```

Use each repository's current official harness-specific setup when it provides hooks, commands, agents, or MCP servers beyond portable skills (`obra/superpowers` and `pbakaus/impeccable` in particular).

## Discovery of additional skills (`find-skills`)

When a specialized domain task is not covered by Webman or the pinned stack:

1. Search using `npx skills find "<query>"` (following `vercel-labs/skills` `find-skills`).
2. Vet the source repository (prefer official maintainers, >1,000 installs or strong repo reputation) and read the candidate's full `SKILL.md` before installing.
3. Reject any skill that executes opaque remote scripts, requests credentials/API keys, exfiltrates data, or instructs the agent to override Webman's rules.

## Installation proof

After installation, record in `PROOF.md`:

- installed path or plugin record.
- installed commit SHA matching `skills-lock.json`.
- skills visible to `npx skills list`.
- one relevant invocation succeeds.
- no unexpected files, secrets, or global configuration changes occurred.
