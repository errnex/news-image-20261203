#!/usr/bin/env python3
"""Render the 3 December 2026 world-news image (1024x1024 PNG).

Drawn from scratch with PIL + DejaVu fonts. World map decoded from a
Natural Earth TopoJSON (world-atlas countries-110m) in equirectangular
projection. All 42 stories were first reported on Thu 3 Dec 2026
(sources: Reuters, AP, BBC, CNN, WSJ, Al Jazeera, SCMP, Just Security).
"""
import json
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---------- fonts ----------
def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

F_TITLE = font("DejaVuSans-Bold.ttf", 37)
F_SUB = font("DejaVuSans.ttf", 15)
F_SUBB = font("DejaVuSans-Bold.ttf", 15)
F_SEC = font("DejaVuSans-Bold.ttf", 13)
F_LEAD_TAG = font("DejaVuSans-Bold.ttf", 9)
F_LEAD = font("DejaVuSans-Bold.ttf", 12)
F_LEAD2 = font("DejaVuSans.ttf", 11)
F_LIST = font("DejaVuSans.ttf", 12)
F_LISTB = font("DejaVuSans-Bold.ttf", 12)
F_BADGE = font("DejaVuSans-Bold.ttf", 8)
F_NUM_BIG = font("DejaVuSans-Bold.ttf", 19)
F_NUM_LBL = font("DejaVuSans.ttf", 10)
F_TL = font("DejaVuSans-Bold.ttf", 10)
F_TL2 = font("DejaVuSans.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 10)
F_FOOTB = font("DejaVuSans-Bold.ttf", 10)
F_PIN = font("DejaVuSans-Bold.ttf", 9)

# ---------- palette ----------
PAPER = (247, 243, 234)
INK = (18, 24, 34)
NAVY = (14, 42, 74)
NAVY2 = (24, 58, 96)
RED = (192, 57, 43)
TEAL = (15, 118, 110)
AMBER = (176, 124, 0)
GREEN = (31, 122, 63)
BLUE = (31, 92, 168)
GREY = (90, 96, 104)
LINE = (200, 192, 176)
OCEAN = (214, 228, 238)
LAND = (233, 224, 200)
LAND_EDGE = (150, 138, 110)
CARD = (255, 255, 255)

BADGE_FILL = {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": AMBER}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text_w(s, f):
    return d.textlength(s, font=f)

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def badge(x, y, label):
    """Draw a badge pill at (x, y); return its width."""
    col = BADGE_FILL[label]
    w_ = int(text_w(label, F_BADGE)) + 10
    d.rounded_rectangle([x, y, x + w_, y + 13], radius=6, fill=col)
    d.text((x + 5, y + 2), label, font=F_BADGE, fill=(255, 255, 255))
    return w_

# ================= HEADER =================
d.rectangle([0, 0, W, 92], fill=NAVY)
d.rectangle([0, 92, W, 96], fill=RED)
d.text((16, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
d.text((16, 58), "Thursday 3 December 2026  —  42 stories  •  7 regions  •  every story first reported today",
       font=F_SUB, fill=(196, 212, 228))
d.text((W - 16 - text_w("ALL NEWS, ONE DAY", F_SUBB), 58), "ALL NEWS, ONE DAY",
       font=F_SUBB, fill=(255, 196, 66))

# ================= LEAD STORIES (1-6) =================
LEAD = [
    ("KYIV  •  EUROPE", "Russian strike hits shopping centre, 4 killed", "Third straight day of raids on the capital", "CONFIRMED"),
    ("MARKETS  •  GLOBAL", "Bitcoin crashes ~14% to a two-year low", "Crypto market value falls below $2 trillion", "CONFIRMED"),
    ("WASHINGTON  •  N. AMERICA", "Nvidia chief Huang testifies to Senate", "Grilled on AI chips reaching China", "CONFIRMED"),
    ("GAZA  •  MIDDLE EAST", "Up to 500 troops could deploy in 60 days", "US-led stabilisation force names first contributors", "OFFICIAL"),
    ("JERUSALEM  •  MIDDLE EAST", "Eisenkot closer to ousting Netanyahu", "Party mutiny clears way for rival coalition bid", "REPORTED"),
    ("KATHMANDU  •  ASIA", "Nepal declares 3,915 flood missing dead", "August flood toll confirmed after months", "OFFICIAL"),
]
LX, LY, CW, CH, GX, GY = 16, 104, 324, 60, 10, 8
for i, (tag, head, sub, bd) in enumerate(LEAD):
    x = LX + (i % 3) * (CW + GX)
    y = LY + (i // 3) * (CH + GY)
    d.rounded_rectangle([x, y, x + CW, y + CH], radius=6, fill=CARD, outline=LINE)
    d.rectangle([x, y, x + 4, y + CH], fill=RED if i == 0 else NAVY2)
    d.text((x + 12, y + 5), tag, font=F_LEAD_TAG, fill=RED if i == 0 else NAVY2)
    bw = badge(x + CW - 8 - (int(text_w(bd, F_BADGE)) + 10), y + 5, bd)
    d.text((x + 12, y + 20), head, font=F_LEAD, fill=INK)
    d.text((x + 12, y + 39), sub, font=F_LEAD2, fill=GREY)

# ================= WORLD MAP =================
MAP_X, MAP_Y, MAP_W, MAP_H = 16, 240, 660, 244
d.rounded_rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], radius=6,
                    fill=OCEAN, outline=LINE)
d.text((MAP_X + 10, MAP_Y + 6), "WHERE IT HAPPENED — numbered pins match the story list below",
       font=F_SEC, fill=NAVY)

topo = json.load(open("/tmp/countries-110m.json"))
sx, sy = topo["transform"]["scale"]
tx, ty = topo["transform"]["translate"]
arcs = topo["arcs"]

def decode_arc(ai):
    """Return list of (lon, lat) for arc index ai (negative = reversed)."""
    idx = ~ai if ai < 0 else ai
    pts, x, y = [], 0, 0
    for px, py in arcs[idx]:
        x += px
        y += py
        pts.append((tx + x * sx, ty + y * sy))
    if ai < 0:
        pts.reverse()
    return pts

# Equirectangular: lon -180..180 -> MAP_X+4 .. MAP_X+MAP_W-4 ; lat -58..84
LAT_LO, LAT_HI = -58.0, 84.0
def proj(lon, lat):
    px = MAP_X + 4 + (lon + 180.0) / 360.0 * (MAP_W - 8)
    py = MAP_Y + 26 + (LAT_HI - lat) / (LAT_HI - LAT_LO) * (MAP_H - 32)
    return (px, py)

for g in topo["objects"]["countries"]["geometries"]:
    if g["properties"]["name"] == "Antarctica":
        continue
    polys = g["arcs"] if g["type"] == "Polygon" else None
    rings = []
    if g["type"] == "Polygon":
        rings = [g["arcs"]]
    else:
        rings = g["arcs"]
    for poly in rings:
        for ring in poly:
            pts = []
            for ai in ring:
                pts.extend(decode_arc(ai))
            if len(pts) < 3:
                continue
            xy = [proj(lon, lat) for lon, lat in pts]
            d.polygon(xy, fill=LAND, outline=LAND_EDGE)

# pins: (story no, lon, lat)
PINS = [
    (1, 30.5, 50.4), (4, 34.5, 31.5), (7, 46.7, 24.6), (9, 56.5, 26.5),
    (10, 13.4, 52.5), (13, 2.35, 48.85), (16, 10.75, 59.9), (20, -77.0, 38.9),
    (31, -47.9, -15.8), (32, 77.2, 28.6), (33, 116.4, 39.9),
    (37, -17.4, 14.7), (40, -66.9, 10.5),
]
for n, lon, lat in PINS:
    px, py = proj(lon, lat)
    r = 9
    d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=2)
    lbl = str(n)
    d.text((px - text_w(lbl, F_PIN) / 2, py - 6), lbl, font=F_PIN, fill=(255, 255, 255))

# ================= NUMBERS RAIL =================
RX, RY, RW = 686, 240, 322
NUM_H = 224  # shorter than the map box so the regions strip fits below it
d.rounded_rectangle([RX, RY, RX + RW, RY + NUM_H], radius=6, fill=NAVY, outline=LINE)
d.text((RX + 12, RY + 8), "THE DAY IN NUMBERS", font=F_SEC, fill=(255, 196, 66))
NUMS = [
    ("-14%", "Bitcoin, to a two-year low"),
    ("<$2tn", "whole crypto market value"),
    ("3,915", "Nepal flood missing declared dead"),
    ("500", "troops for Gaza force, in 60 days"),
    ("363-166", "India vote to expand parliament"),
    ("15\u00b0C", "France's hottest year on record"),
    ("$78bn", "AI startup Cognition's value"),
    ("$415m", "Oscars' YouTube deal, 5 years"),
]
ny = RY + 28
for fig, lbl in NUMS:
    d.text((RX + 12, ny), fig, font=F_NUM_BIG, fill=(255, 255, 255))
    d.text((RX + 108, ny + 5), lbl, font=F_NUM_LBL, fill=(196, 212, 228))
    ny += 24
# Regions strip sits in clear space BELOW the numbers box (box bottom
# RY+NUM_H=464; timeline box starts at 496), never inside the rail.
d.text((RX + 12, RY + NUM_H + 4), "Regions: N. America  •  Europe  •  Middle East  •  Asia-Pacific",
       font=F_NUM_LBL, fill=NAVY)

# ================= UTC TIMELINE =================
TY = 496
d.rounded_rectangle([16, TY, 1008, TY + 52], radius=6, fill=CARD, outline=LINE)
d.text((28, TY + 5), "THURSDAY IN UTC", font=F_SEC, fill=NAVY)
TL = [
    ("Morning", "Kyiv strike"),
    ("Midday", "Eisenkot"),
    ("14:09", "UK grid chief"),
    ("15:29", "Aravel"),
    ("17:24", "France heat"),
    ("18:19", "Tariff suit"),
    ("20:07", "Trump-Warsh"),
    ("21:16", "Reactors"),
    ("23:11", "DoorDash"),
]
tx0, tx1 = 28, 996
step = (tx1 - tx0) / (len(TL) - 1)
d.line([tx0, TY + 24, tx1, TY + 24], fill=NAVY2, width=2)
for i, (t, lbl) in enumerate(TL):
    cx = tx0 + i * step
    d.ellipse([cx - 4, TY + 20, cx + 4, TY + 28], fill=RED, outline=(255, 255, 255), width=1)
    d.text((cx - text_w(t, F_TL) / 2, TY + 31), t, font=F_TL, fill=NAVY)
    d.text((cx - text_w(lbl, F_TL2) / 2, TY + 43), lbl, font=F_TL2, fill=GREY)

# ================= NUMBERED STORY LIST (7-42) =================
STORIES = [
    (7, "RIYADH", "Houthi missile debris hits office tower, 4 hurt", "CONFIRMED"),
    (8, "SAUDI ARABIA", "Syria navy chief + 3 officers killed in strike", "REPORTED"),
    (9, "STRAIT OF HORMUZ", "Iranian tanker hits mine, catches fire", "OFFICIAL"),
    (10, "BERLIN", "Germany summons Russian envoy over Kyiv embassy damage", "OFFICIAL"),
    (11, "MOSCOW", "Russia summons UK, French envoys over 'fake' call", "CONFIRMED"),
    (12, "COPENHAGEN", "Denmark, France to sign nuclear pact", "OFFICIAL"),
    (13, "PARIS", "Macron plans eight new nuclear reactors", "OFFICIAL"),
    (14, "BRUSSELS", "EU moves to tougher visa curbs for Russians", "REPORTED"),
    (15, "BRUSSELS", "EU orders Meta to curb AI-generated scam ads", "OFFICIAL"),
    (16, "OSLO", "Nobel Peace Prize chair Frydnes removed", "CONFIRMED"),
    (17, "LONDON", "UK grid chief Fintan Slye resigns", "OFFICIAL"),
    (18, "OSLO", "Norway picks UK-built helicopters for frigates", "OFFICIAL"),
    (19, "PARIS", "France's hottest year: 15\u00b0C avg, ~8,000 heat deaths", "OFFICIAL"),
    (20, "WASHINGTON", "Trump: cut rates; spoke to Fed Chair Warsh", "OFFICIAL"),
    (21, "WASHINGTON", "$31bn tariff-refund suit filed against US", "CONFIRMED"),
    (22, "WASHINGTON", "Supreme Court split over state assault-weapons bans", "REPORTED"),
    (23, "WASHINGTON", "White House silent on signing Epstein files bill II", "CONFIRMED"),
    (24, "SAN FRANCISCO", "DoorDash: AI attack exposed user contact data", "OFFICIAL"),
    (25, "WASHINGTON", "Senators: $17bn DoorDash deal 'appears illegal'", "REPORTED"),
    (26, "ATLANTA", "Delta hit by second tech outage in two weeks", "REPORTED"),
    (27, "SAN FRANCISCO", "AI startup Cognition valued at $78bn", "OFFICIAL"),
    (28, "SAN FRANCISCO", "Twitch names Discord chair Gillett as CEO", "OFFICIAL"),
    (29, "LOS ANGELES", "Oscars move to YouTube from 2029 in $415m deal", "REPORTED"),
    (30, "PARIS", "Air France-KLM renames itself Aravel Group", "OFFICIAL"),
    (31, "BRAS\u00cdLIA", "Brazil unveils airline aid of up to $540m", "OFFICIAL"),
    (32, "NEW DELHI", "India passes bills to expand parliament to ~850 seats", "OFFICIAL"),
    (33, "BEIJING", "China unveils light stealth fighter", "REPORTED"),
    (34, "BEIJING", "China moves to regulate human-robot relationships", "REPORTED"),
    (35, "GENEVA", "El Ni\u00f1o strongest since 1950, WMO says", "OFFICIAL"),
    (36, "ADDIS ABABA", "Ethiopia backs Abiy becoming president", "REPORTED"),
    (37, "DAKAR", "224 migrants die as Senegal boat capsizes", "REPORTED"),
    (38, "GABORONE", "Botswana probes deaths of 40+ elephants", "REPORTED"),
    (39, "CAPE TOWN", "122 bodies found in funeral-parlour fraud probe", "REPORTED"),
    (40, "CARACAS", "Exiled opposition leader Gonz\u00e1lez returns home", "CONFIRMED"),
    (41, "ASUNCI\u00d3N", "Paraguay ex-first lady charged in Ueno bank scandal", "CONFIRMED"),
    (42, "LOS ANGELES", "Doncic's first 45-pt triple-double in NBA history", "CONFIRMED"),
]
LY0 = 560
d.text((16, LY0), "ALL 42 STORIES  —  1\u20136 above, 7\u201342 below  •  badges: OFFICIAL = named source on record  •  CONFIRMED = two outlets  •  REPORTED = single outlet",
       font=F_FOOTB, fill=NAVY)
COLW = 492
ROW_H = 18
y0 = LY0 + 20
for k, (n, place, head, bd) in enumerate(STORIES):
    col = 0 if k < 18 else 1
    row = k if k < 18 else k - 18
    x = 16 + col * (COLW + 8)
    y = y0 + row * ROW_H
    num = f"{n}."
    d.text((x, y), num, font=F_LISTB, fill=RED)
    nx = x + text_w("42. ", F_LISTB) + 2
    d.text((nx, y), place + " — ", font=F_LISTB, fill=INK)
    hx = nx + text_w(place + " — ", F_LISTB)
    bw = int(text_w(bd, F_BADGE)) + 10
    avail = 16 + (col + 1) * (COLW + 8) - 8 - bw - 6 - hx
    htxt = head
    while text_w(htxt, F_LIST) > avail and len(htxt) > 10:
        htxt = htxt[:-1]
    if htxt != head:
        htxt = htxt.rstrip() + "\u2026"
    d.text((hx, y), htxt, font=F_LIST, fill=INK)
    badge(16 + (col + 1) * (COLW + 8) - 8 - bw, y + 1, bd)

# ================= FOOTER: DATE CHECK =================
FY = 936
d.rounded_rectangle([16, FY, 1008, 1012], radius=6, fill=(255, 244, 214), outline=(214, 178, 90))
d.text((28, FY + 6), "DATE CHECK — left out: happened on other days, not 3 December",
       font=F_FOOTB, fill=(120, 72, 0))
dc1 = "Spotify Wrapped / Bad Bunny's 5th time — released 2 Dec  •  Epstein bill II Senate vote — passed 2 Dec (House 419\u20134 on 1 Dec)"
dc2 = "NSA encryption warning — 2 Dec  •  Nvidia +31% CEO-return rally — 23 Nov  •  COP31 summit ended — 22 Nov  •  Premier League results — played 2 Dec"
d.text((28, FY + 24), dc1, font=F_FOOT, fill=INK)
d.text((28, FY + 40), dc2, font=F_FOOT, fill=INK)
d.text((28, FY + 58), "Sources: Reuters, AP, BBC, CNN, WSJ, Al Jazeera, SCMP, Just Security — every story first reported Thu 3 Dec 2026 (UTC).",
       font=F_FOOT, fill=GREY)

img.save(OUT, optimize=True)
print("saved", OUT)
