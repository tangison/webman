"""Unit and integration tests for skills/tangison-documents/scripts/preflight_pdf.py."""
from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = (
    Path(__file__).resolve().parent.parent
    / "skills"
    / "tangison-documents"
    / "scripts"
    / "preflight_pdf.py"
)


def _load_preflight_module():
    spec = importlib.util.spec_from_file_location("preflight_pdf", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


try:
    PREFLIGHT = _load_preflight_module()
    HAS_PDF_DEPS = True
except ModuleNotFoundError:
    PREFLIGHT = None
    HAS_PDF_DEPS = False


class _Box:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height


class _FakePage:
    def __init__(self, mediabox, trimbox=None, cropbox=None, rotate: int = 0) -> None:
        self.mediabox = mediabox
        self.trimbox = trimbox
        self.cropbox = cropbox
        self._rotate = rotate

    def get(self, key: str, default=None):
        if key == "/Rotate":
            return self._rotate
        return default


@unittest.skipUnless(HAS_PDF_DEPS, "Pillow and pypdf are required for preflight_pdf tests")
class PreflightPdfUnitTests(unittest.TestCase):
    def test_page_size_prefers_trimbox_and_respects_rotation(self) -> None:
        bleed_page = _FakePage(
            mediabox=_Box(612.0, 858.0),
            trimbox=_Box(595.276, 841.89),
            rotate=90,
        )
        w, h = PREFLIGHT.page_size(bleed_page)
        self.assertAlmostEqual(w, 841.89, places=2)
        self.assertAlmostEqual(h, 595.276, places=2)

    def test_clean_render_dir_removes_stale_pages(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            render_dir = Path(tmp)
            stale = render_dir / "page-99.png"
            stale.write_bytes(b"stale")
            sheet = render_dir / "contact-sheet.jpg"
            sheet.write_bytes(b"stale-sheet")
            keep = render_dir / "notes.txt"
            keep.write_text("keep", encoding="utf-8")

            PREFLIGHT.clean_render_dir(render_dir)
            self.assertFalse(stale.exists())
            self.assertFalse(sheet.exists())
            self.assertTrue(keep.exists())

    def test_is_image_blank_distinguishes_blank_from_content(self) -> None:
        from PIL import Image, ImageDraw

        with tempfile.TemporaryDirectory() as tmp:
            blank_path = Path(tmp) / "blank.png"
            drawn_path = Path(tmp) / "drawn.png"
            Image.new("RGB", (100, 100), "#FFFFFF").save(blank_path)
            img = Image.new("RGB", (100, 100), "#FFFFFF")
            ImageDraw.Draw(img).rectangle([10, 10, 60, 60], fill="#111315")
            img.save(drawn_path)

            self.assertTrue(PREFLIGHT.is_image_blank(blank_path))
            self.assertFalse(PREFLIGHT.is_image_blank(drawn_path))

    def test_contact_sheet_writes_output_without_leaking_handles(self) -> None:
        from PIL import Image

        with tempfile.TemporaryDirectory() as tmp:
            p1 = Path(tmp) / "page-1.png"
            p2 = Path(tmp) / "page-2.png"
            out = Path(tmp) / "contact-sheet.jpg"
            Image.new("RGB", (595, 842), "#F6F4EF").save(p1)
            Image.new("RGB", (595, 842), "#FFFFFF").save(p2)

            PREFLIGHT.contact_sheet([p1, p2], out)
            self.assertTrue(out.is_file())
            with Image.open(out) as sheet:
                self.assertGreater(sheet.width, 800)

    @unittest.skipUnless(shutil.which("pdftoppm"), "pdftoppm (poppler-utils) is required for end-to-end CLI test")
    def test_cli_end_to_end_with_a4_and_blank_detection(self) -> None:
        from PIL import Image, ImageDraw
        from pypdf import PdfWriter

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            img_path = tmp_path / "cover.png"
            img = Image.new("RGB", (595, 842), "#FFFFFF")
            ImageDraw.Draw(img).text((60, 100), "Tangison Test Cover", fill="#111315")
            img.save(img_path)

            good_pdf = tmp_path / "good.pdf"
            img.save(good_pdf, "PDF", resolution=72.0)

            render_dir = tmp_path / "renders"
            stale_file = render_dir / "page-99.png"
            render_dir.mkdir()
            stale_file.write_bytes(b"old")

            res = subprocess.run(
                [sys.executable, str(SCRIPT_PATH), str(good_pdf), "--render-dir", str(render_dir)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            self.assertFalse(stale_file.exists())
            self.assertTrue((render_dir / "contact-sheet.jpg").is_file())

            blank_pdf = tmp_path / "blank.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=595.276, height=841.89)
            with open(blank_pdf, "wb") as fh:
                writer.write(fh)

            res_blank = subprocess.run(
                [sys.executable, str(SCRIPT_PATH), str(blank_pdf), "--render-dir", str(render_dir)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res_blank.returncode, 1)
            self.assertIn("blank", res_blank.stdout)


if __name__ == "__main__":
    unittest.main()
