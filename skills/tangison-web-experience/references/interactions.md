# Ten Signature Scroll and Cursor Interactions

Use interactions only when they clarify content or domain meaning. Cap at **3 signature interactions per site** and **1 focal interaction per page**. Prefer CSS and IntersectionObserver for simple transitions; use Anime.js or GSAP ScrollTrigger only when timeline sequencing or scrubbing justifies the runtime cost.

| # | Interaction | Best fit | Implementation path | Reduced-motion fallback |
|---|---|---|---|---|
| 1 | **Staggered hero entrance** | All flagship landing pages | CSS keyframes or Anime.js timeline on opacity/translateY (`<= 500ms`) | Render immediately at final opacity/position |
| 2 | **Blueprint / hairline reveal** | Architecture, engineering, construction | `IntersectionObserver` animating SVG `stroke-dashoffset` or `scaleX` rules | Draw static completed lines immediately |
| 3 | **Section progress rail / road** | Logistics, multi-step processes, long guides | Scroll-linked `scaleY`/`scaleX` transform on GPU layer | Static step markers with active-section highlight |
| 4 | **Pinned split narrative** | Product walkthroughs, case studies | CSS `position: sticky` or GSAP ScrollTrigger pin on desktop only | Normal vertical flow of media + copy |
| 5 | **Editorial image curtain** | Portfolios, hospitality, real estate | `clip-path: inset(...)` reveal triggered once by `IntersectionObserver` | Immediate unclipped image |
| 6 | **Magnetic CTA detent** | Studio or boutique focal buttons (desktop pointer only) | `pointermove` listener gated by `(hover: hover) and (pointer: fine)` (`<= 6px` travel) | Standard hover colour/underline shift |
| 7 | **Cursor-linked spec preview** | Project indexes, service tables | Floating preview thumbnail inside `(hover: hover)` containers | Inline thumbnail or click-to-open card |
| 8 | **Counter / metric roll** | Verified operational figures only | `IntersectionObserver` stepping verified numbers once on entry | Show exact verified figure immediately |
| 9 | **Accordion height/chevron morph** | FAQs, compliance matrices, pricing tiers | CSS Grid `grid-template-rows: 0fr -> 1fr` + `aria-expanded` | Instant open/close state |
| 10 | **Horizontal marquee / ticker** | Verified partner marks or press strip (never fake logos) | Pure CSS `transform: translateX` with pause-on-hover and focus-within | Static wrapped logo grid |

## Mandatory performance and accessibility gates

- **Compositor properties only:** Animate `transform`, `opacity`, and restrained `clip-path`. Never animate `width`, `height`, `top`, `left`, or `margin`.
- **Clean lifecycle:** Every `IntersectionObserver`, `requestAnimationFrame`, scroll listener, and GSAP/Anime instance must disconnect or revert on route unmount.
- **Zero blocking of first paint:** Hero text and primary CTA must remain visible and interactive even if JavaScript fails or loads late.
- **Reduced motion:** Wrap all non-essential motion in `@media (prefers-reduced-motion: no-preference)` or check `window.matchMedia('(prefers-reduced-motion: reduce)').matches`.
- **Verify in browser:** Log observed frame stability, `CLS < 0.1`, `INP < 200ms`, keyboard operability, and reduced-motion output in `PROOF.md`.
