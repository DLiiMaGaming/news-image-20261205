#!/usr/bin/env python3
"""Draw v2: one image summing up world news of Saturday 5 December 2026.

Fresh build for make.fun news-image-20261205. A newspaper front page:
masthead with the date, one lead story (the Gulf), six picture panels
across regions and fields, and a footer strip of further items.
Every fact was checked against reporting dated 5 December 2026.
Only Pillow is used; output is deterministic.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 230)
CARD = (255, 255, 255)
INK = (27, 42, 74)
RED = (179, 38, 30)
TEAL = (14, 110, 106)
GOLD = (185, 127, 16)
GREY = (90, 90, 82)
LINE = (201, 194, 174)
LEAD_BG = (251, 239, 233)
NAVY_STRIP = (27, 42, 74)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, spacing, align="left", max_w=None):
    for line in lines:
        if align == "center":
            lx = x + (max_w - d.textlength(line, font=fnt)) / 2
        else:
            lx = x
        d.text((lx, y), line, font=fnt, fill=fill)
        y += spacing
    return y


def chip(d, box, fill):
    d.rounded_rectangle(box, radius=10, fill=fill, outline=LINE, width=1)


def icon_explosion(d, x, y, s):
    cx, cy, r = x + s / 2, y + s / 2, s * 0.42
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(232, 120, 30))
    pts2 = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r * 0.55 if i % 2 == 0 else r * 0.28
        pts2.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts2, fill=(245, 200, 60))
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(120, 40, 20))


def icon_mountain(d, x, y, s):
    d.polygon([(x + 4, y + s - 8), (x + s * 0.42, y + 8), (x + s * 0.72, y + s - 8)],
              fill=(120, 110, 95))
    d.polygon([(x + s * 0.38, y + s - 8), (x + s * 0.78, y + 18), (x + s - 4, y + s - 8)],
              fill=(90, 82, 70))
    d.polygon([(x + s * 0.36, y + 8), (x + s * 0.42, y + 8), (x + s * 0.30, y + 26)],
              fill=(255, 255, 255))
    d.pieslice([x + s * 0.40, y + s * 0.58, x + s * 0.62, y + s * 0.92],
               180, 360, fill=(40, 35, 28))


def icon_asteroid(d, x, y, s):
    cx, cy, r = x + s / 2, y + s / 2, s * 0.30
    d.ellipse([x + 4, y + 16, x + s - 4, y + s - 16], outline=(150, 140, 160),
              width=2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 148, 140))
    d.ellipse([cx - r * 0.55, cy - r * 0.45, cx - r * 0.15, cy - r * 0.05],
              fill=(110, 108, 100))
    d.ellipse([cx + r * 0.10, cy + r * 0.30, cx + r * 0.50, cy + r * 0.65],
              fill=(110, 108, 100))
    d.ellipse([cx + r * 0.35, cy - r * 0.60, cx + r * 0.65, cy - r * 0.30],
              fill=(125, 123, 115))


def icon_ballot(d, x, y, s):
    d.ellipse([x + s * 0.38, y + 2, x + s * 0.62, y + s * 0.26], fill=RED)
    d.rectangle([x + 8, y + s * 0.34, x + s - 8, y + s - 6], fill=(43, 94, 167))
    d.rectangle([x + s * 0.28, y + s * 0.34, x + s * 0.72, y + s * 0.44],
                fill=(20, 50, 90))
    d.line([(x + s * 0.30, y + s * 0.72), (x + s * 0.45, y + s * 0.86),
            (x + s * 0.74, y + s * 0.56)], fill=(255, 255, 255), width=5)


def icon_gavel(d, x, y, s):
    # unrotated gavel: head on top, handle below, sound block at base
    d.rounded_rectangle([x + 8, y + 10, x + s - 8, y + 32], radius=6,
                        fill=(122, 74, 30))
    d.rectangle([x + s / 2 - 5, y + 32, x + s / 2 + 5, y + s - 18],
                fill=(150, 105, 55))
    d.rounded_rectangle([x + 12, y + s - 18, x + s - 12, y + s - 8], radius=4,
                        fill=(90, 55, 22))


def icon_chart(d, x, y, s):
    d.line([(x + 10, y + 10), (x + 10, y + s - 12), (x + s - 8, y + s - 12)],
           fill=GREY, width=3)
    pts = [(x + 14, y + 18), (x + 28, y + 30), (x + 42, y + 26),
           (x + 56, y + 44), (x + 70, y + 58)]
    d.line(pts, fill=RED, width=4, joint="curve")
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
    d.polygon([(x + 70, y + 58), (x + 58, y + 56), (x + 68, y + 70)],
              fill=RED)


def icon_tanker(d, x, y, w, h):
    # smoke
    for cx, cy, r in [(x + w * 0.72, y + 8, 10), (x + w * 0.78, y + 2, 8),
                      (x + w * 0.84, y + 10, 9)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 195, 185))
    # containers
    d.rectangle([x + 8, y + 34, x + 52, y + 58], fill=RED)
    d.rectangle([x + 56, y + 34, x + 100, y + 58], fill=TEAL)
    d.rectangle([x + 104, y + 34, x + 138, y + 58], fill=GOLD)
    # bridge tower
    d.rectangle([x + w - 46, y + 14, x + w - 14, y + 58], fill=INK)
    d.rectangle([x + w - 42, y + 20, x + w - 18, y + 28], fill=(180, 210, 230))
    # hull
    d.polygon([(x, y + 58), (x + w, y + 58), (x + w - 16, y + 84), (x + 16, y + 84)],
              fill=(30, 45, 70))
    # waves
    for i, wy in enumerate([y + 96, y + 108]):
        d.line([(x + i * 12, wy), (x + w - i * 12, wy)], fill=(70, 130, 170),
               width=3)


PANELS = [
    dict(tag="EUROPE · UKRAINE", accent=(43, 94, 167), icon=icon_explosion,
         head="12 KILLED AS RUSSIA STRIKES UKRAINE",
         body="123 drones, 25 missiles overnight; Kyiv and Kaniv dam hit."),
    dict(tag="ASIA · PAKISTAN", accent=(46, 125, 50), icon=icon_mountain,
         head="MINE SIEGE ENDS: 8 HOSTAGES DEAD",
         body="Gunmen killed at Reko Diq; 1,000 staff evacuated."),
    dict(tag="SCIENCE · SPACE", accent=(91, 58, 142), icon=icon_asteroid,
         head="CHINA SAMPLES ASTEROID KAMO'OALEWA",
         body="Tianwen-2's first sample; smallest body ever sampled. Home 2027."),
    dict(tag="AFRICA", accent=(194, 87, 11), icon=icon_ballot,
         head="GAMBIA VOTES WITH MARBLES",
         body="First woman candidate runs. Gunmen kill 50+ in Nigeria villages."),
    dict(tag="AMERICAS · U.S.", accent=RED, icon=icon_gavel,
         head="FORT HOOD SHOOTER EXECUTED",
         body="Firing squad — first U.S. military execution in 60+ years."),
    dict(tag="MARKETS · TECH", accent=TEAL, icon=icon_chart,
         head="NVIDIA MISSES FILING; BITCOIN DOWN 13.8%",
         body="Bitcoin $41,399. U.S. sheds 6,000 jobs; jobless rate 4.0%."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer double border
    d.rectangle([10, 10, 1013, 1013], outline=INK, width=3)
    d.rectangle([17, 17, 1006, 1006], outline=INK, width=1)

    # ---- masthead ----
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(58)
    d.text(((W - d.textlength(title, font=tf)) / 2, 30), title, font=tf, fill=INK)
    date = "SATURDAY · 5 DECEMBER 2026"
    df = SANS_B(34)
    d.text(((W - d.textlength(date, font=df)) / 2, 100), date, font=df, fill=RED)
    d.line([(26, 146), (998, 146)], fill=INK, width=3)
    d.line([(26, 151), (998, 151)], fill=INK, width=1)

    # ---- lead story: the Gulf ----
    lx, ly, lw, lh = 26, 162, 972, 174
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=LEAD_BG, outline=LINE, width=1)
    d.rectangle([lx, ly, lx + 8, ly + lh], fill=RED)
    kf = SANS_B(18)
    d.text((lx + 24, ly + 12), "LEAD — THE GULF", font=kf, fill=RED)
    hf = SANS_B(36)
    head_lines = wrap(d, "SAUDI STRIKES HOUTHIS; TANKER HIT, U.S. JET DOWN",
                      hf, 700)
    y = draw_lines(d, head_lines, lx + 24, ly + 38, hf, INK, 42)
    bf = SANS(22)
    body = ("Tanker struck off Fujairah; F-16 crashes near Hormuz, pilot rescued. "
            "Iran says five tankers hit — a claim not yet verified.")
    body_lines = wrap(d, body, bf, 700)
    draw_lines(d, body_lines, lx + 24, y + 6, bf, (60, 60, 55), 28)
    icon_tanker(d, lx + 748, ly + 34, 200, 120)

    # ---- six panels ----
    px0, py0 = 26, 352
    pw, ph, gap = 314, 276, 14
    for i, p in enumerate(PANELS):
        x = px0 + (i % 3) * (pw + gap)
        y = py0 + (i // 3) * (ph + 12)
        d.rectangle([x, y, x + pw, y + ph], fill=CARD, outline=LINE, width=2)
        d.rectangle([x, y, x + pw, y + 6], fill=p["accent"])
        tagf = SANS_B(16)
        d.text((x + 14, y + 16), p["tag"], font=tagf, fill=p["accent"])
        chip(d, [x + pw - 92, y + 12, x + pw - 14, y + 90], (242, 240, 235))
        p["icon"](d, x + pw - 92, y + 12, 78)
        hlines = wrap(d, p["head"], SANS_B(26), pw - 28)
        hy = draw_lines(d, hlines, x + 14, y + 100, SANS_B(26), INK, 31)
        blines = wrap(d, p["body"], SANS(21), pw - 28)
        draw_lines(d, blines, x + 14, hy + 6, SANS(21), (70, 70, 65), 26)

    # ---- footer strip ----
    fx, fy, fw, fh = 26, 928, 972, 72
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=NAVY_STRIP)
    f1 = "ALSO: Ebola cases pass 12,500 · Truck fire kills 26 in China · 23 migrants die off Tunisia"
    f2 = "Hadjar takes first F1 pole · Marchand breaks 400m medley record · Trump pardons Billie Holiday"
    for size in range(19, 12, -1):
        ff = SANS(size)
        if (d.textlength(f1, font=ff) <= fw - 24
                and d.textlength(f2, font=ff) <= fw - 24):
            break
    d.text(((W - d.textlength(f1, font=ff)) / 2, fy + 12), f1, font=ff,
           fill=(235, 235, 225))
    d.text(((W - d.textlength(f2, font=ff)) / 2, fy + 38), f2, font=ff,
           fill=(235, 235, 225))

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
