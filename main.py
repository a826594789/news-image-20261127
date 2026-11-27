#!/usr/bin/env python3
"""Front page for Friday 27 November 2026.

Renders a 1024x1024 newspaper front page summing up four world
stories from 27 November 2026 and writes it as entry.png.

The picture is drawn from scratch with Pillow: flat-colour panels,
rules and type only. It uses no network, no randomness and no
timestamps, so two runs produce byte-identical output. Only the
standard library and Pillow are needed.
"""

import os
import stat

from PIL import Image, ImageDraw, ImageFont

# ------------------------------------------------------------------
# Page geometry and palette
# ------------------------------------------------------------------

PAGE = 1024
MARGIN = 40
CONTENT = PAGE - 2 * MARGIN          # 944

PAPER = (248, 244, 232)              # warm newsprint
INK = (26, 26, 26)                   # near-black type
SOFT_INK = (74, 70, 60)              # decks and captions
RED = (163, 30, 34)                  # kicker red
RULE = (26, 26, 26)
FAINT_RULE = (178, 170, 152)
PANEL = (238, 231, 214)              # pale panel fill
SKY = (214, 228, 235)
SEA = (46, 111, 143)
GREEN_DARK = (20, 92, 66)
GREEN_MID = (0, 122, 61)

# ------------------------------------------------------------------
# The four stories of the day (all reported on 27 November 2026)
# ------------------------------------------------------------------

STORIES = [
    {
        "kicker": "MIDDLE EAST  ·  DEFENCE",
        "headline": "Erdogan seals Turkey's part in the Mecca defence pact",
        "deck": (
            "President Erdogan approved the joint defence deal with "
            "Pakistan and Saudi Arabia, completing Turkey's "
            "ratification. Signed in Mecca in August, it treats an "
            "attack on one member as an attack on all three. Pakistan "
            "hosts the partners in Islamabad today."
        ),
        "art": "flags",
    },
    {
        "kicker": "NEW ZEALAND  ·  ELECTION",
        "headline": "Final count leaves New Zealand with a hung parliament",
        "deck": (
            "Final results give the National-led coalition 65 of 130 "
            "seats \u2014 one short of a majority. The new centrist "
            "Opportunity Party, with seven seats, now holds the "
            "balance of power."
        ),
        "art": "seats",
    },
    {
        "kicker": "KOREA  ·  THE BORDER",
        "headline": "Seoul sends six rescued fishermen home; one stays",
        "deck": (
            "South Korea returned six North Korean crewmen across the "
            "sea border on Friday, 24 days after their boat was found "
            "drifting near Ulleung Island. A seventh chose to stay "
            "and will be protected as a defector."
        ),
        "art": "boat",
    },
    {
        "kicker": "MARKETS  ·  CHINA",
        "headline": "China's stocks post their biggest jump in two years",
        "deck": (
            "The Shanghai Composite rose 3.7% and the CSI 300 gained "
            "4.2% \u2014 their biggest daily rises since October 2024 "
            "\u2014 after Beijing promised state-backed investors a "
            "bigger role. The STAR 50 jumped 15%."
        ),
        "art": "chart",
    },
]

DATE_LINE = "FRIDAY, 27 NOVEMBER 2026"
MASTHEAD = "THE WORLD IN ONE DAY"
FOOTER = (
    "Sources: Reuters  ·  Associated Press  ·  Yonhap  ·  Korea Herald  ·  "
    "Channel News Asia  ·  MarketWatch"
)
FOOTER_NOTE = "All four stories happened or were first reported on Friday 27 November 2026."

# ------------------------------------------------------------------
# Fonts: try the usual system paths, fall back to Pillow's default.
# ------------------------------------------------------------------

_SERIF_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
]
_SERIF = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
]
_SANS = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]
_SANS_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def _load(candidates, size):
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


def fonts():
    """Return the font set used across the page."""
    return {
        "masthead": _load(_SERIF_BOLD, 58),
        "date": _load(_SANS_BOLD, 24),
        "kicker": _load(_SANS_BOLD, 19),
        "headline_lead": _load(_SERIF_BOLD, 40),
        "headline_col": _load(_SERIF_BOLD, 30),
        "deck_lead": _load(_SANS, 21),
        "deck_col": _load(_SANS, 18),
        "caption": _load(_SANS, 15),
        "footer": _load(_SANS, 15),
    }


# ------------------------------------------------------------------
# Text helpers
# ------------------------------------------------------------------

def wrap_text(draw, text, font, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = current + " " + word
            if draw.textlength(trial, font=font) <= width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def draw_lines(draw, x, y, lines, font, fill, leading):
    """Draw wrapped lines top to bottom; return the y below the last."""
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def draw_spaced(draw, cx, y, text, font, fill, spacing):
    """Draw `text` centred on `cx` with extra space between letters."""
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + spacing


def rule(draw, x0, x1, y, fill=RULE, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)

# ------------------------------------------------------------------
# Small flat-colour pictures, one per story
# ------------------------------------------------------------------

def _crescent(draw, cx, cy, r, colour, bg):
    """A crescent in `colour`: a disc with a shifted disc of the
    flag's own colour cut out of it."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    draw.ellipse(
        [cx - r + r * 0.45, cy - r, cx + r + r * 0.45, cy + r], fill=bg
    )


def draw_flags(draw, box):
    """Three flags on poles under a pale sky: Turkey, Saudi Arabia,
    Pakistan — the three partners of the Mecca pact."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(196, 178, 140))
    pole_top = y0 + 14
    pole_bottom = y1 - 26
    flags = [
        ((227, 10, 23), "TR"),      # Turkey
        ((0, 122, 61), "SA"),       # Saudi Arabia
        ((20, 92, 66), "PK"),       # Pakistan
    ]
    span = (x1 - x0 - 60) / 3
    for i, (colour, _code) in enumerate(flags):
        px = x0 + 30 + i * span + span / 2
        draw.line([(px, pole_top), (px, pole_bottom)], fill=INK, width=3)
        fx0, fy0 = px, pole_top + 2
        fx1, fy1 = px + 74, pole_top + 44
        draw.rectangle([fx0, fy0, fx1, fy1], fill=colour)
        if i == 0:
            _crescent(draw, fx0 + 26, fy0 + 21, 11, (255, 255, 255), colour)
            draw.ellipse(
                [fx0 + 40, fy0 + 15, fx0 + 52, fy0 + 27], fill=(255, 255, 255)
            )
        elif i == 1:
            draw.line(
                [(fx0 + 12, fy0 + 21), (fx1 - 12, fy0 + 21)],
                fill=(255, 255, 255),
                width=3,
            )
        else:
            draw.rectangle([fx0, fy0, fx0 + 16, fy1], fill=(255, 255, 255))
            _crescent(draw, fx0 + 40, fy0 + 21, 10, (255, 255, 255), colour)
    draw.rectangle(box, outline=INK, width=2)


def draw_seats(draw, box, fnt):
    """The 130-seat New Zealand parliament as one bar:
    65 coalition, 58 Labour-led bloc, 7 Opportunity."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PANEL)
    bar_y = y0 + 34
    bar_h = 34
    total_w = x1 - x0 - 40
    segments = [
        (65, (31, 58, 95), "65"),
        (58, (178, 34, 34), "58"),
        (7, (42, 140, 90), "7"),
    ]
    bx = x0 + 20
    for seats, colour, label in segments:
        w = total_w * seats / 130
        draw.rectangle([bx, bar_y, bx + w, bar_y + bar_h], fill=colour)
        draw.text(
            (bx + w / 2 - 10, bar_y + 8), label, font=fnt["caption"],
            fill=(255, 255, 255),
        )
        bx += w
    draw.rectangle([x0 + 20, bar_y, x0 + 20 + total_w, bar_y + bar_h],
                   outline=INK, width=2)
    draw.text(
        (x0 + 20, bar_y + bar_h + 12),
        "Coalition 65  ·  Labour bloc 58  ·  Opportunity 7",
        font=fnt["caption"], fill=SOFT_INK,
    )
    draw.text(
        (x0 + 20, y0 + 8), "130 SEATS — 66 FOR A MAJORITY",
        font=fnt["caption"], fill=INK,
    )
    draw.rectangle(box, outline=INK, width=2)


def draw_boat(draw, box):
    """A small fishing boat crossing a line of waves at dawn."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    horizon = y0 + (y1 - y0) * 0.55
    draw.rectangle([x0, horizon, x1, y1], fill=SEA)
    # sun
    draw.ellipse([x1 - 62, y0 + 12, x1 - 22, y0 + 52], fill=(240, 178, 60))
    # hull and cabin
    cx = (x0 + x1) / 2
    draw.polygon(
        [(cx - 78, horizon - 6), (cx + 78, horizon - 6),
         (cx + 52, horizon + 22), (cx - 52, horizon + 22)],
        fill=(122, 62, 32),
    )
    draw.rectangle([cx - 34, horizon - 34, cx + 10, horizon - 6],
                   fill=(240, 238, 228))
    draw.line([(cx - 6, horizon - 66), (cx - 6, horizon - 34)],
              fill=INK, width=3)
    draw.polygon([(cx - 6, horizon - 66), (cx + 30, horizon - 42),
                  (cx - 6, horizon - 42)], fill=RED)
    # wave lines
    for wy, wl in [(horizon + 34, 0.6), (horizon + 52, 0.9), (horizon + 68, 0.4)]:
        x = x0 + 16
        while x < x1 - 16:
            draw.arc([x, wy, x + 26, wy + 12], 180, 360, fill=(255, 255, 255),
                     width=2)
            x += 30
    draw.rectangle(box, outline=INK, width=2)


def draw_chart(draw, box, fnt):
    """Rising bars and a steep line: the day's market jump."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PANEL)
    base = y1 - 30
    top = y0 + 26
    heights = [0.18, 0.26, 0.22, 0.38, 0.34, 0.55, 0.48, 0.78, 1.0]
    bw = 26
    gap = (x1 - x0 - 40 - bw * len(heights)) / (len(heights) - 1)
    pts = []
    x = x0 + 20
    for h in heights:
        bh = (base - top) * h
        draw.rectangle([x, base - bh, x + bw, base], fill=(42, 140, 90))
        pts.append((x + bw / 2, base - bh - 6))
        x += bw + gap
    draw.line(pts, fill=RED, width=4)
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
    draw.line([(x0 + 20, base), (x1 - 20, base)], fill=INK, width=2)
    draw.text((x0 + 20, y0 + 6), "SHANGHAI +3.7%  ·  CSI 300 +4.2%",
              font=fnt["caption"], fill=INK)
    draw.rectangle(box, outline=INK, width=2)

# ------------------------------------------------------------------
# Page layout
# ------------------------------------------------------------------

def draw_masthead(draw, fnt):
    """Masthead, date line and the double rule under them."""
    y = 26
    rule(draw, MARGIN, PAGE - MARGIN, y, width=3)
    y += 10
    draw.text(
        ((PAGE - draw.textlength(MASTHEAD, font=fnt["masthead"])) / 2, y),
        MASTHEAD, font=fnt["masthead"], fill=INK,
    )
    y += 70
    draw_spaced(draw, PAGE / 2, y, DATE_LINE, fnt["date"], RED, 5)
    y += 30
    rule(draw, MARGIN, PAGE - MARGIN, y, width=4)
    rule(draw, MARGIN, PAGE - MARGIN, y + 6, width=2)
    return y + 12


def draw_lead(draw, y, fnt):
    """Story 1, full width: kicker, headline, deck left, flags right."""
    story = STORIES[0]
    draw.text((MARGIN, y), story["kicker"], font=fnt["kicker"], fill=RED)
    y += 28
    lines = wrap_text(draw, story["headline"], fnt["headline_lead"], CONTENT)
    y = draw_lines(draw, MARGIN, y, lines, fnt["headline_lead"], INK, 48)
    y += 8
    art_w, art_h = 330, 136
    art_box = (PAGE - MARGIN - art_w, y, PAGE - MARGIN, y + art_h)
    deck_w = CONTENT - art_w - 28
    deck_lines = wrap_text(draw, story["deck"], fnt["deck_lead"], deck_w)
    deck_end = draw_lines(
        draw, MARGIN, y, deck_lines, fnt["deck_lead"], SOFT_INK, 27
    )
    draw_flags(draw, art_box)
    return max(deck_end, y + art_h) + 6


def draw_column(draw, x, y, width, story, fnt):
    """One of the two middle stories: kicker, headline, picture,
    deck."""
    draw.text((x, y), story["kicker"], font=fnt["kicker"], fill=RED)
    y += 26
    lines = wrap_text(draw, story["headline"], fnt["headline_col"], width)
    y = draw_lines(draw, x, y, lines, fnt["headline_col"], INK, 36)
    y += 6
    art_h = 116
    if story["art"] == "seats":
        draw_seats(draw, (x, y, x + width, y + art_h), fnt)
    else:
        draw_boat(draw, (x, y, x + width, y + art_h))
    y += art_h + 8
    deck_lines = wrap_text(draw, story["deck"], fnt["deck_col"], width)
    return draw_lines(draw, x, y, deck_lines, fnt["deck_col"], SOFT_INK, 23)


def draw_bottom(draw, y, fnt):
    """Story 4: kicker, headline and chart side by side, then the
    deck across the full width underneath."""
    story = STORIES[3]
    draw.text((MARGIN, y), story["kicker"], font=fnt["kicker"], fill=RED)
    y += 28
    art_w, art_h = 380, 116
    art_box = (PAGE - MARGIN - art_w, y, PAGE - MARGIN, y + art_h)
    head_w = CONTENT - art_w - 28
    lines = wrap_text(draw, story["headline"], fnt["headline_col"], head_w)
    head_end = draw_lines(
        draw, MARGIN, y, lines, fnt["headline_col"], INK, 36
    )
    draw_chart(draw, art_box, fnt)
    y = max(head_end, y + art_h) + 6
    deck_lines = wrap_text(draw, story["deck"], fnt["deck_col"], CONTENT)
    return draw_lines(
        draw, MARGIN, y, deck_lines, fnt["deck_col"], SOFT_INK, 23
    ) + 6


def draw_footer(draw, y, fnt):
    rule(draw, MARGIN, PAGE - MARGIN, y, fill=FAINT_RULE, width=2)
    y += 8
    draw.text((MARGIN, y), FOOTER, font=fnt["footer"], fill=SOFT_INK)
    y += 19
    draw.text((MARGIN, y), FOOTER_NOTE, font=fnt["footer"], fill=SOFT_INK)
    return y + 19


def render():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(img)
    fnt = fonts()

    y = draw_masthead(draw, fnt)
    y = draw_lead(draw, y, fnt)
    rule(draw, MARGIN, PAGE - MARGIN, y + 4, fill=FAINT_RULE, width=2)
    y += 18

    col_w = (CONTENT - 32) // 2
    left_end = draw_column(draw, MARGIN, y, col_w, STORIES[1], fnt)
    right_end = draw_column(
        draw, MARGIN + col_w + 32, y, col_w, STORIES[2], fnt
    )
    y = max(left_end, right_end)
    rule(draw, MARGIN, PAGE - MARGIN, y + 4, fill=FAINT_RULE, width=2)
    y += 18

    y = draw_bottom(draw, y, fnt)
    draw_footer(draw, y, fnt)
    return img


def output_path():
    """Where the image goes: the grader's output dir, or ./out."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not base:
        base = "/output" if os.path.isdir("/output") else "out"
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "entry.png")


def main():
    img = render()
    path = output_path()
    img.save(path, "PNG", optimize=True)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
