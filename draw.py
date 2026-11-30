#!/usr/bin/env python3
"""Render the 29 Nov 2026 world-news front page, 1024x1024, deterministic.

Angle b45: GIANT MAP LEFT HALF. The left half of the page is one big
WHERE IT HAPPENED map with 13 numbered pins; the right half holds the
Spain hero on top and a 6-number KPI strip below it; cards 2-13 sit in a
4x3 grid under both columns, then the 30-brief ALSO list, a red DATE CHECK
box and the HOW SURE footer. All facts come from the verified canon of
43 stories (13 drawn cards + 30 briefs, 12 regions).
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---- palette: deep navy masthead + warm paper, dark map sea ----
NAVY = (13, 34, 64)
NAVY2 = (24, 58, 102)
PAPER = (250, 246, 236)
PAPER2 = (244, 238, 226)
INK = (26, 26, 26)
MUTED = (90, 86, 78)
RED = (196, 30, 30)
RED_DK = (160, 22, 22)
BLUE = (31, 95, 168)
GREEN = (34, 120, 66)
GOLD = (176, 124, 22)
TEAL = (14, 110, 110)
SEA = (203, 222, 236)
LAND = (232, 214, 172)
LAND_LN = (190, 168, 120)
WHITE = (255, 255, 255)
CREAM = (250, 240, 214)
CARD_BG = (255, 255, 255)
LINE = (200, 190, 170)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    for cand in (os.path.join(FONT_DIR, name), name):
        try:
            return ImageFont.truetype(cand, size)
        except Exception:
            continue
    return ImageFont.load_default()


F_SERIF = "DejaVuSerif-Bold.ttf"
F_SERIF_IT = "DejaVuSerif-Italic.ttf"
F_SANS = "DejaVuSans.ttf"
F_SANS_B = "DejaVuSans-Bold.ttf"
F_SANS_OB = "DejaVuSans-BoldOblique.ttf"


def wrap(d, text, fnt, max_w):
    """Greedy word wrap, returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, fnt, fill=INK, anchor="la"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


def fit_lines(d, lines, fnt, max_w):
    out = []
    for ln in lines:
        out.extend(wrap(d, ln, fnt, max_w))
    return out

# ---- canon data: 13 drawn cards (1 hero + 12) ----
# (num, badge, badge_fill, kicker, headline, detail, source, callout, scene)
CARDS = [
    (2, "CLAIM", RED, "MIDDLE EAST · Hormuz",
     "Iran's Guards say 3 tankers hit mines in Hormuz",
     "US says main lanes are clear. Sun 29 Nov.",
     "Tasnim · Al Jazeera · CENTCOM", "3 TANKERS, IRAN SAYS", "hormuz"),
    (3, "CONFIRMED", BLUE, "EASTERN EUROPE · Kyiv",
     "Zelensky offers a ceasefire on the current front line",
     "\u201cA very careful compromise,\u201d he says. 08:00 UTC.",
     "Al Jazeera · Kyiv Post", "CEASEFIRE OFFER", "kyiv"),
    (4, "OFFICIAL", NAVY2, "SPACE · Inner Mongolia",
     "Shenzhou-23 lands with Pakistan's first astronaut",
     "189 days in orbit for two of three crew. 21:21 UTC.",
     "Xinhua · CMSA · RTHK", "LANDED 21:21 UTC", "shenzhou"),
    (5, "OFFICIAL", NAVY2, "EUROPE · Bern",
     "Swiss voters ease limits on arms exports",
     "54.3% yes in the national referendum. 11:00 UTC.",
     "swissinfo · AFP", "54.3% YES", "bern"),
    (6, "OFFICIAL", NAVY2, "MIDDLE EAST · Jerusalem",
     "Israel backs pilot deployment of Gaza stabilisation force",
     "Its task: disarm Hamas. Ben-Gvir votes no.",
     "France 24 · CNBC · Arab News", "PILOT APPROVED", "jerusalem"),
    (7, "CONFIRMED", BLUE, "SOUTH ASIA · Kohlu",
     "Gunmen kill 11 coal miners in Balochistan",
     "11 dead, taken from two trucks, police say.",
     "Reuters · Dawn · Arab News", "11 MINERS KILLED", "kohlu"),
    (8, "REPORTED", GOLD, "AFRICA · W. Kordofan",
     "Drone strikes kill 14 civilians in Sudan",
     "14 dead: 8 in a car, 6 in a restaurant.",
     "AFP · Sudan Tribune", "14 KILLED", "sudan"),
    (9, "OFFICIAL", NAVY2, "EUROPE · Crete",
     "Crete sees 2,027 migrant arrivals in one day",
     "2,027 in 24 h, most this year, minister says.",
     "Kathimerini · AA · Greek Herald", "2,027 ARRIVALS", "crete"),
    (10, "CONFIRMED", BLUE, "SOUTH ASIA · Shariatpur",
     "Lockdown clashes kill 2 in Bangladesh",
     "2 dead as Awami League lockdown begins.",
     "Dhaka Tribune · TBS · ANI", "2 KILLED", "bangladesh"),
    (11, "OFFICIAL", NAVY2, "EUROPE · Bologna",
     "Italy beat Spain to win a 4th straight Davis Cup",
     "Italy 2-1 Spain, their 4th title in a row.",
     "ITF · Tennis Majors", "ITALY 2-1 SPAIN", "bologna"),
    (12, "CONFIRMED", BLUE, "LATIN AMERICA · Quito",
     "Ecuador votes early for mayors; Quito mayor Mu\u00f1oz leads",
     "39.9% for Mu\u00f1oz; 79% of tallies counted.",
     "Primicias · Vistazo · Extra", "PARTIAL COUNT", "quito"),
    (13, "OFFICIAL", NAVY2, "N. AMERICA · Cape Canaveral",
     "SpaceX launches Cygnus XL cargo ship to the ISS",
     "About 11,000 lb of cargo; due at ISS 1 Dec.",
     "NASA · SpaceX · Space.com", "LAUNCHED 15:47 UTC", "canaveral"),
]

# ---- ALSO: briefs 14-43, one line each with source ----
BRIEFS = [
    "14  Kyiv: 101 of 140 Russian drones downed (Air Force)",
    "15  Ukraine: Russian strikes kill at least 3 (AP)",
    "16  Moscow: says it downed 1,017 drones \u2014 CLAIM (MoD)",
    "17  Russia: drones hit a rubber factory (Kyiv Independent)",
    "18  Albania: second day of street clashes (Euronews)",
    "19  Moldova: Gagauzia elects a governor (Moldova 1)",
    "20  Vatican: Pope Leo XIV opens Advent (Vatican News)",
    "21  Football: Arsenal 2-2 Man City (Premier League)",
    "22  Rugby: France beat South Africa 40-34 (AP)",
    "23  MotoGP: Fernandez wins in Valencia (MotoGP)",
    "24  Chess: Sindarov leads Gukesh 3-2 in Geneva (FIDE)",
    "25  Israel: Netanyahu-Eisenkot talks fail (Reuters)",
    "26  Riyadh: says it downed 3 missiles \u2014 CLAIM (Coalition)",
    "27  Pakistan: to send troops to Saudi Arabia (AP)",
    "28  Gulf: US says it hit Iran mine boat \u2014 CLAIM (CENTCOM)",
    "29  Iran: says US drone hit a fishing boat \u2014 CLAIM (Xinhua)",
    "30  Jordan: church attack toll rises to 10 (Petra)",
    "31  OPEC+: puts off 2027 quotas until June (OPEC)",
    "32  Formula 1: Antonelli wins Qatar Grand Prix (F1)",
    "33  Kazakhstan: council elections, 58.6% turnout (CEC)",
    "34  Libya: recalls its ambassador to Ukraine (AA)",
    "35  Algeria: FLN leads local election results (ANIE)",
    "36  DR Congo: Ebola deaths pass 6,000 (AFP)",
    "37  Karachi: building collapse toll rises to 16 (Dawn)",
    "38  India: highway crash kills 13 pilgrims (Police)",
    "39  Seoul: Kim-Xi summit not confirmed (Korea Times)",
    "40  China: rocket puts 4 satellites in orbit (Xinhua)",
    "41  Cricket: NZ lead India by 243 runs (Cricinfo)",
    "42  United States: storms delay over 5,000 flights (AP)",
    "43  Skiing: Shiffrin's 100th slalom podium (AP)",
]

KPI = [
    ("186", "seats \u2014 Spain's right wins"),
    ("3", "tankers \u2014 Hormuz, Iran says"),
    ("1,246", "drones claimed downed"),
    ("2,027", "arrivals \u2014 Crete in one day"),
    ("54.3%", "yes \u2014 Swiss arms vote"),
    ("6,000", "Ebola deaths \u2014 DR Congo"),
]

UTC_STRIP = [
    ("08:00", "Zelensky ceasefire offer"),
    ("11:00", "Swiss polls shut"),
    ("15:47", "Cygnus launch"),
    ("19:00", "Spain polls shut"),
    ("21:21", "Shenzhou lands"),
    ("22:00", "Italy win Davis Cup"),
]

REGIONS = [
    ("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5),
    ("South Asia", 4), ("Africa", 4), ("North America", 3),
    ("East Asia", 2), ("Asia-Pacific", 1), ("Latin America", 1),
    ("Central Asia", 1), ("Global", 1), ("Oceania", 1),
]

# map pins: (num, lon, lat, label, dx, dy) dx/dy nudge the pin so crowded
# European pins do not sit on top of each other; a thin leader joins them.
PINS = [
    (1, -3.7, 40.4, "Madrid", -14, -8),
    (2, 56.5, 26.5, "Hormuz", 10, 10),
    (3, 30.5, 50.4, "Kyiv", 12, -10),
    (4, 111.0, 42.0, "Inner Mongolia", 0, -12),
    (5, 7.4, 46.9, "Bern", -16, 6),
    (6, 35.2, 31.8, "Jerusalem", 10, 8),
    (7, 69.9, 29.9, "Kohlu", 0, 12),
    (8, 28.0, 12.0, "W. Kordofan", -12, 10),
    (9, 25.0, 35.2, "Crete", 0, 12),
    (10, 90.4, 23.2, "Shariatpur", 0, 12),
    (11, 11.3, 44.5, "Bologna", 14, 8),
    (12, -78.5, -0.2, "Quito", -12, -10),
    (13, -80.5, 28.4, "Cape Canaveral", -14, 10),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-65, 60),
     (-55, 52), (-60, 45), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-77, 4), (-72, -5), (-80, -15), (-70, -23), (-58, -35),
     (-65, -45), (-68, -52), (-70, -55), (-60, -40), (-48, -28), (-40, -20),
     (-35, -8), (-50, 0), (-60, 5), (-75, 10)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -29),
     (25, -34), (18, -35), (12, -18), (9, 4), (-8, 5), (-13, 8)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (28, 65), (25, 70),
     (20, 70), (15, 68), (12, 65), (5, 60), (0, 58), (-5, 50), (-2, 44),
     (-9, 37)],
    [(30, 62), (40, 68), (60, 70), (80, 73), (100, 77), (120, 73),
     (140, 72), (160, 70), (178, 66), (170, 60), (162, 55), (158, 50),
     (142, 45), (140, 38), (130, 35), (127, 33), (122, 30), (120, 25),
     (110, 20), (108, 10), (105, 2), (100, 8), (95, 15), (90, 22),
     (85, 20), (80, 13), (77, 8), (75, 12), (70, 20), (66, 25), (60, 25),
     (57, 26), (52, 28), (50, 30), (48, 30), (44, 29), (40, 32), (36, 36),
     (30, 36), (28, 41), (30, 45), (28, 50)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
     (130, -13), (126, -14), (122, -17), (118, -20)],
]

# ---- mini-scenes: small drawn pictures, one per card ----
def scene_sky(d, box, top, bot):
    d.rectangle(box, fill=top)
    d.rectangle([box[0], box[1] + (box[3] - box[1]) // 2, box[2], box[3]], fill=bot)


def scene_parliament(d, box):
    scene_sky(d, box, (168, 205, 232), (214, 226, 238))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # ground + steps
    d.rectangle([x0, y1 - h * 0.22, x1, y1], fill=(196, 188, 168))
    # columns
    for i in range(5):
        cx = x0 + w * (0.18 + i * 0.16)
        d.rectangle([cx - 3, y0 + h * 0.42, cx + 3, y1 - h * 0.22], fill=(240, 234, 220))
    # roof triangle + dome
    d.polygon([(x0 + w * 0.10, y0 + h * 0.42), (x0 + w * 0.90, y0 + h * 0.42),
               (x0 + w * 0.50, y0 + h * 0.16)], fill=(214, 200, 170))
    d.pieslice([x0 + w * 0.44, y0 + h * 0.02, x0 + w * 0.56, y0 + h * 0.30],
               180, 360, fill=(150, 40, 40))
    # flag
    d.rectangle([x1 - 16, y0 + 4, x1 - 4, y0 + 12], fill=(198, 40, 40))
    d.rectangle([x1 - 16, y0 + 12, x1 - 4, y0 + 16], fill=(240, 200, 40))


def scene_seats(d, box):
    """Semicircle seat chart: PP blue 132, Vox green 52, PSOE red 116, others grey."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, y1 - 4
    import math
    segs = [(BLUE, 132), (GREEN, 52), ((150, 150, 150), 48), (RED, 116)]
    total = 350.0
    a0 = 180.0
    for col, n in segs:
        a1 = a0 + 180.0 * n / total
        d.pieslice([cx - 52, cy - 52, cx + 52, cy + 52], a0, a1, fill=col)
        a0 = a1
    d.pieslice([cx - 26, cy - 26, cx + 26, cy + 26], 180, 360, fill=(250, 246, 236))
    d.text((cx, cy - 8), "186", font=font(F_SANS_B, 15), fill=INK, anchor="mm")


def scene_hormuz(d, box):
    scene_sky(d, box, (140, 180, 210), (40, 90, 130))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(28, 70, 110))
    for i, fx in enumerate((0.14, 0.46, 0.76)):
        hx = x0 + w * fx
        d.rectangle([hx - 16, y0 + h * 0.44, hx + 16, y0 + h * 0.60], fill=(60, 60, 60))
        d.rectangle([hx - 4, y0 + h * 0.30, hx + 4, y0 + h * 0.44], fill=(90, 90, 90))
    for mx, my in ((0.30, 0.72), (0.62, 0.80), (0.88, 0.70)):
        d.ellipse([x0 + w * mx - 3, y0 + h * my - 3, x0 + w * mx + 3, y0 + h * my + 3],
                  fill=(30, 30, 30), outline=(240, 200, 60), width=1)


def scene_kyiv(d, box):
    scene_sky(d, box, (120, 170, 220), (250, 210, 110))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # dove
    d.ellipse([x0 + w * 0.34, y0 + h * 0.30, x0 + w * 0.58, y0 + h * 0.55], fill=WHITE)
    d.ellipse([x0 + w * 0.52, y0 + h * 0.22, x0 + w * 0.64, y0 + h * 0.38], fill=WHITE)
    d.polygon([(x0 + w * 0.60, y0 + h * 0.28), (x0 + w * 0.72, y0 + h * 0.32),
               (x0 + w * 0.60, y0 + h * 0.36)], fill=(230, 160, 40))
    d.polygon([(x0 + w * 0.34, y0 + h * 0.40), (x0 + w * 0.16, y0 + h * 0.18),
               (x0 + w * 0.26, y0 + h * 0.48)], fill=WHITE)
    # olive branch
    d.line([x0 + w * 0.62, y0 + h * 0.72, x0 + w * 0.86, y0 + h * 0.60],
           fill=GREEN, width=2)
    for t in (0.25, 0.5, 0.75):
        px = x0 + w * (0.62 + 0.24 * t)
        py = y0 + h * (0.72 - 0.12 * t)
        d.ellipse([px - 4, py - 2, px + 4, py + 2], fill=GREEN)


def scene_shenzhou(d, box):
    scene_sky(d, box, (30, 40, 80), (200, 150, 90))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y1 - h * 0.18, x1, y1], fill=(170, 120, 70))
    d.pieslice([x0 + w * 0.30, y0 + h * 0.06, x0 + w * 0.70, y0 + h * 0.46],
               180, 360, fill=(220, 80, 60))
    d.line([x0 + w * 0.32, y0 + h * 0.26, x0 + w * 0.46, y0 + h * 0.52], fill=WHITE, width=1)
    d.line([x0 + w * 0.68, y0 + h * 0.26, x0 + w * 0.54, y0 + h * 0.52], fill=WHITE, width=1)
    d.rounded_rectangle([x0 + w * 0.42, y0 + h * 0.50, x0 + w * 0.58, y0 + h * 0.72],
                        radius=4, fill=(240, 240, 240), outline=NAVY, width=1)
    for sx, sy in ((0.12, 0.20), (0.85, 0.14), (0.90, 0.34)):
        d.ellipse([x0 + w * sx - 1, y0 + h * sy - 1, x0 + w * sx + 1, y0 + h * sy + 1],
                  fill=WHITE)


def scene_bern(d, box):
    scene_sky(d, box, (190, 210, 225), (225, 225, 220))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # ballot box
    d.rectangle([x0 + w * 0.30, y0 + h * 0.42, x0 + w * 0.70, y0 + h * 0.86],
                fill=(120, 60, 60))
    d.rectangle([x0 + w * 0.26, y0 + h * 0.34, x0 + w * 0.74, y0 + h * 0.44],
                fill=(90, 40, 40))
    d.rectangle([x0 + w * 0.44, y0 + h * 0.18, x0 + w * 0.56, y0 + h * 0.36],
                fill=WHITE, outline=NAVY, width=1)
    # swiss cross flag
    d.rectangle([x0 + w * 0.78, y0 + h * 0.10, x0 + w * 0.94, y0 + h * 0.34], fill=RED)
    d.rectangle([x0 + w * 0.845, y0 + h * 0.14, x0 + w * 0.875, y0 + h * 0.30], fill=WHITE)
    d.rectangle([x0 + w * 0.80, y0 + h * 0.19, x0 + w * 0.92, y0 + h * 0.25], fill=WHITE)


def scene_jerusalem(d, box):
    scene_sky(d, box, (150, 190, 225), (225, 205, 160))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y1 - h * 0.30, x1, y1], fill=(210, 190, 150))
    # dome of the rock
    d.pieslice([x0 + w * 0.38, y0 + h * 0.12, x0 + w * 0.62, y0 + h * 0.55],
               180, 360, fill=(60, 120, 170))
    d.rectangle([x0 + w * 0.38, y0 + h * 0.50, x0 + w * 0.62, y0 + h * 0.72],
                fill=(230, 220, 200))
    # wall
    d.rectangle([x0 + w * 0.08, y0 + h * 0.66, x0 + w * 0.34, y0 + h * 0.86],
                fill=(200, 180, 140))
    d.rectangle([x0 + w * 0.66, y0 + h * 0.66, x0 + w * 0.92, y0 + h * 0.86],
                fill=(200, 180, 140))


def scene_kohlu(d, box):
    scene_sky(d, box, (200, 180, 140), (150, 120, 80))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.polygon([(x0, y1), (x0 + w * 0.30, y0 + h * 0.25), (x0 + w * 0.60, y1)],
              fill=(120, 95, 60))
    d.polygon([(x0 + w * 0.45, y1), (x0 + w * 0.75, y0 + h * 0.35),
               (x1, y1)], fill=(100, 80, 50))
    d.rectangle([x0 + w * 0.10, y1 - h * 0.34, x0 + w * 0.34, y1 - h * 0.16],
                fill=(70, 70, 70))
    d.rectangle([x0 + w * 0.58, y1 - h * 0.34, x0 + w * 0.82, y1 - h * 0.16],
                fill=(90, 90, 90))
    d.ellipse([x0 + w * 0.16, y1 - h * 0.14, x0 + w * 0.22, y1 - h * 0.08], fill=(30, 30, 30))
    d.ellipse([x0 + w * 0.64, y1 - h * 0.14, x0 + w * 0.70, y1 - h * 0.08], fill=(30, 30, 30))


def scene_sudan(d, box):
    scene_sky(d, box, (220, 190, 130), (190, 150, 95))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y1 - h * 0.22, x1, y1], fill=(180, 140, 85))
    # drone
    d.ellipse([x0 + w * 0.44, y0 + h * 0.22, x0 + w * 0.56, y0 + h * 0.34], fill=(50, 50, 50))
    d.line([x0 + w * 0.38, y0 + h * 0.28, x0 + w * 0.62, y0 + h * 0.28],
           fill=(50, 50, 50), width=2)
    # smoke columns
    for fx, fh in ((0.18, 0.42), (0.80, 0.52)):
        d.polygon([(x0 + w * fx - 6, y1 - h * 0.22), (x0 + w * fx - 2, y0 + h * fh),
                   (x0 + w * fx + 6, y1 - h * 0.22)], fill=(120, 115, 110))


def scene_crete(d, box):
    scene_sky(d, box, (140, 185, 220), (40, 100, 150))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.60, x1, y1], fill=(30, 85, 135))
    d.ellipse([x0 + w * 0.30, y0 + h * 0.44, x0 + w * 0.70, y0 + h * 0.66],
              fill=(90, 60, 40))
    for fx in (0.36, 0.44, 0.52, 0.60):
        d.ellipse([x0 + w * fx - 2, y0 + h * 0.36, x0 + w * fx + 2, y0 + h * 0.42],
                  fill=(40, 40, 40))
    d.line([x0, y0 + h * 0.72, x1, y0 + h * 0.72], fill=(200, 225, 240), width=1)
    d.line([x0, y0 + h * 0.84, x1, y0 + h * 0.84], fill=(200, 225, 240), width=1)


def scene_bangladesh(d, box):
    scene_sky(d, box, (210, 200, 180), (170, 160, 140))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y1 - h * 0.26, x1, y1], fill=(140, 130, 115))
    for fx in (0.16, 0.34, 0.52, 0.70, 0.86):
        d.ellipse([x0 + w * fx - 3, y1 - h * 0.52, x0 + w * fx + 3, y1 - h * 0.40],
                  fill=(50, 50, 50))
        d.rectangle([x0 + w * fx - 2, y1 - h * 0.42, x0 + w * fx + 2, y1 - h * 0.26],
                    fill=(70, 70, 70))
    d.polygon([(x0 + w * 0.60, y0 + h * 0.10), (x0 + w * 0.66, y0 + h * 0.30),
               (x0 + w * 0.72, y0 + h * 0.10)], fill=(200, 80, 60))


def scene_bologna(d, box):
    scene_sky(d, box, (60, 110, 160), (90, 140, 90))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(70, 130, 80))
    d.rectangle([x0 + w * 0.12, y0 + h * 0.60, x0 + w * 0.88, y0 + h * 0.92],
                fill=(40, 90, 160), outline=WHITE, width=1)
    d.line([x0 + w * 0.50, y0 + h * 0.60, x0 + w * 0.50, y0 + h * 0.92],
           fill=WHITE, width=1)
    # trophy
    d.polygon([(x0 + w * 0.44, y0 + h * 0.12), (x0 + w * 0.56, y0 + h * 0.12),
               (x0 + w * 0.54, y0 + h * 0.34), (x0 + w * 0.46, y0 + h * 0.34)],
              fill=(230, 190, 60))
    d.rectangle([x0 + w * 0.42, y0 + h * 0.34, x0 + w * 0.58, y0 + h * 0.40],
                fill=(200, 160, 40))
    d.ellipse([x0 + w * 0.72, y0 + h * 0.14, x0 + w * 0.76, y0 + h * 0.18], fill=(240, 240, 240))


def scene_quito(d, box):
    scene_sky(d, box, (150, 190, 230), (120, 160, 120))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.polygon([(x0, y1), (x0 + w * 0.25, y0 + h * 0.30), (x0 + w * 0.50, y1)],
              fill=(90, 120, 90))
    d.polygon([(x0 + w * 0.50, y1), (x0 + w * 0.78, y0 + h * 0.22),
               (x1, y1)], fill=(70, 100, 75))
    d.rectangle([x0 + w * 0.36, y0 + h * 0.52, x0 + w * 0.64, y0 + h * 0.88],
                fill=(120, 60, 60))
    d.rectangle([x0 + w * 0.32, y0 + h * 0.46, x0 + w * 0.68, y0 + h * 0.54],
                fill=(90, 40, 40))
    d.rectangle([x0 + w * 0.47, y0 + h * 0.30, x0 + w * 0.53, y0 + h * 0.48],
                fill=WHITE, outline=NAVY, width=1)


def scene_canaveral(d, box):
    scene_sky(d, box, (40, 70, 120), (200, 160, 110))
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y1 - h * 0.16, x1, y1], fill=(150, 120, 80))
    # rocket
    d.polygon([(x0 + w * 0.46, y0 + h * 0.12), (x0 + w * 0.54, y0 + h * 0.12),
               (x0 + w * 0.54, y0 + h * 0.48), (x0 + w * 0.46, y0 + h * 0.48)],
              fill=WHITE)
    d.polygon([(x0 + w * 0.46, y0 + h * 0.12), (x0 + w * 0.50, y0 + h * 0.02),
               (x0 + w * 0.54, y0 + h * 0.12)], fill=RED)
    d.polygon([(x0 + w * 0.42, y0 + h * 0.48), (x0 + w * 0.46, y0 + h * 0.40),
               (x0 + w * 0.46, y0 + h * 0.52)], fill=RED)
    d.polygon([(x0 + w * 0.58, y0 + h * 0.48), (x0 + w * 0.54, y0 + h * 0.40),
               (x0 + w * 0.54, y0 + h * 0.52)], fill=RED)
    # flame + smoke
    d.polygon([(x0 + w * 0.47, y0 + h * 0.52), (x0 + w * 0.50, y0 + h * 0.72),
               (x0 + w * 0.53, y0 + h * 0.52)], fill=(240, 160, 40))
    d.ellipse([x0 + w * 0.30, y0 + h * 0.70, x0 + w * 0.42, y0 + h * 0.84], fill=(220, 220, 220))
    d.ellipse([x0 + w * 0.58, y0 + h * 0.70, x0 + w * 0.70, y0 + h * 0.84], fill=(220, 220, 220))


SCENES = {
    "hormuz": scene_hormuz, "kyiv": scene_kyiv, "shenzhou": scene_shenzhou,
    "bern": scene_bern, "jerusalem": scene_jerusalem, "kohlu": scene_kohlu,
    "sudan": scene_sudan, "crete": scene_crete, "bangladesh": scene_bangladesh,
    "bologna": scene_bologna, "quito": scene_quito, "canaveral": scene_canaveral,
}

# ---- page assembly ----
def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SEA)
    # graticule
    for lon in range(-150, 181, 30):
        gx = x0 + (lon + 170) * (x1 - x0) / 350.0
        d.line([gx, y0, gx, y1], fill=(190, 210, 225), width=1)
    for lat in range(-60, 86, 30):
        gy = y1 - (lat + 60) * (y1 - y0) / 145.0
        d.line([x0, gy, x1, gy], fill=(190, 210, 225), width=1)
    for poly in CONTINENTS:
        pts = [(x0 + (lo + 170) * (x1 - x0) / 350.0,
                y1 - (la + 60) * (y1 - y0) / 145.0) for lo, la in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LN)
    for num, lon, lat, _lab, dx, dy in PINS:
        px = x0 + (lon + 170) * (x1 - x0) / 350.0
        py = y1 - (lat + 60) * (y1 - y0) / 145.0
        qx, qy = px + dx, py + dy
        if dx or dy:
            d.line([px, py, qx, qy], fill=NAVY, width=1)
        d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=RED, outline=WHITE, width=2)
        d.text((qx, qy), str(num), font=font(F_SANS_B, 9), fill=WHITE, anchor="mm")


def badge_chip(d, x, y, label, fill):
    f = font(F_SANS_B, 8)
    w = d.textlength(label, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], radius=3, fill=fill)
    d.text((x + w / 2, y + 6.5), label, font=f, fill=WHITE, anchor="mm")
    return w


def trunc(d, s, fnt, max_w):
    """Shorten s with an ellipsis so it fits max_w."""
    if d.textlength(s, font=fnt) <= max_w:
        return s
    while s and d.textlength(s + "\u2026", font=fnt) > max_w:
        s = s[:-1]
    return s + "\u2026"


def draw_card(d, box, card):
    num, badge, bfill, kicker, headline, detail, source, callout, scene = card
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CARD_BG, outline=LINE, width=1)
    # scene band with badge chip on it
    sbox = [x0 + 1, y0 + 1, x1 - 1, y0 + 27]
    SCENES[scene](d, sbox)
    d.ellipse([x0 + 5, y0 + 4, x0 + 19, y0 + 18], fill=NAVY, outline=WHITE, width=1)
    d.text((x0 + 12, y0 + 11), str(num), font=font(F_SANS_B, 8), fill=WHITE, anchor="mm")
    badge_chip(d, x1 - 8 - (d.textlength(badge, font=font(F_SANS_B, 8)) + 10),
               y0 + 4, badge, bfill)
    # kicker (truncated) + callout, one row
    ky = y0 + 30
    cf = font(F_SANS_B, 8)
    cw = d.textlength(callout, font=cf)
    kick = trunc(d, kicker, font(F_SANS_B, 8), (x1 - x0) - cw - 16)
    text(d, (x0 + 5, ky), kick, font(F_SANS_B, 8), fill=RED)
    text(d, (x1 - 5 - cw, ky), callout, cf, fill=bfill)
    # headline, 2 lines max
    hl = wrap(d, headline, font(F_SANS_B, 11), x1 - x0 - 10)[:2]
    hy = ky + 10
    for ln in hl:
        text(d, (x0 + 5, hy), ln, font(F_SANS_B, 11), fill=INK)
        hy += 11
    # detail (truncated to one line) + source
    text(d, (x0 + 5, y0 + 63),
         trunc(d, detail, font(F_SANS, 8), x1 - x0 - 10), font(F_SANS, 8), fill=MUTED)
    text(d, (x0 + 5, y1 - 10),
         trunc(d, source, font(F_SANS, 7), x1 - x0 - 10), font(F_SANS, 7), fill=MUTED)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- utility bar ----
    d.rectangle([0, 0, W, 24], fill=NAVY)
    text(d, (10, 12), "THE WORLD IN ONE DAY", font(F_SANS_B, 11), fill=CREAM, anchor="lm")
    util = "43 STORIES \u00b7 12 REGIONS \u00b7 13 DRAWN SCENES \u00b7 SUN 29 NOV 2026"
    text(d, (W - 10, 12), util, font(F_SANS_B, 11), fill=CREAM, anchor="rm")

    # ---- masthead (navy) ----
    d.rectangle([0, 24, W, 96], fill=NAVY)
    d.line([0, 96, W, 96], fill=(210, 170, 60), width=2)
    text(d, (12, 30), "Sunday 29 November 2026", font(F_SERIF, 40), fill=CREAM)
    text(d, (12, 76),
         "Spain swings right, Iran claims 3 tankers hit Hormuz mines, Zelensky offers a front-line ceasefire",
         font(F_SERIF_IT, 14), fill=(220, 210, 185))

    # ---- UTC strip ----
    d.rectangle([0, 98, W, 118], fill=PAPER2)
    text(d, (10, 108), "SUNDAY IN UTC", font(F_SANS_B, 10), fill=NAVY, anchor="lm")
    ux = 118
    for t, label in UTC_STRIP:
        text(d, (ux, 108), t, font(F_SANS_B, 10), fill=RED, anchor="lm")
        ux += d.textlength(t, font=font(F_SANS_B, 10)) + 5
        text(d, (ux, 108), label, font(F_SANS, 10), fill=INK, anchor="lm")
        ux += d.textlength(label, font=font(F_SANS, 10)) + 12

    # ---- LEFT: giant map ----
    d.rectangle([8, 122, 508, 544], fill=CARD_BG, outline=LINE, width=1)
    text(d, (16, 128), "WHERE IT HAPPENED", font(F_SANS_B, 14), fill=NAVY)
    text(d, (500, 128), "pins = picture numbers", font(F_SANS, 10), fill=MUTED, anchor="ra")
    draw_map(d, [12, 146, 504, 402])
    # legend: 13 pins, two columns
    lx, ly = 16, 412
    for i, (num, _lo, _la, lab, _dx, _dy) in enumerate(PINS):
        cx = lx if i < 7 else 264
        cy = ly + (i % 7) * 18
        d.ellipse([cx, cy, cx + 13, cy + 13], fill=RED, outline=WHITE, width=1)
        d.text((cx + 6.5, cy + 6.5), str(num), font=font(F_SANS_B, 8), fill=WHITE, anchor="mm")
        text(d, (cx + 18, cy + 6), lab, font(F_SANS, 10), fill=INK, anchor="lm")

    # ---- RIGHT: hero Spain ----
    hx0, hy0, hx1 = 516, 122, 1016
    d.rectangle([hx0, hy0, hx1, 404], fill=CARD_BG, outline=LINE, width=1)
    d.ellipse([hx0 + 6, hy0 + 6, hx0 + 24, hy0 + 24], fill=NAVY, outline=WHITE, width=1)
    d.text((hx0 + 15, hy0 + 15), "1", font=font(F_SANS_B, 11), fill=WHITE, anchor="mm")
    text(d, (hx0 + 30, hy0 + 8), "MADRID \u00b7 EUROPE \u00b7 ELECTION", font(F_SANS_B, 10), fill=RED)
    badge_chip(d, hx1 - 78, hy0 + 6, "OFFICIAL", NAVY2)
    hl = wrap(d, "Spain's right wins 186 of 350 seats; S\u00e1nchez concedes",
              font(F_SERIF, 25), hx1 - hx0 - 16)
    hy = hy0 + 28
    for ln in hl[:2]:
        text(d, (hx0 + 8, hy), ln, font(F_SERIF, 25), fill=INK)
        hy += 28
    text(d, (hx0 + 8, hy + 2), "SEATS IN CONGRESS \u00b7 99.7% COUNTED \u00b7 INTERIOR MINISTRY",
         font(F_SANS_B, 9), fill=MUTED)
    # scenes: parliament left, seat chart right
    sy = hy + 16
    scene_parliament(d, [hx0 + 8, sy, hx0 + 252, sy + 92])
    scene_seats(d, [hx0 + 262, sy, hx1 - 8, sy + 92])
    # seat chips
    chips = [("PP 132 + UPN 2", BLUE), ("Vox 52", GREEN),
             ("Others 48", (150, 150, 150)), ("PSOE 116", RED)]
    cy = sy + 98
    cx = hx0 + 8
    for label, col in chips:
        f = font(F_SANS_B, 10)
        w = d.textlength(label, font=f) + 12
        d.rounded_rectangle([cx, cy, cx + w, cy + 18], radius=3, fill=col)
        d.text((cx + w / 2, cy + 9), label, font=f, fill=WHITE, anchor="mm")
        cx += w + 6
    text(d, (hx0 + 8, cy + 22),
         "PP + ally UPN + Vox = 186 of 350 seats, a majority is 176.",
         font(F_SANS_B, 10), fill=INK)
    text(d, (hx0 + 8, cy + 36),
         "WHY IT MATTERS: Ends S\u00e1nchez's 8 years in power. PP and Vox together",
         font(F_SANS_B, 10), fill=INK)
    text(d, (hx0 + 8, cy + 50),
         "pass the 176-seat majority; Congress meets 23 Dec. 19:00 UTC polls close.",
         font(F_SANS, 10), fill=INK)
    text(d, (hx0 + 8, cy + 64),
         "Reports: turnout over 79%, highest since 1982 \u00b7 Interior Ministry \u00b7 RT\u00c9 \u00b7 CNN \u00b7 France 24",
         font(F_SANS, 9), fill=MUTED)

    # ---- RIGHT: KPI strip ----
    d.rectangle([hx0, 412, hx1, 544], fill=NAVY, outline=LINE, width=1)
    text(d, (hx0 + 8, 420), "THE DAY IN NUMBERS", font(F_SANS_B, 11), fill=CREAM)
    kw, kh = 160, 48
    for i, (num, label) in enumerate(KPI):
        bx = hx0 + 8 + (i % 3) * (kw + 4)
        by = 438 + (i // 3) * (kh + 4)
        d.rectangle([bx, by, bx + kw, by + kh], fill=(255, 255, 255))
        text(d, (bx + 8, by + 4), num, font(F_SANS_B, 20), fill=NAVY)
        lab_lines = wrap(d, label, font(F_SANS, 9), kw - 12)
        ly2 = by + 27
        for ln in lab_lines[:1]:
            text(d, (bx + 8, ly2), ln, font(F_SANS, 9), fill=MUTED)

    # ---- cards 2-13 grid, 4 x 3 ----
    cw, ch, gap = 247, 84, 7
    for i, card in enumerate(CARDS):
        cx = 8 + (i % 4) * (cw + gap)
        cy = 552 + (i // 4) * (ch + 6)
        draw_card(d, [cx, cy, cx + cw, cy + ch], card)

    # ---- ALSO list, 3 columns x 10 ----
    ay = 824
    text(d, (8, ay), "ALSO ON SUNDAY 29 NOVEMBER", font(F_SANS_B, 11), fill=NAVY)
    text(d, (1016, ay), "30 more stories, each with its source",
         font(F_SANS, 10), fill=MUTED, anchor="ra")
    d.line([8, ay + 15, 1016, ay + 15], fill=NAVY, width=1)
    for i, item in enumerate(BRIEFS):
        col = i // 10
        row = i % 10
        bx = 8 + col * 336
        by = ay + 20 + row * 10
        text(d, (bx, by), item, font(F_SANS, 8), fill=INK)

    # ---- DATE CHECK (red border) ----
    dy0 = 946
    d.rectangle([8, dy0, 1016, dy0 + 32], outline=RED, width=2)
    d.rectangle([8, dy0, 8 + d.textlength("DATE CHECK", font=font(F_SANS_B, 10)) + 14,
                 dy0 + 32], fill=RED)
    text(d, (14, dy0 + 5), "DATE CHECK", font(F_SANS_B, 10), fill=WHITE)
    lx = 8 + d.textlength("DATE CHECK", font=font(F_SANS_B, 10)) + 22
    text(d, (lx, dy0 + 5),
         "Not Sunday's news \u2014 Sat 28: Taiwan local elections \u00b7 Victoria votes \u00b7 Kunar blast \u00b7 Myanmar air strikes \u00b7 LA quake \u00b7 Libertadores final \u00b7 Falklands ruling.",
         font(F_SANS, 9), fill=INK)
    text(d, (lx, dy0 + 18),
         "Not yet happened \u2014 Mon 30: Duterte ICC trial opens.",
         font(F_SANS, 9), fill=INK)

    # ---- footer HOW SURE ----
    fy = 986
    text(d, (8, fy), "HOW SURE:", font(F_SANS_B, 9), fill=INK)
    fx = 8 + d.textlength("HOW SURE: ", font=font(F_SANS_B, 9))
    for label, col, desc in (("OFFICIAL", NAVY2, "an authority's word"),
                             ("CONFIRMED", BLUE, "2+ outlets"),
                             ("REPORTED", GOLD, "witnesses or one outlet"),
                             ("CLAIM", RED, "one side, unverified")):
        w = badge_chip(d, fx, fy - 2, label, col)
        fx += w + 4
        text(d, (fx, fy), desc, font(F_SANS, 9), fill=MUTED)
        fx += d.textlength(desc, font=font(F_SANS, 9)) + 14
    text(d, (8, fy + 14),
         "Times are UTC. \u2018Sun 29 Nov\u2019 = hour not reported \u00b7 all scenes are drawn \u00b7 43 stories \u00b7 12 regions",
         font(F_SANS, 9), fill=MUTED)

    # ---- region pills, bottom strip ----
    ry = 1012
    text(d, (8, ry), "REGIONS:", font(F_SANS_B, 8), fill=MUTED)
    rx = 8 + d.textlength("REGIONS: ", font=font(F_SANS_B, 8))
    for name, n in REGIONS:
        s = "%s %d" % (name, n)
        text(d, (rx, ry), s, font(F_SANS, 8), fill=MUTED)
        rx += d.textlength(s, font=font(F_SANS, 8)) + 10

    img.save(OUT, format="PNG", compress_level=6)
    print("wrote", OUT)


if __name__ == "__main__":
    render()
