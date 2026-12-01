---
name: tangison-web-experience
description: Design-and-experience layer for Tangison and client websites. Covers palette strategy (the third-colour rule and monochrome mode), the 20 interface design rules, ten signature scroll and cursor interactions with reduced-motion fallbacks, the full site-feature checklist (search, floating contact, cookie banner, FAQ, async form states, print styles), abuse-proofing and legal safeguards, and a draft social growth playbook. Use whenever a build needs a colour palette, accent colour or theme decision, an intentional motion or cursor interaction, a floating bar or modal rule, a full feature checklist, protection against spam or runaway API costs, or a launch content calendar. Runs after tangison-web-plan and tangison-web-content, alongside tangison-web-create, and before tangison-web-audit.
---

# Tangison Web Experience

This skill defines visual tokens, motion behaviour, and abuse protections for a website. It does not write copy (`tangison-web-content`), deploy (`tangison-web-deploy`), or run the release audit (`tangison-web-audit`). It supplies design tokens, interaction patterns, feature requirements, and rate limits to `tangison-web-create` and hands verification targets to `tangison-web-audit`.

## Pipeline placement and ownership

```text
tangison-web-plan -> tangison-web-content -> tangison-web-create + tangison-web-experience -> tangison-web-audit -> tangison-web-deploy
```

- Treat the fact ledger, `BRAND.md`, `CONTENT_PLAN.md`, and the approved brief as authoritative. Never invent a brand fact or metric to justify a design choice.
- Respect Webman's single art-direction owner rule (`Taste`, `Hallmark`, or `Impeccable`). Where a rule in this skill conflicts with the approved `BRAND.md` or the named art-direction owner, `BRAND.md` and the explicit brief take precedence. Record every resolved conflict in `PROOF.md`.
- Hand the checklist in [references/site-features.md](references/site-features.md) and the protections in [references/abuse-proofing.md](references/abuse-proofing.md) to `tangison-web-audit` as explicit audit targets.
- Keep the standing Studio rules: a visible `Made by Tangison Studio` credit linked to `https://studio.tangison.com` on every public page unless the user explicitly removes it for that project, and a named top-in-niche benchmark site (using `https://wearecollins.com` as the editorial baseline only when the project has no more specific industry leader).
- Respect build mode: in explicitly requested demo mode, unlock only the home page and `/brand` (plus any routes explicitly approved by the user) and lock all other planned routes with a designed preview state; in full mode, build and unlock every approved route and applicable feature.

## Step 1: Read the brief and pick a theme mode

Read the owner's brief and `BRAND.md` first, then choose one mode and log it in `PROOF.md`:

| Mode | When | Accent |
|---|---|---|
| `mono` | The owner requests monochrome, black-and-white, or no accent colour; default for dark, industrial, or ultra-restrained brands when no colour is decided. | None. `--accent` stays unset. Hierarchy comes from contrast, scale, weight, spacing, and thin rules. |
| `accent` | The owner wants colour, or a brand logo/brief establishes one focal accent. | One primary accent chosen via [references/colour.md](references/colour.md). |

If the owner has not chosen an accent colour, implement `mono` first, wire `--accent` as a single CSS custom property, and present two or three candidate accents side by side with measured WCAG AA contrast ratios before applying any colour to the live build.

Every build uses semantic design tokens for colour, typography, spacing, border radii, borders, and surface depth. A theme change must be a token change, never a manual find-and-replace.

## Step 2: Apply the design rules

Read [references/design-rules.md](references/design-rules.md) and apply all 20 rules. Where a rule collides with `mono` mode (such as neutral tinting) or an explicit `BRAND.md` rule, `BRAND.md` and the active mode win; record each collision in `PROOF.md`.

Shape language is a brief-level decision. If the brief specifies square geometry, set `--radius: 0px` across every component, including buttons, inputs, cards, modals, floating bars, and canvas-rendered UI. Check UI library defaults explicitly so rounded corners do not leak back in.

## Step 3: Choose signature interactions

Read [references/interactions.md](references/interactions.md). It defines 10 interactions, when each fits, implementation notes, and reduced-motion fallbacks.

- Choose only interactions that reinforce the client's subject matter (for example, a blueprint line reveal for engineering or a progress road for logistics). Never add motion purely as decoration.
- Use at most 3 signature interactions per site and at most 1 focal signature interaction per page, unless the brief explicitly specifies more.
- Every interaction must run via CSS, IntersectionObserver, Anime.js, or GSAP ScrollTrigger (one primary runtime engine unless justified), clean up on unmount, and pass the performance and `prefers-reduced-motion` gates. Drop any effect that fails and record the drop in `PROOF.md`.

## Step 4: Build the feature checklist

Read [references/site-features.md](references/site-features.md). Every item must be implemented or explicitly marked `not applicable` with a concrete reason in `BUILD_PLAN.md` or `PROOF.md`. Features requiring persistence or backend logic (search index, forms, cookie consent storage) require a working server or static index implementation, never a fake stub.

Follow the floating bar and enquiry modal rules in [references/site-features.md](references/site-features.md): modals never auto-open on page load, and confirmation states appear only after a verified server response.

## Step 5: Defend the site

Read [references/abuse-proofing.md](references/abuse-proofing.md) before writing any handler that calls a paid API, sends email or SMS, accepts file uploads, creates accounts, or serves large downloads. Assume hostile traffic. Implement the stated limits only for capabilities the site actually exposes, then try to break each limit and log the verification result in `PROOF.md`.

Legal templates (privacy policy, terms, cookie notice) must be marked as drafts for legal review before production sign-off. Never present generated legal copy as jurisdiction-specific legal advice.

## Step 6: Growth playbook (only when asked)

Read [references/growth.md](references/growth.md) only when the owner asks for launch copy, a posting schedule, or an ad plan. All outputs are drafts. Never post, schedule, boost, or fund ads without explicit user approval.

## Hard stops

Stop and ask the user before any of these actions:

1. Spending money or creating, funding, or launching paid campaigns.
2. Posting or scheduling content on a live public account.
3. Applying an unapproved accent colour.
4. Creating, rotating, or exposing a secret or API key.
5. Bypassing a security limit, auth gate, or deployment protection.
6. Using an image, font, or code dependency whose licence is unverified.
7. Treating template legal copy as final reviewed legal advice.

## Output and proof

Record evidence in `PROOF.md` using Webman's 8-column contract:

`Phase | Action | Target | Command or method | Result | Evidence path or URL | Timestamp | Status`

Record:

- Active theme mode, defined tokens, and any resolved rule collisions.
- Measured contrast ratios for every text, surface, and UI border pairing.
- Interaction measurements (frame timing / INP / CLS, `prefers-reduced-motion: reduce` behaviour, keyboard usability).
- Feature checklist status (`built`, `not applicable`, or `dropped` with reason).
- Abuse-limit break-test commands and HTTP responses.
- Asset provenance list (source, dimensions, and licence for every image, font, and library).
- Responsive verification across `320, 375, 390, 414, 768, 1024, 1280, and 1440 CSS pixels`, keyboard-only navigation, and initial mobile transfer weight (`< 500 KB` target).

## Writing standard

Use short sentences, plain words, and concrete facts. Zero em dashes. Zero generic AI filler (`cutting-edge`, `world-class`, `seamless`, `synergy`, `revolutionise`). Never invent clients, metrics, testimonials, or results; mark missing inputs `[needs input]` or resolve them in `CONTENT_PLAN.md`.
