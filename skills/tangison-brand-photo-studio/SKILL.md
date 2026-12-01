---
name: tangison-brand-photo-studio
description: Turn a client's raw logo file and raw premises or product photos into a cleaned vector/raster brand kit, labeled contact sheets, structured JSON restyle prompts, and cropped channel-ready assets in Namibian context. Use whenever a logo needs background cleanup or tracing, raw client photos need studio-quality restyle prompts, or returned contact sheets need programmatic panel cropping and channel mapping.
---

# Tangison Brand and Photo Studio

Inputs required: client name, raw logo file, raw premises or product photos, and brand context (industry, audience, town). Derive colours directly from the supplied logo or brand guide. Never invent colours absent from the source artwork.

## 1. Logo intake and cleanup

- Determine whether the source is clean vector art or a lossy raster screenshot/JPEG.
- For lossy raster sources: remove background using **edge flood-fill only** (never a global white-threshold filter, which destroys white interior shapes inside the mark), quantize compression noise to the exact dominant brand palette, and trace cleanly to SVG.
- Verify transparency by compositing the cleaned mark over both a checkerboard and a high-contrast magenta canvas (`#FF00FF`) before sign-off.

## 2. Brand asset pack

Export an organized package containing:

- `Logo-Light/`: transparent and light-background variants.
- `Logo-Dark/`: reversed/dark-background variants (only when officially supplied or verified monochrome).
- `Icon-Only/`: standalone symbol crop.
- `Brand-Palette/`: favicon (`32px`) up to print (`2000px+`) PNGs, clean SVG masters, and a one-page palette sheet listing measured hex and RGB values.

If multiple logo versions appeared in conversation, confirm which file is authoritative before building assets.

## 3. Raw photo contact-sheet batching

- Group raw photos logically by room or subject (typically 3 panels per group, e.g., hero exteriors, interiors, details).
- Assemble one labeled contact sheet per group featuring numbered panel badges, crisp room/subject labels, and a bottom brand strip with the verified logo and exact hex swatches.

## 4. Structured JSON restyle prompts

Produce one JSON prompt object per contact sheet with consistent keys:

- `output`: instruct the image model to return a single combined contact sheet matching the source grid layout (never separate unaligned images).
- `brand_assets.logo_usage`: mandate pixel-exact placement of the supplied logo only where needed. Explicitly forbid redrawing or reinterpreting the mark.
- `global_style`: photorealistic editorial lighting with explicit exclusions (no illustration style, warped hands/faces, extra limbs, staged stock poses, or plastic skin).
- `panels`: per-panel edits and whether people appear. Describe requested local representation plainly and respectfully without naming real individuals.
- `copy_pattern`: optional headline, subtext, and CTA (`N$`, `+264` context) **only** for social/flyer channels. Keep website photos completely free of baked-in text, phone numbers, or domains.
- `negative_instructions`: explicitly block logo reinvention and unintended people appearing in empty-room shots.

State plainly when the current harness lacks a photorealistic image-generation tool and deliver the verified JSON prompts for execution in the chosen image model.

## 5. Programmatic post-batch cropping and QA

- When restyled contact sheets are returned, crop panels back to individual files programmatically by scanning pixel rows/columns for uniform separator bands rather than guessing fixed coordinates.
- Inspect every cropped output for distorted faces/hands, garbled signage, and colour accuracy before mapping files to website heroes, galleries, or social channels.
- Zero em dashes in any generated copy or placement guides.
