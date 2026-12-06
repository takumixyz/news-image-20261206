# render.py — v7: "The World in One Day — Sunday 6 December 2026".
# One-page infographic in the winners' formula: masthead + counts, numbers
# strip, 3 large + 12 small pictured stories (flat vector drawings in code),
# every pictured panel with a corner data chip, world map with numbered
# pins, ALSO ON list, DATE CHECK box, confidence legend. No photos, no 3D
# renders. Deterministic: no network, no random, no timestamps.
# Run: python3 render_v7.py  ->  entry_v7.png (1024x1024).
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

from v7_data import (LEADS, SMALLS, ALSO, NUMBERS, TIMELINE, DATE_CHECK,
                     LEGEND, PINS)

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
NAVY = (15, 42, 74)
NAVY2 = (23, 58, 99)
CREAM = (247, 242, 231)
PAPER = (251, 248, 241)
INK = (26, 26, 26)
MUTED = (90, 90, 90)
RED = (179, 32, 44)
RED_DK = (140, 20, 30)
GOLD = (212, 160, 40)
LINE = (200, 192, 175)
SKY = (214, 228, 240)

FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = f"{FD}/DejaVuSerif-Bold.ttf"
SANS = f"{FD}/DejaVuSans.ttf"
SANS_B = f"{FD}/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(d, text, f, max_w, max_lines, where):
    """Wrap text, asserting it fits in max_lines; returns lines."""
    lines = wrap(d, text, f, max_w)
    if len(lines) > max_lines:
        raise AssertionError(
            f"OVERFLOW {where}: {len(lines)} lines > {max_lines}: {text!r}")
    return lines


def text_block(d, x, y, lines, f, fill, leading):
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=f, fill=fill)
    return y + len(lines) * leading


BADGE_FILL = {"OFFICIAL": (27, 94, 32), "CONFIRMED": (21, 101, 140),
              "REPORTED": (120, 90, 0), "CLAIM": (179, 32, 44)}


def badge_w(d, name):
    f = font(SANS_B, 8)
    return int(d.textlength(name, font=f)) + 8


def badge(d, x, y, name):
    """Small confidence badge; returns width used."""
    w = badge_w(d, name)
    d.rounded_rectangle([x, y, x + w, y + 12], radius=2,
                        fill=BADGE_FILL[name])
    f = font(SANS_B, 8)
    d.text((x + 4, y + 2), name, font=f, fill=(255, 255, 255))
    return w


def chip_w(d, text):
    f = font(SANS_B, 10)
    return int(d.textlength(text, font=f)) + 10


def chip(d, x, y, text, fill=RED):
    w = chip_w(d, text)
    f = font(SANS_B, 10)
    d.rounded_rectangle([x, y, x + w, y + 16], radius=2, fill=fill)
    d.text((x + 5, y + 3), text, font=f, fill=(255, 255, 255))
    return w


def chip_small_w(d, text):
    f = font(SANS_B, 8)
    return int(d.textlength(text, font=f)) + 8


def chip_small(d, x, y, text, fill=RED):
    """Small corner data chip for the small pictured panels."""
    w = chip_small_w(d, text)
    f = font(SANS_B, 8)
    d.rounded_rectangle([x, y, x + w, y + 13], radius=2, fill=fill)
    d.text((x + 4, y + 3), text, font=f, fill=(255, 255, 255))
    return w


def num_badge(d, x, y, n, r=9):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED)
    f = font(SANS_B, 10 if n < 10 else 9)
    t = str(n)
    tw = d.textlength(t, font=f)
    d.text((x - tw / 2, y - 6), t, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- pictures
# Flat vector illustrations drawn in code. Each takes (d, x, y, w, h) and
# draws inside that box. Bold, simple, specific to the story.

def pic_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 196, 130))
    d.ellipse([x + w - 34, y + 6, x + w - 8, y + 32], fill=(255, 244, 200))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.42),
               (x + w * 0.7, y + h)], fill=(214, 164, 96))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.8, y + h * 0.30),
               (x + w, y + h)], fill=(201, 148, 84))
    bx, by = x + w * 0.52, y + h * 0.30
    d.line([bx - 16, y + h - 8, bx, by], fill=(60, 40, 26), width=4)
    d.line([bx + 16, y + h - 8, bx, by], fill=(60, 40, 26), width=4)
    d.line([bx - 11, by + 18, bx + 11, by + 18], fill=(60, 40, 26), width=3)
    d.rectangle([bx - 9, by - 8, bx + 9, by + 2], fill=(60, 40, 26))
    d.pieslice([x + w * 0.08, y + h * 0.62, x + w * 0.34, y + h * 0.95],
               180, 360, fill=(164, 110, 58))
    d.rectangle([x + w * 0.62, y + h * 0.72, x + w * 0.90, y + h * 0.86],
                fill=(232, 160, 40))
    d.rectangle([x + w * 0.80, y + h * 0.60, x + w * 0.90, y + h * 0.72],
                fill=(240, 180, 60))
    d.rectangle([x + w * 0.83, y + h * 0.63, x + w * 0.88, y + h * 0.69],
                fill=(180, 220, 240))
    for wx in (0.66, 0.76, 0.86):
        d.ellipse([x + w * wx, y + h * 0.84, x + w * wx + 12,
                   y + h * 0.84 + 12], fill=(40, 40, 40))


def pic_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    d.ellipse([x + w - 30, y + 5, x + w - 10, y + 25], fill=(235, 230, 200))
    towers = [(0.02, 0.42, 0.10), (0.12, 0.30, 0.10), (0.24, 0.48, 0.09),
              (0.35, 0.22, 0.11), (0.48, 0.38, 0.09), (0.59, 0.28, 0.10),
              (0.71, 0.44, 0.09), (0.82, 0.34, 0.10), (0.93, 0.50, 0.07)]
    for fx, fy, fw in towers:
        tx, ty = x + w * fx, y + h * fy
        tw = w * fw
        d.rectangle([tx, ty, tx + tw, y + h * 0.97], fill=(38, 50, 80))
        for wy in range(3):
            for wx in range(2):
                if (int(fx * 100) + wy * 2 + wx) % 3:
                    d.rectangle([tx + 3 + wx * (tw / 2), ty + 5 + wy * 9,
                                 tx + 3 + wx * (tw / 2) + 4,
                                 ty + 5 + wy * 9 + 5], fill=(255, 210, 110))
    tx = x + w * 0.35
    d.polygon([(tx, y + h * 0.22), (tx + w * 0.11, y + h * 0.22),
               (tx + w * 0.13, y + h * 0.10), (tx + w * 0.02, y + h * 0.14)],
              fill=(52, 64, 96))
    for i, r in enumerate((7, 10, 13)):
        d.ellipse([tx + 4 + i * 8, y + h * 0.02 + i * 3,
                   tx + 4 + i * 8 + r, y + h * 0.02 + i * 3 + r],
                  fill=(120, 120, 130))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(10, 14, 28))


def pic_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 28, 32))
    cx, cy = x + w / 2, y + h
    for r, col in ((w * 0.40, (58, 54, 60)), (w * 0.33, (84, 78, 84)),
                   (w * 0.27, (110, 102, 108))):
        d.pieslice([cx - r, cy - r * 0.92, cx + r, cy + r * 0.92],
                   180, 360, fill=col)
    d.pieslice([cx - w * 0.22, cy - w * 0.20, cx + w * 0.22, cy + w * 0.20],
               180, 360, fill=(16, 14, 18))
    d.polygon([(x + w * 0.18, y + h), (x + w * 0.42, y + h * 0.62),
               (x + w * 0.58, y + h * 0.62), (x + w * 0.82, y + h)],
              fill=(52, 50, 56))
    for i in range(4):
        yy = y + h * (0.66 + i * 0.09)
        ww = 2 + i * 2
        d.rectangle([cx - ww / 2, yy, cx + ww / 2, yy + 3], fill=(240, 200, 60))
    bw, bh = w * 0.30, h * 0.30
    bx, by = x + w * 0.34, y + h * 0.60
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=4,
                        fill=(150, 30, 34))
    for i in range(4):
        d.rectangle([bx + 4 + i * (bw - 8) / 4, by + 5,
                     bx + 4 + (i + 1) * (bw - 8) / 4 - 3, by + bh * 0.45],
                    fill=(170, 210, 230))
    d.ellipse([bx + 6, by + bh - 6, bx + 14, by + bh + 2], fill=(20, 20, 20))
    d.ellipse([bx + bw - 14, by + bh - 6, bx + bw - 6, by + bh + 2],
              fill=(20, 20, 20))
    fx = x + w * 0.70
    d.polygon([(fx, y + h * 0.42), (fx + 14, y + h * 0.62),
               (fx + 26, y + h * 0.42), (fx + 34, y + h * 0.66),
               (fx + 16, y + h * 0.86), (fx - 4, y + h * 0.66)],
              fill=(240, 120, 20))
    d.polygon([(fx + 8, y + h * 0.55), (fx + 16, y + h * 0.68),
               (fx + 24, y + h * 0.55), (fx + 20, y + h * 0.78),
               (fx + 10, y + h * 0.78)], fill=(255, 200, 40))
    for i in range(3):
        lx = x + w * (0.15 + i * 0.35)
        d.ellipse([lx, y + 6, lx + 7, y + 11], fill=(255, 240, 180))


def pic_dam(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x, y + h * 0.55), (x + w, y + h * 0.45),
               (x + w, y + h), (x, y + h)], fill=(70, 120, 180))
    d.polygon([(x, y + h * 0.42), (x + w, y + h * 0.34),
               (x + w, y + h * 0.52), (x, y + h * 0.60)],
              fill=(140, 140, 145))
    for i in range(5):
        gx = x + w * (0.08 + i * 0.18)
        d.rectangle([gx, y + h * 0.44, gx + 8, y + h * 0.58],
                    fill=(90, 95, 100))
    d.polygon([(x + w * 0.55, y + h * 0.10), (x + w * 0.62, y + h * 0.22),
               (x + w * 0.58, y + h * 0.30), (x + w * 0.50, y + h * 0.20)],
              fill=(60, 60, 60))
    d.polygon([(x + w * 0.55, y + h * 0.10), (x + w * 0.75, y + h * 0.02),
               (x + w * 0.80, y + h * 0.08), (x + w * 0.62, y + h * 0.22)],
              fill=(90, 90, 90))
    bx, by = x + w * 0.68, y + h * 0.30
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([bx, by, bx + 12 * math.cos(a), by + 12 * math.sin(a)],
               fill=(240, 120, 20), width=3)
    d.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=(255, 190, 60))


def pic_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.62], fill=(150, 190, 225))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(40, 90, 140))
    for i in range(3):
        d.arc([x + w * (0.1 + i * 0.3), y + h * 0.70,
               x + w * (0.3 + i * 0.3), y + h * 0.95],
              180, 360, fill=(220, 240, 250), width=2)
    jx, jy = x + w * 0.30, y + h * 0.30
    d.polygon([(jx, jy), (jx + 62, jy + 6), (jx + 78, jy + 12),
               (jx + 62, jy + 18), (jx, jy + 22)], fill=(70, 76, 84))
    d.polygon([(jx + 30, jy - 12), (jx + 44, jy + 4), (jx + 36, jy + 8)],
              fill=(70, 76, 84))
    d.polygon([(jx + 44, jy + 22), (jx + 58, jy + 30), (jx + 46, jy + 26)],
              fill=(70, 76, 84))
    d.polygon([(jx + 8, jy + 2), (jx + 22, jy + 6), (jx + 8, jy + 10)],
              fill=(150, 200, 230))
    px, py = x + w * 0.78, y + h * 0.18
    d.pieslice([px - 14, py - 12, px + 14, py + 12], 180, 360,
               fill=(240, 90, 40))
    d.line([px - 12, py, px, py + 16], fill=(60, 60, 60), width=1)
    d.line([px + 12, py, px, py + 16], fill=(60, 60, 60), width=1)
    d.rectangle([px - 3, py + 16, px + 3, py + 22], fill=(60, 60, 60))
    # drone boat at bottom-left (v6: kept clear of the data chip, bottom-right)
    d.rectangle([x + w * 0.06, y + h * 0.78, x + w * 0.30, y + h * 0.86],
                fill=(230, 230, 230))
    d.rectangle([x + w * 0.14, y + h * 0.70, x + w * 0.22, y + h * 0.78],
                fill=(200, 60, 40))


def _axes(d, x, y, w, h):
    d.line([x + 14, y + 4, x + 14, y + h - 12], fill=(120, 120, 120), width=1)
    d.line([x + 14, y + h - 12, x + w - 4, y + h - 12],
           fill=(120, 120, 120), width=1)


def pic_chart_btc(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    _axes(d, x, y, w, h)
    pts = [(0.0, 0.18), (0.2, 0.30), (0.4, 0.28), (0.55, 0.45),
           (0.7, 0.62), (0.85, 0.72), (1.0, 0.85)]
    px = [(x + 16 + fx * (w - 24), y + 4 + fy * (h - 22)) for fx, fy in pts]
    d.polygon(px + [(px[-1][0], y + h - 12), (px[0][0], y + h - 12)],
              fill=(240, 200, 200))
    d.line(px, fill=RED, width=3, joint="curve")
    d.ellipse([x + w - 30, y + 4, x + w - 6, y + 28], fill=(240, 160, 40))
    f = font(SANS_B, 13)
    d.text((x + w - 22, y + 8), "B", font=f, fill=(255, 255, 255))
    f2 = font(SANS_B, 11)
    d.text((x + 18, y + h - 26), "\u22127.8%", font=f2, fill=RED)


def pic_chart_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    _axes(d, x, y, w, h)
    bars = [("Wamena", 39, RED), ("Elsewhere", 23, (200, 120, 60))]
    bw = (w - 40) / 2
    for i, (lab, v, col) in enumerate(bars):
        bh = (h - 30) * v / 39
        bx = x + 22 + i * (bw + 6)
        top = y + h - 14 - bh
        d.rectangle([bx, top, bx + bw, y + h - 12], fill=col)
        # value + label above the bar (v6: bottom labels would collide
        # with the corner data chip)
        f = font(SANS_B, 8)
        d.text((bx + 1, top - 11), f"{v} {lab}", font=f, fill=INK)
    f3 = font(SANS_B, 10)
    d.text((x + w - 56, y + 2), "TOTAL 62+", font=f3, fill=RED)


def pic_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 214))
    d.polygon([(x + w * 0.18, y + h * 0.30), (x + w * 0.82, y + h * 0.30),
               (x + w * 0.5, y + h * 0.08)], fill=(90, 80, 66))
    for i in range(4):
        cx = x + w * (0.24 + i * 0.17)
        d.rectangle([cx, y + h * 0.32, cx + 9, y + h * 0.78],
                    fill=(240, 234, 220))
    d.rectangle([x + w * 0.14, y + h * 0.78, x + w * 0.86, y + h * 0.86],
                fill=(90, 80, 66))
    d.line([x + w * 0.62, y + h * 0.52, x + w * 0.88, y + h * 0.30],
           fill=(70, 50, 30), width=3)
    d.rectangle([x + w * 0.80, y + h * 0.24, x + w * 0.94, y + h * 0.36],
                fill=(90, 60, 30))
    f = font(SANS_B, 10)
    d.text((x + 6, y + h - 14), "SINCE 1961", font=f, fill=RED_DK)


def pic_gauge(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    cx, cy = x + w / 2, y + h - 14
    r = min(w, h) * 0.42
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(200, 200, 200),
          width=8)
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 270, fill=(60, 120, 60),
          width=8)
    d.arc([cx - r, cy - r, cx + r, cy + r], 270, 315, fill=(220, 160, 40),
          width=8)
    d.arc([cx - r, cy - r, cx + r, cy + r], 315, 360, fill=RED, width=8)
    ang = math.radians(180 + 150)  # 1.5 on a 0-2 scale
    d.line([cx, cy, cx + (r - 6) * math.cos(ang),
            cy + (r - 6) * math.sin(ang)], fill=INK, width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=INK)
    f = font(SANS_B, 12)
    d.text((cx - 14, cy - 22), "1.5%", font=f, fill=RED)
    f2 = font(SANS, 8)
    d.text((x + 4, cy - 10), "0", font=f2, fill=MUTED)
    d.text((x + w - 12, cy - 10), "2%", font=f2, fill=MUTED)


def pic_chart_jobs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    f = font(SANS_B, 9)
    f2 = font(SANS, 8)
    # horizontal bars: expected +86,000 (full green) vs actual -6,000 (short red)
    # rows start at y+22 so the number badge (top-left) does not cover EXP
    d.text((x + 2, y + 22), "EXP", font=f, fill=(60, 110, 60))
    d.rectangle([x + 30, y + 23, x + w - 46, y + 32], fill=(110, 160, 110))
    d.text((x + w - 44, y + 22), "+86,000", font=f, fill=(60, 110, 60))
    d.text((x + 2, y + 36), "ACT", font=f, fill=RED)
    d.rectangle([x + 30, y + 37, x + 30 + 12, y + 46], fill=RED)
    d.text((x + 46, y + 36), "\u22126,000", font=f, fill=RED)
    # no NOV label: the corner data chip sits bottom-right there


def pic_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    bx, by = x + w * 0.06, y + h * 0.30
    bw, bh = w * 0.34, h * 0.60
    d.rectangle([bx, by, bx + bw, by + bh], fill=(210, 190, 150))
    d.rectangle([bx - 4, by - 8, bx + bw + 4, by], fill=(160, 130, 90))
    d.rectangle([bx + bw * 0.35, by - 8, bx + bw * 0.65, by - 4],
                fill=(60, 60, 60))
    for i, col in enumerate(((40, 90, 160), (220, 60, 60), (60, 140, 80))):
        d.ellipse([bx + bw + 8 + i * 16, by + bh - 16 - i * 4,
                   bx + bw + 20 + i * 16, by + bh - 4 - i * 4], fill=col)
    # names inside the bars; the vote numbers live in the body text below
    # v7: 10:00 GMT count — Barrow 164,694 (49.9%), Darboe 92,204
    bars = [("Barrow", 164694, NAVY2, (255, 255, 255)),
            ("Darboe", 92204, (150, 150, 150), INK)]
    bx2 = x + w * 0.52
    for i, (lab, v, col, tcol) in enumerate(bars):
        yy = y + 4 + i * 15
        bl = (w * 0.40) * v / 164694
        d.rectangle([bx2, yy, bx2 + bl, yy + 11], fill=col)
        f = font(SANS_B, 8)
        d.text((bx2 + 3, yy + 2), lab, font=f, fill=tcol)


def pic_port(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(150, 190, 225))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(40, 90, 140))
    d.rectangle([x + w * 0.08, y + h * 0.62, x + w * 0.92, y + h * 0.72],
                fill=(120, 100, 80))
    for i in range(5):
        px = x + w * (0.14 + i * 0.17)
        d.rectangle([px, y + h * 0.72, px + 5, y + h * 0.86],
                    fill=(100, 82, 64))
    d.polygon([(x + w * 0.55, y + h * 0.52), (x + w * 0.88, y + h * 0.52),
               (x + w * 0.82, y + h * 0.66), (x + w * 0.60, y + h * 0.66)],
              fill=(60, 60, 70))
    d.rectangle([x + w * 0.66, y + h * 0.40, x + w * 0.74, y + h * 0.52],
                fill=(200, 200, 200))
    bx, by = x + w * 0.28, y + h * 0.42
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        d.line([bx, by, bx + 16 * math.cos(a), by + 16 * math.sin(a)],
               fill=(240, 120, 20), width=3)
    d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(255, 190, 60))
    d.ellipse([bx + 10, by - 14, bx + 26, by + 2], fill=(120, 120, 130))


def pic_street(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 200, 170))
    for i, (fx, fh, col) in enumerate(
            ((0.02, 0.55, (150, 140, 120)), (0.30, 0.68, (130, 120, 105)),
             (0.60, 0.50, (150, 140, 120)), (0.82, 0.62, (130, 120, 105)))):
        d.rectangle([x + w * fx, y + h * (1 - fh), x + w * (fx + 0.16),
                     y + h * 0.82], fill=col)
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(90, 88, 92))
    for i in range(4):
        d.rectangle([x + w * (0.06 + i * 0.25), y + h * 0.90,
                     x + w * (0.16 + i * 0.25), y + h * 0.93],
                    fill=(240, 220, 80))
    tx, ty = x + w * 0.62, y + h * 0.60
    for i in range(3):
        d.ellipse([tx + i * 4, ty - i * 9, tx + 18 + i * 4, ty + 8 - i * 9],
                  fill=(30, 30, 30))
    d.polygon([(tx + 4, ty - 26), (tx + 10, ty - 12), (tx + 16, ty - 24),
               (tx + 20, ty - 10), (tx + 10, ty - 2), (tx + 2, ty - 10)],
              fill=(240, 120, 20))
    d.ellipse([tx + 22, ty - 30, tx + 34, ty - 18], fill=(120, 120, 130))
    d.rectangle([x + w * 0.10, y + h * 0.52, x + w * 0.34, y + h * 0.66],
                fill=(255, 255, 255))
    d.line([x + w * 0.22, y + h * 0.66, x + w * 0.22, y + h * 0.84],
           fill=(80, 60, 40), width=3)


def pic_thermo(d, x, y, w, h):
    """Thermometer chart: heat tops 40C (scale 20-45C)."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    tx = x + w * 0.58  # tube centre
    top, bot = y + 6, y + h - 12
    d.rounded_rectangle([tx - 7, top, tx + 7, bot], radius=7,
                        fill=(230, 230, 230), outline=(150, 150, 150))
    # mercury to 40 on a 20-45 scale (80% up)
    mtop = bot - 0.80 * (bot - top)
    d.rounded_rectangle([tx - 4, mtop, tx + 4, bot - 2], radius=4,
                        fill=RED)
    d.ellipse([tx - 12, bot - 10, tx + 12, bot + 12], fill=RED,
              outline=(150, 150, 150))
    f = font(SANS, 8)
    # ticks at 45/40/35/30, but only 45 and 30 labelled: the 8px labels
    # are taller than the 6px tick spacing and would overlap each other
    for temp, frac in ((45, 1.0), (40, 0.80), (35, 0.60), (30, 0.40)):
        yy = bot - frac * (bot - top)
        d.line([tx - 12, yy, tx - 7, yy], fill=INK, width=1)
        if temp in (45, 30):
            d.text((tx - 34, yy - 4), str(temp), font=f, fill=MUTED)
    f2 = font(SANS_B, 12)
    # "40C" starts at x+24 so the number badge (top-left) does not cover it
    d.text((x + 24, y + 4), "40\u00b0C", font=f2, fill=RED)
    f3 = font(SANS, 8)
    d.text((x + 6, y + 22), "HEAT", font=f3, fill=MUTED)
    d.text((x + 6, y + 32), "RECORD", font=f3, fill=MUTED)


def pic_mi6(d, x, y, w, h):
    """Single-bar chart: 600,000 Russian troops killed (MI6 estimate)."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    _axes(d, x, y, w, h)
    # bar shifted right so the "600k" axis label clears the number badge
    bx = x + 58
    bw = 46
    top = y + 16
    d.rectangle([bx, top, bx + bw, y + h - 12], fill=NAVY2)
    f = font(SANS_B, 11)
    d.text((bx - 4, top - 13), "600,000+", font=f, fill=RED)
    f2 = font(SANS, 8)
    # only 600k/300k labelled: the "0" label would sit 10px below "300k"
    # and overlap it at this height
    for lab, frac in (("600k", 1.0), ("300k", 0.5)):
        yy = y + h - 12 - frac * (h - 28)
        d.text((x + 22, yy - 4), lab, font=f2, fill=MUTED)
        d.line([x + 46, yy, x + 51, yy], fill=(150, 150, 150), width=1)
    f3 = font(SANS, 8)
    d.text((bx, y + h - 11), "KILLED", font=f3, fill=MUTED)


def pic_drones(d, x, y, w, h):
    """Night sky over Ukraine: Russian drones and air-defence bursts."""
    d.rectangle([x, y, x + w, y + h], fill=(14, 20, 42))
    for sx, sy in ((0.12, 0.15), (0.35, 0.08), (0.62, 0.18), (0.85, 0.10),
                   (0.22, 0.30), (0.55, 0.32), (0.78, 0.28)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2],
                  fill=(220, 220, 220))

    def drone(dx, dy, s):
        d.ellipse([dx - 3 * s, dy - 2 * s, dx + 3 * s, dy + 2 * s],
                  fill=(180, 180, 190))
        for ox, oy in ((-5, -4), (5, -4), (-5, 4), (5, 4)):
            d.line([dx + ox * s - 3, dy + oy * s, dx + ox * s + 3,
                    dy + oy * s], fill=(140, 140, 150), width=1)

    drone(x + w * 0.25, y + h * 0.35, 1.6)
    drone(x + w * 0.60, y + h * 0.22, 1.4)
    drone(x + w * 0.80, y + h * 0.45, 1.2)
    # air-defence bursts
    for bx, by, r in ((0.42, 0.55, 12), (0.72, 0.62, 9)):
        cx, cy = x + w * bx, y + h * by
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            d.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)],
                   fill=(240, 140, 30), width=2)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 210, 90))
    # rooftops below
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(8, 12, 26))
    for fx, fw, fh in ((0.05, 0.16, 0.14), (0.30, 0.12, 0.10),
                       (0.55, 0.18, 0.16), (0.80, 0.14, 0.12)):
        d.rectangle([x + w * fx, y + h * (0.82 - fh), x + w * (fx + fw),
                     y + h * 0.82], fill=(30, 38, 60))
        d.rectangle([x + w * fx + 3, y + h * (0.82 - fh) + 3,
                     x + w * fx + 7, y + h * (0.82 - fh) + 7],
                    fill=(255, 210, 110))


def pic_search(d, x, y, w, h):
    """Ocean search for MH370: plane silhouette, search ship, sonar arcs."""
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(150, 195, 230))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(28, 80, 130))
    for i in range(3):
        d.arc([x + w * (0.08 + i * 0.3), y + h * 0.62,
               x + w * (0.28 + i * 0.3), y + h * 0.88],
              180, 360, fill=(200, 225, 240), width=2)
    # plane silhouette
    px, py = x + w * 0.55, y + h * 0.20
    d.polygon([(px, py), (px + 66, py + 6), (px + 84, py + 12),
               (px + 66, py + 18), (px, py + 22)], fill=(60, 66, 76))
    d.polygon([(px + 30, py - 12), (px + 46, py + 4), (px + 36, py + 8)],
              fill=(60, 66, 76))
    d.polygon([(px + 46, py + 22), (px + 60, py + 30), (px + 48, py + 26)],
              fill=(60, 66, 76))
    # search ship with sonar arcs
    sx, sy = x + w * 0.30, y + h * 0.62
    d.polygon([(sx - 26, sy), (sx + 26, sy), (sx + 18, sy + 12),
               (sx - 18, sy + 12)], fill=(210, 210, 210))
    d.rectangle([sx - 4, sy - 14, sx + 4, sy], fill=(180, 60, 40))
    d.line([sx - 8, sy - 14, sx + 8, sy - 14], fill=(180, 60, 40), width=2)
    for r in (18, 28, 38):
        d.arc([sx - r, sy + 12 - r, sx + r, sy + 12 + r], 0, 180,
              fill=(140, 200, 240), width=2)
    d.ellipse([sx - 3, sy + 10, sx + 3, sy + 16], fill=(255, 220, 90))


def pic_quake(d, x, y, w, h):
    """Seismograph trace: M5.6 East Java."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    _axes(d, x, y, w, h)
    mid = y + h / 2
    pts = [(0.0, 0.0), (0.08, 0.05), (0.16, -0.04), (0.24, 0.10),
           (0.30, -0.35), (0.36, 0.42), (0.42, -0.30), (0.48, 0.15),
           (0.54, -0.08), (0.62, 0.05), (0.70, -0.03), (0.80, 0.02),
           (0.90, 0.0), (1.0, 0.0)]
    px = [(x + 16 + fx * (w - 24), mid + fy * (h - 22)) for fx, fy in pts]
    d.line(px, fill=RED, width=2, joint="curve")
    f = font(SANS_B, 12)
    d.text((x + w - 52, y + 3), "M5.6", font=f, fill=RED)
    f2 = font(SANS, 8)
    d.text((x + 18, y + h - 24), "06:03 UTC", font=f2, fill=MUTED)


def pic_race(d, x, y, w, h):
    """Formula 2 car on track with chequered flag."""
    d.rectangle([x, y, x + w, y + h], fill=(70, 90, 110))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(90, 90, 95))
    d.rectangle([x, y + h * 0.62, x + w, y + h * 0.66],
                fill=(240, 240, 240))
    for i in range(6):
        d.rectangle([x + i * w / 6, y + h * 0.66, x + (i + 1) * w / 6,
                     y + h * 0.70], fill=(255, 255, 255) if i % 2 == 0
                    else (30, 30, 30))
    cx, cy = x + w * 0.42, y + h * 0.48
    d.polygon([(cx - 30, cy + 4), (cx + 34, cy + 4), (cx + 40, cy + 10),
               (cx - 26, cy + 10)], fill=(200, 30, 40))
    d.polygon([(cx - 8, cy - 8), (cx + 12, cy - 8), (cx + 16, cy + 4),
               (cx - 4, cy + 4)], fill=(180, 20, 30))
    d.ellipse([cx - 24, cy + 8, cx - 10, cy + 20], fill=(20, 20, 20))
    d.ellipse([cx + 22, cy + 8, cx + 36, cy + 20], fill=(20, 20, 20))
    d.ellipse([cx - 21, cy + 11, cx - 13, cy + 17], fill=(180, 180, 180))
    d.ellipse([cx + 25, cy + 11, cx + 33, cy + 17], fill=(180, 180, 180))
    # chequered flag top-right
    fx, fy = x + w - 26, y + 4
    for r in range(2):
        for c in range(3):
            d.rectangle([fx + c * 7, fy + r * 7, fx + (c + 1) * 7,
                         fy + (r + 1) * 7],
                        fill=(20, 20, 20) if (r + c) % 2 == 0
                        else (255, 255, 255))
    d.line([fx, fy + 14, fx, fy + 22], fill=(120, 90, 40), width=2)


def pic_ufc(d, x, y, w, h):
    """Octagon with two fighters."""
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 46))
    cx, cy = x + w / 2, y + h / 2 + 4
    r = min(w, h) * 0.42
    octagon = []
    for i in range(8):
        a = math.radians(22.5 + i * 45)
        octagon.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(octagon, fill=(90, 90, 100), outline=(200, 200, 200))
    d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55],
              outline=(160, 160, 170))

    def fighter(fx, col):
        d.ellipse([fx - 6, cy - 22, fx + 6, cy - 10], fill=col)
        d.rectangle([fx - 5, cy - 10, fx + 5, cy + 6], fill=col)
        d.line([fx - 4, cy + 6, fx - 7, cy + 20], fill=col, width=4)
        d.line([fx + 4, cy + 6, fx + 7, cy + 20], fill=col, width=4)
        d.line([fx - 5, cy - 6, fx - 14, cy + 2], fill=col, width=3)
        d.line([fx + 5, cy - 6, fx + 14, cy + 2], fill=col, width=3)

    fighter(cx - r * 0.35, (200, 60, 50))
    fighter(cx + r * 0.35, (60, 110, 200))


def pic_hockey(d, x, y, w, h):
    """Ice rink, goal net, puck, stick."""
    d.rectangle([x, y, x + w, y + h], fill=(190, 220, 240))
    d.line([x, y + h * 0.55, x + w, y + h * 0.55], fill=(200, 60, 60),
           width=2)
    d.line([x + w * 0.5, y, x + w * 0.5, y + h], fill=(220, 220, 230),
           width=2)
    # goal net right
    gx, gy = x + w * 0.72, y + h * 0.18
    d.rectangle([gx, gy, gx + 26, gy + 22], outline=(40, 40, 40), width=2)
    for i in range(1, 4):
        d.line([gx + i * 6.5, gy, gx + i * 6.5, gy + 22],
               fill=(120, 120, 130), width=1)
        d.line([gx, gy + i * 5.5, gx + 26, gy + i * 5.5],
               fill=(120, 120, 130), width=1)
    # player + stick + puck
    px, py = x + w * 0.30, y + h * 0.62
    d.ellipse([px - 5, py - 22, px + 5, py - 12], fill=(20, 20, 20))
    d.rectangle([px - 4, py - 12, px + 4, py + 4], fill=(200, 30, 40))
    d.line([px - 3, py + 4, px - 6, py + 16], fill=(20, 20, 20), width=3)
    d.line([px + 3, py + 4, px + 6, py + 16], fill=(20, 20, 20), width=3)
    d.line([px + 4, py - 8, px + 22, py + 10], fill=(120, 90, 40), width=2)
    d.ellipse([px + 20, py + 8, px + 28, py + 14], fill=(20, 20, 20))
    f = font(SANS_B, 11)
    d.text((x + 4, y + 3), "931", font=f, fill=RED)


def pic_ball(d, x, y, w, h):
    """Football on green, with group-draw slots."""
    d.rectangle([x, y, x + w, y + h], fill=(60, 140, 70))
    d.line([x, y + h * 0.55, x + w, y + h * 0.55], fill=(255, 255, 255),
           width=2)
    for i in range(4):
        d.ellipse([x + w * (0.08 + i * 0.22), y + h * 0.78,
                   x + w * (0.20 + i * 0.22), y + h * 0.90],
                  outline=(255, 255, 255))
    cx, cy = x + w * 0.55, y + h * 0.32
    r = min(w, h) * 0.30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=(40, 40, 40))
    d.polygon([(cx, cy - 8), (cx + 8, cy - 2), (cx + 5, cy + 8),
               (cx - 5, cy + 8), (cx - 8, cy - 2)], fill=(30, 30, 30))
    for ang in (90, 210, 330):
        a = math.radians(ang)
        d.line([cx, cy, cx + r * 0.85 * math.cos(a),
                cy + r * 0.85 * math.sin(a)], fill=(30, 30, 30), width=1)
    f = font(SANS_B, 11)
    d.text((x + 4, y + 3), "54", font=f, fill=(255, 255, 255))


def pic_golf(d, x, y, w, h):
    """Green, flagstick, ball at the hole."""
    d.rectangle([x, y, x + w, y + h], fill=(70, 150, 80))
    d.ellipse([x + w * 0.55, y + h * 0.55, x + w * 0.95, y + h * 0.85],
              fill=(90, 175, 95))
    d.ellipse([x + w * 0.05, y + h * 0.70, x + w * 0.45, y + h * 0.95],
              fill=(90, 175, 95))
    fx, fy = x + w * 0.72, y + h * 0.18
    d.line([fx, fy, fx, fy + 26], fill=(240, 240, 240), width=2)
    d.polygon([(fx, fy), (fx + 22, fy + 5), (fx, fy + 10)], fill=RED)
    d.ellipse([fx - 7, fy + 26, fx + 7, fy + 32], fill=(30, 30, 30))
    d.ellipse([fx - 16, fy + 30, fx - 9, fy + 36], fill=(255, 255, 255),
              outline=(120, 120, 120))
    # sand trap
    d.ellipse([x + w * 0.10, y + h * 0.30, x + w * 0.38, y + h * 0.48],
              fill=(235, 220, 170))


def pic_shark(d, x, y, w, h):
    """Wave, shark fin, surfboard."""
    d.rectangle([x, y, x + w, y + h * 0.45], fill=(150, 195, 230))
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(28, 90, 150))
    d.polygon([(x, y + h * 0.62), (x + w * 0.35, y + h * 0.38),
               (x + w * 0.7, y + h * 0.62), (x + w, y + h * 0.50),
               (x + w, y + h), (x, y + h)], fill=(40, 110, 170))
    d.polygon([(x + w * 0.55, y + h * 0.52), (x + w * 0.62, y + h * 0.28),
               (x + w * 0.70, y + h * 0.52)], fill=(70, 80, 90))
    d.ellipse([x + w * 0.10, y + h * 0.68, x + w * 0.42, y + h * 0.76],
              fill=(240, 120, 40))
    d.line([x + w * 0.10, y + h * 0.72, x + w * 0.42, y + h * 0.72],
           fill=(200, 90, 20), width=1)


def pic_clock(d, x, y, w, h):
    """Clock face at 9pm; overnight trading 9pm-4am."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    cx, cy = x + w * 0.38, y + h / 2 + 2
    r = min(w, h) * 0.38
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 245, 245),
              outline=NAVY, width=2)
    for i in range(12):
        a = math.radians(i * 30)
        d.line([cx + (r - 4) * math.sin(a), cy - (r - 4) * math.cos(a),
                cx + r * math.sin(a), cy - r * math.cos(a)],
               fill=INK, width=1)
    d.line([cx, cy, cx - r * 0.55, cy], fill=INK, width=3)
    d.line([cx, cy, cx, cy - r * 0.75], fill=INK, width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
    f = font(SANS_B, 10)
    d.text((x + w * 0.68, y + 6), "9PM", font=f, fill=NAVY)
    d.text((x + w * 0.68, y + 20), "\u2013", font=f, fill=NAVY)
    d.text((x + w * 0.68, y + 32), "4AM", font=f, fill=NAVY)


def pic_thermo46(d, x, y, w, h):
    """Thermometer chart: South Australia hit 46C (scale 20-50C)."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    tx = x + w * 0.58  # tube centre
    top, bot = y + 6, y + h - 12
    d.rounded_rectangle([tx - 7, top, tx + 7, bot], radius=7,
                        fill=(230, 230, 230), outline=(150, 150, 150))
    # mercury to 46 on a 20-50 scale (86.7% up)
    mtop = bot - 0.867 * (bot - top)
    d.rounded_rectangle([tx - 4, mtop, tx + 4, bot - 2], radius=4,
                        fill=RED)
    d.ellipse([tx - 12, bot - 10, tx + 12, bot + 12], fill=RED,
              outline=(150, 150, 150))
    f = font(SANS, 8)
    for temp, frac in ((50, 1.0), (40, 0.667), (30, 0.333)):
        yy = bot - frac * (bot - top)
        d.line([tx - 12, yy, tx - 7, yy], fill=INK, width=1)
        if temp in (50, 30):
            d.text((tx - 34, yy - 4), str(temp), font=f, fill=MUTED)
    f2 = font(SANS_B, 12)
    d.text((x + 24, y + 4), "46\u00b0C", font=f2, fill=RED)
    f3 = font(SANS, 8)
    d.text((x + 6, y + 22), "HEAT", font=f3, fill=MUTED)
    d.text((x + 6, y + 32), "46\u00b0C", font=f3, fill=MUTED)


def pic_btc(d, x, y, w, h):
    """Bitcoin chart: $43,728 on Sunday, down 26.6% in a week."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    _axes(d, x, y, w, h)
    pts = [(0.0, 0.18), (0.2, 0.30), (0.4, 0.28), (0.55, 0.45),
           (0.7, 0.62), (0.85, 0.72), (1.0, 0.85)]
    px = [(x + 16 + fx * (w - 24), y + 4 + fy * (h - 22)) for fx, fy in pts]
    d.polygon(px + [(px[-1][0], y + h - 12), (px[0][0], y + h - 12)],
              fill=(240, 200, 200))
    d.line(px, fill=RED, width=3, joint="curve")
    d.ellipse([x + w - 30, y + 4, x + w - 6, y + 28], fill=(240, 160, 40))
    f = font(SANS_B, 13)
    d.text((x + w - 22, y + 8), "B", font=f, fill=(255, 255, 255))
    f2 = font(SANS_B, 11)
    d.text((x + 18, y + h - 26), "\u221226.6%", font=f2, fill=RED)


PICS = {"mine": pic_mine, "gaza": pic_gaza, "tunnel": pic_tunnel,
        "dam": pic_dam, "jet": pic_jet, "chart_btc": pic_chart_btc,
        "chart_papua": pic_chart_papua, "court": pic_court,
        "gauge": pic_gauge, "chart_jobs": pic_chart_jobs,
        "ballot": pic_ballot, "port": pic_port, "street": pic_street,
        "thermo": pic_thermo, "chart_mi6": pic_mi6,
        "drones": pic_drones, "search": pic_search, "quake": pic_quake,
        "race": pic_race, "ufc": pic_ufc, "hockey": pic_hockey,
        "ball": pic_ball, "golf": pic_golf, "shark": pic_shark,
        "clock": pic_clock, "thermo46": pic_thermo46, "btc": pic_btc}

# ---------------------------------------------------------------- world map
# Simplified continent outlines (lon, lat). Stylised but recognisable:
# the winners' maps are the same kind of flat outline.

NA = [(-168, 66), (-161, 58), (-153, 58), (-143, 60), (-135, 57),
      (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29),
      (-109, 23), (-105, 20), (-97, 16), (-92, 15), (-87, 13), (-83, 9),
      (-79, 9), (-80, 13), (-84, 16), (-87, 21), (-91, 19), (-96, 19),
      (-97, 26), (-94, 29), (-90, 29), (-84, 30), (-81, 25), (-80, 32),
      (-76, 35), (-75, 39), (-71, 41), (-68, 44), (-65, 44), (-60, 46),
      (-55, 47), (-56, 50), (-60, 55), (-64, 58), (-68, 58), (-72, 62),
      (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-105, 68), (-115, 69),
      (-125, 70), (-135, 69), (-145, 70), (-155, 71), (-162, 70),
      (-168, 66)]
GL = [(-55, 60), (-48, 60), (-43, 60), (-40, 64), (-32, 68), (-25, 70),
      (-20, 74), (-22, 76), (-30, 78), (-40, 80), (-52, 80), (-58, 76),
      (-60, 70), (-58, 64), (-55, 60)]
SA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-78, -11), (-74, -16),
      (-70, -19), (-70, -24), (-70, -30), (-72, -37), (-73, -44),
      (-74, -50), (-70, -54), (-66, -55), (-68, -50), (-65, -45),
      (-62, -40), (-58, -35), (-53, -33), (-48, -28), (-41, -23),
      (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0),
      (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-77, 8),
      (-79, 9)]
AF = [(-17, 15), (-16, 21), (-15, 27), (-10, 31), (-6, 34), (-1, 35),
      (5, 37), (10, 37), (11, 34), (15, 32), (20, 32), (25, 31),
      (30, 31), (32, 31), (34, 28), (35, 24), (37, 20), (39, 15),
      (41, 11), (44, 11), (48, 11), (51, 11), (46, 5), (41, 0),
      (40, -5), (39, -10), (36, -17), (33, -25), (28, -33), (20, -35),
      (17, -32), (15, -27), (13, -18), (12, -10), (13, -5), (9, 4),
      (4, 6), (-2, 5), (-8, 5), (-13, 8), (-16, 12), (-17, 15)]
EA = [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (2, 51), (4, 53),
      (8, 55), (8, 57), (11, 59), (6, 58), (5, 60), (5, 62), (9, 64),
      (13, 66), (18, 69), (25, 71), (30, 70), (34, 68), (38, 68),
      (44, 68), (50, 69), (56, 69), (62, 69), (68, 70), (74, 72),
      (80, 73), (86, 74), (93, 75), (100, 76), (105, 77), (110, 74),
      (115, 73), (122, 72), (128, 72), (135, 72), (142, 72), (150, 70),
      (157, 69), (162, 67), (170, 67), (178, 65), (178, 62), (173, 62),
      (170, 60), (162, 58), (158, 52), (156, 51), (150, 59), (143, 55),
      (141, 50), (140, 45), (135, 43), (130, 42), (127, 40), (126, 38),
      (122, 38), (121, 34), (120, 30), (122, 26), (120, 23), (118, 21),
      (112, 22), (108, 18), (106, 10), (105, 8), (103, 7), (100, 6),
      (98, 8), (97, 13), (94, 16), (92, 21), (91, 22), (88, 22),
      (86, 20), (84, 18), (80, 15), (80, 10), (77, 8), (76, 10),
      (74, 14), (72, 20), (70, 22), (67, 24), (63, 25), (61, 25),
      (57, 25), (52, 26), (50, 29), (48, 30), (44, 30), (40, 31),
      (36, 36), (33, 36), (30, 36), (27, 37), (23, 36), (22, 38),
      (19, 40), (15, 40), (12, 42), (8, 44), (3, 43), (0, 39),
      (-2, 37), (-6, 36), (-9, 37), (-9, 43), (-10, 36)]
ARABIA = [(34, 29), (36, 27), (39, 24), (41, 21), (43, 17), (45, 14),
          (48, 14), (51, 15), (55, 17), (58, 20), (59, 23), (57, 25),
          (54, 26), (51, 26), (50, 29), (48, 30), (44, 29), (40, 28),
          (36, 29), (34, 29)]
AU = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
      (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
      (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
      (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
      (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
      (113, -22)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
      (1, 51), (-3, 50), (-5, 50)]
JP = [(130, 31), (132, 33), (134, 34), (137, 35), (139, 35), (140, 38),
      (141, 41), (142, 44), (144, 44), (141, 40), (140, 37), (138, 35),
      (136, 33), (133, 34), (131, 32), (130, 31)]
IDN = [(95, 5), (98, 3), (100, 0), (102, -3), (105, -6), (107, -7),
       (110, -7), (114, -8), (118, -9), (120, -10), (123, -10),
       (125, -9), (127, -8), (130, -4), (132, -2), (134, -2), (136, -3),
       (138, -6), (141, -8), (138, -8), (136, -4), (134, 0), (132, 0),
       (130, 1), (128, 2), (126, 2), (124, 1), (122, 0), (120, 1),
       (118, 0), (116, 0), (114, -1), (112, -3), (110, -4), (108, -5),
       (106, -6), (104, -5), (102, -4), (100, -1), (98, 2), (95, 5)]
NZ = [(167, -45), (170, -43), (174, -41), (176, -38), (178, -37),
      (175, -40), (172, -43), (168, -46), (167, -45)]
CONTINENTS = [NA, GL, SA, AF, EA, ARABIA, AU, UK, JP, IDN, NZ]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 234, 240))
    lat_top, lat_bot = 78, -56

    def proj(lon, lat):
        px = x + (lon + 180) / 360 * w
        py = y + (lat_top - lat) / (lat_top - lat_bot) * h
        return (px, py)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=(216, 210, 194), outline=(150, 142, 126))
    # pins, with leader lines where a display offset is used
    for n, (lon, lat, dx, dy) in sorted(PINS.items()):
        px, py = proj(lon, lat)
        qx, qy = px + dx, py + dy
        if dx or dy:
            d.line([px, py, qx, qy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        f = font(SANS_B, 9)
        t = str(n)
        tw = d.textlength(t, font=f)
        d.text((qx - tw / 2, qy - 5), t, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- layout
# Vertical budget (1024): masthead 0-122, numbers 122-170, leads 170-440,
# small grid 440-680, map+timeline 680-826, ALSO ON 826-946,
# DATE CHECK + legend 946-1012, footer 1012-1024.

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)
    M = 10
    CW = W - 2 * M  # 1004 content width

    # ---- Masthead ----
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.text((W / 2, 6), "THE WORLD IN ONE DAY", font=font(SERIF_B, 26),
           fill=CREAM, anchor="ma")
    d.text((W / 2, 36), "SUNDAY 6 DECEMBER 2026", font=font(SERIF_B, 40),
           fill=(255, 255, 255), anchor="ma")
    d.rectangle([0, 84, W, 106], fill=RED)
    ticker = ("GAZA CHIEF CLAIMED  \u00b7  127 DRONES DOWNED  \u00b7  "
              "MH370 SEARCH RESUMES  \u00b7  BITCOIN $43,728  \u00b7  "
              "SA HEAT 46\u00b0C")
    d.text((W / 2, 89), ticker, font=font(SANS_B, 13), fill=(255, 255, 255),
           anchor="ma")
    d.text((W / 2, 110),
           "31 stories \u00b7 8 regions \u00b7 15 pictured \u00b7 "
           "all dated 6 Dec \u00b7 times UTC",
           font=font(SANS_B, 11), fill=INK, anchor="ma")

    # ---- Numbers strip ----
    y0, y1 = 122, 170
    d.rectangle([M, y0, W - M, y1], fill=(255, 255, 255), outline=LINE)
    cell = CW / 6
    for i, (num, lab, story_n) in enumerate(NUMBERS):
        cx = M + cell * i
        if i:
            d.line([cx, y0 + 6, cx, y1 - 6], fill=LINE, width=1)
        d.text((cx + cell / 2, y0 + 4), num, font=font(SANS_B, 24),
               fill=NAVY, anchor="ma")
        d.text((cx + cell / 2, y0 + 32), lab, font=font(SANS_B, 8),
               fill=MUTED, anchor="ma")
        d.text((cx + cell - 16, y0 + 32), f"#{story_n}",
               font=font(SANS_B, 8), fill=RED, anchor="ra")

    # ---- 3 large leads ----
    ly0, ly1 = 170, 440
    lw = (CW - 16) / 3
    for i, s in enumerate(LEADS):
        x0 = M + i * (lw + 8)
        x1 = x0 + lw
        d.rectangle([x0, ly0, x1, ly1], fill=(255, 255, 255), outline=INK,
                    width=2)
        ph = 118
        PICS[s["pic"]](d, x0 + 2, ly0 + 2, lw - 4, ph)
        num_badge(d, x0 + 14, ly0 + 16, s["n"], r=11)
        chip(d, x1 - 8 - chip_w(d, s["chip"]), ly0 + ph - 22, s["chip"])
        tx = x0 + 8
        ty = ly0 + ph + 6
        d.text((tx, ty), s["kicker"], font=font(SANS_B, 10), fill=RED)
        ty += 14
        hl = fit_text(d, s["headline"], font(SERIF_B, 20), lw - 16, 2,
                      f"lead {s['n']} headline")
        ty = text_block(d, tx, ty, hl, font(SERIF_B, 20), INK, 22)
        ty += 2
        bl = fit_text(d, s["body"], font(SANS, 11), lw - 16, 3,
                      f"lead {s['n']} body")
        ty = text_block(d, tx, ty, bl, font(SANS, 11), INK, 13)
        ty += 3
        wl = fit_text(d, "WHY IT MATTERS: " + s["why"], font(SANS_B, 9),
                      lw - 16, 2, f"lead {s['n']} why")
        ty = text_block(d, tx, ty, wl, font(SANS_B, 9), RED_DK, 11)
        # source line + badge at card bottom
        sy = ly1 - 16
        d.text((tx, sy), s["src"], font=font(SANS, 8), fill=MUTED)
        badge(d, x1 - 8 - badge_w(d, s["badge"]), sy - 1, s["badge"])
        assert ty <= sy - 2, f"lead {s['n']} text runs into source line"

    # ---- 12 small pictured stories, 2 rows x 6 ----
    sy0, sy1 = 440, 680
    sw = (CW - 5 * 6) / 6
    sh = (sy1 - sy0 - 6) / 2
    for i, s in enumerate(SMALLS):
        r, c = divmod(i, 6)
        x0 = M + c * (sw + 6)
        y0 = sy0 + r * (sh + 6)
        x1, y1 = x0 + sw, y0 + sh
        d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=LINE,
                    width=1)
        ph = 48
        PICS[s["pic"]](d, x0 + 1, y0 + 1, sw - 2, ph)
        num_badge(d, x0 + 11, y0 + 12, s["n"], r=8)
        chip_small(d, x1 - 2 - chip_small_w(d, s["chip"]),
                   y0 + ph - 14, s["chip"])
        tx = x0 + 5
        ty = y0 + ph + 2
        d.text((tx, ty), s["kicker"], font=font(SANS_B, 7), fill=RED)
        ty += 8
        hl = fit_text(d, s["headline"], font(SANS_B, 11), sw - 10, 2,
                      f"small {s['n']} headline")
        ty = text_block(d, tx, ty, hl, font(SANS_B, 11), INK, 12)
        bl = fit_text(d, s["body"], font(SANS, 9), sw - 10, 2,
                      f"small {s['n']} body")
        ty = text_block(d, tx, ty, bl, font(SANS, 9), (60, 60, 60), 10)
        sy = y1 - 13
        d.text((tx, sy), s["src"], font=font(SANS, 7), fill=MUTED)
        badge(d, x1 - 5 - badge_w(d, s["badge"]), sy - 1, s["badge"])
        assert ty <= sy - 1, f"small {s['n']} text runs into source line"

    # ---- Map + UTC timeline ----
    my0, my1 = 680, 826
    mx0, mx1 = M, 470
    d.rectangle([mx0, my0, mx1, my1], fill=(255, 255, 255), outline=LINE,
                width=1)
    d.text((mx0 + 8, my0 + 4), "WHERE IT HAPPENED \u2014 15 PICTURED STORIES",
           font=font(SANS_B, 11), fill=NAVY)
    draw_map(d, mx0 + 8, my0 + 22, mx1 - mx0 - 16, my1 - my0 - 30)
    tx0, tx1 = 478, W - M
    d.rectangle([tx0, my0, tx1, my1], fill=NAVY, outline=LINE, width=1)
    d.text((tx0 + 10, my0 + 4), "THE DAY IN UTC", font=font(SANS_B, 11),
           fill=GOLD)
    # timeline in 2 columns x 4 rows (7 time points)
    ty = my0 + 22
    for i, (t, ev) in enumerate(TIMELINE):
        col, row = divmod(i, 4)
        ex = tx0 + 10 + col * 268
        ey = ty + row * 14
        d.text((ex, ey), t, font=font(SANS_B, 11), fill=GOLD)
        ev_lines = fit_text(d, ev, font(SANS, 11), 268 - 52, 1,
                            f"timeline {t}")
        d.text((ex + 48, ey), ev_lines[0], font=font(SANS, 11),
               fill=(255, 255, 255))
    ty += 4 * 14 + 6
    d.line([tx0 + 10, ty, tx1 - 10, ty], fill=(120, 140, 170), width=1)
    ty += 8
    d.text((tx0 + 10, ty), "STORIES BY REGION", font=font(SANS_B, 10),
           fill=GOLD)
    ty += 14
    regions = fit_text(
        d, "MIDDLE EAST 6 \u00b7 EUROPE 4 \u00b7 E. ASIA 6 \u00b7 "
        "AFRICA 1 \u00b7 OCEANIA 4 \u00b7 N. AMERICA 8 \u00b7 "
        "S. ASIA 1 \u00b7 GLOBAL 1 = 31",
        font(SANS, 10), tx1 - tx0 - 20, 2, "regions")
    ty = text_block(d, tx0 + 10, ty, regions, font(SANS, 10),
                    (255, 255, 255), 12)
    ty += 4
    foot = fit_text(d, "Pictured stories are numbered 1\u201315; the same "
                    "numbers mark the map.", font(SANS, 10), tx1 - tx0 - 20,
                  1, "map footnote")
    text_block(d, tx0 + 10, ty, foot, font(SANS, 10), (220, 228, 240), 12)

    # ---- ALSO ON list ----
    ay0, ay1 = 826, 946
    d.text((M, ay0 + 2), "ALSO ON SUNDAY 6 DECEMBER \u2014 16\u201331",
           font=font(SANS_B, 12), fill=NAVY)
    d.line([M, ay0 + 18, W - M, ay0 + 18], fill=RED, width=2)
    col_w = CW / 3
    for i, (n, text, src) in enumerate(ALSO):
        # 6 rows per column: 16 items balance as 6/6/4 across the width
        col, row = divmod(i, 6)
        x = M + col * col_w
        y = ay0 + 22 + row * 11
        line = f"{n}  {text} [{src}]"
        w = d.textlength(line, font=font(SANS, 9))
        assert w <= col_w - 8, f"ALSO {n} too long: {line!r}"
        d.text((x, y), line, font=font(SANS, 9), fill=INK)

    # ---- DATE CHECK + legend ----
    by0, by1 = 946, 1012
    bx0, bx1 = M, 640
    d.rectangle([bx0, by0, bx1, by1], outline=RED, width=2,
                fill=(255, 240, 240))
    d.text((bx0 + 8, by0 + 3), "DATE CHECK \u2014 NOT 6 DECEMBER, SO LEFT OUT",
           font=font(SANS_B, 10), fill=RED)
    dc = fit_text(d, DATE_CHECK, font(SANS, 9), bx1 - bx0 - 16, 4,
                  "date check")
    text_block(d, bx0 + 8, by0 + 17, dc, font(SANS, 9), INK, 11)
    lx0, lx1 = 648, W - M
    d.rectangle([lx0, by0, lx1, by1], outline=LINE, width=1,
                fill=(255, 255, 255))
    d.text((lx0 + 8, by0 + 3), "HOW SURE", font=font(SANS_B, 10), fill=NAVY)
    ly = by0 + 17
    for name, meaning in LEGEND:
        bw = badge(d, lx0 + 8, ly, name)
        d.text((lx0 + 8 + bw + 6, ly + 1), f"= {meaning}",
               font=font(SANS, 9), fill=INK)
        ly += 12

    # ---- Footer ----
    d.text((W / 2, 1010), "Pictures are drawings, not photos.",
           font=font(SANS_B, 8), fill=MUTED, anchor="ma")

    out = os.path.join(HERE, "entry_v7.png")
    img.save(out)
    size = os.path.getsize(out)
    print(f"saved {out} {img.size} {size} bytes")
    assert size <= 1048576, f"entry over 1 MiB: {size}"
    return out


if __name__ == "__main__":
    main()
