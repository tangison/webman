# The 20 Interface Design Rules

Apply all 20 rules unless the active `mono` mode or `BRAND.md` explicitly overrides one (record any override in `PROOF.md`).

1. **One visual idea per project:** State the visual metaphor in one sentence before writing CSS.
2. **Real hierarchy over box-packing:** Separate sections with whitespace and typographic scale before adding borders or cards.
3. **Strict token discipline:** No raw hex values, magic pixel spacing, or ad-hoc border radii in component files; read every value from design tokens.
4. **Honour shape language:** If the brief specifies square corners, enforce `--radius: 0px` everywhere, including third-party widgets, inputs, modals, floating bars, and toasts.
5. **Maximum two font families (plus optional mono):** Pair one expressive display or brand face with one high-legibility text face; load via `font-display: swap`.
6. **Readable measure:** Cap long-form prose columns at 58 to 72 characters (`max-width: 65ch`) so lines scan comfortably.
7. **Baseline rhythm and 4/8px spacing grid:** Keep vertical section rhythm and internal component padding on consistent multiples of 4px or 8px.
8. **Single primary action per viewport:** Make the primary CTA unmistakable; demote secondary actions to ghost links or text buttons.
9. **Asymmetric editorial pacing:** Vary layout structure across consecutive sections rather than stacking identical 3-column card grids.
10. **Zero decorative AI clutter:** Reject floating status pills, random background blobs, purposeless glassmorphism, and fake metric counters.
11. **Authentic media with declared geometry:** Preserve natural aspect ratios, declare explicit `width` and `height`, serve WebP/AVIF with fallback, and keep SVG logos vector-crisp.
12. **Sub-500KB mobile first-load budget:** Keep initial transferred weight on mobile under 500 KB by trimming unused JS, fonts, and oversized hero images.
13. **Zero layout shift (`CLS < 0.1`):** Reserve space for async content, skeletons, sticky bars, and web fonts so elements never jump after paint.
14. **Visible keyboard focus everywhere:** Provide a high-contrast `:focus-visible` outline (`>= 2px`, `>= 3:1` contrast) on every interactive control.
15. **Touch-ready hit areas:** Size interactive targets to at least `44 x 44 CSS pixels` on touch breakpoints (`320px` to `768px`).
16. **Complete async states:** Design and wire idle, loading, empty, no-results, success, validation error, server error, and offline/retry states for every dynamic surface.
17. **Honest tables and data views:** Align numbers `tabular-nums`, keep headers sticky or repeatable, and avoid horizontal clipping at 320px.
18. **Restrained surface depth:** Use crisp 1px borders or subtle tonal shifts instead of heavy drop shadows.
19. **No dead or deceptive controls:** Never ship `#` links, disabled buttons without explanation, or controls that mimic interactivity while doing nothing.
20. **Verify rendered pixels, not code:** Inspect real screenshots at `320, 375, 390, 414, 768, 1024, 1280, and 1440 px` before calling layout complete.
