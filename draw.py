#!/usr/bin/env python3
"""Render entry.png — a bold front page for 29 Nov 2026 world news.

Dark front-page design: big masthead, one hero story (Spain votes in a
snap election), seven compact cards with geometric icons, and a
day-in-numbers panel. Deterministic: no network, no randomness, no
timestamps.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (10, 14, 26)
CARD = (20, 29, 51)
CARD2 = (16, 23, 42)
WHITE = (245, 247, 250)
MUTE = (178, 188, 205)
FAINT = (140, 150, 172)
GREEN = (64, 224, 130)
RED = (255, 92, 92)
ORANGE = (255, 158, 66)
BLUE = (96, 165, 250)
YELLOW = (250, 204, 21)
PURPLE = (196, 141, 255)
TEAL = (45, 212, 191)
VIOLET = (167, 139, 250)
AMBER = (251, 191, 36)

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, lh):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def icon_flame(draw, x, y, s, c):
    draw.polygon([(x + s / 2, y), (x + s, y + s * 0.75), (x + s * 0.72, y + s),
                  (x + s * 0.28, y + s), (x, y + s * 0.75)], fill=c)
    draw.polygon([(x + s / 2, y + s * 0.55), (x + s * 0.68, y + s * 0.85),
                  (x + s * 0.32, y + s * 0.85)], fill=BG)


def icon_ship(draw, x, y, s, c):
    draw.polygon([(x, y + s * 0.55), (x + s, y + s * 0.55),
                  (x + s * 0.82, y + s * 0.95), (x + s * 0.18, y + s * 0.95)], fill=c)
    draw.rectangle([x + s * 0.46, y + s * 0.08, x + s * 0.54, y + s * 0.55], fill=c)
    draw.polygon([(x + s * 0.54, y + s * 0.08), (x + s * 0.86, y + s * 0.22),
                  (x + s * 0.54, y + s * 0.36)], fill=c)


def icon_orbit(draw, x, y, s, c):
    draw.ellipse([x, y + s * 0.2, x + s, y + s * 0.8], outline=c, width=4)
    draw.ellipse([x + s * 0.36, y + s * 0.32, x + s * 0.64, y + s * 0.68], fill=c)


def icon_warn(draw, x, y, s, c):
    draw.polygon([(x + s / 2, y), (x + s, y + s), (x, y + s)], fill=c)
    draw.text((x + s / 2 - 4, y + s * 0.42), "!", font=font(BOLD, int(s * 0.5)),
              fill=BG)


def icon_chip(draw, x, y, s, c):
    draw.rounded_rectangle([x + s * 0.18, y + s * 0.18, x + s * 0.82, y + s * 0.82],
                           radius=8, outline=c, width=6)
    draw.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62], fill=c)
    for i in range(3):
        t = 0.3 + i * 0.2
        draw.line([x + s * t, y, x + s * t, y + s * 0.18], fill=c, width=5)
        draw.line([x + s * t, y + s * 0.82, x + s * t, y + s], fill=c, width=5)
        draw.line([x, y + s * t, x + s * 0.18, y + s * t], fill=c, width=5)
        draw.line([x + s * 0.82, y + s * t, x + s, y + s * t], fill=c, width=5)


def icon_globe(draw, x, y, s, c):
    draw.ellipse([x, y, x + s, y + s], outline=c, width=5)
    draw.ellipse([x + s * 0.18, y, x + s * 0.82, y + s], outline=c, width=3)
    draw.line([x, y + s / 2, x + s, y + s / 2], fill=c, width=3)


def icon_check(draw, x, y, s, c):
    draw.ellipse([x, y, x + s, y + s], outline=c, width=5)
    draw.line([x + s * 0.22, y + s * 0.52, x + s * 0.44, y + s * 0.74],
              fill=c, width=7)
    draw.line([x + s * 0.44, y + s * 0.74, x + s * 0.8, y + s * 0.3],
              fill=c, width=7)


def icon_wave(draw, x, y, s, c):
    # three stacked wave humps (flood)
    for i in range(3):
        yy = y + i * s * 0.3
        draw.arc([x, yy, x + s, yy + s * 0.34], start=180, end=360,
                 fill=c, width=6)


def icon_plus(draw, x, y, s, c):
    # medical cross (vaccine / health)
    draw.rectangle([x + s * 0.38, y + s * 0.1, x + s * 0.62, y + s * 0.9], fill=c)
    draw.rectangle([x + s * 0.1, y + s * 0.38, x + s * 0.9, y + s * 0.62], fill=c)


def icon_ballot(draw, x, y, s, c):
    # ballot box with a paper slip and a check (election)
    draw.rectangle([x + s * 0.38, y, x + s * 0.62, y + s * 0.42], fill=c)
    draw.rounded_rectangle([x, y + s * 0.42, x + s, y + s], radius=8,
                           outline=c, width=6)
    draw.line([x + s * 0.28, y + s * 0.72, x + s * 0.46, y + s * 0.88],
              fill=c, width=7)
    draw.line([x + s * 0.46, y + s * 0.88, x + s * 0.76, y + s * 0.56],
              fill=c, width=7)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- subtle background: faint diagonal band ----
d.polygon([(0, 0), (1024, 0), (1024, 60), (0, 180)], fill=(13, 19, 36))

# ---- masthead ----
d.text((28, 22), "WORLD NEWS", font=font(BOLD, 82), fill=WHITE)
d.rectangle([28, 118, 240, 126], fill=RED)
d.text((28, 138), "SUNDAY  ·  29 NOVEMBER 2026", font=font(BOLD, 30), fill=YELLOW)
d.text((640, 138), "THE DAY IN ONE IMAGE", font=font(BOLD, 24), fill=FAINT)

# ---- hero: Spain votes ----
hx0, hy0, hx1, hy1 = 28, 176, 996, 436
d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=18, fill=CARD)
d.rectangle([hx0, hy0 + 18, hx0 + 10, hy1 - 18], fill=RED)
d.text((56, 196), "TOP STORY  ·  ELECTIONS", font=font(BOLD, 22), fill=RED)
d.text((56, 228), "SPAIN VOTES AS FAR", font=font(BOLD, 58), fill=WHITE)
d.text((56, 290), "RIGHT NEARS POWER", font=font(BOLD, 58), fill=WHITE)
d.text((56, 362), "Conservatives and Vox seek a majority", font=font(REG, 25), fill=MUTE)
d.text((56, 394), "to end Sanchez's eight years in office.", font=font(REG, 25), fill=MUTE)
# right: ballot icon + huge number
icon_ballot(d, 700, 196, 96, RED)
d.text((700, 300), "45%", font=font(BOLD, 88), fill=RED)
d.text((706, 398), "VOTED BY 2 PM", font=font(BOLD, 24), fill=MUTE)

# ---- cards grid ----
cards = [
    # (tag, colour, headline, detail, icon)
    ("CONFLICT", RED, "PAKISTAN TROOPS TO SAUDI ARABIA",
     "Deployed as Houthi attacks continue", "warn"),
    ("CONFLICT", ORANGE, "TWO TANKERS HIT MINES IN HORMUZ",
     "Both catch fire; one carried 2m barrels", "ship"),
    ("DIPLOMACY", YELLOW, "KYIV OFFERS FRONT-LINE CEASEFIRE",
     "Zelenskyy calls it a 'very big compromise'", "check"),
    ("DISASTER", BLUE, "EL NIÑO FLOODS KILL 34",
     "Heavy rain floods Peru and Ecuador", "wave"),
    ("HEALTH", GREEN, "UGANDA'S FIRST mRNA EBOLA TRIAL",
     "Africa's first trial, with Moderna", "plus"),
    ("DISASTER", RED, "AFGHAN SCHOOL BLAST",
     "Blast kills 10 students; 110 wounded", "warn"),
    ("JUSTICE", PURPLE, "DUTERTE'S ICC TRIAL BEGINS",
     "Ex-president, 81, faces Hague trial", "globe"),
]
gx, gy = 28, 452
cw, ch, gap = 232, 268, 14
icons = {"flame": icon_flame, "ship": icon_ship, "orbit": icon_orbit,
         "warn": icon_warn, "chip": icon_chip, "globe": icon_globe,
         "check": icon_check, "wave": icon_wave, "plus": icon_plus,
         "ballot": icon_ballot}

for i, (tag, col, head, detail, ic) in enumerate(cards):
    cx = gx + (i % 4) * (cw + gap)
    cy = gy + (i // 4) * (ch + 12)
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=14, fill=CARD2)
    d.rectangle([cx + 16, cy, cx + cw - 16, cy + 6], fill=col)
    if ic == "star":
        star(d, cx + 44, cy + 52, 26, col)
    else:
        icons[ic](d, cx + 18, cy + 24, 52, col)
    ty = cy + 92
    d.text((cx + 16, ty), tag, font=font(BOLD, 17), fill=col)
    lines = wrap(d, head, font(BOLD, 26), cw - 32)
    y = draw_lines(d, lines[:3], cx + 16, ty + 26, font(BOLD, 26), WHITE, 31)
    dlines = wrap(d, detail, font(REG, 18), cw - 32)
    draw_lines(d, dlines[:2], cx + 16, y + 8, font(REG, 18), MUTE, 23)

# ---- numbers panel (4th slot, row 2) ----
nx = gx + 3 * (cw + gap)
ny = gy + ch + 12
d.rounded_rectangle([nx, ny, nx + cw, ny + ch], radius=14, fill=(24, 20, 8))
d.rectangle([nx + 16, ny, nx + cw - 16, ny + 6], fill=YELLOW)
d.text((nx + 16, ny + 22), "THE DAY IN", font=font(BOLD, 26), fill=WHITE)
d.text((nx + 16, ny + 52), "NUMBERS", font=font(BOLD, 26), fill=YELLOW)
stats = [("45%", "SPAIN TURNOUT BY 2 PM", RED),
         ("1,246", "DRONES DOWNED", ORANGE),
         ("1,444", "GOLD FOUND IN CHINA", YELLOW),
         ("34", "DEAD IN ECUADOR", BLUE)]
sy = ny + 96
for num, lab, col in stats:
    d.text((nx + 16, sy), num, font=font(BOLD, 26), fill=col)
    lab_lines = wrap(d, lab, font(BOLD, 13), cw - 124)
    draw_lines(d, lab_lines[:2], nx + 108, sy + 3, font(BOLD, 13), MUTE, 16)
    sy += 38

img.save("entry.png", optimize=True)
print("saved entry.png")
