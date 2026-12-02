"""Tests for the logo files (site/brand) and the /brand/ pages.

usage: python3 -m unittest dev/docs/test_brand.py
"""
import re
import struct
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import brand  # noqa: E402

SVG = "{http://www.w3.org/2000/svg}"


def svg_root(name):
    return ElementTree.parse(brand.FILES / "svg" / f"{name}.svg").getroot()


def fills(name):
    """Every fill colour in the SVG, upper case."""
    return {e.get("fill").upper() for e in svg_root(name).iter() if e.get("fill") not in (None, "none")}


class Files(unittest.TestCase):
    def test_every_variant_committed(self):
        self.assertEqual(len(brand.VARIANTS), 10)
        for name in brand.VARIANTS:
            self.assertTrue((brand.FILES / "svg" / f"{name}.svg").is_file(), name)
            self.assertTrue((brand.FILES / "png" / f"{name}.png").is_file(), name)

    def test_svg_elements_simple(self):
        """PowerPoint and print tools read plain paths: no text, pictures, styles or reuse."""
        for name in brand.VARIANTS:
            root = svg_root(name)
            self.assertEqual(root.tag, SVG + "svg", name)
            self.assertTrue(root.get("viewBox"), name)
            for element in root.iter():
                self.assertIn(element.tag.removeprefix(SVG), {"svg", "g", "path", "title"}, name)
                for attribute in ("style", "font-family", "class"):
                    self.assertIsNone(element.get(attribute), f"{name}: {attribute}")

    def test_mark_single_color(self):
        """The eyes and lines are holes, so a coloured mark has one colour only."""
        lilac, ink, white, black = (brand.COLORS[k] for k in ("lilac", "ink", "white", "black"))
        for shape in ("mark", "lockup", "stacked"):
            self.assertEqual(fills(f"podbag-{shape}-white"), {white}, shape)
            self.assertEqual(fills(f"podbag-{shape}-black"), {black}, shape)
        self.assertEqual(fills("podbag-mark-color"), {lilac})
        self.assertEqual(fills("podbag-lockup-color"), {lilac, ink})
        self.assertEqual(fills("podbag-stacked-color"), {lilac, ink})
        self.assertEqual(fills("podbag-icon"), {lilac, white})

    def test_png_size_and_alpha(self):
        for name in brand.VARIANTS:
            data = (brand.FILES / "png" / f"{name}.png").read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n", name)
            width, height, depth, color = struct.unpack(">IIBB", data[16:26])
            self.assertEqual(max(width, height), 2048, name)
            self.assertEqual(color, 6, f"{name}: RGBA")

    def test_lockup_proportions(self):
        """The bag is as tall in every drawing: the name sits beside it or below it."""
        def box(name):
            return [float(v) for v in svg_root(name).get("viewBox").split()]
        _, _, mark_w, mark_h = box("podbag-mark-color")
        _, _, wide_w, wide_h = box("podbag-lockup-color")
        _, _, tall_w, tall_h = box("podbag-stacked-color")
        self.assertEqual(wide_h, mark_h)
        self.assertGreater(wide_w / wide_h, 2.5)
        self.assertGreater(tall_h, 1.5 * mark_h)
        self.assertLess(tall_w / tall_h, wide_w / wide_h / 2)

    def test_source_matches_podbag(self):
        source = brand.REPO / brand.SOURCE
        if not source.is_file():
            self.skipTest(f"no podbag repository at {brand.REPO}")
        recorded = (brand.FILES / "source.sha256").read_text().split()[0]
        self.assertEqual(
            brand.source_hash(brand.REPO), recorded,
            f"{brand.SOURCE} changed in podbag: run python3 dev/docs/brand.py make --font <InterDisplay-ExtraBold.otf>")


if __name__ == "__main__":
    unittest.main()
