#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261127.

A one-page newspaper front page summing up Friday 27 November 2026:
the Hormuz blockade clash, Russia's drone night over Ukraine, the EU
budget deadlock, Gaza, Canada's Bill 21 ruling, New Zealand's hung
parliament, plus a ticker of the day's other big numbers.

Flat editorial style, drawn entirely with Pillow primitives. No photos,
no copied artwork, no network: everything is drawn here from the news
facts listed in STORIES below. Output: 1024x1024 PNG, well under 1 MiB.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 244, 236)
INK = (22, 21, 19)
RED = (179, 32, 44)
NAVY = (23, 58, 94)
SEA = (46, 109, 164)
SKY = (214, 230, 240)
SAND = (232, 221, 200)
GREY = (90, 86, 80)
DARK = (30, 42, 56)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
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


def para(draw, x, y, text, fnt, color, max_w, leading):
    """Draw wrapped text, return y after the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    fnt = SANS_B(19)
    draw.text((x, y), text, font=fnt, fill=color)
    return y + 26


def star(draw, cx, cy, r, color):
    pts = []
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy - rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def draw_tanker_scene(draw, x, y, w, h):
    """Gulf of Oman: a tanker on the sea under a jet's contrail."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    # sun
    draw.ellipse([x + w - 78, y + 18, x + w - 26, y + 70], fill=(233, 196, 106))
    # jet silhouette + contrail
    jx, jy = x + 30, y + 34
    draw.line([x + 8, jy + 26, jx + 150, jy + 6], fill=(255, 255, 255), width=4)
    draw.polygon([(jx, jy), (jx + 46, jy + 8), (jx + 58, jy + 12),
                  (jx + 30, jy + 18), (jx + 34, jy + 26), (jx + 16, jy + 18)],
                 fill=INK)
    # sea
    sea_y = y + h - 108
    draw.rectangle([x, sea_y, x + w, y + h], fill=SEA)
    for wx in range(0, w, 64):
        draw.arc([x + wx - 20, sea_y + 26, x + wx + 44, sea_y + 66],
                 start=180, end=360, fill=(255, 255, 255), width=3)
    # tanker hull
    hx, hy = x + 26, sea_y - 6
    hull_w, hull_h = w - 52, 62
    draw.polygon([(hx, hy), (hx + hull_w - 34, hy), (hx + hull_w, hy + 26),
                  (hx + hull_w, hy + hull_h), (hx, hy + hull_h)], fill=(58, 58, 60))
    draw.rectangle([hx, hy + hull_h - 10, hx + hull_w, hy + hull_h],
                   fill=RED)
    # containers on deck
    cols = [(179, 32, 44), (233, 196, 106), (46, 109, 164), (90, 130, 80)]
    cx = hx + 14
    for i, c in enumerate(cols):
        draw.rectangle([cx, hy - 34, cx + 56, hy - 4], fill=c,
                       outline=INK, width=2)
        cx += 62
    # bridge tower + funnel
    draw.rectangle([hx + hull_w - 92, hy - 58, hx + hull_w - 52, hy - 4],
                   fill=(240, 238, 232), outline=INK, width=2)
    draw.rectangle([hx + 8, hy - 52, hx + 34, hy - 4], fill=INK)
    draw.rectangle([hx + 8, hy - 52, hx + 34, hy - 40], fill=RED)
    # caption
    draw.text((x + 10, y + h - 26),
              "Tanker in the Gulf of Oman — 27 Nov 2026",
              font=SANS(15), fill=(255, 255, 255))


def draw_drones(draw, x, y, w, h):
    """Night sky over Ukraine: drone silhouettes and bursts."""
    draw.rectangle([x, y, x + w, y + h], fill=DARK)
    for sx, sy in [(x + 22, y + 20), (x + w - 30, y + 44), (x + 60, y + h - 30)]:
        star(draw, sx, sy, 3, (255, 255, 255))
    # three quadcopter drones
    for dx, dy, s in [(x + 34, y + 46, 1.0), (x + 88, y + 92, 0.8),
                      (x + 46, y + 128, 0.65)]:
        r = 26 * s
        draw.ellipse([dx - 7 * s, dy - 5 * s, dx + 7 * s, dy + 5 * s],
                     fill=(200, 205, 210))
        for ox, oy in [(-r, -r * 0.6), (r, -r * 0.6),
                       (-r, r * 0.6), (r, r * 0.6)]:
            draw.line([dx, dy, dx + ox, dy + oy], fill=(200, 205, 210),
                      width=2)
            draw.ellipse([dx + ox - 7 * s, dy + oy - 3 * s,
                          dx + ox + 7 * s, dy + oy + 3 * s],
                         outline=(200, 205, 210), width=2)
    # orange bursts
    for bx, by in [(x + w - 34, y + 26), (x + w - 22, y + h - 40)]:
        star(draw, bx, by, 12, (233, 150, 60))


def draw_eu_stars(draw, x, y, w, h):
    """EU flag motif: a ring of twelve gold stars on blue."""
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx, cy = x + w // 2, y + h // 2
    ring = min(w, h) // 2 - 16
    for i in range(12):
        ang = math.pi / 2 + i * math.pi / 6
        star(draw, cx + ring * math.cos(ang), cy - ring * math.sin(ang),
             8, (255, 209, 50))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # ---- masthead ----
    d.text((W // 2, 26), "THE WORLD IN ONE DAY", font=SERIF_B(58),
           fill=INK, anchor="ma")
    d.rectangle([M, 104, W - M, 108], fill=INK)
    d.text((W // 2, 116), "FRIDAY  ·  27 NOVEMBER 2026",
           font=SANS_B(32), fill=RED, anchor="ma")
    d.rectangle([M, 158, W - M, 162], fill=INK)

    # ---- lead story: Hormuz ----
    ly = 178
    art_x, art_w = 636, 360
    art_h = 292
    draw_tanker_scene(d, art_x, ly, art_w, art_h)
    tx = M
    y = kicker(d, tx, ly + 2, "STRAIT OF HORMUZ — LEAD STORY")
    y = para(d, tx, y + 4, "U.S. JET STOPS SHIP RUNNING IRAN BLOCKADE",
             SANS_B(40), INK, 588, 48)
    y = para(d, tx, y + 10,
             "Pacific Archer disabled in the Gulf of Oman after defying "
             "warnings; Tehran says commandos retook two seized tankers. "
             "Brent crude nears $98 a barrel.",
             SANS(23), INK, 588, 30)
    d.rectangle([M, ly + art_h + 14, W - M, ly + art_h + 16], fill=INK)

    # ---- row 2: Ukraine + EU ----
    ry = 500
    rh = 200
    col_w = (W - 2 * M - 16) // 2
    # Ukraine
    ux = M
    d.rectangle([ux, ry, ux + col_w, ry + rh], outline=INK, width=2)
    y = kicker(d, ux + 14, ry + 12, "KYIV — UKRAINE")
    y = para(d, ux + 14, y + 2, "RUSSIA FIRES 155 DRONES IN ONE NIGHT",
             SANS_B(27), INK, 316, 32)
    para(d, ux + 14, y + 6,
         "Zelensky calls Trump's “my friend” for Putin “strange”.",
         SANS(20), INK, 316, 26)
    draw_drones(d, ux + col_w - 134, ry + 12, 120, rh - 24)
    # EU
    ex = M + col_w + 16
    d.rectangle([ex, ry, ex + col_w, ry + rh], outline=INK, width=2)
    y = kicker(d, ex + 14, ry + 12, "BRUSSELS — EU")
    y = para(d, ex + 14, y + 2, "EU BUDGET TALKS FAIL",
             SANS_B(26), INK, 316, 32)
    para(d, ex + 14, y + 6,
         "Budget deferred to December; 24 states back €45bn for Ukraine.",
         SANS(20), INK, 316, 26)
    draw_eu_stars(d, ex + col_w - 134, ry + 12, 120, rh - 24)

    # ---- row 3: Gaza, Canada, New Zealand ----
    ty = 716
    th = 180
    tw = (W - 2 * M - 32) // 3
    panels = [
        ("GAZA", "ISRAELI STRIKES KILL 10 IN GAZA",
         "Senior Hamas official among the dead, hospitals say."),
        ("OTTAWA — CANADA", "TOP COURT UPHOLDS QUEBEC BILL 21",
         "Religious-symbols ban for public workers stands."),
        ("WELLINGTON", "HUNG PARLIAMENT AFTER FINAL COUNT",
         "Coalition 65 of 130 seats; Opportunity Party, 7 seats, decides."),
    ]
    for i, (kick, head, sub) in enumerate(panels):
        px = M + i * (tw + 16)
        d.rectangle([px, ty, px + tw, ty + th], outline=INK, width=2)
        d.rectangle([px, ty, px + tw, ty + 6], fill=RED)
        y = kicker(d, px + 12, ty + 12, kick)
        y = para(d, px + 12, y + 2, head, SANS_B(24), INK, tw - 24, 28)
        para(d, px + 12, y + 6, sub, SANS(19), GREY, tw - 24, 23)

    # ---- bottom ticker ----
    by = 908
    d.rectangle([M, by, W - M, 996], fill=INK)
    d.text((W // 2, by + 12),
           "EBOLA IN CONGO PASSES 12,000 CASES  •  U.S. TRADE DEFICIT $149.5BN",
           font=SANS_B(22), fill=(248, 244, 236), anchor="ma")
    d.text((W // 2, by + 46),
           "FRANCE SLIPS INTO RECESSION  •  KARACHI COLLAPSE: 7 DEAD, 14 MISSING",
           font=SANS_B(22), fill=(248, 244, 236), anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
