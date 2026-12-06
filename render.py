#!/usr/bin/env python3
"""Render v2 of the news-image entry, 1024x1024, legible at ~300px.

Design rules from the judge criteria (competition.yaml, in order):
1. Names the day, big, and leads with the day's most consequential story.
2. Breadth: Pakistan, Gaza, China, plus Ukraine / Hormuz / markets below.
3. Reads at 300px: only 3 main stories, headlines 40-68px, body 25-30px,
   every story has a picture, nothing in tiny columns. Every text block
   is measured and asserted to fit inside its panel.
4. Faithful, hype-free, hedged where unconfirmed (see research report
   ~/workspace/research_notes/dec-6-2026-world-news-20261206-0937/report.md):
   - Reko Diq: 8 killed (1 Australian, 2 South Africans, 5 Pakistanis).
   - Gaza: "Israel says" + "Hamas has not confirmed".
   - Tunnel: 26 dead, all on the bus behind the truck.
   - F-16: cause under inquiry, NOT stated as friendly fire.
   - Australia ban and Gambia win are NOT in v2: the ban took effect
     10 Dec 2025, and Barrow had not been declared winner.
Layout budget (1024 high): header 24-168, hero 180-480,
middle 492-788, also-today 800-932, footer 944-1000.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
INK = (20, 20, 20)
RED = (160, 30, 30)
NAVY = (20, 50, 74)
GOLD = (212, 160, 60)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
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


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.18)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def check_fit(name, y_end, limit):
    print(f"{name}: ends {y_end}, limit {limit}")
    assert y_end <= limit, f"{name} overflows: {y_end} > {limit}"


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)

# ---- Masthead ----
d.text((W // 2, 30), "THE WORLD IN ONE DAY", font=font(SERIF_B, 62),
       fill=INK, anchor="ma")
d.rectangle([24, 116, W - 24, 168], fill=INK)
d.text((W // 2, 124), "SUNDAY  •  6 DECEMBER 2026", font=font(SANS_B, 38),
       fill=(255, 255, 255), anchor="ma")

# ---- Hero: Reko Diq mine attack (ranked #1 in research) ----
d.rectangle([24, 180, W - 24, 480], outline=INK, width=3, fill=(255, 255, 255))
ix0, iy0, ix1, iy1 = 584, 180, 1000, 480
d.rectangle([ix0, iy0, ix1, iy1], fill=(232, 178, 110))
d.rectangle([ix0, iy0 + 150, ix1, iy1], fill=(120, 84, 48))
d.polygon([(ix0, 330), (ix0 + 140, 210), (ix0 + 260, 330)], fill=(96, 62, 34))
d.polygon([(ix0 + 200, 330), (ix0 + 340, 240), (ix1, 330)], fill=(74, 48, 28))
d.rectangle([ix0 + 90, 250, ix0 + 150, 330], outline=INK, width=5)
d.line([(ix0 + 90, 330), (ix0 + 150, 250)], fill=INK, width=5)
d.line([(ix0 + 90, 250), (ix0 + 150, 330)], fill=INK, width=5)
d.rectangle([ix0 + 105, 225, ix0 + 135, 250], fill=INK)
d.rectangle([ix0 + 230, 300, ix0 + 330, 330], fill=INK)
d.text((ix0 + 12, iy1 - 42), "Reko Diq, Balochistan", font=font(SANS, 24),
       fill=(255, 255, 255))
x = 48
d.text((x, 192), "PAKISTAN  •  LEAD STORY", font=font(SANS_B, 26), fill=RED)
y = text_block(d, x, 222, ["Mine attack kills 8", "in Pakistan"],
               font(SERIF_B, 62), leading=68)
y += 8
hero_body = ("One Australian, two South Africans and five Pakistanis "
             "were killed. Barrick shut the mine.")
hero_lines = wrap(d, hero_body, font(SANS, 30), 512)
print("hero body lines:", hero_lines)
y = text_block(d, x, y, hero_lines, font(SANS, 30), leading=37)
check_fit("hero", y, 480)

# ---- Middle row: Gaza (left) and China tunnel (right) ----
def panel(x0, x1, kicker, headline_lines, body, art):
    d.rectangle([x0, 492, x1, 788], outline=INK, width=3, fill=(255, 255, 255))
    art(x0, x1)
    y = 492 + 68
    d.text((x0 + 16, y), kicker, font=font(SANS_B, 24), fill=RED)
    y += 32
    y = text_block(d, x0 + 16, y, headline_lines, font(SERIF_B, 40), leading=44)
    y += 6
    lines = wrap(d, body, font(SANS, 26), x1 - x0 - 32)
    print(kicker, "body lines:", lines)
    y = text_block(d, x0 + 16, y, lines, font(SANS, 26), leading=32)
    check_fit(kicker, y, 788)


def art_gaza(x0, x1):
    d.rectangle([x0, 492, x1, 556], fill=(52, 68, 92))
    d.text((x0 + 16, 496), "Gaza City", font=font(SANS, 22), fill=(255, 255, 255))
    for tx, th in [(x0 + 20, 26), (x0 + 70, 34), (x0 + 130, 28), (x0 + 190, 38),
                   (x0 + 250, 24), (x0 + 310, 32), (x0 + 370, 28)]:
        d.rectangle([tx, 556 - th, tx + 42, 556], fill=(18, 24, 36))


def art_tunnel(x0, x1):
    d.rectangle([x0, 492, x1, 556], fill=(30, 30, 30))
    d.text((x0 + 16, 496), "Jikeng Tunnel", font=font(SANS, 22),
           fill=(255, 255, 255))
    d.pieslice([x0 + 150, 512, x1 - 150, 620], 180, 360, fill=(60, 60, 60))
    d.pieslice([x0 + 190, 520, x1 - 190, 610], 180, 360, fill=(214, 120, 40))


panel(24, 500, "GAZA", ["Israel says", "Hamas chief killed"],
      "Six killed, eight wounded, Shifa Hospital said. "
      "Hamas has not confirmed the death.", art_gaza)
panel(524, 1000, "CHINA", ["Tunnel fire", "kills 26"],
      "A truck fire trapped 58 vehicles. All 26 who died "
      "were on the bus behind the truck.", art_tunnel)

# ---- Also today: three one-line items, large type ----
d.rectangle([24, 800, W - 24, 932], outline=INK, width=3, fill=NAVY)
d.text((48, 810), "ALSO TODAY", font=font(SANS_B, 26), fill=GOLD)
items = [
    ("UKRAINE — ", "Russian strikes kill at least 12; dam targeted."),
    ("HORMUZ — ", "US F-16 down; pilot rescued, cause under inquiry."),
    ("MARKETS — ", "Bitcoin below $42,000; Nvidia delays its filing."),
]
y = 842
for lead, rest in items:
    d.text((48, y), lead, font=font(SANS_B, 27), fill=GOLD)
    w = d.textlength(lead, font=font(SANS_B, 27))
    d.text((48 + w, y), rest, font=font(SANS, 27), fill=(255, 255, 255))
    y += 30
check_fit("also-today", y, 932)

# ---- Footer ----
d.text((48, 950), "Reports: Reuters, AP, AFP, BBC, Al Jazeera, Dawn",
       font=font(SANS, 22), fill=(80, 80, 80))
d.text((976, 950), "6 Dec 2026", font=font(SANS, 22), fill=(80, 80, 80),
       anchor="ra")

img.save("entry_v2.png")
import os
print("saved entry_v2.png", img.size, os.path.getsize("entry_v2.png"), "bytes")
