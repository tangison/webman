#!/usr/bin/env python3
"""Preflight a PDF, render every page, and build a contact sheet for visual QA."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader


A4_PT = (595.276, 841.89)


def near(value: float, target: float, tolerance: float = 4.0) -> bool:
    return abs(value - target) <= tolerance


def page_size(page) -> tuple[float, float]:
    """Return effective display dimensions in points, respecting TrimBox/CropBox and /Rotate."""
    box = getattr(page, "trimbox", None) or getattr(page, "cropbox", None) or page.mediabox
    width = float(box.width)
    height = float(box.height)
    rotate = int(page.get("/Rotate", 0) or 0) % 360
    if rotate in (90, 270):
        return height, width
    return width, height


def is_image_blank(image_path: Path) -> bool:
    """Return True when every pixel channel in the rendered image is uniform."""
    with Image.open(image_path) as raw:
        rgb = raw.convert("RGB")
        extrema = rgb.getextrema()
    return all(low == high for low, high in extrema)


def clean_render_dir(render_dir: Path) -> None:
    """Remove stale rendered pages and contact sheet before rendering."""
    if not render_dir.exists():
        return
    for old_page in render_dir.glob("page-*.png"):
        old_page.unlink()
    sheet = render_dir / "contact-sheet.jpg"
    if sheet.exists():
        sheet.unlink()


def render_pdf(pdf: Path, render_dir: Path, dpi: int) -> list[Path]:
    tool = shutil.which("pdftoppm")
    if not tool:
        raise RuntimeError("pdftoppm is required for rendering but was not found (install poppler-utils)")
    render_dir.mkdir(parents=True, exist_ok=True)
    clean_render_dir(render_dir)
    prefix = render_dir / "page"
    subprocess.run(
        [tool, "-png", "-r", str(dpi), str(pdf), str(prefix)],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return sorted(
        render_dir.glob("page-*.png"),
        key=lambda p: (int(p.stem.split("-")[-1]) if p.stem.split("-")[-1].isdigit() else 0, p.name),
    )


def _load_label_font() -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
    try:
        return ImageFont.load_default(size=18)
    except TypeError:
        return ImageFont.load_default()


def contact_sheet(images: list[Path], output: Path) -> None:
    thumb_width = 420
    gap = 24
    label_height = 36
    thumbs: list[Image.Image] = []
    for path in images:
        with Image.open(path) as raw:
            rgb = raw.convert("RGB")
            height = round(rgb.height * thumb_width / rgb.width)
            thumbs.append(rgb.resize((thumb_width, height), Image.Resampling.LANCZOS))
    cell_height = max(image.height for image in thumbs) + label_height
    columns = 2 if len(thumbs) > 1 else 1
    rows = (len(thumbs) + columns - 1) // columns
    sheet = Image.new(
        "RGB",
        (columns * thumb_width + (columns + 1) * gap, rows * cell_height + (rows + 1) * gap),
        "#E8E8E8",
    )
    draw = ImageDraw.Draw(sheet)
    font = _load_label_font()
    for index, image in enumerate(thumbs):
        row, column = divmod(index, columns)
        x = gap + column * (thumb_width + gap)
        y = gap + row * cell_height
        sheet.paste(image, (x, y + label_height))
        draw.text((x, y + 8), f"PAGE {index + 1}", fill="#222222", font=font)
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output, quality=92)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Preflight a PDF, render every page, and generate a contact sheet for visual QA."
    )
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--render-dir", type=Path, required=True)
    parser.add_argument("--dpi", type=int, default=144)
    parser.add_argument("--allow-non-a4", action="store_true")
    args = parser.parse_args()

    if not args.pdf.is_file():
        print(f"ERROR: PDF not found: {args.pdf}", file=sys.stderr)
        return 2

    reader = PdfReader(str(args.pdf))
    if not reader.pages:
        print("ERROR: PDF has no pages", file=sys.stderr)
        return 2

    errors: list[str] = []
    warnings: list[str] = []
    page_text_lengths: list[int] = []
    page_has_xobjects: list[bool] = []

    for index, page in enumerate(reader.pages, 1):
        width, height = page_size(page)
        portrait_a4 = near(width, A4_PT[0]) and near(height, A4_PT[1])
        landscape_a4 = near(width, A4_PT[1]) and near(height, A4_PT[0])
        if not args.allow_non_a4 and not (portrait_a4 or landscape_a4):
            errors.append(f"page {index}: non-A4 page box {width:.1f} x {height:.1f} pt")
        text = (page.extract_text() or "").strip()
        resources = page.get("/Resources")
        has_xobject = bool(resources and resources.get("/XObject"))
        page_text_lengths.append(len(text))
        page_has_xobjects.append(has_xobject)

    try:
        renders = render_pdf(args.pdf, args.render_dir, args.dpi)
    except (RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: rendering failed: {exc}", file=sys.stderr)
        return 2

    if len(renders) != len(reader.pages):
        errors.append(f"render count {len(renders)} does not match page count {len(reader.pages)}")
    else:
        for index, render_path in enumerate(renders, 1):
            if is_image_blank(render_path):
                errors.append(f"page {index}: rendered page is blank")
            elif page_text_lengths[index - 1] < 30 and not page_has_xobjects[index - 1]:
                warnings.append(f"page {index}: very little extractable content; inspect intent")
        if renders:
            contact_sheet(renders, args.render_dir / "contact-sheet.jpg")

    print(f"PDF: {args.pdf}")
    print(f"Pages: {len(reader.pages)}")
    print(f"Renders: {args.render_dir}")
    print(f"Contact sheet: {args.render_dir / 'contact-sheet.jpg'}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    print(
        "MANUAL CHECK REQUIRED: inspect every rendered page for clipping, overflow, "
        "logo fidelity, watermark opacity, hierarchy, and print quality."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
