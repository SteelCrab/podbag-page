#!/usr/bin/env python3
"""Build the website into OUT: one page per language from site/page.html and site/i18n/*.json.

English is at /, the other languages at /<lang>/. Every language must have every string that
English has; the build stops if one is missing.

The pictures, videos, install.sh and version come from the podbag repository: a clone next to
this folder (../podbag), or the folder in PODBAG_REPO.

The blog (dev/docs/blog.py, posts in site/blog/posts) is at /blog/ and /<lang>/blog/.
Documentation (dev/docs/guide.py, guides in site/docs) is at /docs/ and /<lang>/docs/.
Training (dev/docs/training.py, modules in site/training) is at /training/ and /<lang>/training/.
The logo page and its files (dev/docs/brand.py, files in site/brand) are at /brand/ and /<lang>/brand/.
The home page's scenes move with site/scenes.css and site/scenes.js. Its long parts are on
/install/ (site/install.html) and /benchmarks/ (site/benchmarks.html), in every language.

usage: python3 dev/docs/site.py OUT
       python3 dev/docs/check_links.py OUT     # no broken internal links
       python3 -m unittest dev/docs/test_blog.py dev/docs/test_training.py dev/docs/test_brand.py dev/docs/test_home.py
       python3 -m http.server -d OUT 8000      # look at it
       python3 dev/docs/site.py --moved OUT    # pages that send the old address to podbag.dev
"""
import html
import importlib.util
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blog  # noqa: E402
import brand  # noqa: E402
import guide  # noqa: E402
import training  # noqa: E402
from comparisons import Metric, Reading, picker, series  # noqa: E402

PAGE = Path(__file__).resolve().parents[2]
SITE = PAGE / "site"
# The podbag repository: its pictures, videos, install.sh, version and picture texts.
REPO = Path(os.environ.get("PODBAG_REPO", PAGE.parent / "podbag")).resolve()
URL = "https://podbag.dev/"
LANGS = [("en", "English"), ("ko", "한국어"), ("ja", "日本語"), ("zh-CN", "简体中文"),
         ("fil", "Filipino"), ("es", "Español"), ("vi", "Tiếng Việt"), ("ru", "Русский")]
# Thousands and decimal separators; the rest use "," and ".".
SEPARATORS = {"es": (".", ","), "vi": (".", ","), "ru": ("\u00a0", ",")}
ASSETS = ["style.css", "blog.css", "scenes.css", "main.js", "scenes.js", "theme.js", "favicon.png", "apple-touch-icon.png", "_headers"]


def version():
    text = (REPO / "Cargo.toml").read_text()
    return re.search(r'^version = "([^"]+)"', text, re.M).group(1)


def storage_text():
    """The animated picture's description in each language (dev/docs/storage.py)."""
    spec = importlib.util.spec_from_file_location("storage", REPO / "dev/docs/storage.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return {lang: words["aria"] for lang, words in module.TEXT.items()}


def number(literal, lang):
    group, decimal = SEPARATORS.get(lang, (",", "."))
    whole, _, part = literal.partition(".")
    whole = f"{int(whole):,}".replace(",", group)
    return whole + (decimal + part if part else "")


def path_of(code):
    return "" if code == "en" else f"{code}/"


# Values in the Linux benchmarks (podbag 0.4.1). The charts show podbag's better mode.
LINUX = {
    "start": ("ms", {"podbag-root": 5.9, "kiri": 9.8, "podman": 56.9, "docker": 73.7}),
    "mem": ("MiB", {"podbag-root": 109, "kiri": 120, "podman": 217, "docker": 576}),
    "disk": ("MiB", {"podbag-root": 903, "podman": 1783, "kiri": 2960, "docker": 2970}),
    "cache": ("MiB", {"podbag-root": 342, "kiri": 964, "podman": 971, "docker": 983}),
    "idle": ("", {"podbag-rootless": 0, "podbag-root": 0, "kiri": 1, "podman": 2, "docker": 4}),
}


# Docker Engine's memory with no containers ("202 MiB with no containers" in podbag's docs/benchmarks.md).
DOCKER_IDLE_MIB = 202
# The speed scene's clock runs from 0 to this many ms while the reader scrolls.
RACE_MS = 80


# One Kind node with 30 pods, memory in MiB: containerd or podbag cri serve in the node
# (site/blog/posts/kind-pods-with-podbag, median of 3 rounds).
KIND_30_PODS = {"containerd": 748.7, "podbag": 444.2}


# The icons of the layers scene: 24 × 24, drawn with the text colour.
SCENE_ICONS = {
    "linux": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 10 3 2-3 2M12.5 15H17"/>',
    "java": '<path d="M5 10h12v4.5A5.5 5.5 0 0 1 11.5 20h-1A5.5 5.5 0 0 1 5 14.5z"/>'
            '<path d="M17 11.5h1.2a2.3 2.3 0 0 1 0 4.6H17M9 3.5c-.9 1.2.9 2.3 0 3.5M13 3.5c-.9 1.2.9 2.3 0 3.5"/>',
    "spring": '<path d="M20 4C11 4 5 8 5 15c0 1.6.5 3 1.4 4C14.5 19 20 14 20 4z"/><path d="M4 21c2.5-5 6.5-8.5 11-10.5"/>',
    "orders": '<circle cx="9.5" cy="19.5" r="1.5"/><circle cx="17.5" cy="19.5" r="1.5"/>'
              '<path d="M2.5 3.5h3l2.4 11.5h11l2-8.5H6.3"/>',
    "payments": '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 10h19M6.5 15h4"/>',
}


def scene_values(lang):
    """The home page scenes' numbers, all from LINUX: the text a reader sees without motion, the
    counters' targets, the bars' lengths and when each bar of the start race ends."""
    start, disk, cache = (LINUX[key][1] for key in ("start", "disk", "cache"))
    values = {"idle_docker": number(str(DOCKER_IDLE_MIB), lang)}
    for key, data in (("disk", disk), ("cache", cache)):
        for engine, name in (("docker", "docker"), ("podbag-root", "podbag")):
            values[f"{key}_{name}"] = number(str(data[engine]), lang)
            values[f"{key}_{name}_raw"] = str(data[engine])
        values[f"{key}_share"] = f"{100 * data['podbag-root'] / data['docker']:.1f}%"
    for engine, name in (("docker", "docker"), ("podbag-root", "podbag")):
        ms = start[engine]
        values[f"start_{name}"] = number(str(ms), lang)
        values[f"start_{name}_raw"] = str(ms)
        values[f"start_{name}_share"] = f"{100 * ms / RACE_MS:.2f}%"
        # The race runs from 0.08 to 0.88 of the scene: a bar grows for its share of that.
        values[f"start_{name}_for"] = f"{0.8 * ms / RACE_MS:.4f}"
        values[f"start_{name}_end"] = f"{0.08 + 0.8 * ms / RACE_MS:.4f}"
    # Four steps under the race bars; the last label carries the unit.
    values["axis"] = "".join(
        f'<span style="--t:{step / 4:g}">{number(str(RACE_MS * step // 4), lang)}{" ms" if step == 4 else ""}</span>'
        for step in range(5))
    for name, mib in KIND_30_PODS.items():
        values[f"kind_{name}"] = number(str(mib), lang)
        values[f"kind_{name}_raw"] = str(mib)
    values["kind_share"] = f"{100 * KIND_30_PODS['podbag'] / KIND_30_PODS['containerd']:.1f}%"
    for name, paths in SCENE_ICONS.items():
        values[f"icon_{name}"] = ('<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
                                  'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
                                  f"{paths}</svg>")
    # The memory scene's 16 Spring services start one after another.
    values["services"] = "".join(
        f'<span class="a" style="--k:pop;--at:{0.04 + 0.022 * i:.3f};--for:.05">{i + 1}</span>' for i in range(16))
    return {f"s_{key}": value for key, value in values.items()}


def reading(engine, value, unit, lang):
    product, _, mode = engine.partition("-")
    name = {"podbag": "podbag", "orbstack": "OrbStack"}.get(product, product.title())
    if engine == "docker-desktop":
        name = "Docker Desktop"
    elif mode:
        name += f"<small>{mode}</small>"
    magnitude = value * 1024 if unit == "GiB" else value
    return Reading(product, name, magnitude, (number(str(value), lang) + " " + unit).rstrip())


def homepage_comparisons(template, words, lang, root):
    linux = {}
    for key, (unit, values) in LINUX.items():
        title = words["fact_idle" if key == "idle" else f"chart_{key}_t"]
        caption = "" if key == "idle" else words[f"chart_{key}_s"]
        linux[key] = Metric(title, [reading(k, v, unit, lang) for k, v in values.items()], caption)

    panels = []
    for key, metric, engine in (("start", "start", "podbag-root"), ("idle", "idle", "podbag-rootless"),
                                ("memory", "cache", "podbag-root"), ("disk", "disk", "podbag-root")):
        unit, values = LINUX[metric]
        value, baseline = values[engine], values["docker"]
        reduction = key in ("memory", "disk")
        target = str(round(100 * (1 - value / baseline)) if reduction else value)
        rows = [reading("podbag" if key == "idle" else engine, value, unit, lang),
                reading("docker", baseline, unit, lang)]
        panels.append(render(template, {
            "key": key, "label": words[f"fact_{key}"], "headline": number(target, lang),
            "target": target, "decimals": str(len(target.partition(".")[2])),
            "prefix": "−" if reduction else "", "suffix": "%" if reduction else (" " + unit).rstrip(),
            "checked": "checked" if key == "start" else "",
            "context": linux[metric].caption if key == "start" else linux[metric].name,
            "nav_benchmarks": words["nav_benchmarks"], "series": series(rows, root),
        }, lang))

    storage = []
    for key, label, engine in (("cache", "fact_memory", "podbag-root"), ("disk", "fact_disk", "podbag-root")):
        unit, values = LINUX[key]
        rows = [reading(k, values[k], unit, lang) for k in (engine, "docker")]
        storage.append(Metric(words[label], rows, f'{linux[key].name} · {linux[key].caption}'))

    mac = []
    engines = ("podbag", "docker-desktop", "orbstack", "colima", "kiri")
    for label, samples in [
        ("row_start", [(14.4, "ms"), (97.4, "ms"), (90.4, "ms"), (73.6, "ms"), (11.8, "ms")]),
        ("row_memory", [(1.7, "MiB"), (950, "MiB"), (795, "MiB"), (1.54, "GiB"), (12, "MiB")]),
    ]:
        rows = [reading(engine, value, unit, lang) for engine, (value, unit) in zip(engines, samples, strict=True)]
        mac.append(Metric(words[label], rows))
    return {
        "hero_facts": "\n".join(panels),
        "linux_charts": picker("linux", words["bench_title"], list(linux.values()), root),
        "mac_charts": picker("mac", words["compare_title"], mac, root),
        "storage_charts": picker("storage", words["layers_title"], storage, root),
    }


def session(words, ver):
    return [
        ["c", "curl -fsSL https://podbag.dev/install.sh | sh"],
        ["o", "Downloading podbag-x86_64-linux (latest)"],
        ["o", f"Installed /usr/local/bin/podbag (podbag {ver})"],
        ["c", "podbag run --rm alpine echo hello"],
        ["o", "hello"],
        ["c", "sleep 15; pgrep -l podbag"],
        ["m", words["term_note"]],
    ]


def session_html(lines):
    out = []
    for kind, text in lines:
        if kind == "c":
            out.append(f'<span class="p">$ </span><span class="c">{html.escape(text)}</span>')
        else:
            out.append(f'<span class="{kind}">{html.escape(text)}</span>')
    # The last, empty line is where the cursor waits; keep room for it.
    return "\n".join(out) + "\n "


def render(template, values, lang):
    def fill(match):
        key, kind = match.group(1), match.group(2)
        if key.startswith("n:"):
            return number(key[2:], lang)
        if key not in values:
            raise SystemExit(f"{lang}: no string for {{{{{key}}}}}")
        value = values[key]
        if kind == "attr":
            return html.escape(html.unescape(re.sub(r"<[^>]+>", "", value)), quote=True)
        return value
    page = re.sub(r"\{\{([a-z0-9_:.]+)(?:\|(attr))?\}\}", fill, template)
    if "{{" in page:
        raise SystemExit(f"{lang}: a placeholder is left: {page[page.index('{{'):][:40]}")
    return page


def moved(out):
    """Pages for the old address (GitHub Pages): each one sends the reader to podbag.dev."""
    if out.exists():
        shutil.rmtree(out)
    for code, _ in LANGS:
        target = URL + path_of(code)
        page = out / path_of(code) / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(
            f'<!doctype html>\n<html lang="{code}">\n<meta charset="utf-8">\n<title>podbag</title>\n'
            f'<link rel="canonical" href="{target}">\n'
            f'<meta http-equiv="refresh" content="0; url={target}">\n'
            f'<p>The podbag website is now at <a href="{target}">{target}</a>.</p>\n</html>\n')
    (out / "404.html").write_text(
        '<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n<title>podbag</title>\n'
        '<script>location.replace("https://podbag.dev" + '
        'location.pathname.replace(/^\\/podbag(?=\\/|$)/, "") + location.hash)</script>\n'
        f'<p>The podbag website is now at <a href="{URL}">{URL}</a>.</p>\n</html>\n')
    print(f"wrote pages that point to {URL} into {out}")


def animation(stem, code):
    """The name of an animated picture and its video (intro, perf) in this language, and the
    picture's description: its aria-label, which dev/docs/<stem>.py writes with the numbers.
    A language without its own picture and video gets the English ones."""
    name = f"{stem}-{code}"
    if code == "en" or not ((REPO / f"docs/images/{name}.svg").is_file()
                            and (REPO / f"docs/media/{name}.mp4").is_file()):
        name = stem
    svg = (REPO / f"docs/images/{name}.svg").read_text()
    label = re.search(r'<svg[^>]*\saria-label="([^"]*)"', svg).group(1)
    return name, html.unescape(label)


def animation_block(stem, code, root, note):
    """The picture and the video link of an animation that the home page shows only when the
    podbag repository has it (kind.svg came with podbag 0.4.1's benchmarks)."""
    if not (REPO / f"docs/images/{stem}.svg").is_file():
        return ""
    name, alt = animation(stem, code)
    return (f'<div class="intro reveal"><img src="{root}images/{name}.svg" '
            f'alt="{html.escape(alt, quote=True)}" width="800" height="450" loading="lazy"></div>\n'
            f'      <p class="note reveal">{note}: <a href="{root}media/{name}.mp4">{name}.mp4</a></p>')


def values(words, code, root):
    """Everything the home page template and its fragments (install.html, benchmarks.html) fill in,
    for a page at ROOT (the way back to the site's top folder)."""
    lines = session(words, version())
    group, decimal = SEPARATORS.get(code, (",", "."))
    alts = storage_text()
    modules = len(json.loads((SITE / "training/catalog.json").read_text())["modules"])
    result = dict(words)
    result.update({
        "lang": code, "lang_name": dict(LANGS)[code], "root": root, "site": URL, "version": version(),
        "group": group, "decimal": decimal,
        "canonical": URL + path_of(code),
        "alternates": "\n".join(
            [f'<link rel="alternate" hreflang="{c}" href="{URL}{path_of(c)}">' for c, _ in LANGS]
            + [f'<link rel="alternate" hreflang="x-default" href="{URL}">']),
        "lang_menu": "".join(
            f'<a href="{root}{path_of(c)}" hreflang="{c}" lang="{c}"'
            f'{" aria-current=\"page\"" if c == code else ""}>{n}</a>' for c, n in LANGS),
        "lang_links": " · ".join(
            f'<a href="{root}{path_of(c)}" hreflang="{c}" lang="{c}">{n}</a>' for c, n in LANGS),
        "home": root + path_of(code),
        # A language the podbag repository has no storage picture for gets the English one.
        "storage": f"storage-{code}" if code in alts and code != "en" else "storage",
        "storage_alt": alts.get(code, alts["en"]),
        **{key: value for stem in ("intro", "perf")
           for key, value in zip((stem, f"{stem}_alt"), animation(stem, code))},
        "kind_block": animation_block("kind", code, root, words["kind_video"]),
        **homepage_comparisons((SITE / "fact.html").read_text(), words, code, root),
        "session_html": session_html(lines),
        **scene_values(code),
        "s_modules": str(modules),
        "scene_apps_d": words["scene_apps_d"].replace("{n}", str(modules)),
        "session_json": json.dumps(lines, ensure_ascii=False).replace("</", "<\\/"),
    })
    return result


def home_intro(code, page_values):
    """Feature the new film only when its localized poster and video ship together."""
    editions = [(lang, name) for lang, name in LANGS
                if (REPO / f"docs/media/petclinic-intro-{lang}.mp4").is_file()
                and (REPO / f"docs/images/petclinic-intro-{lang}.jpg").is_file()]
    featured = any(lang == code for lang, _ in editions)
    links = []
    for lang, name in editions:
        if lang == code:
            links.append(f'<span aria-current="page" lang="{lang}">{name}</span>')
        else:
            links.append(f'<a href="/{path_of(lang)}#intro" hreflang="{lang}" lang="{lang}">{name}</a>')
    fragment = "intro-video.html" if featured else "intro-animation.html"
    intro = render((SITE / fragment).read_text(),
                   {**page_values, "intro_language_links": " ".join(links)}, code)
    label = html.escape(page_values["intro_video"])
    return {
        "intro_link": f'<a class="intro-link" href="#intro">{label} (1:42)</a>' if featured else "",
        "featured_intro": intro if featured else "",
        "translated_intro": "" if featured else intro,
    }


def subpages(pages):
    """/install/ and /benchmarks/ in every language: the long parts the home page links to."""
    for name, title, lead in (("install", "install_title", "install_lead"),
                              ("benchmarks", "bench_title", "bench_sub")):
        fragment = (SITE / f"{name}.html").read_text().split("-->\n", 1)[1]
        targets = {c: path_of(c) + f"{name}/" for c in pages.langs}
        for code in pages.langs:
            words, path = pages.words[code], targets[code]
            root = "../" * path.count("/")
            band = (f'<div class="band"><div class="wrap"><h1 class="band-title">{words[title]}</h1>'
                    f'<p class="band-sub">{words[lead]}</p></div></div>')
            pages.page(code, path, {
                "targets": targets, "page_title": f"{words[title]} · podbag",
                "page_description": blog.strip(words[lead]), "alternates": pages.alternates(targets),
                "blog_current": "", f"{name}_current": ' aria-current="true"', "band": band,
                "content": render(fragment, values(words, code, root), code), "side": "",
                "body_class": "blog docs",
            })


def need_repo():
    if not (REPO / "Cargo.toml").is_file() or not (REPO / "install.sh").is_file():
        raise SystemExit(
            f"cannot find the podbag repository at {REPO}: clone "
            "https://github.com/SteelCrab/podbag next to this folder, or set PODBAG_REPO"
        )


def main():
    need_repo()
    if len(sys.argv) == 3 and sys.argv[1] == "--moved":
        return moved(Path(sys.argv[2]))
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    out = Path(sys.argv[1])
    if out.exists():
        shutil.rmtree(out)
    (out / "images").mkdir(parents=True)
    for name in ASSETS:
        shutil.copy(SITE / name, out / name)
    # The logos of the tools the benchmarks compare with.
    shutil.copytree(SITE / "logos", out / "logos")
    # Pictures of Podbag Desktop for the home page, one per language and theme.
    shutil.copytree(SITE / "home", out / "home")
    # `curl -fsSL https://podbag.dev/install.sh | sh` gets the same script as the repository.
    shutil.copy(REPO / "install.sh", out / "install.sh")
    pictures = REPO / "docs/images"
    for picture in sorted(pictures.rglob("*")):
        if picture.is_file() and picture.suffix in (".svg", ".png", ".jpg"):
            target = out / "images" / picture.relative_to(pictures)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(picture, target)
    (out / "media").mkdir()
    for video in sorted((REPO / "docs/media").glob("*.mp4")):
        shutil.copy(video, out / "media" / video.name)

    template = (SITE / "page.html").read_text()
    english = json.loads((SITE / "i18n/en.json").read_text())
    words_of = {}
    for code, _ in LANGS:
        words = json.loads((SITE / f"i18n/{code}.json").read_text())
        missing = sorted(set(english) - set(words))
        extra = sorted(set(words) - set(english))
        if missing or extra:
            raise SystemExit(f"{code}.json: missing {missing}, unknown {extra}")
        words_of[code] = words
    for code, _ in LANGS:
        page_values = values(words_of[code], code, "" if code == "en" else "../")
        page_values.update(home_intro(code, page_values))
        page = render(template, page_values, code)
        target = out / path_of(code) / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page)

    (out / "404.html").write_text(render(
        (SITE / "404.html").read_text(),
        {"lang_links": " · ".join(f'<a href="/{path_of(c)}" hreflang="{c}" lang="{c}">{n}</a>'
                                  for c, n in LANGS)}, "en"))
    pages = blog.Builder(out, sys.modules[__name__], words_of)
    posts = pages.build()
    docs_pages = guide.build(pages)
    brand_pages = brand.build(pages)
    subpages(pages)
    modules = training.build(out, sys.modules[__name__], words_of)
    print(f"built {len(LANGS)} languages, {posts} blog posts, {docs_pages} documentation pages, "
          f"{brand_pages} logo pages, {2 * len(LANGS)} install and benchmark pages and {modules} training "
          f"modules into {out}")


if __name__ == "__main__":
    main()
