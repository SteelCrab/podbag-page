"""Build the documentation index, user guides and engine reference."""
import html
import re
from urllib.parse import urlsplit

import blog

GUIDES = ("start", "gui", "cli", "tui")
TOPICS = (*GUIDES, "reference")
UPSTREAM = "https://github.com/SteelCrab/podbag/blob/main/"


def docs_path(site, lang, topic=""):
    return site.path_of(lang) + "docs/" + (f"{topic}/" if topic else "")


class GuideMarkdown(blog.Markdown):
    """Internal page links follow the guide's language. Shared assets keep their paths."""

    def url(self, href):
        parts = urlsplit(href)
        path = parts.path
        page = path.endswith("/") and path.startswith(("/docs/", "/training/", "/blog/"))
        if self.lang != "en" and not (parts.scheme or parts.netloc) and (page or href.startswith("/#")):
            href = f"/{self.lang}{href}"
        return super().url(href)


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
        for topic in ("", *TOPICS):
            path = docs_path(site, lang, topic)
            root = "../" * path.count("/")
            targets = {c: docs_path(site, c, topic) for c in pages.langs}
            title = w[f"guide_{topic}"] if topic else w["guide_title"]
            description = w[f"guide_{topic}_desc"] if topic else w["guide_lead"]

            def topic_link(key, label):
                href = root + docs_path(site, lang, key)
                current = ' aria-current="page"' if key == topic else ""
                return f'<a href="{href}"{current}>{label}</a>'

            nav = topic_link("", w["nav_docs"]) + "".join(topic_link(key, w[f"guide_{key}"]) for key in TOPICS)
            upstream = topic == "reference" and lang == "en"
            lead = w["guide_reference_lead"] if upstream else description
            band = (f'<div class="band"><div class="wrap"><h1 class="band-title">{title}</h1>'
                    f'<p class="band-sub">{lead}</p><nav class="band-nav" aria-label="{w["nav_docs"]}">'
                    f'{nav}</nav></div></div>')

            practice = f'<a href="{root}{pages.training_path(lang)}">{w["guide_practice"]}</a>'
            if topic:
                markdown = ReferenceMarkdown if upstream else GuideMarkdown
                text = usage if upstream else (source / lang / f"{topic}.md").read_text()
                body = markdown(
                    lang=lang, root=root, code_button=blog.copy_button(w),
                    picture=picture,
                    outline="" if upstream else w["guide_outline"],
                ).convert(text)
                content = f'<article class="post guide-article"><div class="prose">{body}<p>{practice}</p></div></article>'
            else:
                cards = "".join(f'<li><h2>{topic_link(key, w[f"guide_{key}"])}</h2>'
                                f'<p>{w[f"guide_{key}_desc"]}</p></li>' for key in TOPICS)
                content = f'<section class="guide-index"><ul class="guide-cards">{cards}</ul><p>{practice}</p></section>'

            pages.page(lang, path, {
                "targets": targets,
                "page_title": title if not topic else f"{title} · {w['guide_title']}",
                "page_description": description, "alternates": pages.alternates(targets),
                "docs_current": ' aria-current="true"', "blog_current": "",
                "band": band, "content": content, "side": "", "body_class": "blog docs",
            })
            count += 1
    return count
