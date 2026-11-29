#!/usr/bin/env python3
"""Front page for Sunday 29 November 2026.

Original renderer for the make.fun news-image bounty
(slug news-image-20261129). Draws a dark newspaper front page
with PIL: masthead, hero story, seven story cards and a numbers
strip. Deterministic - no network, no randomness, no timestamps.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT_PATH = HERE / "entry.png"

PAGE_W, PAGE_H = 1024, 1024
EDGE = 34
CONTENT_W = PAGE_W - 2 * EDGE

INK = (15, 17, 20)
PANEL = (24, 27, 33)
PANEL_EDGE = (48, 53, 62)
PAPER = (243, 238, 229)
SOFT = (170, 175, 184)
FAINT = (122, 128, 137)
GOLD = (219, 166, 66)
RUST = (216, 74, 56)
HAIR = (60, 65, 73)
STRIP_BG = (36, 29, 17)

FONT_DIR = Path("/usr/share/fonts/truetype/liberation")


def load(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


F_MAST = load("LiberationSerif-Bold.ttf", 96)
F_HERO = load("LiberationSerif-Bold.ttf", 60)
F_DECK = load("LiberationSans-Regular.ttf", 20)
F_KICK = load("LiberationSans-Bold.ttf", 14)
F_HEAD = load("LiberationSans-Bold.ttf", 21)
F_BODY = load("LiberationSans-Regular.ttf", 16)
F_DATE = load("LiberationSans-Bold.ttf", 17)
F_NUM = load("LiberationSerif-Bold.ttf", 28)
F_LAB = load("LiberationSans-Regular.ttf", 13)
F_FOOT = load("LiberationSans-Regular.ttf", 13)
F_PLACE = load("LiberationSans-Bold.ttf", 12)


def wrap(font, text, width):
    """Split text into lines that fit inside width."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if font.getlength(trial) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit(lines, limit):
    """Cap a wrapped block to limit lines, marking a cut."""
    if len(lines) <= limit:
        return lines
    cut = lines[:limit]
    cut[-1] = cut[-1].rstrip() + " ..."
    return cut


def put_lines(draw, x, y, lines, font, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def centre(draw, cx, y, text, font, fill):
    w = font.getlength(text)
    draw.text((cx - w / 2, y), text, font=font, fill=fill)
    return w


def masthead(draw):
    centre(draw, PAGE_W / 2, 26, "WORLD NEWS", F_MAST, PAPER)
    draw.line([(EDGE, 132), (PAGE_W - EDGE, 132)], fill=HAIR, width=2)
    draw.line([(EDGE, 137), (PAGE_W - EDGE, 137)], fill=HAIR, width=1)
    dateline = "SUNDAY \u00b7 29 NOVEMBER 2026"
    tw = F_DATE.getlength(dateline)
    mid = PAGE_W / 2
    draw.line([(EDGE, 164), (mid - tw / 2 - 18, 164)], fill=HAIR, width=1)
    draw.line([(mid + tw / 2 + 18, 164), (PAGE_W - EDGE, 164)], fill=HAIR, width=1)
    centre(draw, mid, 152, dateline, F_DATE, GOLD)


def hero(draw):
    draw.rectangle([(EDGE, 199), (EDGE + 10, 209)], fill=RUST)
    draw.text((EDGE + 18, 196), "SPAIN VOTES", font=F_KICK, fill=RUST)
    head = fit(wrap(F_HERO, "Spain votes as the far right nears power", CONTENT_W), 2)
    put_lines(draw, EDGE, 222, head, F_HERO, PAPER, 68)
    deck = fit(
        wrap(
            F_DECK,
            "A snap election that could redraw the map of Europe \u2014 "
            "45% had voted by 2 pm.",
            CONTENT_W,
        ),
        2,
    )
    put_lines(draw, EDGE, 366, deck, F_DECK, SOFT, 27)
    draw.line([(EDGE, 436), (PAGE_W - EDGE, 436)], fill=HAIR, width=1)


def story(draw, box, kicker, headline, deck, place, accent):
    x, y, w, h = box
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=PANEL_EDGE, width=1)
    draw.rectangle([x, y, x + w, y + 3], fill=accent)
    pad = 14
    inner = w - 2 * pad
    draw.text((x + pad, y + 16), kicker, font=F_KICK, fill=accent)
    head = fit(wrap(F_HEAD, headline, inner), 3)
    put_lines(draw, x + pad, y + 42, head, F_HEAD, PAPER, 25)
    body = fit(wrap(F_BODY, deck, inner), 2)
    body_y = y + 42 + len(head) * 25 + 10
    put_lines(draw, x + pad, body_y, body, F_BODY, SOFT, 20)
    draw.text((x + pad, y + h - 26), place, font=F_PLACE, fill=FAINT)


def grid(draw):
    gap = 14
    row_h = 200
    col4 = (CONTENT_W - 3 * gap) // 4
    col3 = (CONTENT_W - 2 * gap) // 3
    y1 = 452
    y2 = y1 + row_h + gap
    top = [
        ("PAKISTAN", "Pakistan sends troops to Saudi Arabia",
         "Troops head to the kingdom as tensions rise.", "RIYADH", GOLD),
        ("STRAIT OF HORMUZ", "Two tankers hit by mines in the Strait of Hormuz",
         "Shipping on alert after the blasts in the strait.", "THE GULF", RUST),
        ("UKRAINE", "Kyiv offers a front-line ceasefire",
         "The offer would freeze fighting along the front.", "KYIV", GOLD),
        ("ECUADOR", "El Ni\u00f1o floods kill 34 in Ecuador",
         "Rains swamp towns; 34 people are confirmed dead.", "QUITO", RUST),
    ]
    for i, (kick, head, deck, place, accent) in enumerate(top):
        x = EDGE + i * (col4 + gap)
        story(draw, (x, y1, col4, row_h), kick, head, deck, place, accent)
    bottom = [
        ("UGANDA", "Uganda begins its first mRNA Ebola vaccine trial",
         "The first trial of its kind in the country.", "KAMPALA", GOLD),
        ("AFGHANISTAN", "Afghan school blast: 10 killed, 110 wounded",
         "Students bore the brunt of the explosion.", "KABUL", RUST),
        ("PHILIPPINES", "Duterte's ICC trial begins",
         "The former president faces court in The Hague.", "THE HAGUE", GOLD),
    ]
    for i, (kick, head, deck, place, accent) in enumerate(bottom):
        x = EDGE + i * (col3 + gap)
        story(draw, (x, y2, col3, row_h), kick, head, deck, place, accent)


def numbers(draw):
    x, y, w, h = 34, 880, CONTENT_W, 78
    draw.rectangle([x, y, x + w, y + h], fill=STRIP_BG, outline=GOLD, width=1)
    stats = [
        ("45%", "Spain turnout by 2 pm"),
        ("1,246", "drones downed"),
        ("1,444 t", "tonnes of gold found in China"),
        ("34", "dead in Ecuador floods"),
    ]
    cell = w / 4
    for i, (num, lab) in enumerate(stats):
        cx = x + cell * i + cell / 2
        centre(draw, cx, y + 8, num, F_NUM, GOLD)
        centre(draw, cx, y + 46, lab, F_LAB, SOFT)
        if i:
            sx = x + cell * i
            draw.line([(sx, y + 12), (sx, y + h - 12)], fill=HAIR, width=1)


def footer(draw):
    centre(draw, PAGE_W / 2, 970,
           "WORLD NEWS \u00b7 SUNDAY 29 NOVEMBER 2026 \u00b7 FRONT PAGE",
           F_FOOT, FAINT)


def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), INK)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    hero(draw)
    grid(draw)
    numbers(draw)
    footer(draw)
    img.save(OUT_PATH, optimize=True)
    print(f"saved {OUT_PATH} ({OUT_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
