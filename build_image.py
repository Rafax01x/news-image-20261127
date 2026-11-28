#!/usr/bin/env python3
"""News image for 27 November 2026 (1024x1024 PNG) — dot-matrix world map.

The world itself is the design: a dot-matrix world map drawn from real
Natural Earth 110m land polygons (public domain), with a numbered pin at
the real location of every story. The lead story sits on top; the other
six are cards below, numbered to match their pins. Every fact was
verified in-session against a named source (Bloomberg, Reuters).
Deterministic: two runs write byte-identical output.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (11, 21, 38)
PAPER = (245, 242, 234)
GREY = (158, 170, 188)
DOT = (110, 132, 165)
RED = (229, 72, 77)
GOLD = (217, 164, 65)
RULE = (38, 54, 82)

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def serif_b(size):
    return load("DejaVuSerif-Bold.ttf", size)


def sans(size):
    return load("DejaVuSans.ttf", size)


def sans_b(size):
    return load("DejaVuSans-Bold.ttf", size)


def split_lines(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit width."""
    out = []
    cur = ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(draw, text, fnt, x, y, width, leading, fill=PAPER):
    for line in split_lines(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def ring_contains(px, py, ring):
    """Ray-casting point-in-polygon. ring is a list of (lon, lat)."""
    inside = False
    prev = ring[-1]
    for cur in ring:
        if (cur[1] > py) != (prev[1] > py):
            cross = (prev[0] - cur[0]) * (py - cur[1]) / (prev[1] - cur[1]) + cur[0]
            if px < cross:
                inside = not inside
        prev = cur
    return inside


# ---- real land data: Natural Earth 110m, public domain ----
with open("/home/hatch/workspace/makefun/newsimage/ne_land.geojson") as fh:
    land = json.load(fh)

polys = []  # (bbox, [(lon, lat), ...]) for the outer ring of each polygon
for feature in land["features"]:
    geom = feature["geometry"]
    if geom["type"] == "Polygon":
        shapes = [geom["coordinates"]]
    else:  # MultiPolygon
        shapes = geom["coordinates"]
    for shape in shapes:
        outer = shape[0]
        xs = [c[0] for c in outer]
        ys = [c[1] for c in outer]
        polys.append(((min(xs), min(ys), max(xs), max(ys)),
                      [(c[0], c[1]) for c in outer]))

print("land polygons:", len(polys))


def is_land(lon, lat):
    for (x0, y0, x1, y1), ring in polys:
        if x0 <= lon <= x1 and y0 <= lat <= y1 and ring_contains(lon, lat, ring):
            return True
    return False


img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)
MX = 44
CW = W - 2 * MX

# ---- header ----
y = 30
d.text((MX, y), "FRIDAY  ·  THE WORLD IN ONE PAGE", font=sans_b(14), fill=RED)
y += 26
d.text((MX, y), "27 NOVEMBER 2026", font=serif_b(46), fill=PAPER)
y += 58
d.line([(MX, y), (W - MX, y)], fill=RED, width=3)
y += 16

# ---- lead story ----
d.text((MX, y), "THE BIG STORY  ·  SHANGHAI, CHINA",
       font=sans_b(14), fill=RED)
y += 24
y = para(d, "Banned Blackwell chips found in a Shanghai data centre",
         serif_b(30), MX, y, CW, 37)
y += 2
y = para(d, "Bloomberg reports GB300 and GB200 servers at the Yangtze River "
         "Delta Project, linked to Alice Huang\u2019s Megaspeed. How they "
         "reached China is not established, and Megaspeed denies wrongdoing.",
         sans(15), MX, y, CW, 20, fill=GREY)
y += 6
d.text((MX, y), "27 NOVEMBER 2026  ·  BLOOMBERG", font=sans_b(12), fill=GOLD)
y += 30

# ---- dotted world map (finer grid than v3: step 5) ----
MAP_TOP = y
DEG = 2.2                      # px per degree, same on both axes
MAP_W = int(360.0 * DEG)       # 792
MAP_X0 = (W - MAP_W) // 2
TOP_LAT, BOT_LAT = 85.0, -55.0
MAP_H = int((TOP_LAT - BOT_LAT) * DEG)


def to_xy(lon, lat):
    return MAP_X0 + (lon + 180.0) * DEG, MAP_TOP + (TOP_LAT - lat) * DEG


STEP = 5
for gy in range(MAP_TOP + 3, MAP_TOP + MAP_H - 2, STEP):
    lat = TOP_LAT - (gy - MAP_TOP) / DEG
    for gx in range(MAP_X0 + 3, MAP_X0 + MAP_W - 2, STEP):
        lon = (gx - MAP_X0) / DEG - 180.0
        if is_land(lon, lat):
            d.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=DOT)

MAP_BOT = MAP_TOP + MAP_H

# ---- numbered pins at the stories' real coordinates ----
# (number, label, lat, lon, label dx, dy, colour, number colour)
pins = [
    (1, "SHANGHAI", 31.23, 121.47, 14, -5, GOLD, NAVY),
    (2, "NEW YORK", 40.71, -74.01, 14, -5, RED, PAPER),
    (3, "SANAM", 14.83, 3.92, 14, -5, RED, PAPER),
    (4, "WELLINGTON", -41.29, 174.78, -108, -5, RED, PAPER),
    (5, "DHAKA", 23.81, 90.41, 14, -5, RED, PAPER),
    (6, "HORMUZ", 26.57, 56.27, -78, -5, RED, PAPER),
    (7, "LONDON", 51.51, -0.13, 14, -5, RED, PAPER),
]
PR = 10
for num, label, lat, lon, dx, dy, col, numcol in pins:
    px, py = to_xy(lon, lat)
    d.ellipse([px - PR - 2, py - PR - 2, px + PR + 2, py + PR + 2], fill=PAPER)
    d.ellipse([px - PR, py - PR, px + PR, py + PR], fill=col)
    digit = str(num)
    dw = d.textlength(digit, font=sans_b(11))
    d.text((px - dw / 2, py - 8), digit, font=sans_b(11), fill=numcol)
    lx, ly = px + dx, py + dy
    for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        d.text((lx + ox, ly + oy), label, font=sans_b(12), fill=NAVY)
    d.text((lx, ly), label, font=sans_b(12), fill=PAPER)

y = MAP_BOT + 14
d.line([(MX, y), (W - MX, y)], fill=RULE, width=1)
y += 10
cap = "Pins mark where each story happened \u2014 numbered to match the stories below."
d.text((MX, y), cap, font=sans(11), fill=GREY)
y += 24

# ---- six story cards, 2 columns x 3 rows ----
stories = [
    ("2 \u00b7 NEW YORK",
     "Thanksgiving storm knocks out power to a million",
     "Gusts to 70 mph leave about a million customers dark on the US East "
     "Coast; the 100th Macy\u2019s parade moves to Saturday, a first for "
     "severe weather.",
     "27 NOVEMBER 2026  \u00b7  REUTERS"),
    ("3 \u00b7 SANAM",
     "Suspected militants kill 13 soldiers in Niger",
     "Gunmen attack a National Guard post in Sanam, Abala department; 20 "
     "more soldiers are wounded, the defence ministry says.",
     "27 NOVEMBER 2026  \u00b7  REUTERS"),
    ("4 \u00b7 WELLINGTON",
     "New Zealand coalition falls one seat short",
     "Final results give Luxon\u2019s National-led bloc 65 of 130 seats; the "
     "centrist Opportunity Party, with seven, holds the balance of power.",
     "27 NOVEMBER 2026  \u00b7  REUTERS"),
    ("5 \u00b7 DHAKA",
     "Fashion brands shift $254m of orders to India",
     "Zara, H&M and others divert about a tenth of monthly orders from "
     "Bangladesh as labour unrest disrupts production; losses top $400m.",
     "27 NOVEMBER 2026  \u00b7  REUTERS"),
    ("6 \u00b7 HORMUZ",
     "Oil climbs on Gulf supply fears after attacks",
     "Strikes on tankers in the Strait of Hormuz and a Saudi energy site "
     "lift prices; a projectile hit a Saudi site on Thursday, killing one "
     "worker.",
     "27 NOVEMBER 2026  \u00b7  REUTERS"),
    ("7 \u00b7 LONDON",
     "UK pensions hit by \u2018serious\u2019 cyber incident",
     "The DWP takes services offline; minister Pat McFadden says there is "
     "no evidence so far that personal data was compromised.",
     "27 NOVEMBER 2026  \u00b7  REUTERS"),
]

col_w = (CW - 24) // 2
row_h = 108
for i, (kick, head, detail, meta) in enumerate(stories):
    col = i % 2
    row = i // 2
    x = MX + col * (col_w + 24)
    yy = y + row * row_h
    if col == 1:
        d.line([(MX + col_w + 12, yy), (MX + col_w + 12, yy + row_h - 12)],
               fill=RULE, width=1)
    d.text((x, yy), kick, font=sans_b(11), fill=RED)
    yy += 17
    yy = para(d, head, serif_b(16), x, yy, col_w, 20)
    yy += 1
    yy = para(d, detail, sans(12), x, yy, col_w, 16, fill=GREY)
    yy += 2
    d.text((x, yy), meta, font=sans_b(10), fill=GOLD)

# ---- footer ----
fy = y + 3 * row_h + 6
d.line([(MX, fy), (W - MX, fy)], fill=RULE, width=1)
foot = "Sources: Bloomberg  \u00b7  Reuters"
fw = d.textlength(foot, font=sans(12))
d.text(((W - fw) / 2, fy + 10), foot, font=sans(12), fill=GREY)

out = os.path.join(HERE, "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
