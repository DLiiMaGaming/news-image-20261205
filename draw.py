#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up Saturday 5 December 2026.

All six stories happened, or were first reported, on 5 December 2026:
  1. Tianwen-2 samples asteroid Kamo'oalewa (CNSA / SpaceNews, 03:59 UTC)
  2. Gambia votes with marbles; Barrow seeks a third term (AP)
  3. Fort Hood: Nidal Hasan executed by firing squad (AP)
  4. Gulf escalation: Saudi-led strikes on the Houthis, tanker hit off
     Fujairah, US F-16 pilot rescued off Oman (Reuters)
  5. Russian strikes on Ukraine kill four, Zelenskyy says (Reuters)
  6. Ireland beat Poland 2-0, reach the 2027 Women's World Cup (Irish Times)

Run: python3 draw.py  -> writes entry.png (1024x1024, PNG)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (26, 26, 26)
MUTED = (90, 84, 72)
RED = (176, 42, 30)
RULE = (26, 26, 26)
PANEL = (255, 253, 247)
GREEN = (31, 110, 70)
BLUE = (30, 80, 140)
ORANGE = (198, 96, 20)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def spaced(draw, cx, y, text, fnt, fill, tracking=4):
    """Draw text centred on cx with letter tracking."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def kicker(draw, x, y, text, color):
    f = font(SANS_B, 20)
    draw.text((x, y), text, font=f, fill=color)


def headline(draw, x, y, text, size, width, fill=INK):
    f = font(SANS_B, size)
    lines = wrap(draw, text, f, width)
    for i, line in enumerate(lines):
        draw.text((x, y + i * (size + 6)), line, font=f, fill=fill)
    return y + len(lines) * (size + 6)


def caption(draw, x, y, text, size, width, fill=MUTED):
    f = font(SANS, size)
    lines = wrap(draw, text, f, width)
    for i, line in enumerate(lines):
        draw.text((x, y + i * (size + 7)), line, font=f, fill=fill)
    return y + len(lines) * (size + 7)


def panel_box(draw, x, y, w, h, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=PANEL, outline=(200, 192, 172), width=2)
    draw.rectangle([x, y, x + 8, y + h], fill=accent)


# ---------------- icons (flat, drawn with PIL primitives) ----------------

def icon_asteroid(draw, cx, cy, s):
    # Grey irregular asteroid with craters, small probe at upper right.
    pts = [(cx - 0.52 * s, cy - 0.10 * s), (cx - 0.30 * s, cy - 0.42 * s),
           (cx + 0.05 * s, cy - 0.50 * s), (cx + 0.38 * s, cy - 0.34 * s),
           (cx + 0.52 * s, cy - 0.02 * s), (cx + 0.34 * s, cy + 0.32 * s),
           (cx + 0.02 * s, cy + 0.48 * s), (cx - 0.34 * s, cy + 0.36 * s)]
    draw.polygon(pts, fill=(148, 142, 128), outline=(90, 84, 72))
    for ox, oy, r in [(-0.18, -0.12, 0.11), (0.16, 0.10, 0.14), (-0.02, 0.22, 0.08)]:
        draw.ellipse([cx + ox * s - r * s, cy + oy * s - r * s,
                      cx + ox * s + r * s, cy + oy * s + r * s],
                     fill=(120, 114, 102))
    # probe: body + solar panel + sampling arm reaching the rock
    px, py = cx + 0.42 * s, cy - 0.40 * s
    draw.rectangle([px - 0.16 * s, py - 0.07 * s, px + 0.16 * s, py + 0.07 * s],
                   fill=(30, 80, 140), outline=INK)
    draw.rectangle([px - 0.34 * s, py - 0.16 * s, px - 0.18 * s, py - 0.02 * s],
                   fill=(70, 130, 190), outline=INK)
    draw.line([px, py + 0.07 * s, cx + 0.18 * s, cy - 0.30 * s],
              fill=INK, width=4)
    draw.ellipse([cx + 0.12 * s, cy - 0.36 * s, cx + 0.24 * s, cy - 0.24 * s],
                 fill=RED)


def icon_marble_drum(draw, cx, cy, s):
    # Voting drum: cylinder with party-colour bands, marble dropping in.
    top = cy - 0.30 * s
    draw.ellipse([cx - 0.34 * s, top - 0.10 * s, cx + 0.34 * s, top + 0.10 * s],
                 fill=(31, 110, 70), outline=INK)
    draw.rectangle([cx - 0.34 * s, top, cx + 0.34 * s, cy + 0.34 * s],
                   fill=(245, 222, 120), outline=INK)
    draw.ellipse([cx - 0.34 * s, cy + 0.24 * s, cx + 0.34 * s, cy + 0.44 * s],
                 fill=(220, 190, 80), outline=INK)
    draw.rectangle([cx - 0.34 * s, cy - 0.12 * s, cx + 0.34 * s, cy + 0.02 * s],
                   fill=(176, 42, 30))
    draw.rectangle([cx - 0.34 * s, cy + 0.10 * s, cx + 0.34 * s, cy + 0.20 * s],
                   fill=(30, 80, 140))
    # marble falling into the pipe
    draw.line([cx, top - 0.52 * s, cx, top - 0.10 * s], fill=INK, width=5)
    draw.ellipse([cx - 0.09 * s, top - 0.62 * s, cx + 0.09 * s, top - 0.44 * s],
                 fill=(255, 255, 255), outline=INK, width=3)
    # bell arc under the drum
    draw.arc([cx - 0.22 * s, cy + 0.30 * s, cx + 0.22 * s, cy + 0.62 * s],
             0, 180, fill=INK, width=4)


def icon_scales(draw, cx, cy, s):
    # Balance scales (justice).
    draw.line([cx, cy - 0.48 * s, cx, cy + 0.42 * s], fill=INK, width=6)
    draw.line([cx - 0.42 * s, cy - 0.28 * s, cx + 0.42 * s, cy - 0.28 * s],
              fill=INK, width=6)
    draw.ellipse([cx - 0.05 * s, cy - 0.56 * s, cx + 0.05 * s, cy - 0.46 * s],
                 fill=RED)
    for side in (-1, 1):
        px = cx + side * 0.42 * s
        draw.line([px, cy - 0.28 * s, px - 0.14 * s, cy + 0.02 * s],
                  fill=INK, width=3)
        draw.line([px, cy - 0.28 * s, px + 0.14 * s, cy + 0.02 * s],
                  fill=INK, width=3)
        draw.arc([px - 0.16 * s, cy - 0.04 * s, px + 0.16 * s, cy + 0.22 * s],
                 0, 180, fill=INK, width=4)
    draw.line([cx - 0.20 * s, cy + 0.42 * s, cx + 0.20 * s, cy + 0.42 * s],
              fill=INK, width=6)


def icon_tanker(draw, cx, cy, s):
    # Tanker with containers and a small flame at the bow.
    draw.polygon([(cx - 0.52 * s, cy + 0.05 * s), (cx + 0.52 * s, cy + 0.05 * s),
                  (cx + 0.38 * s, cy + 0.34 * s), (cx - 0.38 * s, cy + 0.34 * s)],
                 fill=(60, 60, 60), outline=INK)
    for i, col in enumerate([(176, 42, 30), (30, 80, 140), (31, 110, 70)]):
        x0 = cx - 0.40 * s + i * 0.26 * s
        draw.rectangle([x0, cy - 0.22 * s, x0 + 0.22 * s, cy + 0.05 * s],
                       fill=col, outline=INK)
    draw.rectangle([cx + 0.38 * s, cy - 0.30 * s, cx + 0.50 * s, cy + 0.05 * s],
                   fill=(240, 240, 240), outline=INK)
    # flame
    fx, fy = cx - 0.44 * s, cy - 0.28 * s
    draw.polygon([(fx, fy - 0.22 * s), (fx + 0.12 * s, fy + 0.02 * s),
                  (fx + 0.05 * s, fy + 0.10 * s), (fx - 0.05 * s, fy + 0.10 * s),
                  (fx - 0.12 * s, fy + 0.02 * s)],
                 fill=(230, 120, 20), outline=(176, 42, 30))
    # sea lines
    for i, yy in enumerate((0.44, 0.54)):
        draw.line([cx - 0.55 * s, cy + yy * s, cx + 0.55 * s, cy + yy * s],
                  fill=(70, 130, 190), width=4)


def icon_drone(draw, cx, cy, s):
    # Quadcopter drone over a blast star.
    draw.ellipse([cx - 0.14 * s, cy - 0.12 * s, cx + 0.14 * s, cy + 0.12 * s],
                 fill=(60, 60, 60), outline=INK)
    for sx in (-1, 1):
        for sy in (-1, 1):
            ax, ay = cx + sx * 0.34 * s, cy + sy * 0.26 * s
            draw.line([cx, cy, ax, ay], fill=INK, width=4)
            draw.ellipse([ax - 0.10 * s, ay - 0.05 * s, ax + 0.10 * s, ay + 0.05 * s],
                         fill=(120, 120, 120), outline=INK)
    draw.ellipse([cx - 0.05 * s, cy - 0.05 * s, cx + 0.05 * s, cy + 0.05 * s],
                 fill=RED)
    # small blast star below
    bx, by = cx, cy + 0.48 * s
    for ang in range(0, 360, 45):
        import math
        r1, r2 = 0.16 * s, 0.07 * s
        a = math.radians(ang)
        draw.line([bx, by, bx + r1 * math.cos(a), by + r1 * math.sin(a)],
                  fill=(230, 120, 20), width=5)


def icon_ball(draw, cx, cy, s):
    # Soccer ball: white circle, black pentagon, seam lines.
    r = 0.42 * s
    draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                 fill=(255, 255, 255), outline=INK, width=4)
    pr = 0.16 * s
    pent = []
    import math
    for k in range(5):
        a = math.radians(-90 + k * 72)
        pent.append((cx + pr * math.cos(a), cy + pr * math.sin(a)))
    draw.polygon(pent, fill=INK)
    for k in range(5):
        a = math.radians(-90 + k * 72)
        draw.line([cx + pr * math.cos(a), cy + pr * math.sin(a),
                   cx + r * 0.98 * math.cos(a), cy + r * 0.98 * math.sin(a)],
                  fill=INK, width=3)


# ---------------- page ----------------

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin

    # Masthead
    spaced(d, W // 2, 30, "THE WORLD IN ONE DAY", font(SERIF_B, 30), INK, 6)
    d.text((W // 2, 66), "SATURDAY 5 DECEMBER 2026",
           font=font(SANS_B, 56), fill=INK, anchor="ma")
    d.line([mx, 140, W - mx, 140], fill=RULE, width=3)
    d.line([mx, 146, W - mx, 146], fill=RULE, width=1)
    d.text((W // 2, 154), "Six stories from Saturday, 5 December 2026 — "
           "space, votes, justice, war and football.",
           font=font(SERIF_I, 20), fill=MUTED, anchor="ma")

    # Lead story: Tianwen-2
    lx, ly, lw, lh = mx, 196, W - 2 * mx, 198
    panel_box(d, lx, ly, lw, lh, BLUE)
    icon_asteroid(d, lx + 110, ly + lh // 2 + 8, 175)
    tx = lx + 230
    kicker(d, tx, ly + 18, "SPACE  ·  CHINA", BLUE)
    y = headline(d, tx, ly + 48, "China grabs first samples from a tiny asteroid",
                 36, lw - 250)
    caption(d, tx, y + 8,
            "Tianwen-2 touches asteroid Kamo'oalewa and collects its first "
            "samples — China's first asteroid sampling.",
            21, lw - 250)

    # Grid: 2 x 2 panels
    gx, gy = mx, 410
    gw, gh, gap = (W - 2 * mx - 20) // 2, 196, 16
    stories = [
        ("GAMBIA  ·  AFRICA", GREEN, icon_marble_drum,
         "Gambia votes with marbles",
         "Voters drop marbles into drums to choose a president. "
         "Barrow seeks a third term."),
        ("JUSTICE  ·  USA", RED, icon_scales,
         "Fort Hood shooter executed",
         "Nidal Hasan dies by firing squad — the first US military "
         "execution since 1961."),
        ("WAR  ·  THE GULF", ORANGE, icon_tanker,
         "Gulf escalation",
         "Saudi-led coalition strikes the Houthis. A tanker is hit off "
         "Fujairah; a US pilot is rescued off Oman."),
        ("WAR  ·  UKRAINE", BLUE, icon_drone,
         "Strikes on Ukraine",
         "Russian drone and missile attacks kill four, "
         "President Zelenskyy says."),
    ]
    for i, (kick, color, icon, head, cap) in enumerate(stories):
        x = gx + (i % 2) * (gw + gap)
        y = gy + (i // 2) * (gh + gap)
        panel_box(d, x, y, gw, gh, color)
        icon(d, x + 74, y + gh // 2 + 4, 120)
        tx = x + 148
        kicker(d, tx, y + 14, kick, color)
        yy = headline(d, tx, y + 40, head, 27, gw - 164)
        caption(d, tx, yy + 6, cap, 18, gw - 164)

    # Bottom wide panel: Ireland
    bx, by, bw, bh = mx, 832, W - 2 * mx, 100
    panel_box(d, bx, by, bw, bh, GREEN)
    icon_ball(d, bx + 62, by + bh // 2, 84)
    tx = bx + 126
    kicker(d, tx, by + 12, "SPORT  ·  IRELAND", GREEN)
    headline(d, tx, by + 40, "Ireland are Brazil-bound",
             27, 300)
    caption(d, bx + 460, by + 38,
            "Ireland beat Poland 2–0 in Dublin to reach the 2027 Women's "
            "World Cup — a record 50,549 crowd at the Aviva.",
            19, bw - 460 - 16)

    # Footer
    d.line([mx, 948, W - mx, 948], fill=RULE, width=2)
    d.text((W // 2, 960),
           "ALSO TODAY:  EU, UK and NATO press Putin to set a date for "
           "Ukraine peace talks.",
           font=font(SANS_B, 19), fill=INK, anchor="ma")

    # Palette PNG: the flat-colour artwork compresses to ~50 KB, well under
    # the 128 KB single-argument limit of the GitHub push path.
    img = img.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
