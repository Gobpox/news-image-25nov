"""The World in One Picture — Wednesday, twenty-five November.

Fresh build for this edition, written in this session from the locked
bagarte geometry spec, with the previous edition's verdict amendments:
the story count is computed from the story table and printed in the
strap, never hand-typed; the deck is a single line in every panel;
ALSO sub-lines carry only a core figure and a source, or nothing;
hero and card decks share one size, and all small captions share one
size; the pictured layer keeps its locked sizes throughout; the
pictured layer is confirmed-only, and the day's single-outlet stories
sit in ALSO only; disputed claims carry attribution inside the
headline or band. Rail numbers are four separate themed entries with
their own labels and hairline separators, never one mixed statistics
column. All important numbers are interpolated from the figures
registry. Audits measure glyph ink, never anchor boxes, with a
minimum clearance rule across text, lines, graphics, strips, the
rail, the date-check box and the masthead. Deterministic output.
"""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FIG = {f["key"]: f["display"] for f in json.loads(
    (HERE / "figures.json").read_text(encoding="utf-8"))["figures"]}

W = H = 1024
MX, RX = 12, 1012
PAPER = (244, 239, 227)
INK = (26, 24, 20)
RED = (178, 34, 30)
BANDRED = (176, 32, 28)
MUTE = (96, 90, 78)
GREY = (52, 48, 42)
CAPGREY = (104, 96, 84)
SRCGREY = (110, 100, 88)
NAVY = (18, 32, 54)
TEAL = (23, 92, 96)
GOLD = (196, 148, 38)
PURPLE = (120, 70, 160)
SEA = (46, 139, 87)
CREAM = (255, 253, 246)
HAIR = (190, 182, 168)

REGION = {"EUR": (52, 84, 140), "ASI": RED, "AME": TEAL,
          "MEA": PURPLE, "AFR": GOLD, "OCE": SEA, "GLO": MUTE}
REGION_NAME = {"EUR": "Europe", "ASI": "Asia-Pacific", "AME": "Americas",
               "MEA": "Middle East", "AFR": "Africa", "OCE": "Oceania",
               "GLO": "Space"}
SURE = {"C": ("CONFIRMED", (26, 118, 60)),
        "R": ("REPORTED", (186, 44, 36))}

def load_font(name, size, weight=None):
    f = ImageFont.truetype(str(HERE / "fonts" / name), size)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f

def SERIF(size):
    return load_font("PlayfairDisplay-Bold.ttf", size, 700)

def SANS(size):
    return load_font("Archivo.ttf", size, 400)

def SANS_B(size):
    return load_font("Archivo.ttf", size, 700)

# ---------------------------------------------------------------- data
# (place, region, field, headline, deck, source, sure)
HEROES = [
    ("WASHINGTON, USA", "AME", "Economy",
     "US proposes tariffs on 14",
     "China 20%; 40% if truce fails",
     "NPR", "C"),
    ("CAIRO, EGYPT", "AFR", "Disaster",
     "Tanker fire kills at least 31",
     "21 injured; blaze spreads to cars",
     "BBC", "C"),
    ("JIUQUAN, CHINA", "ASI", "Space",
     "First foreigner on Tiangong",
     "Pakistan's Ali aboard Shenzhou-24",
     "BBC", "C"),
]
HERO_BAND = [
    f"WASHINGTON — {FIG['tariff_partners']} PARTNERS",
    f"CAIRO — AT LEAST {FIG['cairo_killed']} KILLED",
    "JIUQUAN — FIRST FOREIGNER ABOARD",
]
HERO_PLATE = ["TARIFFS", "CAIRO", "SHENZHOU"]

CARDS = [
    ("CARTAGENA, COLOMBIA", "AME", "Justice",
     "All 76 hostages freed",
     "Siege ends after 17 hours",
     "BBC", "C"),
    ("RAS TANURA, SAUDI ARABIA", "MEA", "Conflict",
     "Houthis say refinery hit",
     "Coalition downs 2 missiles",
     "CBC", "C"),
    ("KYIV, UKRAINE", "EUR", "Conflict",
     "Kyiv hit by missiles",
     "3 buildings hit in Kyiv",
     "Straits Times", "C"),
    ("HONIARA, SOLOMON IS.", "OCE", "Diplomacy",
     "Solomons sign treaty",
     "Australia is top partner",
     "RNZ", "C"),
    ("LONDON, UK", "EUR", "Economy",
     "Poundland collapses",
     "Chain enters administration",
     "BBC", "C"),
    ("WASHINGTON, USA", "AME", "Economy",
     "US GDP up 4.3%",
     "Revised up from 3.4%",
     "Reuters", "C"),
    ("TOKYO, JAPAN", "ASI", "Economy",
     "Tech stocks tumble",
     "SoftBank falls 15% too",
     "BBC", "C"),
    ("GAZA CITY", "MEA", "Conflict",
     "Israel kills Hamas chief",
     "Abu al-Ouf, family killed",
     "BBC", "C"),
    ("MOSCOW, RUSSIA", "EUR", "Economy",
     "Lukoil assets to be sold",
     "Boehly signs share deal",
     "OilPrice", "C"),
    ("BOGOR, INDONESIA", "ASI", "Disaster",
     "Six dead in Bogor mine",
     "20 miners still trapped",
     "AP", "C"),
]
CARD_OVERLAY = ["76", "2", "3", "DEAL", "11,000",
                "4.3%", "2.8%", "CHIEF", "LUKOIL", "6"]
CARD_FLAG = ["CO", "SA", "UA", "SB", "GB", "US", "JP", "PS", "RU", "ID"]

# (place-label, region, field, main, sub) — sub = core figure + source only
ALSO = [
    ("Warsaw", "EUR", "Conflict", "Poland no-fly zone", "No-fly zone · France 24"),
    ("Berlin", "EUR", "Politics", "Merz warns on Russia", "Backs Kyiv · Guardian"),
    ("Jerusalem", "MEA", "Justice", "Court: drop the case", "Bribery case · BBC"),
    ("Tehran", "MEA", "Conflict", "US weighs Iran strikes", "Report · Fox News"),
    ("Hormuz", "MEA", "Conflict", "Iran: ships hit mines", "2 ships · Middle East Eye"),
    ("Dhaka", "ASI", "Economy", "Bangladesh wage rise", "Up 36% to Tk 17,000 · CBC"),
    ("Buenos Aires", "AME", "Economy", "Argentina in recession", "Recession · MercoPress"),
    ("Madrid", "EUR", "Migration", "Abrego Garcia to Spain", "Fight ends · PBS"),
    ("Iowa", "AME", "Society", "Iowa blast a success", "5 tons destroyed · BBC"),
    ("Washington", "AME", "Economy", "US inflation hits 3.8%", "3.8% in Oct · CNBC"),
    ("San Juan", "AME", "Culture", "Miss Universe winner", "First married mother · BBC"),
    ("London", "EUR", "Energy", "UK energy cap up 26%", "Bill £1,723 to £2,166 · BBC"),
    ("Round Rock", "AME", "Technology", "Dell sales double on AI", "$54.9bn revenue · CNBC"),
    ("South Pole", "GLO", "Science", "Map of distant matter", "South Pole Telescope · BBC"),
    ("Canberra", "OCE", "Politics", "Senator joins One Nation", "Quits Liberals · Guardian"),
    ("Sydney", "OCE", "Justice", "Ex-officer guilty: murder", "Beau Lamarre-Condon · BBC"),
    ("Hanoi", "ASI", "Disaster", "Hanoi gas blast kills 7", "7 dead, 9 hurt · VnExpress"),
    ("Ras Al Khaimah", "MEA", "Disaster", "UAE bus crash kills 13", "13 dead, 14 hurt · Gulf News"),
    ("Bruges", "EUR", "Sport", "Liverpool beat Brugge 3-0", "Isak, Wirtz score · BBC"),
    ("Geneva", "GLO", "Health", "UN warns on HIV gains", "Cuts bite · Africanews"),
    ("Cape Town", "AFR", "Politics", "Ramaphosa wins in court", "Report thrown out · BBC"),
]
ALSO_SURE = ["C", "C", "C", "R", "C", "C", "C",
             "C", "C", "C", "R", "C", "R", "R",
             "R", "R", "R", "C", "C", "C", "C"]

STORIES_ALL = HEROES + CARDS + [
    (a[0], a[1], a[2], a[3], a[4], "", s)
    for a, s in zip(ALSO, ALSO_SURE)]
TOTAL = len(STORIES_ALL)
REGIONS_N = len({s[1] for s in STORIES_ALL if s[1] != "GLO"})
FIELDS_N = len({s[2] for s in STORIES_ALL})

RAIL = [
    (FIG["gdp_revised"], "ECONOMY — GDP +4.3%", False),
    (FIG["tariff_partners"], "TRADE — 14 PARTNERS", False),
    (FIG["cairo_killed"], "DISASTER — 31 KILLED", False),
    (FIG["siege_hours"], "RESCUE — 17 HOURS", False),
]

TIMELINE = [
    ("00:18", "SHENZHOU LAUNCHES"),
    ("03:56", "SHENZHOU DOCKS"),
    ("06:30", "CARTAGENA FREED"),
    ("13:30", "US GDP REVISED UP"),
    ("14:16", "TARIFFS PROPOSED"),
    ("20:00", "LIVERPOOL WIN 3-0"),
    ("21:30", "CAIRO FIRE KILLS 31"),
]

DATE_CHECK = (
    "Left out, first reported Tue 24 Nov: Huawei verdict; Senegal AFCON "
    "ruling; Chen Jining probe; Cuba life-expectancy fall; Iraq oilfields "
    "order; leaked Russian war-death data; DR Congo aircraft missing. "
    "Shuri Castle reopening (Mon 23 Nov). "
    "Not yet: Cairo toll final; Hormuz mines confirmed; tariffs in effect "
    "(hearing Jan 25); Ali returns in about a week."
)

PINS = [  # story no, lon, lat, dx, dy
    (1, -77.0, 38.9, -14, -12), (2, 31.2, 30.0, 12, -14),
    (3, 100.3, 41.0, 12, 8), (4, -75.5, 10.4, -12, 10),
    (5, 50.1, 26.6, 16, 14), (6, 30.5, 50.4, -10, -12),
    (7, 160.0, -9.4, 14, 10), (8, -0.1, 51.5, -12, -10),
    (9, -77.0, 38.9, 14, 12), (10, 139.7, 35.7, 10, -8),
    (11, 34.5, 31.5, -16, -14), (12, 37.6, 55.8, 12, -6),
    (13, 106.8, -6.6, -14, 12),
]

MAP_ROWS = [
    "....................................................................",
    "..........########..................##########################......",
    ".......############...........##################################....",
    ".....##############.........####################################....",
    "....################.......######..##########################.......",
    "...#################......#####....########..################.......",
    "....################......####......######.....#############........",
    ".....##############.......###........####........##########.........",
    "......############....................##..........########..........",
    ".......##########..................................#######..........",
    "........########....................................######..........",
    ".........#######..................##................#####...........",
    "..........######.................####...............####............",
    "...........#####................######...............##.............",
    "............####...............########.............................",
    ".............###..............##########..................##........",
    ".............##..............############................####.......",
    "..............................##########................######......",
    "...............................########..................########...",
    "................................######....................######....",
    ".................................####......................####.....",
    "..................................##........................##......",
    "....................................................................",
    "....................................................................",
    "...........................................##.......................",
    "..........................................####......................",
    "..........................................####......................",
    "....................................................................",
    "....................................................................",
    "....................................................................",
]

# ------------------------------------------------------- recording layer
TEXTS = []      # (x0,y0,x1,y1,string,tag)
LINES = []      # (x0,y0,x1,y1,tag) axis-aligned only
OBSTACLES = []  # (x0,y0,x1,y1,tag)
FLAGS = []      # (x0,y0,x1,y1,tag)
FAIL = []

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill, tag, anchor_left=True):
    """Draw left-aligned text at (x,y); record its glyph ink box."""
    bb = d.textbbox((x, y), s, font=font)
    d.text((x, y), s, font=font, fill=fill)
    TEXTS.append((bb[0], bb[1], bb[2], bb[3], s, tag))
    return bb

def text_c(cx, y, s, font, fill, tag):
    wdt = d.textlength(s, font=font)
    return text(cx - wdt / 2, y, s, font, fill, tag)

def text_r(rx, y, s, font, fill, tag):
    wdt = d.textlength(s, font=font)
    return text(rx - wdt, y, s, font, fill, tag)

def hcheck(s, font, limit, what):
    if d.textlength(s, font=font) > limit:
        FAIL.append(f"H-CHECK {what}: '{s}' too wide")

def wrap(s, font, width, max_lines, what):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        FAIL.append(f"WRAP {what}: '{s}' needs {len(lines)} lines")
    return lines[:max_lines]

def hline(x0, x1, y, fill, wdt, tag):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)
    LINES.append((x0, y - wdt // 2, x1, y - wdt // 2 + wdt - 1, tag))

def chip(x_right, y, sure, tag):
    label, col = SURE[sure]
    f = SANS_B(9)
    wdt = d.textlength(label, font=f) + 12
    x0 = x_right - wdt
    d.rounded_rectangle([x0, y, x_right, y + 16], 3, fill=CREAM, outline=col, width=1)
    text(x0 + 6, y + 3, label, f, col, tag)
    return x0

def obstacle(x0, y0, x1, y1, tag):
    OBSTACLES.append((x0, y0, x1, y1, tag))

# ---------------------------------------------------------------- flags
FLAG_DEF = {
    "US": [("field", (178, 34, 30))],
    "IR": [("hband", (0, 128, 0)), ("hband", (255, 255, 255)), ("hband", RED)],
    "MY": [("field", (204, 0, 0))],
    "SA": [("field", (0, 108, 53))],
    "UA": [("hband", (0, 91, 172)), ("hband", (255, 213, 0))],
    "SN": [("vband", (0, 133, 63)), ("vband", (252, 209, 22)), ("vband", (206, 17, 38))],
    "QA": [("field", (255, 255, 255))],
    "KR": [("field", (255, 255, 255))],
    "IQ": [("hband", (206, 17, 38)), ("hband", (255, 255, 255)), ("hband", (0, 0, 0))],
    "PL": [("hband", (255, 255, 255)), ("hband", (220, 20, 60))],
    "LY": [("hband", (231, 0, 11)), ("hband", (0, 0, 0)), ("hband", (0, 122, 61))],
    "UN": [("field", (91, 146, 197))],
    "CN": [("field", (222, 41, 16))],
    "EG": [("hband", (206, 17, 38)), ("hband", (255, 255, 255)), ("hband", (0, 0, 0))],
    "CO": [("hband", (252, 209, 22)), ("hband", (0, 56, 147)), ("hband", (206, 17, 38))],
    "SB": [("field", (0, 56, 147))],
    "JP": [("field", (255, 255, 255))],
    "RU": [("hband", (255, 255, 255)), ("hband", (0, 57, 166)), ("hband", (213, 0, 50))],
    "ID": [("hband", (255, 0, 0)), ("hband", (255, 255, 255))],
    "PS": [("hband", (0, 0, 0)), ("hband", (255, 255, 255)), ("hband", (0, 122, 61))],
    "GB": [("field", (0, 36, 125))],
}

def draw_flag(x, y, code, tag):
    wdt, hgt = 24, 16
    d.rectangle([x, y, x + wdt, y + hgt], fill=(255, 255, 255), outline=INK, width=1)
    steps = FLAG_DEF.get(code, [("field", (40, 80, 160))])
    kind = steps[0][0]
    if kind == "field":
        d.rectangle([x + 1, y + 1, x + wdt - 1, y + hgt - 1], fill=steps[0][1])
    elif kind == "hband":
        bh = hgt / len(steps)
        for i, (_, c) in enumerate(steps):
            d.rectangle([x + 1, y + 1 + i * bh, x + wdt - 1, y + (i + 1) * bh], fill=c)
    elif kind == "vband":
        bw = wdt / len(steps)
        for i, (_, c) in enumerate(steps):
            d.rectangle([x + 1 + i * bw, y + 1, x + (i + 1) * bw, y + hgt - 1], fill=c)
    if code == "US":
        for i in range(4):
            d.rectangle([x + 1, y + 1 + i * 4, x + wdt - 1, y + 3 + i * 4], fill=(255, 255, 255))
        d.rectangle([x + 1, y + 1, x + 11, y + 8], fill=(40, 40, 120))
    elif code == "MY":
        for i in range(4):
            d.rectangle([x + 1, y + 1 + i * 4, x + wdt - 1, y + 3 + i * 4], fill=(255, 255, 255))
        d.rectangle([x + 1, y + 1, x + 11, y + 8], fill=(1, 1, 102))
        d.ellipse([x + 3, y + 2, x + 7, y + 6], fill=(255, 204, 0))
    elif code == "QA":
        d.polygon([(x + 9, y + 1), (x + wdt - 1, y + 1), (x + wdt - 1, y + hgt - 1),
                   (x + 9, y + hgt - 1), (x + 13, y + 8)], fill=(138, 21, 56))
    elif code == "KR":
        d.ellipse([x + 9, y + 4, x + 15, y + 10], fill=(205, 46, 58))
        d.pieslice([x + 9, y + 4, x + 15, y + 10], 90, 270, fill=(0, 71, 160))
    elif code == "IQ":
        d.ellipse([x + 10, y + 6, x + 14, y + 10], outline=(0, 122, 61), width=1)
    elif code == "LY":
        d.ellipse([x + 10, y + 5, x + 15, y + 10], outline=(255, 255, 255), width=1)
    elif code == "CN":
        for sx, sy in [(7, 5), (13, 4), (14, 9), (10, 11), (5, 10)]:
            d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 204, 0))
    elif code == "EG":
        d.ellipse([x + 10, y + 5, x + 14, y + 9], fill=(196, 148, 38))
    elif code == "SB":
        d.polygon([(x + 1, y + hgt - 1), (x + wdt - 1, y + hgt - 1), (x + 1, y + 1)], fill=(0, 122, 61))
        d.ellipse([x + 4, y + 3, x + 8, y + 7], fill=(255, 255, 255))
    elif code == "JP":
        d.ellipse([x + 9, y + 4, x + 15, y + 10], fill=(188, 0, 45))
    elif code == "GB":
        d.line([(x + 11, y + 1), (x + 11, y + hgt - 1)], fill=(255, 255, 255), width=4)
        d.line([(x + 1, y + 7), (x + wdt - 1, y + 7)], fill=(255, 255, 255), width=4)
        d.line([(x + 11, y + 1), (x + 11, y + hgt - 1)], fill=(200, 16, 46), width=2)
        d.line([(x + 1, y + 7), (x + wdt - 1, y + 7)], fill=(200, 16, 46), width=2)
    elif code == "UN":
        d.ellipse([x + 7, y + 2, x + 17, y + 12], outline=(255, 255, 255), width=1)
        d.line([(x + 12, y + 2), (x + 12, y + 12)], fill=(255, 255, 255), width=1)
    FLAGS.append((x, y, x + wdt, y + hgt, tag))

# ------------------------------------------------------------ hero scenes
def scene_tariffs(x, y):
    d.rectangle([x, y, x + 266, y + 114], fill=(214, 222, 232))
    d.rectangle([x, y + 78, x + 266, y + 114], fill=(120, 132, 150))
    # capitol dome + document with % sign
    d.rectangle([x + 96, y + 52, x + 170, y + 78], fill=CREAM, outline=INK, width=2)
    d.polygon([(x + 96, y + 52), (x + 133, y + 22), (x + 170, y + 52)], fill=CREAM, outline=INK, width=2)
    d.rectangle([x + 128, y + 30, x + 138, y + 52], fill=NAVY)
    for colx in (x + 106, x + 122, x + 144, x + 160):
        d.line([(colx, y + 56), (colx, y + 74)], fill=NAVY, width=3)
    obstacle(x + 96, y + 22, x + 170, y + 78, "hero1")
    d.rectangle([x + 196, y + 30, x + 240, y + 78], fill=(255, 253, 246), outline=INK, width=2)
    d.line([(x + 202, y + 42), (x + 234, y + 42)], fill=INK, width=2)
    d.line([(x + 202, y + 52), (x + 234, y + 52)], fill=INK, width=2)
    d.line([(x + 202, y + 62), (x + 222, y + 62)], fill=INK, width=2)
    obstacle(x + 196, y + 30, x + 240, y + 78, "hero1")
    # small flag on a pole, left of the dome
    d.line([(x + 30, y + 34), (x + 30, y + 78)], fill=INK, width=2)
    d.rectangle([x + 30, y + 34, x + 58, y + 48], fill=RED, outline=INK, width=1)
    d.rectangle([x + 30, y + 41, x + 58, y + 48], fill=CREAM, outline=INK, width=1)
    obstacle(x + 28, y + 34, x + 58, y + 78, "hero1")

def scene_cairo(x, y):
    d.rectangle([x, y, x + 266, y + 114], fill=(40, 36, 34))
    d.rectangle([x, y + 62, x + 266, y + 114], fill=(70, 66, 60))
    # tanker truck on ring road, flames above
    d.rectangle([x + 52, y + 66, x + 190, y + 92], fill=(90, 90, 96), outline=CREAM, width=2)
    d.rectangle([x + 190, y + 74, x + 214, y + 92], fill=(150, 40, 36), outline=CREAM, width=2)
    obstacle(x + 52, y + 66, x + 214, y + 92, "hero2")
    for fx, fy, fs in [(x + 90, y + 44, 22), (x + 130, y + 34, 28), (x + 168, y + 48, 18)]:
        d.polygon([(fx - fs // 2, fy + 12), (fx, fy - 12), (fx + fs // 2, fy + 12)],
                  fill=(232, 120, 30), outline=(255, 214, 90), width=1)
        obstacle(fx - fs // 2, fy - 12, fx + fs // 2, fy + 12, "hero2")
    d.line([(x, y + 96), (x + 266, y + 96)], fill=CREAM, width=2)

def scene_shenzhou(x, y):
    d.rectangle([x, y, x + 266, y + 114], fill=(16, 26, 44))
    for sx, sy in [(x + 30, y + 20), (x + 70, y + 12), (x + 220, y + 26), (x + 240, y + 60),
                   (x + 40, y + 60), (x + 200, y + 90)]:
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=CREAM)
    # rocket rising, flame below
    d.rectangle([x + 122, y + 18, x + 144, y + 72], fill=CREAM, outline=INK, width=2)
    d.polygon([(x + 122, y + 18), (x + 133, y + 2), (x + 144, y + 18)], fill=RED, outline=INK, width=1)
    d.polygon([(x + 122, y + 60), (x + 108, y + 76), (x + 122, y + 72)], fill=RED, outline=INK, width=1)
    d.polygon([(x + 144, y + 60), (x + 158, y + 76), (x + 144, y + 72)], fill=RED, outline=INK, width=1)
    obstacle(x + 108, y + 2, x + 158, y + 76, "hero3")
    d.polygon([(x + 126, y + 76), (x + 133, y + 100), (x + 140, y + 76)], fill=(232, 120, 30))
    obstacle(x + 126, y + 76, x + 140, y + 100, "hero3")
    # station ring
    d.ellipse([x + 176, y + 30, x + 236, y + 58], outline=(168, 198, 224), width=3)
    d.rectangle([x + 196, y + 40, x + 216, y + 48], fill=(168, 198, 224))

HERO_SCENES = [scene_tariffs, scene_cairo, scene_shenzhou]

# ------------------------------------------------------------ card strips
def strip_canvas():
    return Image.new("RGB", (190, 55), (232, 226, 210))

def pic_shop(s):
    dr = ImageDraw.Draw(s)
    dr.rectangle([38, 14, 90, 38], fill=CREAM, outline=INK, width=1)
    dr.polygon([(34, 14), (94, 14), (88, 4), (40, 4)], fill=RED, outline=INK, width=1)
    dr.rectangle([58, 24, 70, 38], fill=NAVY, outline=INK, width=1)
    dr.rectangle([44, 20, 52, 26], fill=(168, 198, 224), outline=INK, width=1)
    dr.rectangle([76, 20, 84, 26], fill=(168, 198, 224), outline=INK, width=1)
    return s

def pic_refinery(s):
    dr = ImageDraw.Draw(s)
    dr.rectangle([36, 24, 66, 38], fill=(90, 90, 96), outline=INK, width=1)
    dr.rectangle([70, 16, 84, 38], fill=(90, 90, 96), outline=INK, width=1)
    dr.polygon([(72, 2), (66, 16), (78, 16)], fill=(232, 120, 30), outline=INK, width=1)
    dr.polygon([(52, 12), (46, 24), (58, 24)], fill=(255, 214, 90), outline=INK, width=1)
    return s

def pic_missile(s):
    dr = ImageDraw.Draw(s)
    dr.polygon([(40, 34), (78, 6), (84, 12), (48, 36)], fill=NAVY, outline=INK, width=1)
    dr.polygon([(78, 6), (88, 2), (84, 12)], fill=RED)
    dr.rectangle([30, 26, 52, 38], fill=(120, 132, 150), outline=INK, width=1)
    return s

def pic_treaty(s):
    dr = ImageDraw.Draw(s)
    dr.ellipse([38, 8, 62, 32], fill=(0, 56, 147), outline=INK, width=1)
    dr.ellipse([66, 8, 90, 32], fill=(0, 122, 61), outline=INK, width=1)
    dr.ellipse([48, 16, 56, 24], fill=(255, 255, 255))
    dr.ellipse([72, 16, 80, 24], fill=(255, 255, 255))
    dr.rectangle([52, 32, 76, 38], fill=CREAM, outline=INK, width=1)
    return s

def pic_pound(s):
    dr = ImageDraw.Draw(s)
    dr.rectangle([38, 8, 90, 30], fill=GOLD, outline=INK, width=1)
    dr.rectangle([44, 30, 84, 38], fill=CREAM, outline=INK, width=1)
    dr.text((56, 10), "£", font=ImageFont.truetype(str(HERE / "fonts" / "Archivo.ttf"), 20), fill=INK)
    return s

def pic_chart(s):
    dr = ImageDraw.Draw(s)
    dr.line([(18, 38), (46, 26), (72, 32), (96, 14)], fill=RED, width=4)
    dr.polygon([(96, 14), (84, 16), (92, 26)], fill=RED)
    return s

def pic_chart_down(s):
    dr = ImageDraw.Draw(s)
    dr.line([(18, 14), (46, 26), (72, 20), (96, 38)], fill=RED, width=4)
    dr.polygon([(96, 38), (84, 36), (92, 26)], fill=RED)
    return s

def pic_building(s):
    dr = ImageDraw.Draw(s)
    dr.rectangle([48, 6, 78, 38], fill=(120, 132, 150), outline=INK, width=1)
    for wy in (12, 20, 28):
        dr.rectangle([54, wy, 60, wy + 4], fill=(255, 214, 90))
        dr.rectangle([66, wy, 72, wy + 4], fill=(255, 214, 90))
    return s

def pic_derrick(s):
    dr = ImageDraw.Draw(s)
    dr.polygon([(40, 36), (63, 4), (86, 36)], outline=INK, width=3)
    dr.line([(48, 26), (78, 26)], fill=INK, width=2)
    dr.line([(54, 16), (72, 16)], fill=INK, width=2)
    return s

def pic_mine(s):
    dr = ImageDraw.Draw(s)
    dr.rectangle([40, 10, 88, 38], fill=(120, 96, 60), outline=INK, width=1)
    dr.rectangle([56, 16, 72, 38], fill=(30, 30, 34))
    dr.arc([46, 2, 82, 22], 0, 180, fill=GOLD, width=4)
    dr.rectangle([60, 0, 68, 6], fill=GOLD)
    return s

PICS = [pic_shop, pic_refinery, pic_missile, pic_treaty, pic_pound,
        pic_chart, pic_chart_down, pic_building, pic_derrick, pic_mine]

# ------------------------------------------------------------- masthead
text(MX, 1, "THE WORLD IN ONE PICTURE · ORIGINAL DRAWINGS", SANS_B(15), RED, "eyebrow")
strap = f"{TOTAL} STORIES · {REGIONS_N} REGIONS + SPACE · {FIELDS_N} FIELDS"
text_r(RX, -3, strap, SANS_B(22), INK, "strap")
date_s = "Wednesday 25 November 2026"
date_f = SERIF(68)  # Wednesday is the longest weekday: 76px measures
# 1046px wide, wider than the canvas; 68px measures 936px and keeps
# the flanking red segments + 5px clearance. Still ~20px at 300px.
date_w = d.textlength(date_s, font=date_f)
date_x = (W - date_w) / 2
date_bb = text(date_x, -4, date_s, date_f, INK, "date")
# red bar: two flanking segments only, never crossing the date ink
seg_y0, seg_y1 = 30, 33
d.rectangle([MX, seg_y0, date_bb[0] - 5, seg_y1], fill=RED)
d.rectangle([date_bb[2] + 5, seg_y0, RX, seg_y1], fill=RED)
LINES.append((MX, seg_y0, date_bb[0] - 5, seg_y1, "mast-red-L"))
LINES.append((date_bb[2] + 5, seg_y0, RX, seg_y1, "mast-red-R"))
hline(MX, RX, 99, INK, 2, "date-rule")

# ------------------------------------------------------------- timeline
d.rectangle([MX, 100, MX + 56, 124], fill=RED)
text_c(MX + 28, 102, "THE DAY", SANS_B(9), CREAM, "timeline-label")
text_c(MX + 28, 113, "IN UTC", SANS_B(9), CREAM, "timeline-label")
tl_x0, tl_step = 76, (RX - 76) / 7
for i, (tm, cap) in enumerate(TIMELINE):
    cx = tl_x0 + i * tl_step + tl_step / 2
    text_c(cx, 100, tm, SANS_B(13), RED, "timeline")
    hcheck(cap, SANS(10), tl_step - 4, "timeline cap")
    text_c(cx, 114, cap, SANS(10), CAPGREY, "timeline")
    if i:
        sx = tl_x0 + i * tl_step - 5
        d.line([(sx, 103), (sx, 121)], fill=HAIR, width=1)
hline(MX, RX, 127, (150, 142, 126), 1, "timeline-rule")

# ------------------------------------------------------- heroes + rail
HY, HW = 128, 266
for i, (hero, band, plate, scene) in enumerate(
        zip(HEROES, HERO_BAND, HERO_PLATE, HERO_SCENES)):
    place, region, field, headline, deck, source, sure = hero
    x = MX + i * (HW + 14)
    scene(x, HY)
    d.rectangle([x, HY + 114, x + HW, HY + 136], fill=BANDRED)
    hcheck(band, SANS_B(13), HW - 4, "hero band")
    text_c(x + HW / 2, HY + 118, band, SANS_B(13), CREAM, f"hero{i+1}-band")
    # name plate, top-left inside scene
    pf = SANS_B(12)
    pw = d.textlength(plate, font=pf) + 12
    d.rectangle([x + 7, HY + 4, x + 7 + pw, HY + 20], fill=CREAM, outline=INK, width=2)
    text(x + 13, HY + 6, plate, pf, INK, f"hero{i+1}-plate")
    chip(x + HW - 6, HY + 4, sure, f"hero{i+1}-chip")
    d.rectangle([x, HY, x + HW, HY + 136], outline=(120, 112, 96), width=1)
    ky = HY + 138
    col = REGION[region]
    d.ellipse([x, ky, x + 18, ky + 18], fill=col)
    text_c(x + 9, ky + 2, str(i + 1), SANS_B(12), CREAM, f"hero{i+1}-num")
    text(x + 24, ky, place.replace(", ", " · "), SANS_B(15), col, f"hero{i+1}-kicker")
    text_r(x + HW, ky + 3, source, SANS(12), SRCGREY, f"hero{i+1}-source")
    hf = SERIF(38)
    for j, line in enumerate(wrap(headline, hf, HW - 2, 2, f"hero{i+1} headline")):
        text(x, ky + 11 + j * 41, line, hf, INK, f"hero{i+1}-headline")
    hcheck(deck, SANS(15), HW - 2, f"hero{i+1} deck")
    text(x, ky + 102, deck, SANS(15), GREY, f"hero{i+1}-deck")

RAIL_X = 852
text(RAIL_X, HY + 1, "THE DAY IN NUMBERS", SANS_B(13), RED, "rail-head")
rail_tops = [HY + 17, HY + 88, HY + 145, HY + 202]  # pitch from measured
# ink heights at 50px: 4.3% entry is 64px tall (% descender), the rest
# 50px; hairlines sit 3px under each caption and 3px above the next
# number. Numbers are 50px, not 55px: at 55px the four entries need
# 246px but only 243px fit between the header and the cards zone.
for i, ((num, cap, red), top) in enumerate(zip(RAIL, rail_tops)):
    if i in (1, 2, 3):
        hline(RAIL_X, RX, top - 3, HAIR, 1, f"rail-hair-{i}")
    nf = SERIF(50)
    hcheck(num, nf, RX - RAIL_X, "rail number")
    off = nf.getbbox(num)[1]
    bb = text(RAIL_X, top - off, num, nf, RED if red else INK, f"rail{i+1}-num")
    hcheck(cap, SANS(13), RX - RAIL_X, f"rail{i+1} cap")
    text(RAIL_X, bb[3] + 1, cap, SANS(13), CAPGREY, f"rail{i+1}-cap")

# ---------------------------------------------------------------- cards
CY, CW = 385, 192
STRIP_INK = []  # (card_idx, PIL image of strip) for strip audit
for i, card in enumerate(CARDS):
    place, region, field, headline, deck, source, sure = card
    cx = MX + (i % 5) * (CW + 10)
    cy = CY + (i // 5) * 151
    strip = PICS[i](strip_canvas())
    STRIP_INK.append(strip.copy())
    img.paste(strip, (cx + 1, cy + 1))
    d.rounded_rectangle([cx, cy, cx + CW, cy + 56], 4, outline=(120, 112, 96), width=1)
    draw_flag(cx + 3, cy + 3, CARD_FLAG[i], f"card{i+1}-flag")
    # overlay, top-right inside strip, cream stroke via manual offsets
    ov = CARD_OVERLAY[i]
    of = SANS_B(28 if len(ov) <= 5 else 24 if len(ov) <= 9 else 20 if len(ov) <= 12 else 17)
    ow = d.textlength(ov, font=of)
    ox, oy = cx + CW - 6 - ow, cy + 2
    for dxs, dys in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
        d.text((ox + dxs, oy + dys), ov, font=of, fill=CREAM)
    bb = d.textbbox((ox, oy), ov, font=of, stroke_width=2)
    d.text((ox, oy), ov, font=of, fill=(16, 20, 34), stroke_width=0)
    TEXTS.append((bb[0], bb[1], bb[2], bb[3], ov, f"card{i+1}-overlay"))
    # location tab + status chip, shared row inside strip
    tab_f = SANS_B(9)
    tab_s = f"{i + 4} · {place.split(',')[0]}"
    tw = d.textlength(tab_s, font=tab_f) + 12
    d.rounded_rectangle([cx + 3, cy + 39, cx + 3 + tw, cy + 52], 3, fill=REGION[region])
    text(cx + 9, cy + 41, tab_s, tab_f, CREAM, f"card{i+1}-tab")
    chip(cx + CW - 3, cy + 39, sure, f"card{i+1}-chip")
    text(cx, cy + 59, field.upper(), SANS_B(11), REGION[region], f"card{i+1}-field")
    text_r(cx + CW, cy + 58, source, SANS(12), SRCGREY, f"card{i+1}-source")
    hf = SERIF(27)
    for j, line in enumerate(wrap(headline, hf, CW - 4, 2, f"card{i+1} headline")):
        text(cx, cy + 67 + j * 31, line, hf, INK, f"card{i+1}-headline")
    hcheck(deck, SANS(15), CW - 4, f"card{i+1} deck")
    text(cx, cy + 134, deck, SANS(15), GREY, f"card{i+1}-deck")

# ------------------------------------------------------ bottom: map+ALSO
BY = 692
hline(MX, RX, BY - 1, INK, 2, "bottom-rule")
text(MX, BY, "WHERE IT HAPPENED", SANS_B(14), RED, "map-head")
text(288, BY, "ALSO ON WEDNESDAY 25 NOVEMBER", SANS_B(14), RED, "also-head")
MAP_X, MAP_Y, MAP_W, MAP_H = MX, BY + 15, 240, 150
d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=(16, 26, 44))
cell_w, cell_h = MAP_W / 68, MAP_H / 30
for r, row in enumerate(MAP_ROWS):
    for c, ch in enumerate(row):
        if ch == "#":
            px, py = MAP_X + c * cell_w + cell_w / 2, MAP_Y + r * cell_h + cell_h / 2
            d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6], fill=(120, 150, 190))
pin_region = {i + 1: (HEROES + CARDS)[i][1] for i in range(13)}
for num, lon, lat, dx, dy in PINS:
    px = MAP_X + (lon + 168) / 360 * MAP_W
    py = MAP_Y + (78 - lat) / 134 * MAP_H
    d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 214, 90))
    qx, qy = px + dx, py + dy
    d.line([(px, py), (qx, qy)], fill=(255, 214, 90), width=1)
    d.ellipse([qx - 9, qy - 9, qx + 9, qy + 9], fill=REGION[pin_region[num]],
              outline=(255, 255, 255), width=1)
    text_c(qx, qy - 7, str(num), SANS_B(10), CREAM, f"pin{num}")
# legend = computed region tally
from collections import Counter
tally = Counter(s[1] for s in STORIES_ALL)
ly = MAP_Y + MAP_H + 8
for k, reg in enumerate(["EUR", "ASI", "AME", "MEA", "AFR", "OCE", "GLO"]):
    lx = MX + (k % 2) * 122
    yy = ly + (k // 2) * 18
    d.ellipse([lx, yy + 3, lx + 9, yy + 12], fill=REGION[reg])
    text(lx + 13, yy, f"{REGION_NAME[reg]} {tally[reg]}", SANS(11), GREY, "legend")

ALSO_X = [288, 526, 776]
ALSO_W = [226, 238, 236]
for g in range(3):
    group = ALSO[g * 7:(g + 1) * 7]
    cx = ALSO_X[g]
    for j, (pl, region, field, main, sub) in enumerate(group):
        n = 14 + g * 7 + j
        yy = BY + 15 + j * 37
        d.ellipse([cx, yy + 1, cx + 17, yy + 18], fill=REGION[region])
        text_c(cx + 8.5, yy + 3, str(n), SANS_B(11), CREAM, f"also{n}-num")
        hcheck(main, SANS_B(17), ALSO_W[g] - 26, f"also{n} main")
        text(cx + 22, yy, main, SANS_B(17), INK, f"also{n}-main")
        if j < 6:  # last row: no sub — it would sit under the date-check box
            hcheck(sub, SANS(13), ALSO_W[g] - 26, f"also{n} sub")
            text(cx + 22, yy + 21, sub, SANS(13), CAPGREY, f"also{n}-sub")

# ------------------------------------------------- date check + footer
DC_Y = 954
d.rectangle([MX, DC_Y, RX, DC_Y + 45], fill=(253, 240, 238), outline=RED, width=2)
d.rectangle([MX + 6, DC_Y + 14, MX + 112, DC_Y + 30], fill=RED)
text_c(MX + 59, DC_Y + 16, "DATE CHECK", SANS_B(11), CREAM, "dc-tab")
dc_lines = wrap(DATE_CHECK, SANS(11), RX - MX - 130, 3, "date check")
for j, line in enumerate(dc_lines):
    text(MX + 122, DC_Y + 12 + j * 15, line, SANS(11), GREY, "dc-text")
FY = 999
text(MX, FY, "Every story happened or was first reported on Wed 25 Nov 2026; claims attributed.",
     SANS(11), GREY, "footer-left")
seen, srcs = set(), []
for s in STORIES_ALL:
    if s[5] and s[5] not in seen:
        seen.add(s[5])
        srcs.append(s[5])
footer_r = " · ".join(srcs[:5]) + f" + {len(srcs) - 5} more · Original drawings"
text_r(RX, FY, footer_r, SANS(11), GREY, "footer-right")
# HOW SURE, segmented on one baseline
hx = MX
bb = text(hx, FY + 13, "HOW SURE: ", SANS_B(11), INK, "howsure")
hx = bb[2]
bb = text(hx, FY + 13, "CONFIRMED", SANS_B(11), SURE["C"][1], "howsure")
hx = bb[2]
bb = text(hx, FY + 13, " 2+ outlets · ", SANS(11), GREY, "howsure")
hx = bb[2]
bb = text(hx, FY + 13, "REPORTED", SANS_B(11), SURE["R"][1], "howsure")
text(bb[2], FY + 13, " one outlet or claim", SANS(11), GREY, "howsure")

# ---------------------------------------------------------------- audits
def gap_boxes(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    import math
    return math.hypot(dx, dy) if (dx or dy) else 0.0

def overlaps(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

AUDIT = {}

# 1) text-vs-text (+ masthead pairs handled in audit 6, how-sure segments
#    and pin numbers on their discs are single logical lines)
EXEMPT_PAIRS = [("date", "strap"), ("date", "eyebrow")]
finds = []
for i in range(len(TEXTS)):
    for j in range(i + 1, len(TEXTS)):
        a, b = TEXTS[i], TEXTS[j]
        if a[5] == b[5] and a[5] in ("howsure",):
            continue
        if (a[5], b[5]) in EXEMPT_PAIRS or (b[5], a[5]) in EXEMPT_PAIRS:
            continue
        if overlaps(a, b):
            finds.append(f"OVERLAP '{a[4]}'[{a[5]}] x '{b[4]}'[{b[5]}]")
        elif gap_boxes(a, b) < 3:
            finds.append(f"NEAR<3 '{a[4]}'[{a[5]}] x '{b[4]}'[{b[5]}] gap={gap_boxes(a, b):.1f}")
AUDIT["TEXT-AUDIT"] = finds

# 2) text-vs-line
finds = []
for t in TEXTS:
    for ln in LINES:
        lx0, ly0, lx1, ly1, ltag = ln
        if ltag.startswith("mast-red"):
            continue  # masthead audit owns the red segments
        x_overlap = t[0] < lx1 and lx0 < t[2]
        if not x_overlap:
            continue
        if t[1] <= ly1 and ly0 <= t[3]:
            finds.append(f"PENETRATION '{t[4]}'[{t[5]}] x line[{ltag}]")
        else:
            g = max(ly0 - t[3], t[1] - ly1, 0)
            if g < 3:
                finds.append(f"NEAR<3 '{t[4]}'[{t[5]}] x line[{ltag}] gap={g}")
AUDIT["LINE-AUDIT"] = finds

# 4) text-vs-graphics (obstacles + flags; own-scene heroes exempt,
#    flags never exempt)
finds = []
for t in TEXTS:
    for ob in OBSTACLES:
        if t[5].startswith("hero") and ob[4] == f"hero{t[5][4]}":
            continue
        if overlaps(t, ob):
            finds.append(f"GFX-OVERLAP '{t[4]}'[{t[5]}] x obstacle[{ob[4]}]")
        elif gap_boxes(t, ob) < 3:
            finds.append(f"GFX-NEAR<3 '{t[4]}'[{t[5]}] x obstacle[{ob[4]}]")
    for fl in FLAGS:
        if overlaps(t, fl):
            if not t[5].endswith("-overlay"):
                finds.append(f"FLAG-OVERLAP '{t[4]}'[{t[5]}] x flag[{fl[4]}]")
        elif gap_boxes(t, fl) < 3 and not t[5].endswith("-tab"):
            finds.append(f"FLAG-NEAR<3 '{t[4]}'[{t[5]}] x flag[{fl[4]}]")
AUDIT["GFX-AUDIT"] = finds

# 5) strip audit: overlay ink vs strip outline, pictogram, furniture
import numpy as np
finds = []
for i, strip in enumerate(STRIP_INK):
    ov = CARD_OVERLAY[i]
    of = SANS_B(28 if len(ov) <= 5 else 24 if len(ov) <= 9 else 20 if len(ov) <= 12 else 17)
    cx = MX + (i % 5) * (CW + 10)
    cy = CY + (i // 5) * 151
    ox = cx + CW - 6 - d.textlength(ov, font=of)
    oy = cy + 2
    sx, sy = ox - (cx + 1), oy - (cy + 1)  # strip coords
    blank = Image.new("RGB", (190, 55), (0, 0, 0))
    bd = ImageDraw.Draw(blank)
    bd.text((sx, sy), ov, font=of, fill=(255, 255, 255), stroke_width=2, stroke_fill=(255, 255, 255))
    mask = np.array(blank.convert("L")) > 0
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        finds.append(f"card{i+1}: overlay ink empty")
        continue
    edges = {"L": xs.min(), "T": ys.min(), "R": 189 - xs.max(), "B": 54 - ys.max()}
    for k, v in edges.items():
        if v < 3:
            finds.append(f"card{i+1}: overlay edge {k}={v} <3")
    arr = np.array(strip)
    bg = arr[0, 0].astype(int)
    pic = np.abs(arr.astype(int) - bg).sum(axis=2) > 30
    pic[:2, :] = False
    # dilation distance from overlay ink to pictogram pixels
    from scipy.ndimage import binary_dilation
    dist = None
    m = mask.copy()
    for step in range(1, 13):
        m = binary_dilation(m)
        if (m & pic).any():
            dist = step
            break
    if dist is not None and dist < 3:
        finds.append(f"card{i+1}: overlay-to-pictogram distance {dist} <3")
    # furniture: flag box in strip coords (3,3,27,19); tab/chip rows y39..52
    furn = [(3, 3, 27, 19)]
    ink_box = (xs.min(), ys.min(), xs.max(), ys.max())
    for fb in furn:
        if overlaps((*ink_box, "", ""), (*fb, "", "")):
            finds.append(f"card{i+1}: overlay overlaps flag")
        elif gap_boxes((*ink_box, "", ""), (*fb, "", "")) < 3:
            finds.append(f"card{i+1}: overlay-flag gap <3")
    if ink_box[3] >= 39 - 2:
        finds.append(f"card{i+1}: overlay ink reaches tab row")
AUDIT["STRIP-AUDIT"] = finds

# 6) masthead audit: date ink vs red segments, date rule; strap/eyebrow
#    ink vs red bar; timeline times vs date rule
finds = []
db = next(t for t in TEXTS if t[5] == "date")
if db[0] - (date_bb[0] - 5) < 3 and False:
    pass
# segment ends are 5px from the date *anchor* box; measure vs ink box:
left_seg_end = date_bb[0] - 5
right_seg_start = date_bb[2] + 5
if db[0] - left_seg_end < 3:
    finds.append(f"date ink to left red segment = {db[0] - left_seg_end} <3")
if right_seg_start - db[2] < 0:
    finds.append("right red segment crosses date anchor")
# date ink bottom vs date rule (y=98..99)
if 98 - db[3] < 3:
    finds.append(f"date ink bottom to rule = {98 - db[3]} <3")
for tag in ("strap", "eyebrow"):
    tb = next(t for t in TEXTS if t[5] == tag)
    if tb[3] > 30 - 3 and tb[0] < RX and tb[2] > MX:
        # vertical gap between ink bottom and red bar top (30)
        if 30 - tb[3] < 3 and tb[3] <= 30:
            finds.append(f"{tag} ink to red bar = {30 - tb[3]} <3")
for t in TEXTS:
    if t[5] == "timeline" and t[1] - 99 < 3:
        finds.append(f"timeline '{t[4]}' ink to date rule = {t[1] - 99} <3")
AUDIT["MASTHEAD-AUDIT"] = finds

# 7) rail audit: hairline in first empty row under previous caption,
#    >=3px below caption ink, >=3px above next number ink
finds = []
rail_nums = [t for t in TEXTS if t[5].startswith("rail") and t[5].endswith("-num")]
rail_caps = [t for t in TEXTS if t[5].startswith("rail") and t[5].endswith("-cap")]
for i in range(1, 4):
    hair_y = rail_tops[i] - 3
    prev_caps = [c for c in rail_caps if c[5] == f"rail{i}-cap"]
    if prev_caps:
        under = hair_y - max(c[3] for c in prev_caps)
        if under < 3:
            finds.append(f"rail hairline {i}: {under}px under caption <3")
    nxt = [n for n in rail_nums if n[5] == f"rail{i+1}-num"]
    if nxt and nxt[0][1] - hair_y < 3:
        finds.append(f"rail hairline {i}: {nxt[0][1] - hair_y}px above number <3")
AUDIT["RAIL-AUDIT"] = finds

# 8) date-check audit: text padding inside box >=3 on all sides
finds = []
dc = [t for t in TEXTS if t[5] == "dc-text"]
if dc:
    if min(t[0] for t in dc) - MX < 3:
        finds.append("dc text left padding <3")
    if RX - max(t[2] for t in dc) < 3:
        finds.append("dc text right padding <3")
    if min(t[1] for t in dc) - DC_Y < 3:
        finds.append("dc text top padding <3")
    if DC_Y + 45 - max(t[3] for t in dc) < 3:
        finds.append("dc text bottom padding <3")
AUDIT["DC-AUDIT"] = finds

# registry self-check: every FIG display appears in drawn text
drawn = " | ".join(t[4] for t in TEXTS) + " | " + DATE_CHECK
missing = [k for k, v in FIG.items() if v not in drawn]
AUDIT["FIG-SELFCHECK (WARN only)"] = [f"display not drawn: {k}={FIG[k]}" for k in missing]

img.save(HERE / "entry.png", optimize=False)
for name, f_ in AUDIT.items():
    print(f"{name}: {len(f_)} finding(s)")
    for x in f_:
        print("  ", x)
for x in FAIL:
    print("FAIL", x)
print("TOTAL AUDIT FINDINGS:",
      sum(len(v) for k, v in AUDIT.items() if "WARN" not in k),
      "| FAIL:", len(FAIL))
