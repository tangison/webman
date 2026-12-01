# Full Site-Feature Checklist

Every item below must be marked `built` or `not applicable` (with a clear justification) in `BUILD_PLAN.md` and verified in `PROOF.md`. Items requiring persistence or search must use a real server endpoint or build-time index, never mock data.

## Core navigation and discovery

- [ ] **Semantic header & responsive navigation:** Accessible landmark `<header>` + `<nav>`, visible focus ring, keyboard-operable mobile drawer with focus trap and Escape-to-close.
- [ ] **Skip to main content link:** First focusable element on every page, visible on `:focus`.
- [ ] **Site search (when > 10 pages or catalog/blog):** Build-time or server-backed search with keyboard shortcut, empty-query state, no-results state, and loading state.
- [ ] **Human-readable `/sitemap`:** Clean HTML route listing indexable public routes grouped by section.
- [ ] **Public `/brand` page:** Mandatory for new builds, full redesigns, and client demos; demonstrates real tokens, logo rules, typography, and swatches from `BRAND.md`.

## Conversion and contact controls

- [ ] **Primary & secondary CTAs:** Clear action labels; zero `#` placeholder anchors.
- [ ] **Async form lifecycle:** Client + server validation, field-level `aria-describedby` errors, disabled-while-submitting spinner with preserved inputs, verified-server-only success state, retryable network/server failure state.
- [ ] **Floating contact bar (when appropriate):** Non-blocking bottom/corner WhatsApp or enquiry bar; never obscures primary content, footer links, or cookie controls; keeps `>= 44x44px` tap targets.
- [ ] **Enquiry modal rules:** Never auto-opens on initial page load or via exit-intent traps; triggered solely by explicit user click; traps focus, restores focus on close, and closes on `Escape`.
- [ ] **Interactive FAQ:** Accessible `<details>/<summary>` or `aria-expanded` accordion; zero hidden duplicate SEO stuffing.

## Trust, legal, and compliance

- [ ] **Cookie consent & preference storage (when non-essential analytics/tracking exists):** Blocks non-essential scripts until consent is recorded; persists user choice accurately; provides easy revoke/update access in the footer.
- [ ] **Legal pages (draft templates flagged for legal review):** `/privacy-policy`, `/terms` (and refund/delivery/accessibility policy where applicable) with accurate business details and dates.
- [ ] **Mandatory Studio footer credit:** Visible `Made by Tangison Studio` anchor linking to `https://studio.tangison.com` on every public page unless explicitly removed by the user.

## Resilience, print, and SEO files

- [ ] **System pages:** Custom `/404` with working search/home recovery, custom `/500` + error boundaries, offline/retry notice where network calls exist, maintenance state when needed.
- [ ] **Demo lock state (explicit demo mode only):** Home + `/brand` unlocked; locked routes serve designed preview cards with `noindex, nofollow` and never leak private data.
- [ ] **Print stylesheet (`@media print`):** Hides nav drawers, floating bars, and decorative chrome; expands collapsed accordions/FAQs where useful; preserves legible dark-on-white typography.
- [ ] **Technical SEO files:** `sitemap.xml`, `robots.txt`, `manifest.webmanifest`, favicon suite, canonical tags, Open Graph / social cards, and validated JSON-LD.
