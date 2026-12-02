#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build Thermoplast lockups and favicon / OG assets.

The Georgian wordmark and profile icon are the official kit (outlined with
Dachi The Lynx, which has no Latin or Cyrillic). English (THERMOPLAST) and
Russian (Термопласт) lockups reuse that icon, the EPS tag, the colours and
the same canvas. The word is set in Rubik Black — a heavy geometric sans
with slightly rounded terminals and a full Cyrillic — and outlined into the
SVG so the page does not need the font.

Run from generator/:  python brand/build_lockups.py
"""
import io
import re
import shutil
from pathlib import Path

import cairosvg
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image

HERE = Path(__file__).resolve().parent
KIT = HERE / "kit"
FONT = HERE / "fonts" / "Rubik-Black.ttf"
OUT = HERE.parent / "src_img" / "brand"

NAVY = "#13284F"
AMBER = "#D9892A"
WHITE = "#FFFFFF"

# Shared with the official Georgian wordmark (see kit wordmark.svg / build_final.py).
CANVAS_H = 460
BASELINE = 290.0
TEXT_X = 435.26
TARGET_CAP = 168.9          # Georgian letter height above the baseline at size 190
EPS_BASELINE = 400.0
EPS_ADVANCE = 184.94        # right-anchor advance of the outlined EPS tag
RIGHT_PAD = 60

EN = ("THERMO", "PLAST", "THERMOPLAST")
RU = ("Термо", "пласт", "Термопласт")


def _round_path(d):
    def repl(m):
        s = f"{float(m.group(0)):.2f}".rstrip("0").rstrip(".")
        return "0" if s in ("", "-0") else s
    return re.sub(r"-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?", repl, d)


def _kit_parts():
    svg = (KIT / "wordmark.svg").read_text(encoding="utf-8")
    polys = re.findall(r"<polygon\b[^>]*/>", svg)
    if len(polys) != 3:
        raise SystemExit(f"expected 3 icon polygons, found {len(polys)}")
    paths = re.findall(
        r'<path fill="([^"]+)" transform="translate\(([^)]+)\)" d="([^"]+)"/>',
        svg,
    )
    if len(paths) != 3:
        raise SystemExit(f"expected 3 text paths, found {len(paths)}")
    return "".join(polys), paths[2][2]


def _cap_size(font_path):
    tt = TTFont(font_path)
    upem = tt["head"].unitsPerEm
    gs = tt.getGlyphSet()
    g = gs[tt.getBestCmap()[ord("H")]]
    from fontTools.pens.boundsPen import BoundsPen
    pen = BoundsPen(gs)
    g.draw(pen)
    cap = pen.bounds[3]
    return TARGET_CAP * upem / cap, upem


def _text_path(text, font_size, x, baseline, fill):
    tt = TTFont(FONT)
    upem = tt["head"].unitsPerEm
    gs = tt.getGlyphSet()
    blob = hb.Blob.from_file_path(str(FONT))
    face = hb.Face(blob)
    hbf = hb.Font(face)
    hbf.scale = (upem, upem)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hbf, buf)
    scale = font_size / upem
    pen_x = x
    chunks = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        glyph = gs[tt.getGlyphName(info.codepoint)]
        spen = SVGPathPen(gs)
        ox = pen_x + pos.x_offset * scale
        oy = baseline - pos.y_offset * scale
        glyph.draw(TransformPen(spen, (scale, 0, 0, -scale, ox, oy)))
        d = spen.getCommands()
        if d:
            chunks.append(_round_path(d))
        pen_x += pos.x_advance * scale
    if not chunks:
        raise SystemExit(f"no outlines for {text!r}")
    return f'<path fill="{fill}" d="{" ".join(chunks)}"/>', pen_x - x


def _svg(body, width, title):
    w = int(round(width))
    title = (title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {CANVAS_H}" '
        f'width="{w}" height="{CANVAS_H}" role="img"><title>{title}</title>{body}</svg>\n'
    )


def wordmark(left, right, title, dark):
    main = WHITE if dark else NAVY
    font_size, _ = _cap_size(FONT)
    gap = font_size * 0.075
    icon, eps_d = _kit_parts()
    if dark:
        icon = icon.replace(NAVY, WHITE)
    p1, w1 = _text_path(left, font_size, TEXT_X, BASELINE, main)
    p2, w2 = _text_path(right, font_size, TEXT_X + w1 + gap, BASELINE, AMBER)
    text_right = TEXT_X + w1 + gap + w2
    eps_x = text_right - EPS_ADVANCE
    eps = (
        f'<path fill="{main}" transform="translate({eps_x:.2f},{EPS_BASELINE:.2f})" '
        f'd="{eps_d}"/>'
    )
    width = text_right + RIGHT_PAD
    return _svg(icon + p1 + p2 + eps, width, title), width


def _render_png(svg_path, dest, width=None, height=None):
    kwargs = {}
    if width:
        kwargs["output_width"] = width
    if height:
        kwargs["output_height"] = height
    cairosvg.svg2png(url=str(svg_path), write_to=str(dest), **kwargs)


def _square_icons():
    src = KIT / "profile_1080.svg"
    shutil.copyfile(src, OUT / "favicon.svg")
    for name, size in (
        ("favicon-32.png", 32),
        ("apple-touch-icon.png", 180),
        ("icon-512.png", 512),
        ("logo-square.png", 1024),
    ):
        _render_png(src, OUT / name, width=size, height=size)
    # Multi-size .ico (Pillow resizes the 48px master) and a jpeg square.
    buf = io.BytesIO()
    cairosvg.svg2png(url=str(src), write_to=buf, output_width=48, output_height=48)
    buf.seek(0)
    Image.open(buf).convert("RGBA").save(
        OUT / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)]
    )
    Image.open(OUT / "logo-square.png").convert("RGB").save(
        OUT / "logo-square.jpg", quality=95, subsampling=0, optimize=True
    )


def _og(svg_path, dest):
    buf = io.BytesIO()
    cairosvg.svg2png(url=str(svg_path), write_to=buf, output_width=1000)
    buf.seek(0)
    mark = Image.open(buf).convert("RGBA")
    max_w, max_h = 1000, 280
    scale = min(max_w / mark.width, max_h / mark.height, 1)
    if scale != 1:
        mark = mark.resize((round(mark.width * scale), round(mark.height * scale)), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (1200, 630), NAVY)
    x = (canvas.width - mark.width) // 2
    y = (canvas.height - mark.height) // 2
    canvas.paste(mark, (x, y), mark)
    canvas.save(dest, quality=92, subsampling=0, optimize=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(KIT / "wordmark.svg", OUT / "logo-color.svg")
    shutil.copyfile(KIT / "wordmark_white.svg", OUT / "logo-white.svg")
    for suffix, (left, right, title) in (("-en", EN), ("-ru", RU)):
        color, width = wordmark(left, right, title, dark=False)
        white, _ = wordmark(left, right, title, dark=True)
        (OUT / f"logo-color{suffix}.svg").write_text(color, encoding="utf-8")
        (OUT / f"logo-white{suffix}.svg").write_text(white, encoding="utf-8")
        print(f"{suffix or 'ka'}: {width:.0f}×{CANVAS_H}")
    _square_icons()
    _og(OUT / "logo-white.svg", OUT / "og-image.jpg")
    _og(OUT / "logo-white-en.svg", OUT / "og-image-en.jpg")
    _og(OUT / "logo-white-ru.svg", OUT / "og-image-ru.jpg")
    # Drop the previous monochrome wordmarks so the build cannot copy them.
    for stale in (
        "logo-color.png", "logo-color-en.png", "logo-color-ru.png",
        "logo-white.png", "logo-white-en.png", "logo-white-ru.png", "logo-white-lg.png",
    ):
        p = OUT / stale
        if p.exists():
            p.unlink()
            print("removed", stale)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
