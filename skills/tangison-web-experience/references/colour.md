# Colour Strategy

## Core rules

1. **Derive before inventing:** Extract palette candidates from the client's verified vector logo, existing brand guide, or real product photography first.
2. **Third-colour rule:** Restrict every page palette to three core roles:
   - **Ground (60%):** primary page background (`--bg-ground`) and secondary panel surface (`--bg-surface`).
   - **Ink (30%):** primary text (`--ink-primary`), secondary text (`--ink-secondary`), and hairline rules (`--border-subtle`).
   - **Accent (10% max):** one high-intent colour (`--accent`) reserved strictly for primary CTAs, active navigation markers, focus rings, or critical data highlights.
3. **Never let accent swallow the page:** Avoid full-page accent backgrounds, multi-hue rainbow gradients, or competing secondary accents unless `BRAND.md` explicitly defines them.

## Theme modes

### Monochrome (`mono`)

- Leave `--accent` unset or map it to `--ink-primary`.
- Build hierarchy through luminance steps, type scale, font weight, whitespace, and 1px hairline borders.
- Do not tint neutral greys with blue or warm sepia unless the brief asks for warm paper (`#F6F4EF`) or cool slate.

### Accent (`accent`)

- Select **one** accent hue.
- Define hover (`--accent-hover`), active (`--accent-active`), and subtle tint (`--accent-soft`, <= 10% opacity) variants from the same hue.
- When the user has not confirmed an accent colour, wire `--accent` as a CSS custom property, run in `mono`, and present 2 or 3 candidate swatches with tested light/dark contrast ratios.

## Accessibility and contrast gates

Every foreground/background pair must be measured before handoff:

- **Body text (< 18pt / < 14pt bold):** >= 4.5:1 contrast ratio (WCAG AA).
- **Large headings (>= 18pt or >= 14pt bold) and UI boundaries/focus rings:** >= 3.0:1 contrast ratio.
- **Button text on `--accent`:** test both white (`#FFFFFF`) and dark ink (`#111315`) on the chosen accent and pick whichever clears >= 4.5:1 (for bright accents such as Signal Teal `#2CB5B4`, dark ink clears AA while white fails).

## Required token skeleton

```css
:root {
  --bg-ground: #ffffff;
  --bg-surface: #f7f7f6;
  --ink-primary: #111315;
  --ink-secondary: #52555a;
  --border-subtle: #e2e3e5;
  --accent: #111315;
  --accent-ink: #ffffff;
  --focus-ring: #111315;
}
```
