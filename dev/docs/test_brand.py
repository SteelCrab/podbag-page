"""Tests for the logo files (site/brand) and the /brand/ pages.

usage: python3 -m unittest dev/docs/test_brand.py
"""
import importlib.util
import json
import struct
import sys
import tempfile
import unittest
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import brand  # noqa: E402

SVG = "{http://www.w3.org/2000/svg}"
LANGS = ("en", "ko", "ja", "zh-CN", "fil", "es", "vi", "ru")
WORDS = {lang: json.loads((HERE.parents[1] / f"site/i18n/{lang}.json").read_text()) for lang in LANGS}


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

    def test_svg_has_size(self):
        """Slide programs that ignore viewBox insert the logo at its width and height: 512 on the long side."""
        for name in brand.VARIANTS:
            root = svg_root(name)
            _, _, box_w, box_h = (float(v) for v in root.get("viewBox").split())
            width, height = float(root.get("width") or 0), float(root.get("height") or 0)
            self.assertEqual(max(width, height), 512, name)
            self.assertAlmostEqual(width / height, box_w / box_h, places=2, msg=name)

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


class Tags(HTMLParser):
    """Every start tag of a page, with the classes of the elements around it."""

    VOID = {"img", "meta", "link", "br", "hr", "input", "source"}

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.tags, self.open, self.text = [], [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        around = [c for _, a in self.open for c in (a.get("class") or "").split()]
        self.tags.append((tag, attrs, around))
        if tag not in self.VOID:
            self.open.append((tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.open) - 1, -1, -1):
            if self.open[i][0] == tag:
                del self.open[i:]
                break

    def handle_data(self, data):
        self.text.append(data)


def brand_page(lang):
    return "brand/" if lang == "en" else f"{lang}/brand/"


class Pages(unittest.TestCase):
    """Build the whole site once and look at the /brand/ pages and their files."""

    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("podbag_site", HERE / "site.py")
        cls.site = importlib.util.module_from_spec(spec)
        sys.modules["podbag_site"] = cls.site
        spec.loader.exec_module(cls.site)
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / "site"
        argv = sys.argv
        sys.argv = ["site.py", str(cls.out)]
        try:
            cls.site.main()
        finally:
            sys.argv = argv

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def page(self, lang):
        return Tags((self.out / brand_page(lang) / "index.html").read_text())

    def target(self, page_path, href):
        """The file in the built site that HREF on the page at PAGE_PATH points to."""
        url = urljoin("https://podbag.dev/" + page_path, href)
        path = url.removeprefix("https://podbag.dev/")
        return self.out / (path + "index.html" if path.endswith("/") or not path else path)

    def file_links(self, lang):
        return [(tag, attrs) for tag, attrs, _ in self.page(lang).tags
                if tag == "a" and "/files/" in attrs.get("href", "")]

    def test_page_per_language(self):
        for lang in LANGS:
            page = self.page(lang)
            self.assertIn(WORDS[lang]["brand_title"], "".join(page.text), lang)

    def test_page_links_every_file(self):
        wanted = {f"files/{kind}/{name}.{kind}" for name in brand.VARIANTS for kind in ("svg", "png")}
        wanted.add("files/podbag-logos.zip")
        for lang in LANGS:
            found = set()
            for _, attrs in self.file_links(lang):
                file = self.target(brand_page(lang), attrs["href"])
                self.assertTrue(file.is_file(), f"{lang}: {attrs['href']}")
                found.add(file.relative_to(self.out / "brand").as_posix())
            self.assertEqual(found, wanted, lang)

    def test_links_download(self):
        for lang in LANGS:
            links = self.file_links(lang)
            self.assertTrue(links, lang)
            for _, attrs in links:
                self.assertIn("download", attrs, f"{lang}: {attrs['href']}")

    def test_zip_contents(self):
        with zipfile.ZipFile(self.out / "brand/files/podbag-logos.zip") as archive:
            names = set(archive.namelist())
            readme = archive.read("README.txt").decode()
            for name in brand.VARIANTS:
                self.assertEqual(archive.read(f"svg/{name}.svg"), (brand.FILES / "svg" / f"{name}.svg").read_bytes())
                self.assertEqual(archive.read(f"png/{name}.png"), (brand.FILES / "png" / f"{name}.png").read_bytes())
        self.assertEqual(len(names), 21)
        self.assertIn("© SteelCrab", readme)
        self.assertIn(WORDS["en"]["brand_terms_text"], readme)
        self.assertIn("https://podbag.dev/brand/", readme)
        for value in brand.COLORS.values():
            self.assertIn(value, readme)

    def test_tiles_fixed_background(self):
        """The white logos sit on a dark tile and the others on a light one, in both themes."""
        for lang in LANGS:
            previews = [(attrs["src"], around) for tag, attrs, around in self.page(lang).tags
                        if tag == "img" and "brand-card" in around]
            self.assertEqual(len(previews), len(brand.VARIANTS), lang)
            for src, around in previews:
                tile = "tile-dark" if src.endswith("-white.svg") else "tile-light"
                self.assertIn(tile, around, f"{lang}: {src}")

    def test_footer_links_brand(self):
        for lang in LANGS:
            home = "" if lang == "en" else f"{lang}/"
            for page_path in (home, f"{home}blog/", f"{home}docs/", brand_page(lang)):
                tags = Tags((self.out / page_path / "index.html").read_text()).tags
                links = [attrs["href"] for tag, attrs, around in tags
                         if tag == "a" and "footer-brand" in (attrs.get("class") or "")]
                self.assertEqual(len(links), 1, page_path)
                self.assertEqual(self.target(page_path, links[0]), self.out / brand_page(lang) / "index.html", page_path)

    def test_top_menu_links_brand(self):
        """The header menu links to the logo page in the page's language; on that page it is current."""
        for lang in LANGS:
            home = "" if lang == "en" else f"{lang}/"
            for page_path in (home, f"{home}blog/", f"{home}docs/", f"{home}training/", brand_page(lang)):
                tags = Tags((self.out / page_path / "index.html").read_text()).tags
                links = [attrs for tag, attrs, around in tags
                         if tag == "a" and "top" in around and "nav-brand" in (attrs.get("class") or "")]
                self.assertEqual(len(links), 1, page_path)
                self.assertEqual(self.target(page_path, links[0]["href"]),
                                 self.out / brand_page(lang) / "index.html", page_path)
                current = links[0].get("aria-current")
                self.assertEqual(current, "true" if page_path == brand_page(lang) else None, page_path)
                blog = [a for tag, a, around in tags if tag == "a" and "top" in around
                        and a.get("aria-current") == "true" and "nav-brand" not in (a.get("class") or "")]
                if page_path == brand_page(lang):
                    self.assertEqual(blog, [], f"{page_path}: only the logo link is current")

    def test_copy_image_buttons(self):
        """Each logo tile has a button that copies its PNG, for pasting into slides.

        The button starts hidden: main.js shows it only where the browser can copy images."""
        for lang in LANGS:
            tags = self.page(lang).tags
            previews = [attrs["src"].rsplit("/", 1)[1].removesuffix(".svg") for tag, attrs, around in tags
                        if tag == "img" and "brand-card" in around]
            buttons = [attrs for tag, attrs, around in tags
                       if tag == "button" and "data-copy-image" in attrs and "brand-card" in around]
            self.assertEqual([a["data-copy-image"].rsplit("/", 1)[1] for a in buttons],
                             [f"{name}.png" for name in previews], lang)
            for attrs in buttons:
                file = self.target(brand_page(lang), attrs["data-copy-image"])
                self.assertTrue(file.is_file(), f"{lang}: {attrs['data-copy-image']}")
                self.assertIn("hidden", attrs, lang)
                self.assertEqual(attrs["data-copied"], WORDS[lang]["copied"], lang)
                self.assertEqual(attrs["data-fail"], WORDS[lang]["brand_copy_fail"], lang)
            text = "".join(self.page(lang).text)
            self.assertIn(WORDS[lang]["brand_copy_image"], text, lang)

    def test_terms_binding_note(self):
        english = WORDS["en"]["brand_terms_text"]
        en = "".join(self.page("en").text)
        self.assertEqual(en.count(english), 1)
        for lang in LANGS[1:]:
            text = "".join(self.page(lang).text)
            self.assertIn(WORDS[lang]["brand_terms_binding"], text, lang)
            self.assertIn(WORDS[lang]["brand_terms_text"], text, lang)
            self.assertIn(english, text, lang)
            originals = [a for tag, a, _ in self.page(lang).tags if a.get("lang") == "en" and tag == "blockquote"]
            self.assertEqual(len(originals), 1, lang)

    def test_colour_values_copyable(self):
        for lang in LANGS:
            page = self.page(lang)
            text = "".join(page.text)
            for key in ("lilac", "ink", "white"):
                self.assertIn(brand.COLORS[key], text, lang)
            boxes = [around for tag, _, around in page.tags if tag == "button" and "swatch" in around]
            self.assertEqual(len(boxes), 3, lang)


if __name__ == "__main__":
    unittest.main()
