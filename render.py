"""Draw entry.png: a one-page newspaper front page summing up
Sunday 6 December 2026 world news. Run: python3 render.py
Writes entry.png (1024x1024, PNG) next to this file.
Uses Pillow + DejaVu fonts locally; the entry program (main.ts)
only copies entry.png and needs no library at all."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (166, 30, 30)
NAVY = (22, 50, 79)
TEAL = (15, 76, 92)
GOLD = (192, 138, 43)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, fill=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=fill, width=width)


def draw_lead_art(draw, x, y, w, h):
    """Flat dusk scene over the Strait of Hormuz: sky, sun, sea,
    a tanker, a jet and a small rescue boat."""
    # sky: bands of dusk colour, top to bottom
    bands = [(214, 122, 60), (222, 150, 80), (232, 178, 105),
             (240, 200, 130), (235, 190, 120)]
    bh = h // 2 // len(bands)
    for i, col in enumerate(bands):
        draw.rectangle([x, y + i * bh, x + w, y + (i + 1) * bh], fill=col)
    # sun
    cx, cy, r = x + w - 78, y + 52, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 236, 170))
    # sea
    draw.rectangle([x, y + h // 2, x + w, y + h], fill=(16, 58, 84))
    draw.rectangle([x, y + h // 2, x + w, y + h // 2 + 4], fill=(214, 122, 60))
    # tanker silhouette on the sea
    tx, ty = x + 36, y + h // 2 + 58
    draw.rectangle([tx, ty, tx + 210, ty + 34], fill=(12, 30, 44))
    draw.rectangle([tx + 30, ty - 26, tx + 62, ty], fill=(12, 30, 44))
    draw.rectangle([tx + 120, ty - 18, tx + 150, ty], fill=(12, 30, 44))
    draw.polygon([(tx + 210, ty), (tx + 238, ty + 12), (tx + 210, ty + 34)],
                 fill=(12, 30, 44))
    # jet silhouette in the sky, banking down: long fuselage,
    # swept delta wing and tail fin
    jx, jy = x + 60, y + 58
    draw.polygon([(jx, jy + 6), (jx + 118, jy), (jx + 152, jy + 8),
                  (jx + 118, jy + 14), (jx, jy + 12)], fill=(30, 30, 34))
    draw.polygon([(jx + 58, jy + 10), (jx + 96, jy + 12),
                  (jx + 78, jy + 30), (jx + 58, jy + 16)], fill=(30, 30, 34))
    draw.polygon([(jx + 18, jy + 2), (jx + 40, jy + 4),
                  (jx + 28, jy - 12), (jx + 14, jy - 8)], fill=(30, 30, 34))
    # rescue boat with a white wake
    bx, by = x + w - 128, y + h - 52
    draw.polygon([(bx, by), (bx + 84, by), (bx + 68, by + 18), (bx + 14, by + 18)],
                 fill=(255, 255, 255))
    draw.rectangle([bx + 26, by - 14, bx + 40, by], fill=(255, 255, 255))
    draw.line([(bx - 26, by + 9), (bx - 2, by + 9)], fill=(255, 255, 255), width=3)
    draw.line([(bx + 92, by + 9), (bx + 116, by + 9)], fill=(255, 255, 255), width=3)
    # caption
    draw.text((x + 8, y + h - 26),
              "The Strait of Hormuz, 6 December 2026.",
              font=font(SANS, 14), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # Masthead
    f_mast = font(SERIF_B, 58)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 26),
           title, font=f_mast, fill=INK)
    rule(d, 34, 100, W - 68, width=2)
    # Date band
    d.rectangle([34, 110, W - 34, 146], fill=INK)
    f_date = font(SANS_B, 24)
    date = "SUNDAY  •  6 DECEMBER 2026  •  THE DAY'S NEWS IN ONE IMAGE"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 116),
           date, font=f_date, fill=WHITE)

    # Lead story panel
    d.rectangle([34, 160, W - 34, 456], outline=INK, width=2, fill=PANEL)
    d.text((52, 174), "THE GULF  •  LEAD STORY",
           font=font(SANS_B, 20), fill=RED)
    para(d, 52, 202, "F-16 down near Hormuz",
         font(SERIF_B, 44), 500, leading=50)
    para(d, 52, 302,
         "US probes friendly fire; pilot rescued by drone boat.",
         font(SANS_B, 22), 500, fill=NAVY, leading=28)
    para(d, 52, 362,
         "A US F-16 went down near the Strait of Hormuz. The pilot "
         "ejected and was rescued. US officials are investigating "
         "whether friendly fire brought it down.",
         font(SANS, 18), 500, leading=23)
    draw_lead_art(d, 584, 172, 400, 268)

    # Four stories, 2 x 2 grid
    stories = [
        ("PAKISTAN", "8 killed in mine attack",
         "Gunmen attacked the Reko Diq copper mine in Balochistan. "
         "Eight hostages were killed, including Australian and "
         "South African nationals."),
        ("GAZA", "Hamas military chief killed",
         "Israel says it has killed Hamas's military chief in Gaza, "
         "as fighting and pressure on the territory continue."),
        ("UKRAINE", "Strikes kill 12; dam targeted",
         "Russian attacks killed 12 across Ukraine and targeted the "
         "Kaniv dam. Kyiv was hit and a German embassy building damaged."),
        ("CHINA", "Tunnel fire kills 26",
         "A truck fire in the Jikeng tunnel in Fujian trapped a bus "
         "and other vehicles. Twenty-six people died."),
    ]
    gx, gy, cw, ch = 34, 468, 468, 140
    for i, (kick, head, body) in enumerate(stories):
        x = gx + (i % 2) * (cw + 20)
        y = gy + (i // 2) * (ch + 14)
        d.rectangle([x, y, x + cw, y + ch], outline=INK, width=1, fill=PANEL)
        d.text((x + 14, y + 10), kick, font=font(SANS_B, 17), fill=RED)
        para(d, x + 14, y + 34, head, font(SERIF_B, 25), cw - 28, leading=29)
        para(d, x + 14, y + 68, body, font(SANS, 17), cw - 28, leading=22)

    # Markets band
    d.rectangle([34, 776, W - 34, 884], fill=NAVY)
    d.text((52, 788), "MARKETS", font=font(SANS_B, 18), fill=GOLD)
    para(d, 52, 812, "Nvidia delays filing; Bitcoin below $42,000",
         font(SERIF_B, 26), 640, fill=WHITE, leading=30)
    para(d, 52, 844,
         "Nvidia delayed its quarterly filing, citing internal-control "
         "lapses. Bitcoin fell below $42,000, a first in three years.",
         font(SANS, 16), 640, fill=(220, 228, 238), leading=20)
    # small falling chart
    cx0, cy0 = 730, 800
    pts = [(cx0 + i * 34, cy0 + 8 + i * 9 + (6 if i % 2 else 0))
           for i in range(8)]
    d.line(pts, fill=GOLD, width=3)
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=GOLD)
    d.text((cx0, cy0 + 62), "BITCOIN  ▼", font=font(SANS_B, 16), fill=GOLD)

    # Also today strip
    d.text((34, 900), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
    rule(d, 34, 926, W - 68, width=1)
    briefs = [
        "Bank of Japan set to raise its rate to 1.5% next week, Kyodo reports.",
        "Australia's under-16 social-media ban takes effect, hitting 1.5m accounts.",
        "Gambia votes as President Barrow seeks a third term in office.",
    ]
    bx = 34
    for b in briefs:
        para(d, bx, 936, b, font(SANS, 16), 300, fill=GREY, leading=20)
        bx += 316
    d.text((34, 992),
           "Reports: Reuters, AP, AFP, BBC, WSJ, CNN  •  Sunday 6 December 2026",
           font=font(SANS, 14), fill=GREY)
    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
