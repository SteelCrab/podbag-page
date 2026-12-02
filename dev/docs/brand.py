#!/usr/bin/env python3
"""The podbag logo files (site/brand) and the /brand/ pages.

`make` draws the logo files once, by hand, and they are committed:

    uv run --with pillow --with fonttools --with uharfbuzz \\
        python3 dev/docs/brand.py make --font InterDisplay-ExtraBold.otf

- The bag is the Desktop icon's artwork, desktop/icons/bulk-bag.png in the podbag repository
  (PODBAG_REPO, else ../podbag). potrace turns it into paths.
- The name is "podbag" in Inter Display ExtraBold (https://github.com/rsms/inter, OFL), turned
  into paths, so no file needs the font.
- The icon is the lilac rounded square of desktop/icons/make-icons.swift.
- rsvg-convert draws the PNG files. source.sha256 records the artwork they were made from.

The site build only copies these files and needs nothing outside Python's standard library.
"""
import hashlib
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PAGE = Path(__file__).resolve().parents[2]
SITE = PAGE / "site"
FILES = SITE / "brand"
REPO = Path(os.environ.get("PODBAG_REPO", PAGE.parent / "podbag")).resolve()
SOURCE = "desktop/icons/bulk-bag.png"

COLORS = {"lilac": "#8B65BF", "ink": "#0B0B0B", "white": "#FFFFFF", "black": "#000000"}
TONES = ("color", "white", "black")
VARIANTS = ("podbag-icon", *(f"podbag-{shape}-{tone}" for shape in ("mark", "lockup", "stacked") for tone in TONES))
PNG_SIDE = 2048

# The artwork is traced at 4 times its size, so the curves follow the edge closely.
SCALE = 4
# The icon, as make-icons.swift draws it at 512 px and more: a superellipse (exponent 5) of
# 824 in a 1024 grid, with the whole artwork picture 62% as wide as the shape.
GRID, SHAPE, SHARE, EXPONENT = 1024, 824, 0.62, 5
# The lockups, in units of the bag's height (my call: matched by eye to the site header).
TEXT_HEIGHT = 0.80    # the name's ascender to descender, "d" to "p"
GAP = 0.26            # between the bag and the name, side by side
STACK_GAP = 0.14      # between the bag and the name, one above the other
STACK_TEXT = 0.62     # the name's height in the stacked lockup


def source_hash(repo):
    return hashlib.sha256((repo / SOURCE).read_bytes()).hexdigest()


def number(value):
    return f"{value:.2f}".rstrip("0").rstrip(".")


def exact(value):
    """A transform's number: scales are small, so keep 6 significant digits."""
    return f"{value:.6g}"


def colours(tone):
    """(bag, name) fills for a tone."""
    if tone == "color":
        return COLORS["lilac"], COLORS["ink"]
    return (COLORS[tone],) * 2


def document(width, height, body, title="podbag"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {number(width)} {number(height)}">'
            f"<title>{title}</title>{body}</svg>\n")


# Drawing: only used by `make`.

class Bag:
    """The traced artwork: its path and the box it fills, in traced pixels (SCALE × the PNG)."""

    def __init__(self, png):
        from PIL import Image

        picture = Image.open(png).convert("RGBA")
        alpha = picture.getchannel("A")
        self.picture_size = (picture.width * SCALE, picture.height * SCALE)
        left, top, right, bottom = alpha.getbbox()
        self.box = (left * SCALE, top * SCALE, (right - left) * SCALE, (bottom - top) * SCALE)
        big = alpha.resize(self.picture_size, Image.LANCZOS)
        with tempfile.TemporaryDirectory() as tmp:
            bitmap, traced = Path(tmp) / "bag.bmp", Path(tmp) / "bag.svg"
            big.point(lambda v: 0 if v >= 128 else 255, "1").save(bitmap)
            subprocess.run(["potrace", str(bitmap), "-s", "--flat", "-t", "10", "-O", "0.2",
                            "-o", str(traced)], check=True)
            svg = traced.read_text()
        self.path = re.search(r'<path d="([^"]+)"', svg).group(1).replace("\n", " ")
        # potrace writes tenths of a pixel with y going up from the bottom.
        self.height_px = self.picture_size[1]

    def place(self, x, y, height, fill):
        """The bag with its box's top left at (x, y), HEIGHT tall."""
        left, top, _, box_h = self.box
        s = height / box_h
        # Picture pixel (px, py) lands at (x + (px - left)·s, y + (py - top)·s);
        # potrace's (u, v) is pixel (u/10, height_px - v/10).
        return (f'<g transform="matrix({exact(s / 10)} 0 0 {exact(-s / 10)} '
                f'{exact(x - left * s)} {exact(y + (self.height_px - top) * s)})" fill="{fill}">'
                f'<path d="{self.path}"/></g>')

    def width(self, height):
        return height * self.box[2] / self.box[3]


class Name:
    """ "podbag" as one path, in font units with y going down, and its box."""

    def __init__(self, font):
        import uharfbuzz as hb
        from fontTools.pens.boundsPen import BoundsPen
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.transformPen import TransformPen
        from fontTools.ttLib import TTFont

        data = Path(font).read_bytes()
        face = TTFont(font)
        glyphs = face.getGlyphSet()
        order = face.getGlyphOrder()
        buffer = hb.Buffer()
        buffer.add_str("podbag")
        buffer.guess_segment_properties()
        hb.shape(hb.Font(hb.Face(data)), buffer, {"kern": True, "liga": True})
        pen, bounds = SVGPathPen(glyphs, ntos=number), BoundsPen(glyphs)
        x = 0
        for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
            glyph = glyphs[order[info.codepoint]]
            at = (1, 0, 0, -1, x + position.x_offset, -position.y_offset)
            glyph.draw(TransformPen(pen, at))
            glyph.draw(TransformPen(bounds, at))
            x += position.x_advance
        self.path = pen.getCommands()
        self.box = bounds.bounds  # (x0, y0, x1, y1), y down: ascender is negative

    def place(self, x, y, height, fill):
        """The name with its box's top left at (x, y), HEIGHT tall (ascender to descender)."""
        x0, y0, _, y1 = self.box
        s = height / (y1 - y0)
        return (f'<g transform="matrix({exact(s)} 0 0 {exact(s)} {exact(x - x0 * s)} {exact(y - y0 * s)})" '
                f'fill="{fill}"><path d="{self.path}"/></g>')

    def width(self, height):
        x0, y0, x1, y1 = self.box
        return height * (x1 - x0) / (y1 - y0)


def squircle(side):
    """The icon's rounded square, SIDE wide, as a path from (0, 0)."""
    half, steps = side / 2, 1440
    points = []
    for i in range(steps):
        t = 2 * math.pi * i / steps
        c, s = math.cos(t), math.sin(t)
        points.append((half + half * math.copysign(abs(c) ** (2 / EXPONENT), c),
                       half + half * math.copysign(abs(s) ** (2 / EXPONENT), s)))
    return "M" + "L".join(f"{number(x)} {number(y)}" for x, y in points) + "Z"


def drawings(bag, name):
    """{variant: svg text}."""
    out = {}
    # The icon: make-icons.swift draws the whole artwork picture, margins too, SHARE of the shape.
    picture_w, picture_h = bag.picture_size
    width = SHAPE * SHARE
    height = width * picture_h / picture_w
    left, top, box_w, box_h = bag.box
    scale = width / picture_w
    out["podbag-icon"] = document(SHAPE, SHAPE, (
        f'<path fill="{COLORS["lilac"]}" d="{squircle(SHAPE)}"/>'
        + bag.place((SHAPE - width) / 2 + left * scale, (SHAPE - height) / 2 + top * scale,
                    box_h * scale, COLORS["white"])))

    unit = 1000  # the bag's height in the marks and lockups
    bag_w = bag.width(unit)
    for tone in TONES:
        bag_fill, name_fill = colours(tone)
        out[f"podbag-mark-{tone}"] = document(bag_w, unit, bag.place(0, 0, unit, bag_fill))

        text_h = unit * TEXT_HEIGHT
        text_w = name.width(text_h)
        gap = unit * GAP
        out[f"podbag-lockup-{tone}"] = document(bag_w + gap + text_w, unit, (
            bag.place(0, 0, unit, bag_fill) + name.place(bag_w + gap, (unit - text_h) / 2, text_h, name_fill)))

        text_h = unit * STACK_TEXT
        text_w = name.width(text_h)
        total_w = max(bag_w, text_w)
        out[f"podbag-stacked-{tone}"] = document(total_w, unit + unit * STACK_GAP + text_h, (
            bag.place((total_w - bag_w) / 2, 0, unit, bag_fill)
            + name.place((total_w - text_w) / 2, unit + unit * STACK_GAP, text_h, name_fill)))
    return out


def make(font):
    source = REPO / SOURCE
    if not source.is_file():
        raise SystemExit(f"no {SOURCE} in {REPO}: set PODBAG_REPO to a podbag clone")
    files = drawings(Bag(source), Name(font))
    for kind in ("svg", "png"):
        (FILES / kind).mkdir(parents=True, exist_ok=True)
    for variant, text in files.items():
        svg = FILES / "svg" / f"{variant}.svg"
        svg.write_text(text)
        _, _, w, h = (float(v) for v in re.search(r'viewBox="([^"]+)"', text).group(1).split())
        side = ["-w", str(PNG_SIDE)] if w >= h else ["-h", str(PNG_SIDE)]
        subprocess.run(["rsvg-convert", *side, "-o", str(FILES / "png" / f"{variant}.png"), str(svg)], check=True)
    (FILES / "source.sha256").write_text(f"{source_hash(REPO)}  {SOURCE}\n")
    print(f"wrote {len(files)} logos into {FILES}")


def main():
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "make" and args[1] == "--font":
        return make(Path(args[2]))
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
