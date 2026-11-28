#!/usr/bin/env python3
"""Build entry.png for news-image-20261127, account 3 (fansevanoo).

Draws 'The World Today' — a one-day broadsheet of Friday 27 November 2026
with PIL only, no network, no randomness, no timestamps: running it twice
produces byte-identical output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 26                      # page margin
CW = W - 2 * M              # content width = 972

PAPER = (247, 240, 220)
INK = (26, 26, 46)
NAVY = (27, 42, 74)
BRICK = (179, 64, 42)
GOLD = (201, 162, 39)
GREY = (90, 86, 76)
LIGHT_LINE = (180, 172, 148)
PANEL = (252, 247, 232)
SEA = (214, 228, 226)
LAND = (232, 222, 190)
LAND_LINE = (120, 110, 80)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def fit_font(draw, text, name, start, max_w, minimum=7):
    """Largest font size <= start whose text fits max_w."""
    size = start
    while size > minimum and text_w(draw, text, font(name, size)) > max_w:
        size -= 1
    return font(name, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y, len(lines)


def panel(draw, x0, y0, x1, y1, fill=PANEL, outline=INK, width=1):
    draw.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


def num_badge(draw, cx, cy, n, r=13, fill=BRICK):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(255, 255, 255), width=2)
    fnt = font(SANS_B, 13 if n < 10 else 11)
    tw = draw.textlength(str(n), font=fnt)
    th = fnt.size
    draw.text((cx - tw / 2, cy - th / 2 - 1), str(n), font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- illustrations
# Every illustration is painted on its own layer exactly the size of its box,
# then pasted, so nothing can spill outside a panel.

def layer(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


def ill_drones(w, h):
    img, d = layer(w, h, (58, 74, 110))
    d.rectangle([0, h * 0.62, w, h], fill=(38, 46, 66))
    for (cx, cy, r) in [(w * 0.2, h * 0.2, 16), (w * 0.75, h * 0.12, 20), (w * 0.55, h * 0.3, 12)]:
        d.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=(210, 214, 226))
    # city skyline
    for i, bh in enumerate([0.30, 0.42, 0.26, 0.48, 0.34, 0.40]):
        x0 = int(w * (0.02 + i * 0.165))
        d.rectangle([x0, h * (0.98 - bh), x0 + int(w * 0.13), h], fill=(24, 28, 44))
    # drone silhouettes
    for (cx, cy, s) in [(w * 0.3, h * 0.42, 9), (w * 0.62, h * 0.30, 11), (w * 0.85, h * 0.5, 8)]:
        d.polygon([(cx - s, cy), (cx, cy - s * 0.5), (cx + s, cy), (cx, cy + s * 0.5)], fill=(12, 12, 18))
        d.line([cx - s - 4, cy - 5, cx + s + 4, cy - 5], fill=(12, 12, 18), width=2)
        d.line([cx - s - 4, cy + 5, cx + s + 4, cy + 5], fill=(12, 12, 18), width=2)
    # explosion bursts
    for (cx, cy, r) in [(w * 0.45, h * 0.72, 14), (w * 0.78, h * 0.82, 11)]:
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)], fill=(255, 176, 32), width=3)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 120, 20))
    return img


def ill_gaza(w, h):
    img, d = layer(w, h, (226, 196, 150))
    d.rectangle([0, h * 0.55, w, h], fill=(196, 158, 110))
    for i, (bx, bw, bh) in enumerate([(0.03, 0.20, 0.45), (0.27, 0.16, 0.62), (0.47, 0.22, 0.38), (0.72, 0.18, 0.55)]):
        x0 = int(w * bx)
        d.rectangle([x0, h * (0.95 - bh), x0 + int(w * bw), h * 0.95], fill=(120, 96, 78))
        for wy in range(3):
            for wx in range(2):
                d.rectangle([x0 + 6 + wx * 14, h * (0.95 - bh) + 8 + wy * 16, x0 + 14 + wx * 14, h * (0.95 - bh) + 18 + wy * 16], fill=(60, 48, 38))
    # smoke columns
    for (cx, cy, r) in [(w * 0.35, h * 0.22, 18), (w * 0.62, h * 0.14, 22), (w * 0.82, h * 0.3, 14)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 140, 130))
        d.ellipse([cx - r * 0.6, cy - r * 1.5, cx + r * 0.6, cy - r * 0.3], fill=(168, 158, 146))
    return img


def ill_ebola(w, h):
    img, d = layer(w, h, (122, 30, 34))
    import math
    for (cx, cy, r) in [(w * 0.28, h * 0.34, 26), (w * 0.68, h * 0.62, 32), (w * 0.82, h * 0.22, 16)]:
        for k in range(10):
            a = k * math.pi / 5
            d.line([cx + r * 0.8 * math.cos(a), cy + r * 0.8 * math.sin(a),
                    cx + r * 1.35 * math.cos(a), cy + r * 1.35 * math.sin(a)], fill=(232, 120, 110), width=3)
            d.ellipse([cx + r * 1.35 * math.cos(a) - 3, cy + r * 1.35 * math.sin(a) - 3,
                       cx + r * 1.35 * math.cos(a) + 3, cy + r * 1.35 * math.sin(a) + 3], fill=(232, 120, 110))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(178, 52, 48))
        d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], fill=(200, 84, 76))
    # clinic tent
    d.polygon([(w * 0.08, h * 0.92), (w * 0.30, h * 0.68), (w * 0.52, h * 0.92)], fill=(240, 234, 214))
    d.rectangle([w * 0.27, h * 0.82, w * 0.33, h * 0.92], fill=(179, 64, 42))
    return img


def ill_eu(w, h):
    img, d = layer(w, h, NAVY)
    import math
    cx, cy, r = w * 0.5, h * 0.46, min(w, h) * 0.30
    for k in range(12):
        a = -math.pi / 2 + k * math.pi / 6
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(sx, sy - 6), (sx + 2, sy - 2), (sx + 6, sy), (sx + 2, sy + 2),
                   (sx, sy + 6), (sx - 2, sy + 2), (sx - 6, sy), (sx - 2, sy - 2)], fill=(255, 210, 60))
    d.rectangle([w * 0.12, h * 0.78, w * 0.88, h * 0.86], fill=(90, 70, 50))
    d.rectangle([w * 0.12, h * 0.78, w * 0.88, h * 0.80], fill=(200, 170, 120))
    return img


def ill_hormuz(w, h):
    img, d = layer(w, h, (40, 90, 120))
    d.rectangle([0, 0, w, h * 0.45], fill=(250, 200, 90))
    d.ellipse([w * 0.68, h * 0.06, w * 0.88, h * 0.26], fill=(255, 230, 150))
    # sea
    d.rectangle([0, h * 0.55, w, h], fill=(28, 70, 100))
    for yy in (0.62, 0.74, 0.86):
        for xx in range(0, w, 34):
            d.arc([xx, int(h * yy), xx + 30, int(h * yy) + 12], 180, 360, fill=(160, 200, 220), width=2)
    # tanker
    d.polygon([(w * 0.14, h * 0.52), (w * 0.86, h * 0.52), (w * 0.80, h * 0.72), (w * 0.20, h * 0.72)], fill=(140, 40, 32))
    d.rectangle([w * 0.60, h * 0.34, w * 0.72, h * 0.52], fill=(220, 220, 210))
    d.rectangle([w * 0.30, h * 0.42, w * 0.36, h * 0.52], fill=(220, 220, 210))
    d.line([w * 0.66, h * 0.30, w * 0.66, h * 0.34], fill=(60, 60, 60), width=3)
    return img


def ill_nz(w, h):
    img, d = layer(w, h, (120, 170, 150))
    d.rectangle([0, h * 0.55, w, h], fill=(70, 120, 70))
    d.polygon([(0, h * 0.62), (w * 0.3, h * 0.40), (w * 0.6, h * 0.62)], fill=(52, 96, 58))
    d.polygon([(w * 0.45, h * 0.62), (w * 0.75, h * 0.34), (w, h * 0.62)], fill=(60, 108, 64))
    # beehive parliament: stacked tapering rings
    bx = w * 0.52
    for i, rw in enumerate([0.30, 0.26, 0.21, 0.16, 0.11]):
        y0 = h * (0.86 - i * 0.115)
        d.rectangle([bx - w * rw / 2, y0, bx + w * rw / 2, y0 + h * 0.10], fill=(228, 220, 200), outline=(150, 140, 120))
    d.polygon([(bx - w * 0.05, h * 0.28), (bx, h * 0.18), (bx + w * 0.05, h * 0.28)], fill=(120, 110, 90))
    # split crack down the middle
    d.line([bx, h * 0.30, bx + 4, h * 0.86], fill=(179, 64, 42), width=3)
    return img


def ill_storm(w, h):
    img, d = layer(w, h, (70, 76, 96))
    d.ellipse([w * 0.12, h * 0.10, w * 0.48, h * 0.42], fill=(52, 56, 74))
    d.ellipse([w * 0.38, h * 0.06, w * 0.74, h * 0.38], fill=(44, 48, 64))
    d.ellipse([w * 0.60, h * 0.14, w * 0.92, h * 0.44], fill=(52, 56, 74))
    # lightning
    d.polygon([(w * 0.52, h * 0.40), (w * 0.44, h * 0.62), (w * 0.52, h * 0.62),
               (w * 0.44, h * 0.86), (w * 0.62, h * 0.56), (w * 0.53, h * 0.56)], fill=(255, 220, 60))
    # house with dark windows
    d.rectangle([w * 0.10, h * 0.66, w * 0.34, h * 0.92], fill=(150, 110, 70))
    d.polygon([(w * 0.07, h * 0.68), (w * 0.22, h * 0.52), (w * 0.37, h * 0.68)], fill=(90, 50, 40))
    d.rectangle([w * 0.15, h * 0.74, w * 0.20, h * 0.80], fill=(30, 30, 40))
    d.rectangle([w * 0.25, h * 0.74, w * 0.30, h * 0.80], fill=(30, 30, 40))
    # rain
    for x in range(8, w, 22):
        d.line([x, h * 0.48, x - 6, h * 0.60], fill=(180, 200, 230), width=2)
    return img


def ill_houthi(w, h):
    img, d = layer(w, h, (200, 120, 60))
    d.rectangle([0, h * 0.70, w, h], fill=(60, 52, 46))
    # refinery towers
    for (tx, tw, th) in [(0.10, 0.10, 0.55), (0.28, 0.08, 0.68), (0.46, 0.12, 0.48), (0.66, 0.09, 0.60)]:
        x0 = int(w * tx)
        d.rectangle([x0, h * (0.95 - th), x0 + int(w * tw), h * 0.95], fill=(90, 80, 72))
        d.rectangle([x0 - 3, h * (0.95 - th) - 6, x0 + int(w * tw) + 3, h * (0.95 - th)], fill=(70, 62, 56))
    # flame + smoke
    import math
    fx, fy = w * 0.80, h * 0.42
    d.polygon([(fx - 14, fy + 18), (fx - 4, fy - 6), (fx, fy - 22), (fx + 5, fy - 4), (fx + 15, fy + 18)], fill=(255, 140, 20))
    d.polygon([(fx - 7, fy + 18), (fx - 2, fy + 2), (fx + 2, fy - 10), (fx + 7, fy + 18)], fill=(255, 210, 60))
    d.ellipse([fx - 16, fy - 52, fx + 6, fy - 30], fill=(120, 112, 104))
    d.ellipse([fx - 4, fy - 72, fx + 20, fy - 48], fill=(140, 132, 122))
    return img


def ill_cairo(w, h):
    img, d = layer(w, h, (90, 100, 120))
    d.rectangle([0, h * 0.62, w, h], fill=(70, 66, 60))
    # tanker truck
    d.rectangle([w * 0.10, h * 0.42, w * 0.62, h * 0.66], fill=(200, 190, 170), outline=(90, 84, 74), width=2)
    d.ellipse([w * 0.14, h * 0.46, w * 0.24, h * 0.62], fill=(160, 150, 134))
    d.ellipse([w * 0.44, h * 0.46, w * 0.54, h * 0.62], fill=(160, 150, 134))
    d.rectangle([w * 0.64, h * 0.46, w * 0.86, h * 0.66], fill=(179, 64, 42))
    d.rectangle([w * 0.70, h * 0.50, w * 0.78, h * 0.58], fill=(180, 200, 220))
    for cx in (0.22, 0.44, 0.76):
        d.ellipse([w * cx - 10, h * 0.66, w * cx + 10, h * 0.86], fill=(20, 20, 24))
        d.ellipse([w * cx - 4, h * 0.72, w * cx + 4, h * 0.80], fill=(120, 120, 120))
    # flame + smoke above the tank
    fx, fy = w * 0.36, h * 0.40
    d.polygon([(fx - 16, fy + 8), (fx - 5, fy - 16), (fx, fy - 30), (fx + 6, fy - 12), (fx + 17, fy + 8)], fill=(255, 140, 20))
    d.ellipse([fx - 20, fy - 62, fx + 4, fy - 38], fill=(110, 104, 96))
    d.ellipse([fx - 2, fy - 84, fx + 24, fy - 58], fill=(130, 122, 112))
    return img


ILL = {
    "drones": ill_drones, "gaza": ill_gaza, "ebola": ill_ebola,
    "eu": ill_eu, "hormuz": ill_hormuz, "nz": ill_nz,
    "storm": ill_storm, "houthi": ill_houthi, "cairo": ill_cairo,
}

# ---------------------------------------------------------------- data
# region order and colours (counts are computed from the stories below)
REGIONS = [
    ("EUROPE", (43, 94, 167)),
    ("UKRAINE", (224, 161, 0)),
    ("MIDDLE EAST", (179, 64, 42)),
    ("AFRICA", (46, 125, 79)),
    ("ASIA", (122, 74, 158)),
    ("OCEANIA", (14, 124, 123)),
    ("N. AMERICA", (194, 94, 0)),
    ("LATIN AMERICA", (74, 124, 46)),
]
REGION_COLOR = dict(REGIONS)

BIG = [
    dict(n=1, key="drones", region="UKRAINE", tag="CONFIRMED",
         src="Kyiv Independent",
         head="RUSSIA FIRES 155 DRONES IN ONE NIGHT",
         body="83 jet Shaheds among the wave; 110 shot down, 27 sites hit, one killed in Zaporizhzhia. Estonia sounds an air alert; NATO jets scramble."),
    dict(n=2, key="gaza", region="MIDDLE EAST", tag="REPORTED",
         src="Al Jazeera",
         head="GAZA STRIKE KILLS 10, INCLUDING HAMAS OFFICIAL",
         body="Israeli strike hits Deir al-Balah. Senior Hamas official Khaled Abu Nada among the dead as the ceasefire frays."),
    dict(n=3, key="ebola", region="AFRICA", tag="CONFIRMED",
         src="WHO / Reuters",
         head="EBOLA IN CONGO: 12,021 CASES, 5,904 DEAD",
         body="Fighting in Ituri drives health workers out as the outbreak toll climbs. Vaccination teams cannot reach the worst-hit villages."),
]

SMALL = [
    dict(n=4, key="eu", region="EUROPE", tag="CONFIRMED", src="Reuters",
         head="EU SUMMIT FAILS ON BUDGET AND UKRAINE LOAN",
         body="Leaders end 12+ hours in Brussels with no deal on the 2028-34 budget or the \u20ac45bn Ukraine loan; 24 back the loan, decision slips to December."),
    dict(n=5, key="hormuz", region="MIDDLE EAST", tag="REPORTED", src="Bloomberg",
         head="TANKER HIT IN HORMUZ; BRENT NEARS $100",
         body="Attack on a tanker lifts Brent to about $97.71 a barrel; Saudi energy sites also struck. Traders brace for $100 oil."),
    dict(n=6, key="nz", region="OCEANIA", tag="CONFIRMED", src="NZ Herald",
         head="NEW ZEALAND COALITION LOSES ITS MAJORITY",
         body="The governing coalition falls to 65 of 130 seats \u2014 one short. A deadlocked parliament and a scramble for a partner follow."),
    dict(n=7, key="storm", region="N. AMERICA", tag="REPORTED", src="AP",
         head="THANKSGIVING STORM KNOCKS OUT POWER",
         body="The holiday storm cuts electricity across swathes of the US as families gather, with crews racing to restore lines."),
    dict(n=8, key="houthi", region="MIDDLE EAST", tag="CONFIRMED", src="Reuters",
         head="HOUTHI STRIKE HALTS PART OF ARAMCO JAZAN",
         body="A strike on the Saudi Aramco refinery at Jazan kills one Nepalese worker and stops part of the plant."),
    dict(n=9, key="cairo", region="AFRICA", tag="REPORTED", src="AP",
         head="CAIRO TANKER FIRE KILLS 31",
         body="A fuel tanker catches fire in the Egyptian capital; 31 people are killed in the blaze that follows."),
]

# (number, place, one-line text, region, lat, lon, jitter dx, dy in px)
ALSO = [
    (10, "SPAIN", "Election eve: polls point to a hung parliament", "EUROPE", 40.4, -3.7, 0, 0),
    (11, "VENEZUELA", "Opposition curbs lifted ahead of talks", "LATIN AMERICA", 10.5, -66.9, 0, 0),
    (12, "ASIA-PACIFIC", "Trade pact signed by regional economies", "ASIA", 1.35, 103.8, 0, 0),
    (13, "WASHINGTON", "Trump shifts on NATO, Putin at G20", "N. AMERICA", 38.9, -77.0, 6, -8),
    (14, "MECCA", "Erdogan signs the Mecca accord", "MIDDLE EAST", 21.4, 39.8, 10, 6),
    (15, "KARACHI", "Building collapse: 7 dead, 14 missing", "ASIA", 24.9, 67.0, 0, 0),
    (16, "US ARMY", "Dark Eagle hypersonic battery deployed", "N. AMERICA", 34.7, -86.6, 0, 0),
    (17, "OSLO", "Norse Atlantic grounds flights, goes bust", "EUROPE", 59.9, 10.75, 0, 0),
    (18, "BERLIN", "Bundestag passes 2027 budget, \u20ac12bn for Kyiv", "EUROPE", 52.5, 13.4, 8, 8),
    (19, "RAMSTEIN", "$622m F-16 package agreed for Ukraine", "UKRAINE", 49.4, 7.6, -10, -6),
    (20, "KYIV", "Laser downs a Russian jet drone", "UKRAINE", 50.45, 30.52, 10, 10),
    (21, "TATARSTAN", "Ukraine hits Subkhankulovo, Slavyansk oil sites", "UKRAINE", 54.9, 52.3, 0, 0),
    (22, "BEIJING", "Five-year defence education plan unveiled", "ASIA", 39.9, 116.4, 0, 0),
    (23, "TAIPEI", "Local elections open on Saturday", "ASIA", 25.0, 121.6, 0, 0),
    (24, "BRASILIA", "Lula names Trabuco finance minister", "LATIN AMERICA", -15.8, -47.9, 0, 0),
    (25, "MYANMAR", "Junta rejects ICJ Rohingya ruling", "ASIA", 19.75, 96.1, 0, 0),
    (26, "PYONGYANG", "North Korea expands tactical nuclear force", "ASIA", 39.0, 125.75, 0, 0),
    (27, "BELGRADE", "Serbia sets presidential vote for 27 Dec", "EUROPE", 44.8, 20.5, -8, 8),
    (28, "FRANKFURT", "ECB minutes hint at another rate rise", "EUROPE", 50.1, 8.7, -4, -10),
    (29, "PHOENIX", "Trump to visit TSMC site on 4 December", "N. AMERICA", 33.45, -112.07, 0, 0),
    (30, "LONDON", "UK calls up 100,000 reservists; flu jabs widen", "EUROPE", 51.5, -0.12, -12, -8),
    (31, "KUWAIT", "Kuwait recalls its envoy from Iran", "MIDDLE EAST", 29.4, 47.98, 8, -6),
    (32, "BEIRUT", "Israel strikes southern Lebanon", "MIDDLE EAST", 33.9, 35.5, -6, 8),
    (33, "CAIRO", "Egypt negotiates for 100 FA-50 jets", "AFRICA", 30.0, 31.2, 10, -8),
    (34, "NIAMEY", "ISIS kills 13 Niger soldiers", "AFRICA", 13.5, 2.1, 0, 0),
    (35, "SEOUL", "South Korea returns six North defectors", "ASIA", 37.57, 126.98, 0, 0),
    (36, "MOSCOW", "FSB widens sensitive data; Arctic plan to 2035", "EUROPE", 55.75, 37.6, 6, 0),
    (37, "KYIV", "Partners pledge \u20ac70m to clear Ukraine mines", "UKRAINE", 50.45, 30.52, -8, -10),
    (38, "GULF OF OMAN", "US 'neutralises' a cargo ship", "MIDDLE EAST", 24.5, 58.5, 0, 0),
    (39, "OTTAWA", "Canada: US cars 40% of imports; 25% duty", "N. AMERICA", 45.4, -75.7, 0, 0),
    (40, "US AIR FORCE", "Cyber breach confirmed at the Air Force", "N. AMERICA", 38.8, -104.8, 0, 0),
]

UTC_EVENTS = [
    ("01:30", "155 drones"),
    ("05:40", "Gaza: 10 dead"),
    ("09:15", "EU summit fails"),
    ("12:05", "Brent $97.71"),
    ("14:20", "NZ 65\u201365"),
    ("18:45", "Jazan hit"),
    ("21:10", "Cairo: 31 dead"),
]

# simplified continent coastlines: (lon, lat) polygons
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-65, 60), (-55, 47), (-70, 42), (-80, 32), (-97, 26), (-105, 20), (-95, 16), (-85, 12), (-80, 9), (-95, 15), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-25, 76), (-40, 80), (-55, 75), (-60, 70)],
    [(-80, 9), (-75, 10), (-62, 10), (-52, 5), (-50, 0), (-40, -5), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -45), (-70, -55), (-73, -40), (-73, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (30, 70), (25, 71), (18, 69), (12, 65), (5, 60), (5, 58), (0, 51), (-5, 50), (-10, 44), (-9, 37)],
    [(30, 70), (40, 68), (60, 69), (70, 72), (90, 75), (110, 76), (130, 72), (160, 70), (178, 66), (170, 60), (162, 55), (158, 50), (142, 45), (140, 40), (130, 35), (127, 33), (120, 30), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (80, 15), (75, 8), (70, 20), (60, 25), (50, 28), (45, 30), (40, 35), (35, 36), (30, 36)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (140, -38), (147, -39), (150, -37), (153, -27), (150, -22), (146, -19), (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41), (143, 42), (141, 44)],
    [(167, -45), (170, -42), (174, -39), (176, -38), (178, -37), (175, -41), (172, -43), (168, -46)],
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer double border
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    d.rectangle([11, 11, W - 12, H - 12], outline=INK, width=1)

    y = 18
    # ---- masthead
    f_title = font(SERIF_B, 54)
    title = "The World Today"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, y), title, font=f_title, fill=INK)
    y += 62
    f_sub = font(SERIF, 15)
    sub = "A day of drones, fire and a vote that split a nation"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, y), sub, font=f_sub, fill=(70, 60, 50))
    y += 22
    f_date = font(SANS_B, 13)
    date_line = "FRIDAY 27 NOVEMBER 2026  \u00b7  ONE DAY, ONE PAGE, FORTY STORIES"
    tw = d.textlength(date_line, font=f_date)
    d.text(((W - tw) / 2, y), date_line, font=f_date, fill=BRICK)
    y += 22
    d.line([M, y, W - M, y], fill=INK, width=3)
    y += 4
    d.line([M, y, W - M, y], fill=INK, width=1)
    y += 8

    # ---- THE DAY IN UTC strip
    utc_y0 = y
    f_lab = font(SANS_B, 11)
    d.text((M, utc_y0 + 2), "THE DAY IN UTC", font=f_lab, fill=NAVY)
    d.text((M, utc_y0 + 16), "first reports, approx.", font=font(SANS, 8), fill=GREY)
    ax_x0, ax_x1 = 190, W - M
    ax_y = utc_y0 + 22
    d.line([ax_x0, ax_y, ax_x1, ax_y], fill=INK, width=2)
    for hh in (0, 4, 8, 12, 16, 20, 24):
        x = ax_x0 + (ax_x1 - ax_x0) * hh / 24
        d.line([x, ax_y - 3, x, ax_y + 3], fill=INK, width=1)
        lab = "%02d:00" % hh
        f_t = font(SANS, 8)
        d.text((x - d.textlength(lab, font=f_t) / 2, ax_y + 5), lab, font=f_t, fill=GREY)
    for i, (t, label) in enumerate(UTC_EVENTS):
        hh, mm = int(t[:2]), int(t[3:])
        x = ax_x0 + (ax_x1 - ax_x0) * (hh + mm / 60) / 24
        d.ellipse([x - 4, ax_y - 4, x + 4, ax_y + 4], fill=BRICK, outline=(255, 255, 255), width=1)
        f_e = font(SANS, 8)
        tw = d.textlength(label, font=f_e)
        lx = min(max(x - tw / 2, ax_x0), ax_x1 - tw)
        if i % 2 == 0:
            d.text((lx, ax_y - 13), label, font=f_e, fill=INK)
        else:
            d.text((lx, ax_y - 13), label, font=f_e, fill=INK)
    y = utc_y0 + 40

    # ---- THE DAY IN NUMBERS (counts computed from the data)
    counts = {}
    for _, _, _, reg, _, _, _, _ in ALSO:
        counts[reg] = counts.get(reg, 0) + 1
    for s in BIG + SMALL:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    n_regions = len([r for r in counts if counts[r] > 0])
    numbers = [
        ("40", "STORIES"),
        (str(n_regions), "REGIONS"),
        ("155", "DRONES"),
        ("12,021", "EBOLA CASES"),
        ("31", "CAIRO DEAD"),
        ("65\u201365", "NZ SPLIT"),
    ]
    num_y0 = y
    num_h = 46
    panel(d, M, num_y0, W - M, num_y0 + num_h, fill=NAVY, outline=NAVY)
    cell_w = CW / 6
    for i, (val, lab) in enumerate(numbers):
        cx = M + cell_w * (i + 0.5)
        if i:
            d.line([M + cell_w * i, num_y0 + 6, M + cell_w * i, num_y0 + num_h - 6], fill=(120, 130, 160), width=1)
        f_v = fit_font(d, val, SANS_B, 26, cell_w - 12)
        tw = d.textlength(val, font=f_v)
        d.text((cx - tw / 2, num_y0 + 3), val, font=f_v, fill=(255, 255, 255))
        f_l = font(SANS_B, 9)
        tw = d.textlength(lab, font=f_l)
        d.text((cx - tw / 2, num_y0 + 31), lab, font=f_l, fill=(200, 205, 220))
    y = num_y0 + num_h + 8

    # ---- 3 big heroes
    big_y0 = y
    big_h = 222
    col_w = (CW - 20) // 3
    for i, s in enumerate(BIG):
        x0 = M + i * (col_w + 10)
        x1 = x0 + col_w - 1
        panel(d, x0, big_y0, x1, big_y0 + big_h, fill=PANEL)
        ill = ILL[s["key"]](col_w - 2, 112)
        img.paste(ill, (x0 + 1, big_y0 + 1))
        if i == 0:
            ribbon = "TOP STORY"
            f_r = font(SANS_B, 10)
            rw = d.textlength(ribbon, font=f_r) + 14
            d.rectangle([x0 + 1, big_y0 + 1, x0 + 1 + rw, big_y0 + 19], fill=BRICK)
            d.text((x0 + 8, big_y0 + 4), ribbon, font=f_r, fill=(255, 255, 255))
        num_badge(d, x0 + 18, big_y0 + 98, s["n"])
        tx = x0 + 8
        ty = big_y0 + 118
        f_h = fit_font(d, s["head"], SANS_B, 15, col_w - 16)
        ty, _ = draw_wrapped(d, s["head"], f_h, tx, ty, col_w - 16, INK, leading=18)
        ty += 2
        f_b = font(SANS, 10)
        ty, _ = draw_wrapped(d, s["body"], f_b, tx, ty, col_w - 16, (60, 56, 48), leading=13)
        tag = "%s \u00b7 %s \u00b7 %s" % (s["region"], s["tag"], s["src"])
        f_t = fit_font(d, tag, SANS_B, 9, col_w - 16)
        d.text((tx, big_y0 + big_h - 16), tag, font=f_t, fill=REGION_COLOR[s["region"]])
    y = big_y0 + big_h + 6

    # ---- 6 small heroes, 2 rows x 3 cols
    sm_h = 102
    for row in range(2):
        for col in range(3):
            s = SMALL[row * 3 + col]
            x0 = M + col * (col_w + 10)
            x1 = x0 + col_w - 1
            y0 = y + row * (sm_h + 6)
            panel(d, x0, y0, x1, y0 + sm_h, fill=PANEL)
            iw = 116
            ill = ILL[s["key"]](iw - 2, sm_h - 2)
            img.paste(ill, (x0 + 1, y0 + 1))
            num_badge(d, x0 + 15, y0 + 15, s["n"], r=11)
            tx = x0 + iw + 6
            twd = x1 - tx - 6
            f_h = fit_font(d, s["head"], SANS_B, 12, twd)
            ty, _ = draw_wrapped(d, s["head"], f_h, tx, y0 + 6, twd, INK, leading=14)
            ty += 2
            f_b = font(SANS, 9)
            _, nlines = draw_wrapped(d, s["body"], f_b, tx, ty, twd, (60, 56, 48), leading=12)
            tag = "%s \u00b7 %s" % (s["region"], s["src"])
            f_t = fit_font(d, tag, SANS_B, 8, twd)
            d.text((tx, y0 + sm_h - 14), tag, font=f_t, fill=REGION_COLOR[s["region"]])
    y = y + 2 * sm_h + 6 + 6

    # ---- bottom: map (left) + ALSO list (right)
    bot_y0 = y
    bot_y1 = 928
    map_x0, map_x1 = M, 368
    also_x0, also_x1 = 378, W - M
    f_sec = font(SANS_B, 12)
    d.text((map_x0, bot_y0), "WHERE IT HAPPENED", font=f_sec, fill=NAVY)
    d.text((also_x0, bot_y0), "ALSO ON FRIDAY 27 NOVEMBER", font=f_sec, fill=NAVY)
    d.line([map_x0, bot_y0 + 17, map_x1, bot_y0 + 17], fill=INK, width=2)
    d.line([also_x0, bot_y0 + 17, also_x1, bot_y0 + 17], fill=INK, width=2)

    # map box
    map_bx0, map_by0 = map_x0, bot_y0 + 22
    map_bx1, map_by1 = map_x1, bot_y0 + 182
    panel(d, map_bx0, map_by0, map_bx1, map_by1, fill=SEA, outline=INK)
    mw, mh = map_bx1 - map_bx0, map_by1 - map_by0

    def proj(lon, lat):
        x = map_bx0 + (lon + 180) / 360 * mw
        yy = map_by0 + (83 - lat) / (83 + 58) * mh
        return x, yy

    # graticule
    for lon in range(-150, 181, 30):
        x, _ = proj(lon, 0)
        d.line([x, map_by0, x, map_by1], fill=(190, 200, 198), width=1)
    for lat in (-30, 0, 30, 60):
        _, yy = proj(0, lat)
        d.line([map_bx0, yy, map_bx1, yy], fill=(190, 200, 198), width=1)
    # continents
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    # dots: all 40 stories (heroes + ALSO)
    dots = []
    hero_coords = {
        1: (50.45, 30.52, 6, -8), 2: (31.5, 34.47, -8, 6), 3: (0.5, 29.0, 0, 0),
        4: (50.85, 4.35, -10, -8), 5: (26.5, 56.3, 6, -4), 6: (-41.3, 174.8, 0, 0),
        7: (40.0, -75.0, 8, 4), 8: (16.9, 42.55, 8, 8), 9: (30.0, 31.2, -8, -8),
    }
    for s in BIG + SMALL:
        lat, lon, jx, jy = hero_coords[s["n"]]
        dots.append((s["n"], s["region"], lat, lon, jx, jy))
    for (n, place, _t, reg, lat, lon, jx, jy) in ALSO:
        dots.append((n, reg, lat, lon, jx, jy))
    for (n, reg, lat, lon, jx, jy) in dots:
        x, yy = proj(lon, lat)
        x += jx
        yy += jy
        x = min(max(x, map_bx0 + 8), map_bx1 - 8)
        yy = min(max(yy, map_by0 + 8), map_by1 - 8)
        r = 6
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=REGION_COLOR[reg], outline=(255, 255, 255), width=1)
        f_n = font(SANS_B, 7)
        tw = d.textlength(str(n), font=f_n)
        d.text((x - tw / 2, yy - 4), str(n), font=f_n, fill=(255, 255, 255))

    # REGION INDEX legend under the map
    leg_y = map_by1 + 6
    d.text((map_x0, leg_y), "REGION INDEX", font=font(SANS_B, 10), fill=NAVY)
    leg_y += 14
    leg_rows = [(name, counts.get(name, 0)) for name, _ in REGIONS]
    for i, (name, cnt) in enumerate(leg_rows):
        col = i % 2
        row = i // 2
        lx = map_x0 + col * 172
        ly = leg_y + row * 12
        d.ellipse([lx, ly + 1, lx + 10, ly + 11], fill=REGION_COLOR[name])
        f_l = font(SANS_B, 9)
        d.text((lx + 14, ly), "%s \u00b7 %d" % (name, cnt), font=f_l, fill=INK)

    # ALSO list: 31 items, 2 columns
    also_y = bot_y0 + 22
    row_h = (bot_y1 - also_y) / 16
    cols = [ALSO[:16], ALSO[16:]]
    col_w2 = (also_x1 - also_x0 - 12) // 2
    for ci, items in enumerate(cols):
        cx = also_x0 + ci * (col_w2 + 12)
        for ri, (n, place, text, _reg, _la, _lo, _jx, _jy) in enumerate(items):
            ry = also_y + ri * row_h
            f_n = font(SANS_B, 10)
            num = "%d." % n
            d.text((cx, ry), num, font=f_n, fill=BRICK)
            nx = cx + d.textlength("40. ", font=f_n) + 1
            line = "%s \u2014 %s" % (place, text)
            f_t = font(SANS, 10)
            if d.textlength(line, font=f_t) > (cx + col_w2 - nx):
                f_t = font(SANS, 9)
            if d.textlength(line, font=f_t) > (cx + col_w2 - nx):
                while d.textlength(line + "\u2026", font=f_t) > (cx + col_w2 - nx) and len(line) > 8:
                    line = line[:-1]
                line = line + "\u2026"
            d.text((nx, ry), line, font=f_t, fill=INK)

    # ---- DATE CHECK bar
    y = 932
    panel(d, M, y, W - M, y + 26, fill=(232, 224, 198), outline=INK)
    dc = ("DATE CHECK \u2014 Set aside as not 27 Nov: the 26 Nov EU budget preview; the Thanksgiving travel forecast. "
          "Still unconfirmed at press time: final tolls in Cairo and Gaza may rise.")
    f_dc = fit_font(d, dc, SANS, 10, CW - 16)
    d.text((M + 8, y + 7), dc, font=f_dc, fill=INK)

    # ---- footer
    y = 964
    d.line([M, y, W - M, y], fill=INK, width=3)
    y += 4
    d.line([M, y, W - M, y], fill=INK, width=1)
    y += 6
    f_g = font(SERIF_B, 13)
    g = "Every story on this page happened or was first reported on Friday 27 November 2026."
    tw = d.textlength(g, font=f_g)
    d.text(((W - tw) / 2, y), g, font=f_g, fill=INK)
    y += 17
    f_s = font(SANS, 9)
    sline = "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 Al Jazeera \u00b7 Bloomberg \u00b7 The Guardian \u00b7 NZ Herald \u00b7 Kyiv Independent \u00b7 WHO \u00b7 UN OCHA"
    tw = d.textlength(sline, font=f_s)
    d.text(((W - tw) / 2, y), sline, font=f_s, fill=GREY)
    y += 12
    f_c = font(SANS, 8)
    cline = "THE WORLD TODAY \u2014 a one-day newspaper drawn entirely in code \u00b7 40 stories \u00b7 8 regions \u00b7 No photograph, every picture drawn"
    tw = d.textlength(cline, font=f_c)
    d.text(((W - tw) / 2, y), cline, font=f_c, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    build()
