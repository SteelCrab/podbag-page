"""Tests for the home page scenes and the pages that took its long parts (/install/, /benchmarks/).

usage: python3 -m unittest dev/docs/test_home.py
"""
import importlib.util
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urljoin

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from test_brand import Tags  # noqa: E402

LANGS = ("en", "ko", "ja", "zh-CN", "fil", "es", "vi", "ru")
WORDS = {lang: json.loads((HERE.parents[1] / f"site/i18n/{lang}.json").read_text()) for lang in LANGS}

# Every file and command the old home page's install section offered.
INSTALL = [
    "podbag-desktop-aarch64-macos.dmg", "podbag-desktop-x86_64-macos.dmg", "-1_amd64.deb", "-1_arm64.deb",
    "-1.x86_64.rpm", "-1.aarch64.rpm", "podbag-desktop-x86_64-windows.msi", "podbag-desktop-aarch64-windows.msi",
    "podbag-x86_64-linux", "podbag-aarch64-linux", "podbag-aarch64-macos", "podbag-x86_64-macos",
    "podbag-x86_64-windows.exe", "podbag-aarch64-windows.exe", "cargo install podbag",
    "curl -fsSL https://podbag.dev/install.sh | sh", "PODBAG_DESKTOP=1 sh", "export DOCKER_HOST=",
    "podbag logs -f web",
]


def home(lang):
    return "" if lang == "en" else f"{lang}/"


class Built(unittest.TestCase):
    """Build the whole site once."""

    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("podbag_site_home", HERE / "site.py")
        cls.site = importlib.util.module_from_spec(spec)
        sys.modules["podbag_site_home"] = cls.site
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

    def html(self, page_path):
        return (self.out / page_path / "index.html").read_text()

    def tags(self, page_path):
        return Tags(self.html(page_path)).tags

    def target(self, page_path, href):
        url = urljoin("https://podbag.dev/" + page_path, href)
        path = url.removeprefix("https://podbag.dev/").partition("#")[0]
        return self.out / (path + "index.html" if path.endswith("/") or not path else path)


class Pages(Built):
    def test_install_page_has_every_file(self):
        for lang in LANGS:
            page = self.html(f"{home(lang)}install/")
            for text in INSTALL:
                self.assertIn(text, page, f"{lang}: {text}")
            self.assertIn('id="install-desktop"', page, lang)
            self.assertEqual(page.count("data-copied="), 5, lang)
            self.assertIn(WORDS[lang]["install_lead"], page, lang)

    def test_benchmarks_page_has_charts(self):
        for lang in LANGS:
            path = f"{home(lang)}benchmarks/"
            page = self.html(path)
            for key in ("start", "idle", "memory", "disk"):
                self.assertIn(f'id="metric-{key}"', page, f"{lang}: fact {key}")
            for name in ("linux-1", "mac-1", "storage-1"):
                self.assertIn(f'id="{name}"', page, f"{lang}: chart {name}")
            self.assertIn("<table", page, lang)
            self.assertIn("architecture-light.svg", page, lang)
            self.assertIn('id="benchmarks"', page, lang)
            for tag, attrs, _ in self.tags(path):
                if tag == "img" and "/images/" in attrs.get("src", ""):
                    self.assertTrue(self.target(path, attrs["src"]).is_file(), f"{lang}: {attrs['src']}")

    def test_localized_intro(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                path = home(lang)
                page = self.html(path)
                self.assertEqual(page.count('id="intro"'), 1)
                intro = page.split('id="intro"', 1)[1].split("</section>", 1)[0]
                stem = f"petclinic-intro-{lang}"
                media = f"media/{stem}.mp4"
                poster = f"images/{stem}.jpg"
                files = self.site.REPO / "docs"
                if (files / media).is_file() and (files / poster).is_file():
                    self.assertLess(page.index('id="intro"'), page.index('data-scene'))
                    self.assertIn('href="#intro"', page.split('id="intro"', 1)[0])
                    video, = [a for t, a, _ in self.tags(path) if t == "video"]
                    self.assertIn("controls", video)
                    self.assertIn("playsinline", video)
                    self.assertNotIn("autoplay", video)
                    self.assertEqual(video["preload"], "none")
                    self.assertEqual(self.target(path, video["poster"]), self.out / poster)
                    source, = [a["src"] for t, a, _ in self.tags(path) if t == "source" and a.get("type") == "video/mp4"]
                    self.assertEqual(self.target(path, source), self.out / media)
                    self.assertTrue((self.out / media).is_file())
                    self.assertTrue((self.out / poster).is_file())
                    self.assertNotIn("images/intro", page)
                    self.assertIn(f'<span aria-current="page" lang="{lang}">', intro)
                    for other in LANGS:
                        if other == lang:
                            continue
                        source = files / f"media/petclinic-intro-{other}.mp4"
                        cover = files / f"images/petclinic-intro-{other}.jpg"
                        if source.is_file() and cover.is_file():
                            self.assertIn(f'href="/{home(other)}#intro" hreflang="{other}"', intro)
                else:
                    self.assertNotIn("<video", intro)
                    self.assertIn("images/intro", intro)
                    self.assertIn("media/intro", intro)

    def test_home_install_is_short(self):
        """Blog and docs link to /#install: there the home page has one command and the way on."""
        for lang in LANGS:
            page = self.html(home(lang))
            self.assertNotIn("<table", page, lang)
            short = page[page.index('id="install"'):]
            short = short[:short.index("</section>")]
            self.assertIn("curl -fsSL https://podbag.dev/install.sh | sh", short, lang)
            self.assertIn("https://github.com/SteelCrab/podbag/releases/latest", short, lang)
            links = [a["href"] for tag, a, _ in Tags(short).tags if tag == "a"]
            self.assertIn(self.out / f"{home(lang)}install/index.html",
                          [self.target(home(lang), href) for href in links], lang)

    def test_menu_links_pages(self):
        """Install and Benchmarks in the top menu open their pages; each is current only there."""
        for lang in LANGS:
            pages = {"nav-install": f"{home(lang)}install/", "nav-benchmarks": f"{home(lang)}benchmarks/"}
            brand = "brand/" if lang == "en" else f"{lang}/brand/"
            for page_path in (home(lang), f"{home(lang)}blog/", brand, *pages.values()):
                for name, wanted in pages.items():
                    links = [a for tag, a, around in self.tags(page_path)
                             if tag == "a" and "top" in around and name in (a.get("class") or "").split()]
                    self.assertEqual(len(links), 1, f"{page_path}: {name}")
                    self.assertEqual(self.target(page_path, links[0]["href"]), self.out / wanted / "index.html",
                                     f"{page_path}: {name}")
                    self.assertEqual(links[0].get("aria-current"), "true" if page_path == wanted else None,
                                     f"{page_path}: {name}")


SCENES = ("daemon", "files", "memory", "speed", "docker", "kubernetes", "binary", "tui", "apps")


class Scenes(Built):
    def scene(self, lang, name):
        page = self.html(home(lang))
        start = page.index(f'id="{name}"')
        return page[page.rindex("<section", 0, start):page.index("</section>", start)]

    def test_scenes_in_order(self):
        for lang in LANGS:
            tags = self.tags(home(lang))
            found = [a["id"] for tag, a, _ in tags if tag == "section" and "data-scene" in a]
            self.assertEqual(found, list(SCENES), lang)
            for name in SCENES:
                inner = Tags(self.scene(lang, name)).tags
                self.assertEqual(sum(tag == "h2" for tag, _, _ in inner), 1, f"{lang}: {name}")
                arts = [a for tag, a, _ in inner if "scene-art" in (a.get("class") or "").split()]
                self.assertEqual(len(arts), 1, f"{lang}: {name}")
                self.assertEqual(arts[0].get("role"), "img", f"{lang}: {name}")
                self.assertGreater(len(arts[0].get("aria-label", "")), 20, f"{lang}: {name}")

    def test_scenes_play_on_their_own(self):
        """A scene plays by itself when it comes into view, for its own time; scrolling does not move it."""
        for lang in LANGS:
            for tag, attrs, _ in self.tags(home(lang)):
                if tag == "section" and "data-scene" in attrs:
                    self.assertNotIn("--len", attrs.get("style", ""), f"{lang}: {attrs['id']}")
                    self.assertTrue(3000 <= int(attrs.get("data-play", "0")) <= 8000, f"{lang}: {attrs['id']}")
        css = (HERE.parents[1] / "site/scenes.css").read_text()
        self.assertNotIn("sticky", css)

    def test_scene_numbers(self):
        """Counters end on the measured numbers, and the static page shows them."""
        linux = self.site.LINUX
        wanted = {
            "files": {float(linux["disk"][1]["docker"]), float(linux["disk"][1]["podbag-root"])},
            "memory": {float(linux["cache"][1]["docker"]), float(linux["cache"][1]["podbag-root"])},
            "kubernetes": {self.site.KIND_30_PODS["containerd"], self.site.KIND_30_PODS["podbag"]},
        }
        for lang in LANGS:
            for name, numbers in wanted.items():
                counters = [a for tag, a, _ in Tags(self.scene(lang, name)).tags if "data-to" in a]
                self.assertEqual({float(a["data-to"]) for a in counters}, numbers, f"{lang}: {name}")
            speed = self.scene(lang, "speed")
            for value in (linux["start"][1]["podbag-root"], linux["start"][1]["docker"]):
                self.assertIn(self.site.number(str(value), lang), speed, lang)
            self.assertIn(self.site.number(str(self.site.DOCKER_IDLE_MIB), lang), self.scene(lang, "daemon"), lang)

    def test_scene_text_every_language(self):
        for lang in LANGS:
            w = WORDS[lang]
            for name, key in (("daemon", "f1_t"), ("files", "f3_t"), ("memory", "memory_title"), ("speed", "f4_t"),
                              ("docker", "f5_t"), ("kubernetes", "scene_k8s_t"), ("binary", "f2_t"),
                              ("tui", "scene_tui_t"), ("apps", "scene_apps_t")):
                self.assertIn(w[key], self.scene(lang, name), f"{lang}: {name}")
            self.assertNotIn("{n}", self.html(home(lang)), lang)

    def test_speed_ends_on_podbag(self):
        """The race clock is not a result: the last frame (all that readers without motion see)
        shows podbag's start time large, and the clock only while the bars run."""
        podbag = self.site.LINUX["start"][1]["podbag-root"]
        for lang in LANGS:
            tags = Tags(self.scene(lang, "speed")).tags
            run = [a for tag, a, _ in tags if "clock-run" in (a.get("class") or "").split()]
            self.assertEqual(len(run), 1, lang)
            self.assertIn("gone", run[0]["class"].split(), lang)
            end = self.scene(lang, "speed").split('class="clock-end', 1)[1].split("</p>", 1)[0]
            self.assertIn(self.site.number(str(podbag), lang), end, lang)

    def test_scene_css_stays_in_scenes(self):
        """scenes.css is on the home page only, next to the hero: each rule names a scene part."""
        css = (HERE.parents[1] / "site/scenes.css").read_text()
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        css = re.sub(r"@keyframes[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", css)
        for selector in re.findall(r"([^{}@]+)\{[^{}]*\}", css):
            for part in selector.split(","):
                self.assertRegex(part.strip(), r"^\.(scenes?|scene-[a-z]+|scenes-on|scroll-cue|more-cards)\b",
                                 part.strip())

    def test_kubernetes_scene(self):
        """The Kubernetes scene shows the published Kind numbers and links the post they come from."""
        for lang in LANGS:
            scene = self.scene(lang, "kubernetes")
            for value in self.site.KIND_30_PODS.values():
                self.assertIn(self.site.number(str(value), lang), scene, lang)
            self.assertIn("podbag cri serve", scene, lang)
            links = [a["href"] for tag, a, _ in Tags(scene).tags if tag == "a"]
            self.assertIn(self.out / f"{home(lang)}blog/kind-pods-with-podbag/index.html",
                          [self.target(home(lang), href) for href in links], lang)
            steps = [text for text in re.findall(r'class="scene-step">(\d+)<', self.html(home(lang)))]
            self.assertEqual(steps, [f"{i:02}" for i in range(1, len(SCENES) + 1)], lang)

    def test_tui_scene_shows_the_real_dashboard(self):
        """The TUI scene plays three real podbag tui screens in the reader's language and ends on Images."""
        for lang in LANGS:
            scene = self.scene(lang, "tui")
            shots = [a["src"] for tag, a, _ in Tags(scene).tags if tag == "img"]
            self.assertEqual([s.rsplit("/", 1)[1] for s in shots],
                             [f"tui-{view}-{lang}.png" for view in ("containers", "logs", "images")], lang)
            self.assertIn("podbag tui", scene, lang)
            for key in ("tui_k_run", "tui_k_details", "tui_k_scan", "tui_k_kube", "tui_k_training"):
                self.assertIn(WORDS[lang][key], scene, f"{lang}: {key}")

    def test_files_scene_uses_icons(self):
        """The layers scene tells its story with icon tiles: two services made of the same parts,
        Docker's layer boxes (Spring stored again) and podbag's files (each kept once)."""
        for lang in LANGS:
            w = WORDS[lang]
            scene = self.scene(lang, "files")
            for key in ("scene_orders", "scene_payments", "scene_orders_short", "scene_payments_short",
                        "scene_layer_note", "scene_file_note"):
                self.assertIn(w[key], scene, f"{lang}: {key}")
            tags = Tags(scene).tags
            classes = [(a.get("class") or "").split() for tag, a, _ in tags]
            self.assertEqual(sum("layer-box" in c for c in classes), 3, lang)
            self.assertEqual(sum("dup" in c for c in classes), 1, lang)
            disk = scene[scene.index('class="disk podbag"'):]
            self.assertEqual(sum("tile" in (a.get("class") or "").split() for tag, a, _ in Tags(disk).tags), 5, lang)
            self.assertGreaterEqual(scene.count("<svg"), 18, lang)
            self.assertNotRegex(scene, r"<b>[AB]</b>|A \+ B|spring-boot\.jar", lang)

    def test_files_scene_names_carry_logos(self):
        """Docker's and podbag's headers in the layers scene show their logos, as in scene 01."""
        for lang in LANGS:
            scene = self.scene(lang, "files")
            names = [a.get("src", "") for tag, a, _ in Tags(scene).tags if tag == "img"]
            self.assertEqual([Path(src).name for src in names], ["docker.svg", "logo-small.png"], lang)
            for name in ("Docker", "podbag"):
                header = re.search(r'<p class="disk-name">(.*?)</p>', scene[scene.index(f">{name} <span>") - 120:])
                self.assertIn("<img", header.group(1), f"{lang}: {name}")

    def test_scene_pictures_exist(self):
        for lang in LANGS:
            for tag, attrs, _ in self.tags(home(lang)):
                for key in ("src", "srcset"):
                    if tag in ("img", "source") and attrs.get(key, "").startswith(("home/", "../home/")):
                        self.assertTrue(self.target(home(lang), attrs[key]).is_file(), f"{lang}: {attrs[key]}")


if __name__ == "__main__":
    unittest.main()
