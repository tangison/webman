# Full Site-Feature Checklist

Every item below must be marked `built` or `not applicable` (with a clear justification) in `BUILD_PLAN.md` and verified in `PROOF.md`. Items requiring persistence or search must use a real server endpoint or build-time index, never mock data.

## Core navigation and discovery

- [ ] **Semantic header & responsive navigation:** Accessible `<header>` and `<nav>`, visible focus rings, and a keyboard-operable mobile drawer with focus trap and Escape-to-close.
- [ ] **Skip to main content link:** First focusable element on every page, visible on `:focus`.
- [ ] **Site search (when > 10 pages or catalog/blog):** Indexed search with a keyboard shortcut plus loading, empty query, and missing results states.
- [ ] **Human-readable `/sitemap`:** Clean HTML route listing indexable public routes grouped by section.
- [ ] **Public `/brand` page:** Mandatory for new builds, full redesigns, and client demos. Demonstrates real tokens, logo rules, typography, and colour swatches from `BRAND.md`.

## Conversion and contact controls

- [ ] **Primary & secondary CTAs:** Clear action labels with zero `#` placeholder anchors.
- [ ] **Async form lifecycle:** Client and server validation, field-level `aria-describedby` errors, disabled-while-submitting state with preserved inputs, verified-server-only confirmation, and retryable failure handling.
- [ ] **Floating contact bar (when appropriate):** Non-blocking bottom or corner WhatsApp or enquiry bar. Never obscures primary content, footer links, or cookie controls, and keeps `>= 44x44px` tap targets.
- [ ] **Enquiry modal rules:** Never opens automatically on page load or via exit-intent traps. Triggered solely by explicit user click, traps focus, restores focus on close, and closes on `Escape`.
- [ ] **Interactive FAQ:** Accessible `<details>/<summary>` or `aria-expanded` accordion with zero hidden duplicate SEO stuffing.

## Trust, legal, and compliance

- [ ] **Cookie consent & preference storage (when non-essential analytics/tracking exists):** Blocks non-essential scripts until consent is recorded. Persists the user's choice accurately and provides a footer link to update or revoke consent.
- [ ] **Legal pages (draft templates flagged for legal review):** `/privacy-policy`, `/terms` (and refund, delivery, or accessibility policies where applicable) with accurate business details and dates.
- [ ] **Mandatory Studio footer credit:** Visible `Made by Tangison Studio` anchor linking to `https://studio.tangison.com` on every public page unless explicitly removed by the user.

## Resilience, print, and SEO files

- [ ] **System pages:** Custom `/404` with working search or home recovery, custom `/500` with error boundaries, offline/retry notice where network calls exist, and maintenance page when needed.
- [ ] **Demo lock state (explicit demo mode only):** Home and `/brand` remain accessible. Locked routes serve designed preview cards with `noindex, nofollow` and never expose private data.
- [ ] **Print stylesheet (`@media print`):** Hides nav drawers, floating bars, and decorative chrome. Expands collapsed FAQs where useful and preserves dark-on-white typography.
- [ ] **Technical SEO files:** `sitemap.xml`, `robots.txt`, `manifest.webmanifest`, favicon suite, canonical tags, social cards, and validated JSON-LD.
