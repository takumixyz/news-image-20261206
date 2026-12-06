#!/usr/bin/env python3
"""Render v4 of the news-image entry, 1024x1024, legible at ~300px.

v4 = v2/v3 layout and copy, unchanged, but the three art panels are new
Blender Cycles renders built through the Blender MCP (mcp-for-blender
2.5.0, live Blender under Xvfb, socket 127.0.0.1:9876), iterated with
viewport looks and two fix passes:
  - hero:   hero_v4_graded.png   (Reko Diq mine at dusk: displaced dune
            terrain, cylinder headframe, haul truck, lit windows, low sun)
  - gaza:   gaza_v4_strip.png    (Gaza City skyline at night, lit windows;
            centre band of gaza_v4_graded.png, 952x256 -> 952x128)
  - tunnel: tunnel_v4_strip.png  (Jikeng Tunnel interior: bus with
            taillights + rear window, fire glow beside it, exit light;
            lower band of tunnel_v4_graded.png, 952x256 -> 952x128)
Blender scenes: hero_v4.blend, gaza_v4.blend, tunnel_v4.blend (built via
~/workspace/tools/blender-mcp/mcp_build_v4.py, mcp_fix_v4.py,
mcp_fix_tunnel2.py). PhotoCraft grade: levels + brightness/contrast +
vibrance adjustment layer + flatten + unsharp mask (unsharp failed on
the hero with "not enough working memory", so the hero grade is levels
+ brightness/contrast + vibrance only).

Copy, dates and numbers are the verified Dec 6 facts from the research
report (~/workspace/research_notes/dec-6-2026-world-news-20261206-0937/
report.md) and are identical to v2. Layout budget (1024 high):
header 24-168, hero 180-480, middle 492-788, also-today 800-932,
footer 944-1000. Every text block is measured and asserted to fit.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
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


def paste_art(img, path, box):
    """Paste a Blender render into box (x0, y0, x1, y1), exact aspect fit."""
    x0, y0, x1, y1 = box
    art = Image.open(os.path.join(HERE, path)).convert("RGB")
    bw, bh = x1 - x0, y1 - y0
    assert abs(art.width / art.height - bw / bh) < 0.01, (
        f"{path} aspect {art.width / art.height:.3f} != box {bw / bh:.3f}")
    img.paste(art.resize((bw, bh), Image.LANCZOS), (x0, y0))


# middle strips: centre/lower 128px bands of the 952x256 panel renders
Image.open(os.path.join(HERE, "gaza_v4_graded.png")).crop(
    (0, 64, 952, 192)).save(os.path.join(HERE, "gaza_v4_strip.png"))
Image.open(os.path.join(HERE, "tunnel_v4_graded.png")).crop(
    (0, 96, 952, 224)).save(os.path.join(HERE, "tunnel_v4_strip.png"))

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
paste_art(img, "hero_v4_graded.png", (584, 180, 1000, 480))
# caption on a dark backing so it stays readable over the render
cap = "Reko Diq, Balochistan"
cap_w = d.textlength(cap, font=font(SANS, 24))
d.rectangle([584, 436, 584 + cap_w + 24, 436 + 34], fill=(30, 30, 30))
d.text((584 + 12, 438), cap, font=font(SANS, 24), fill=(255, 255, 255))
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
def panel(x0, x1, kicker, headline_lines, body, art_path, caption):
    d.rectangle([x0, 492, x1, 788], outline=INK, width=3, fill=(255, 255, 255))
    paste_art(img, art_path, (x0, 492, x1, 556))
    cap_w = d.textlength(caption, font=font(SANS, 22))
    d.rectangle([x0, 494, x0 + cap_w + 32, 494 + 30], fill=(30, 30, 30))
    d.text((x0 + 16, 496), caption, font=font(SANS, 22), fill=(255, 255, 255))
    y = 492 + 68
    d.text((x0 + 16, y), kicker, font=font(SANS_B, 24), fill=RED)
    y += 32
    y = text_block(d, x0 + 16, y, headline_lines, font(SERIF_B, 40), leading=44)
    y += 6
    lines = wrap(d, body, font(SANS, 26), x1 - x0 - 32)
    print(kicker, "body lines:", lines)
    y = text_block(d, x0 + 16, y, lines, font(SANS, 26), leading=32)
    check_fit(kicker, y, 788)


panel(24, 500, "GAZA", ["Israel says", "Hamas chief killed"],
      "Six killed, eight wounded, Shifa Hospital said. "
      "Hamas has not confirmed the death.",
      "gaza_v4_strip.png", "Gaza City")
panel(524, 1000, "CHINA", ["Tunnel fire", "kills 26"],
      "A truck fire trapped 58 vehicles. All 26 who died "
      "were on the bus behind the truck.",
      "tunnel_v4_strip.png", "Jikeng Tunnel")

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

img.save(os.path.join(HERE, "entry.png"))
print("saved entry.png", img.size, os.path.getsize(
    os.path.join(HERE, "entry.png")), "bytes")
