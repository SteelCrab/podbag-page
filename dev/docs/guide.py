"""Build the documentation index, user guides and engine reference."""
import html
import re
from urllib.parse import urlsplit

import blog

GUIDES = ("start", "gui", "cli", "tui")
TOPICS = (*GUIDES, "reference")
GUIDE_LANGS = ("en", "ko")
UPSTREAM = "https://github.com/SteelCrab/podbag/blob/main/"


def docs_path(site, lang, topic=""):
    return site.path_of(lang) + "docs/" + (f"{topic}/" if topic else "")


class ReferenceMarkdown(blog.Markdown):
    """Keep GitHub heading anchors and resolve links from the engine repository's docs/."""

    first_duplicate = 1

    @staticmethod
    def heading_slug(label):
        text = html.unescape(re.sub(r"<[^>]+>", "", label)).lower()
        return re.sub(r"[^\w -]", "", text).replace(" ", "-") or "section"

    def url(self, href):
        parts = urlsplit(href)
        if parts.scheme or parts.netloc or not parts.path or parts.path.startswith("/"):
            return super().url(href)
        if parts.path.startswith("images/"):
            return super().url("/" + href)
        if parts.path == "../install.sh":
            return super().url("/install.sh")
        if parts.path == "../README.md" and parts.fragment in ("", "install"):
            return super().url("/" + ("#install" if parts.fragment else ""))
        path = href[3:] if href.startswith("../") else f"docs/{href}"
        return super().url(UPSTREAM + path)

    def image(self, alt, src):
        return super().image(alt, "/" + src if src.startswith("images/") else src)


def build(pages):
    site, words = pages.site, pages.words
    source = site.SITE / "docs"
    usage = (site.REPO / "docs/usage.md").read_text().partition("\n")[2]
    count = 0

    def picture(src):
        if src.startswith("/home/desktop-") and src.endswith("-light.png"):
            dark = src.removesuffix("-light.png") + "-dark.png"
            original = site.SITE / src.lstrip("/")
            return [("(prefers-color-scheme: dark)", dark)], blog.image_size(original)
        return pages.picture(src, None)

    for lang in pages.langs:
        w = words[lang]
        topics = ("", *GUIDES) if lang in GUIDE_LANGS else ("",)
        if lang == "en":
            topics += ("reference",)

        for topic in topics:
            path = docs_path(site, lang, topic)
            root = "../" * path.count("/")
            translated_in = pages.langs
            if topic:
                translated_in = ("en",) if topic == "reference" else GUIDE_LANGS
            targets = {c: docs_path(site, c, topic if c in translated_in else "") for c in pages.langs}
            alternates = {c: targets[c] for c in translated_in}
            title = w[f"guide_{topic}"] if topic else w["guide_title"]
            description = w[f"guide_{topic}_desc"] if topic else w["guide_lead"]

            def topic_link(key, label):
                dst = "en" if key and (lang not in GUIDE_LANGS or key == "reference") else lang
                href = root + docs_path(site, dst, key)
                current = ' aria-current="page"' if key == topic else ""
                language = f' hreflang="{dst}"' if dst != lang else ""
                return f'<a href="{href}"{current}{language}>{label}</a>'

            nav = topic_link("", w["nav_docs"]) + "".join(topic_link(key, w[f"guide_{key}"]) for key in TOPICS)
            lead = w["guide_reference_lead"] if topic == "reference" else description
            band = (f'<div class="band"><div class="wrap"><h1 class="band-title">{title}</h1>'
                    f'<p class="band-sub">{lead}</p><nav class="band-nav" aria-label="{w["nav_docs"]}">'
                    f'{nav}</nav></div></div>')

            practice = f'<a href="{root}{pages.training_path(lang)}">{w["guide_practice"]}</a>'
            if topic:
                markdown = ReferenceMarkdown if topic == "reference" else blog.Markdown
                text = usage if topic == "reference" else (source / lang / f"{topic}.md").read_text()
                body = markdown(
                    lang=lang, root=root, code_button=blog.copy_button(w),
                    picture=picture,
                    outline=w["guide_outline"] if topic != "reference" else "",
                ).convert(text)
                content = f'<article class="post guide-article"><div class="prose">{body}<p>{practice}</p></div></article>'
            else:
                cards = []
                for key in TOPICS:
                    english_only = lang != "en" and (lang != "ko" or key == "reference")
                    language = ' <small lang="en">English</small>' if english_only else ""
                    cards.append(f'<li><h2>{topic_link(key, w[f"guide_{key}"])}{language}</h2>'
                                 f'<p>{w[f"guide_{key}_desc"]}</p></li>')
                notice = f'<p class="note">{w["guide_languages"]}</p>' if lang not in GUIDE_LANGS else ""
                content = (f'<section class="guide-index">{notice}<ul class="guide-cards">{"".join(cards)}'
                           f'</ul><p>{practice}</p></section>')

            pages.page(lang, path, {
                "targets": targets,
                "page_title": title if not topic else f"{title} · {w['guide_title']}",
                "page_description": description, "alternates": pages.alternates(alternates),
                "docs_current": ' aria-current="true"', "blog_current": "",
                "band": band, "content": content, "side": "", "body_class": "blog docs",
            })
            count += 1
    return count
