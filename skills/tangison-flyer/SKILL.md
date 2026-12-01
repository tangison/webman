---
name: tangison-flyer
description: Create, redesign, upscale, and adapt marketing flyers, social ads, and promotional graphics for Tangison Studio and client brands. Covers 4:5 default social geometry, authentic logo preservation, 3D device breakout composition, image-model routing, conversion copy hierarchy, Namibian context (N$, +264), zero em dashes, and the 3/5/10-second readability gate.
---

# Tangison Flyer

A flyer is a visual conversion asset designed to make the target viewer notice, understand, trust, and act within seconds.

**Strong copy + clear hierarchy + deliberate composition + authentic branding + visual precision.**

## 1. Operating modes

Identify the active mode before touching copy or visuals:

- **CREATE:** build a new asset from brief and verified brand inputs.
- **REDESIGN:** improve an existing flyer while preserving its strongest core concept.
- **UPSCALE:** sharpen typography, resolution, alignment, and colour accuracy without changing the layout.
- **COPY FIX:** rewrite weak or cliché copy while locking the visual layout.
- **BRAND ADAPTATION:** apply a verified brand system to an approved layout concept.
- **REFERENCE MATCH:** match the pacing, lighting, and hierarchy of a reference without copying protected marks.
- **CAMPAIGN SERIES:** lock typography, palette, grid, footer, and lighting across sequential variants.

## 2. Entity routing and brand modes

- **Tangison Studio House Mode:** Pure White (`#FFFFFF`), Atlantic Black (`#111315`), Terminal Black (`#0A0B0C`), Signal Teal (`#2CB5B4` strictly as accent, never as a full background). Typography: Cabinet Grotesk (Headings), Satoshi (Body), JetBrains Mono (Metadata/URLs), or Poppins when matching Tangison print collateral. Default contact: `WhatsApp +264 85 341 1522 | studio.tangison.com`.
- **Client Brand Mode:** pull exact hex values and fonts from `BRAND.md` or verified client assets (`tangison-brand-photo-studio`). Never force Tangison black and teal onto external client brands. Use Base + Primary Accent + Neutral with high contrast and zero multi-colour clutter.

## 3. Brand asset integrity

- Use supplied SVG or cleaned transparent PNG logos deterministically. Never redraw, trace, distort, or regenerate a logo via an image model.
- Preserve original aspect ratio and clear space.
- Never fabricate testimonials, star ratings, awards, client logos, prices, or false countdown urgency.

## 4. Format and canvas geometry

- **Default aspect ratio:** **4:5 portrait** (`1080 x 1350 px`) for social feeds and digital flyers unless another size is requested.
- **Explicit overrides:** A4 (`210 x 297 mm`), Square (`1:1`, `1080 x 1080 px`), Story (`9:16`, `1080 x 1920 px`), Landscape (`16:9`, `1920 x 1080 px`).
- **Safe margins:** keep headlines, key visuals, and CTAs inside a 10% safety margin from trim edges.

## 5. Copy hierarchy and frameworks

Move the viewer through **NOTICE (3 sec) -> UNDERSTAND (5 sec) -> TRUST -> ACT (10 sec)** using `tangison-web-content` copy standards:

- **AIDA:** general promotional campaigns.
- **PAS:** pain-aware service offers.
- **BAB:** transformation or case showcases.
- **FAB:** feature-led products.
- **4 U's:** headlines (Useful, Urgent, Unique, Ultra-specific).

Keep headlines bold and brief (3 to 6 words), supporting copy to 1 or 2 concrete sentences, and the CTA specific (for example, `WhatsApp Us`, `Get A Quote`, `Book Consultation`, never `Click Here`). Format currency as `N$` and phone numbers as `+264 ...`. Zero em dashes and zero AI cliches.

## 6. Visual strategy and 3D device breakouts

- Render phone, laptop, and tablet mockups with realistic bezel proportions, true perspective, and grounded shadows.
- When using 3D breakout objects emerging from a screen, ensure physical occlusion, consistent studio lighting, directional ground shadows, and subtle depth separation.
- Specify exact UI screen labels so rendered interfaces do not break into garbled microtext.

## 7. Image model routing and prompt structure

- **Exact copy and clean flat layouts:** route to the model with strongest literal text rendering (or composite text and logos deterministically in HTML/CSS/SVG over a clean visual base).
- **3D breakouts, studio lighting, and multi-variant campaigns:** route to reference-anchored photorealistic models, compositing official logos in post.
- **Prompt structure:** `[Layout & Aspect Ratio] + [Exact Headline] + [Supporting Copy & CTA] + [Hero Visual / Breakout] + [Lighting & Materials] + [Brand Colours & Accent] + [Footer/Contact] + [Strict Exclusions (no regenerated logos, no watermarks, no garbled text)]`.

## 8. Quality gate (3 / 5 / 10-second test)

Before export, inspect the rendered artwork at full size:

- **3 seconds:** Is the core offer immediately obvious?
- **5 seconds:** Is the concrete benefit credible and legible?
- **10 seconds:** Is the exact next action (`WhatsApp`, URL, phone) unmistakable?

Verify zero spelling errors, zero distorted logos, zero em dashes, and clean edge margins.
