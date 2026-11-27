#!/usr/bin/env python3
"""Render the Friday 27 November 2026 morning front page (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W = H = 1024
PAPER = (250, 246, 236)
INK = (24, 32, 48)
NAVY = (18, 38, 74)
RED = (178, 34, 52)
TEAL = (14, 116, 110)
GOLD = (184, 134, 11)
GREY = (90, 98, 110)
LIGHT = (236, 230, 214)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(draw, xy, text, fnt, fill, max_w, leading=4):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((36, 14), "FRIDAY 27 NOVEMBER 2026", font=font(SERIF_B, 40), fill=WHITE)
d.text((36, 62), "The Day So Far  •  Morning Edition verified to 03:45 UTC  •  22 stories", font=font(SANS, 19), fill=(210, 220, 240))
d.text((36, 88), "Asia-Pacific morning is fact. Europe and the US day is still ahead — due items show no result.", font=font(SANS, 15), fill=(170, 185, 215))

# Number strip
nums = [("65 / 130", "NZ coalition"), ("2.9%", "Tokyo core CPI"), ("+16%", "China profits"), ("131-4", "NZ at tea"), ("$96.14", "Brent Fri"), ("103.8", "Dollar index")]
x = 36
for big, small in nums:
    d.rounded_rectangle([x, 132, x+148, 196], radius=10, fill=WHITE, outline=(200, 192, 170), width=2)
    d.text((x+12, 140), big, font=font(SANS_B, 26), fill=NAVY)
    d.text((x+12, 170), small, font=font(SANS, 14), fill=GREY)
    x += 160

# Hero left: NZ parliament
d.rounded_rectangle([36, 212, 512, 500], radius=14, fill=WHITE, outline=(200, 192, 170), width=2)
d.text((56, 226), "NEW ZEALAND — ONE SEAT SHORT", font=font(SANS_B, 20), fill=RED)
y = text_block(d, (56, 254), "Final count leaves Luxon needing Opportunity", font(SERIF_B, 30), INK, 436, 2)
y = text_block(d, (56, y+2), "Coalition 65 of 130. National 40, ACT 13, NZ First 12. Labour 36. Opportunity 7 — leader Qiulae Wong said Friday she will negotiate with National.", font(SANS, 18), INK, 436, 3)
# seats bar: 130 seats, majority 66
bx, by, bw = 56, y+14, 436
d.rectangle([bx, by, bx+bw, by+30], fill=LIGHT)
d.rectangle([bx, by, bx+int(bw*65/130), by+30], fill=NAVY)
mx = bx+int(bw*66/130)
d.line([mx, by-8, mx, by+38], fill=RED, width=4)
d.text((bx, by+40), "Coalition 65", font=font(SANS_B, 16), fill=NAVY)
d.text((mx+8, by+40), "Majority 66", font=font(SANS_B, 16), fill=RED)
d.text((56, by+66), "484,865 special votes reversed a 2-seat prelim. lead.", font=font(SANS, 15), fill=GREY)

# Hero right top: Tokyo CPI
d.rounded_rectangle([528, 212, 988, 366], radius=14, fill=WHITE, outline=(200, 192, 170), width=2)
d.text((548, 224), "TOKYO — INFLATION AT 16-MONTH HIGH", font=font(SANS_B, 19), fill=TEAL)
y = text_block(d, (548, 248), "Core CPI 2.9% in November", font(SERIF_B, 27), INK, 420, 2)
y = text_block(d, (548, y+2), "Above BOJ 2% target a 3rd month. Underlying 2.5%. Power +9.5%, gas near +14%, rice near -34%.", font(SANS, 16), INK, 420, 3)

# Hero right bottom: cricket
d.rounded_rectangle([528, 378, 988, 500], radius=14, fill=(24, 60, 44), outline=(24, 60, 44), width=2)
d.text((548, 390), "CHRISTCHURCH TEST — DAY 1, TEA", font=font(SANS_B, 19), fill=(180, 230, 200))
d.text((548, 414), "New Zealand 131-4", font=font(SERIF_B, 32), fill=WHITE)
y = text_block(d, (548, 452), "Latham 59. Deep 2 wickets. Debutant Brar took Conway (31).", font(SANS, 16), WHITE, 420, 3)

# Markets band
d.rounded_rectangle([36, 514, 988, 714], radius=14, fill=NAVY, outline=NAVY, width=2)
d.text((56, 526), "FRIDAY MARKETS — ASIA STEADIES AFTER A BRUISING MONTH", font=font(SANS_B, 20), fill=WHITE)
rows = [
    ("Nikkei +0.7%  •  Kospi +2%  •  MSCI Asia ex-Japan +0.5%", "China blue chips -0.2% after lowest since Jun 2025"),
    ("ASX 200 +0.4% to 8,796  •  WiseTech +20% to A$56.30", "WiseTech reaffirms $1.48–1.54bn revenue target"),
    ("China industrial profits +16% Jan–Oct", "Dollar 103.8, +1.8% in Nov  •  Brent $96.14, +3.9% this week"),
    ("US futures in Asia: S&P +0.8%, Nasdaq +1%", "GIFT Nifty 25,962 pre-open — India eyes 5th weekly gain"),
]
y = 556
for left, right in rows:
    d.text((56, y), left, font=font(SANS_B, 17), fill=WHITE)
    d.text((56, y+20), right, font=font(SANS, 14), fill=(190, 205, 230))
    y += 39

# Due today timeline (hollow = no result yet)
d.rounded_rectangle([36, 726, 640, 884], radius=14, fill=WHITE, outline=(200, 192, 170), width=2)
d.text((56, 738), "STILL DUE TODAY — NO RESULT CLAIMED", font=font(SANS_B, 19), fill=RED)
due = [
    "07:45 GMT  France flash CPI  •  08:00 GMT  Spain flash CPI",
    "13:30 GMT  F1 Qatar Practice 1  •  17:00 GMT  Practice 2",
    "14:30 GMT  US Black Friday half session (closes 18:00 GMT)",
    "19:30 GMT  Werder v Gladbach  •  20:00 GMT  Forest v Chelsea",
    "Chess: rest day today. Game 4 Sat — Gukesh White, 1.5–1.5",
]
y = 766
for line in due:
    d.ellipse([56, y+3, 69, y+16], outline=RED, width=3)
    d.text((79, y), line, font=font(SANS, 15), fill=INK)
    y += 23

# Date check
d.rounded_rectangle([656, 726, 988, 884], radius=14, fill=(255, 243, 224), outline=(210, 170, 110), width=2)
d.text((676, 738), "DATE CHECK — HELD OUT", font=font(SANS_B, 18), fill=(120, 70, 0))
checks = [
    "Thu 26 Nov: Kuwait strike,",
    "Zelensky warning, UK migration,",
    "Delhi rescue, EU talks,",
    "Chess Game 3 draw, BOK hike.",
    "Nov 24: Argentina recession data.",
    "Morning digests repackage Thu —",
    "not counted as Friday news.",
]
y = 764
for line in checks:
    d.text((676, y), line, font=font(SANS, 15), fill=INK)
    y += 17

# Footer
d.rectangle([0, 896, W, H], fill=NAVY)
d.text((36, 908), "Solid = happened Friday morning. Hollow = scheduled later Friday.", font=font(SANS, 16), fill=WHITE)
d.text((36, 932), "Nothing tonight has a score yet. Sources in repo NOTES.md.", font=font(SANS, 15), fill=(190, 205, 230))
d.text((36, 960), "22 counted stories  •  Asia-Pacific 16  •  Europe due 3  •  Americas due 1  •  Global markets 2", font=font(SANS_B, 16), fill=(255, 220, 130))

out = Path(__file__).resolve().parent / "poster.png"
img.save(out, format="PNG", optimize=True)
print(out, out.stat().st_size)
