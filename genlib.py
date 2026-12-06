#!/usr/bin/env python3
"""genlib.py — shared helpers for the news-image generator.

Palette, fonts, text helpers, provenance tags and the default world-map
continents. Extracted verbatim from the proven 29 Nov 2026 v2 build
(stories29v2.py / draw29v2.py) so the generator renders byte-identical
output for the same input data.
"""
import json
import os

from PIL import ImageFont

INK = (26, 26, 26)
PAPER = (247, 243, 234)
PAPER2 = (255, 252, 245)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GREY = (110, 105, 95)
LINE = (200, 192, 178)
SKY = (205, 220, 235)
SEA = (222, 231, 238)
LAND = (168, 176, 152)
LAND_EDGE = (120, 128, 106)
GREEN = (120, 130, 80)

FONT_DIR = "/usr/share/fonts/truetype/noto/"
F_SERIF_BLACK = FONT_DIR + "NotoSerif-Black.ttf"
F_SERIF_BOLD = FONT_DIR + "NotoSerif-Bold.ttf"
F_SERIF = FONT_DIR + "NotoSerif-Regular.ttf"
F_COND = FONT_DIR + "NotoSans-Condensed.ttf"
F_CONDB = FONT_DIR + "NotoSans-CondensedBold.ttf"
F_CONDEB = FONT_DIR + "NotoSans-CondensedExtraBold.ttf"
F_REG = FONT_DIR + "NotoSans-Regular.ttf"
F_BOLD = FONT_DIR + "NotoSans-Bold.ttf"
F_DEJA = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_DEJAB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_FONT_CACHE = {}
WARNINGS = []


def font(path, size):
    key = (path, size)
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(path, size)
    return _FONT_CACHE[key]


def warn(msg):
    WARNINGS.append(msg)
    print("WARN:", msg)


def reset_warnings():
    del WARNINGS[:]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines (each fits max_w)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, fnt, max_w, max_lines=None, label=""):
    """Wrap text; warn (and truncate with ellipsis) if it exceeds max_lines."""
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None and len(lines) > max_lines:
        warn("%s: %d lines > %d max: %r" % (label, len(lines), max_lines, text))
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".,;:") + "..."
    return lines


# Provenance tags: (fill, text colour, edge colour or None)
TAG_STYLE = {
    "CONFIRMED": ((26, 26, 26), (255, 252, 245), None),
    "REPORTED": ((255, 252, 245), (26, 26, 26), (26, 26, 26)),
    "CLAIM": ((185, 28, 28), (255, 252, 245), None),
    "OFFICIAL": ((30, 58, 95), (255, 252, 245), None),
    "RUMOUR": ((120, 90, 20), (255, 252, 245), None),
    "SCHEDULED": ((90, 90, 90), (255, 252, 245), None),
}

# Simplified continent outlines (lon, lat) — equirectangular, rough but
# recognisable at map scale. Same 12 polygons as the 29 Nov v2 build.
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "continents.json")) as _f:
    CONTINENTS = json.load(_f)
