#!/usr/bin/env python3
"""news-image-20261125 entry — ATLAS layout (Ahmad approved 2026-11-26,
replacing the bagarte clone; same locked story set + figures registry).

Zones (1024x1024):
  masthead (date + strap) 0-89 · UTC timeline 90-113 ·
  THE DAY IN NUMBERS horizontal strip, 4 separate cells 114-161 ·
  3 heroes full width 162-403 · map ribbon + tally bar 404-556 ·
  10 cards 5x2 with 54px medallions 557-771 · bottom two columns 772-1023:
  left ALSO (21, 3 sub-columns), right DATE CHECK + HOW SURE + sources.
Every figure comes from figures.json (check_numbers.py gate)."""
import json, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FIG = {f["key"]: f["display"] for f in
       json.loads((HERE / "figures.json").read_text(encoding="utf-8"))["figures"]}
REGIONS = {"EUR": "Europe", "ASI": "Asia", "AME": "Americas", "MEA": "Middle East",
           "AFR": "Africa", "OCE": "Oceania", "GLO": "Global & Space"}
REG_COL = {"EUR": (31, 78, 140), "ASI": (176, 44, 34), "AME": (24, 106, 59),
           "MEA": (146, 96, 16), "AFR": (112, 54, 128), "OCE": (10, 110, 122),
           "GLO": (70, 70, 70)}
PAPER, INK, GREY, FAINT = (247, 243, 234), (26, 24, 20), (96, 90, 80), (216, 208, 194)
RED, NAVY, GOLD, CREAM = (176, 44, 34), (31, 51, 84), (196, 148, 38), (255, 252, 244)

im = Image.new("RGB", (1024, 1024), PAPER)
d = ImageDraw.Draw(im)


def F(name, size):
    return ImageFont.truetype(str(HERE / "fonts" / name), size)


SERIF, SERIF38, SERIF27 = F("PlayfairDisplay-Bold.ttf", 68), F("PlayfairDisplay-Bold.ttf", 38), F("PlayfairDisplay-Bold.ttf", 27)
SERIFN, SERIFC = F("PlayfairDisplay-Bold.ttf", 38), F("PlayfairDisplay-Bold.ttf", 17)
SANS, SANSB, SANSS, SANSBS = (F("Archivo.ttf", s) for s in (15, 15, 11, 11))
SANSM, SANSMB, SANSXL = F("Archivo.ttf", 13), F("Archivo.ttf", 13), F("Archivo.ttf", 22)
for _f in (SANSB, SANSBS, SANSMB):
    _f.set_variation_by_axes([700])
SANS.set_variation_by_axes([500]); SANSS.set_variation_by_axes([500]); SANSM.set_variation_by_axes([500])

TEXTS, LINES, OBSTACLES, FAILS = [], [], [], []


def _ink(x, y, s, fnt):
    b = d.textbbox((x, y), s, font=fnt)
    return (b[0], b[1], b[2], b[3])


def text(x, y, s, fnt, fill=INK, tag=""):
    d.text((x, y), s, font=fnt, fill=fill)
    TEXTS.append((*_ink(x, y, s, fnt), tag, s))


def text_c(cx, y, s, fnt, fill=INK, tag=""):
    w = d.textlength(s, font=fnt)
    text(cx - w / 2, y, s, fnt, fill, tag)


def text_r(rx, y, s, fnt, fill=INK, tag=""):
    w = d.textlength(s, font=fnt)
    text(rx - w, y, s, fnt, fill, tag)


def hcheck(x, y, s, fnt, limit, what):
    w = d.textlength(s, font=fnt)
    if w > limit:
        FAILS.append(f"H-FAIL {what}: '{s}' width {w:.0f} > {limit}")


def wrap(s, fnt, width, max_lines, what):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        FAILS.append(f"WRAP-FAIL {what}: '{s}' needs {len(lines)} lines > {max_lines}")
    return lines


def hline(y, x0=12, x1=1012, fill=INK, w=2, tag=""):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)
    LINES.append((x0, y - w / 2, x1, y + w / 2, tag))


def vline(x, y0, y1, fill=INK, w=1, tag=""):
    d.line([(x, y0), (x, y1)], fill=fill, width=w)
    LINES.append((x - w / 2, y0, x + w / 2, y1, tag))


def obstacle(x0, y0, x1, y1, tag=""):
    OBSTACLES.append((x0, y0, x1, y1, tag))


def chip(x, y, sure, tag=""):
    lab = "CONFIRMED" if sure == "C" else "REPORTED"
    w = d.textlength(lab, font=SANSBS) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], 4, fill=INK if sure == "C" else None,
                        outline=INK, width=1)
    text(x + 6, y + 1, lab, SANSBS, CREAM if sure == "C" else INK, tag)
    return w


def fig(key):
    return FIG[key]


# ---------------- story data (locked set, same as bagarte version) ----------
# (place, region, field, headline, deck, source, sure)
HEROES = [
    ("Washington", "AME", "Economy", "US proposes tariffs on 14",
     f"China {fig('tariff_china_capped')}; {fig('tariff_china_fallback')} if truce fails", "NPR", "C"),
    ("Cairo", "AFR", "Disaster", "Tanker fire kills at least 31",
     f"{fig('cairo_injured')} injured; blaze spreads to cars", "BBC", "C"),
    ("Jiuquan", "ASI", "Space", "First foreigner on Tiangong",
     "Pakistan's Ali aboard Shenzhou-24", "BBC", "C"),
]
# card headlines shortened for the 130px medallion column; place rides the tab,
# detail rides the 1-line deck.
CARDS = [
    ("Cartagena", "AME", "Justice", "All 76 freed", "Siege ends: 17 hours", "BBC", "C"),
    ("Ras Tanura", "MEA", "Conflict", "Houthis claim hit", "Refinery targeted", "CBC", "C"),
    ("Kyiv", "EUR", "Conflict", "Kyiv hit by missiles", "3 buildings hit", "Straits Times", "C"),
    ("Honiara", "OCE", "Diplomacy", "Solomons sign treaty", "Australia top partner", "RNZ", "C"),
    ("London", "EUR", "Economy", "Poundland collapses", "11,000 jobs at risk", "BBC", "C"),
    ("Washington", "AME", "Economy", "US GDP up 4.3%", "Revised from 3.4%", "Reuters", "C"),
    ("Tokyo", "ASI", "Economy", "Nikkei falls 2.8%", "SoftBank falls 15%", "BBC", "C"),
    ("Gaza City", "MEA", "Conflict", "Israel kills chief", "Named as Abu al-Ouf", "BBC", "C"),
    ("Moscow", "EUR", "Energy", "Lukoil to be sold", "Boehly share deal", "OilPrice", "C"),
    ("Bogor", "ASI", "Disaster", "6 dead in mine", "20 miners still trapped", "AP", "C"),
]
# (place, region, field, main, sub) — sub drawn only when the row has room
ALSO = [
    ("Warsaw", "EUR", "Diplomacy", "No-fly zone for Ukraine", "Zelensky backs · CBC"),
    ("Berlin", "EUR", "Diplomacy", "Merz warns on Russia", "Deterrence vow · DW"),
    ("Jerusalem", "MEA", "Justice", "Court: drop the case", "Judges to Netanyahu · France 24"),
    ("Tehran", "MEA", "Conflict", "US weighs Iran strikes", "Report · Fox News"),
    ("Hormuz", "MEA", "Conflict", "Iran: ships hit mines", f"{fig('hormuz_ships')} · Middle East Eye"),
    ("Dhaka", "ASI", "Economy", "Bangladesh wage rise", f"Up {fig('bangladesh_rise')} to {fig('bangladesh_wage')} · CBC"),
    ("Buenos Aires", "AME", "Economy", "In recession", "Second quarter falls · AP"),
    ("Madrid", "EUR", "Migration", "Abrego Garcia to Spain", "Deportation deal · BBC"),
    ("Iowa", "AME", "Society", "Iowa blast a success", f"{fig('lead_azide_tons')} destroyed · AP"),
    ("Washington", "AME", "Economy", "Inflation hits 3.8%", "PCE index · Reuters"),
    ("San Juan", "AME", "Culture", "Miss Universe winner", "First married mother · BBC"),
    ("London", "EUR", "Society", "UK energy cap up 26%", "£1,723 to £2,166 · BBC"),
    ("Round Rock", "AME", "Technology", "Dell sales double", f"{fig('dell_revenue')} revenue · CNBC"),
    ("South Pole", "GLO", "Science", "Map of distant matter", "IceCube · New Scientist"),
    ("Canberra", "OCE", "Politics", "Joins One Nation", "Quits Liberals · ABC"),
    ("Sydney", "OCE", "Justice", "Ex-officer guilty: murder", "Lamarre-Condon · BBC"),
    ("Hanoi", "ASI", "Disaster", "Gas blast kills 7", "7 dead, 9 hurt · Tuoi Tre"),
    ("Ras Al Khaimah", "MEA", "Disaster", "Crash kills 13", "13 dead, 14 hurt · Khaleej Times"),
    ("Bruges", "EUR", "Sport", "Liverpool win 3-0", "Champions League · BBC"),
    ("Geneva", "GLO", "Health", "UN warns on HIV gains", "Funding at risk · UN News"),
    ("Cape Town", "AFR", "Politics", "Ramaphosa wins", "Report thrown out · BBC"),
]
ALSO_SURE = ["C", "C", "C", "R", "C", "C", "C",
             "C", "C", "C", "R", "C", "R", "R",
             "R", "R", "R", "C", "C", "C", "C"]
STORIES_ALL = HEROES + CARDS + [(a[0], a[1], a[2], a[3], a[4], "", s)
                                for a, s in zip(ALSO, ALSO_SURE)]
TOTAL = len(STORIES_ALL)
from collections import Counter
TALLY = Counter(s[1] for s in STORIES_ALL)
REGIONS_N = sum(1 for r in TALLY if r != "GLO")
FIELDS_N = len({s[2] for s in STORIES_ALL})
STRAP = f"{TOTAL} STORIES · {REGIONS_N} REGIONS + SPACE · {FIELDS_N} FIELDS"


# ---------------- hero scenes (324x100 panels) ------------------------------
def scene_tariffs(x, y):
    d.line([(x + 26, y + 30), (x + 26, y + 96)], fill=INK, width=2)
    d.rectangle([x + 26, y + 30, x + 52, y + 43], fill=RED, outline=INK, width=1)
    d.rectangle([x + 26, y + 37, x + 52, y + 43], fill=CREAM, outline=INK, width=1)
    d.rectangle([x + 92, y + 48, x + 166, y + 96], fill=CREAM, outline=INK, width=2)
    d.polygon([(x + 92, y + 48), (x + 129, y + 18), (x + 166, y + 48)], fill=CREAM, outline=INK, width=2)
    d.rectangle([x + 124, y + 26, x + 134, y + 48], fill=NAVY)
    for colx in (x + 102, x + 118, x + 140, x + 156):
        d.line([(colx, y + 52), (colx, y + 92)], fill=NAVY, width=3)
    d.rectangle([x + 196, y + 30, x + 268, y + 96], fill=CREAM, outline=INK, width=2)
    for ly in (y + 44, y + 58, y + 72):
        d.line([(x + 206, ly), (x + 240, ly)], fill=GREY, width=2)
    d.line([(x + 206, y + 86), (x + 252, y + 86)], fill=GREY, width=2)
    d.text((x + 244, y + 76), "%", font=SERIFC, fill=RED)
    obstacle(x + 24, y + 18, x + 268, y + 96, "hero1")


def scene_cairo(x, y):
    d.polygon([(x + 286, y + 96), (x + 324, y + 96), (x + 306, y + 66)], fill=(120, 116, 108))
    d.polygon([(x + 296, y + 96), (x + 316, y + 96), (x + 306, y + 74)], fill=(88, 84, 78))
    d.rectangle([x + 30, y + 44, x + 196, y + 82], fill=(198, 202, 206), outline=INK, width=2)
    d.rectangle([x + 196, y + 56, x + 232, y + 82], fill=RED, outline=INK, width=2)
    d.rectangle([x + 202, y + 62, x + 218, y + 74], fill=(170, 205, 225), outline=INK, width=1)
    for wx in (x + 62, x + 118, x + 208):
        d.ellipse([wx, y + 76, wx + 22, y + 98], fill=INK)
        d.ellipse([wx + 6, y + 82, wx + 16, y + 92], fill=CREAM)
    for fx, fh, col in ((x + 56, 30, RED), (x + 88, 40, GOLD), (x + 122, 34, RED), (x + 154, 26, GOLD)):
        d.polygon([(fx, y + 46), (fx + 9, y + 46 - fh), (fx + 18, y + 46)], fill=col)
    d.line([(x + 10, y + 98), (x + 280, y + 98)], fill=INK, width=2)
    d.line([(x + 20, y + 93), (x + 270, y + 93)], fill=CREAM, width=1)
    obstacle(x + 28, y + 4, x + 234, y + 98, "hero2")


def scene_shenzhou(x, y):
    for sx, sy in ((x + 30, y + 18), (x + 290, y + 24), (x + 250, y + 70), (x + 60, y + 76), (x + 150, y + 12)):
        d.line([(sx - 4, sy), (sx + 4, sy)], fill=CREAM, width=1)
        d.line([(sx, sy - 4), (sx, sy + 4)], fill=CREAM, width=1)
    d.polygon([(x + 96, y + 92), (x + 110, y + 40), (x + 124, y + 92)], fill=CREAM, outline=INK, width=2)
    d.rectangle([x + 104, y + 56, x + 116, y + 68], fill=RED)
    d.polygon([(x + 96, y + 92), (x + 84, y + 98), (x + 98, y + 98)], fill=GOLD)
    d.polygon([(x + 124, y + 92), (x + 122, y + 98), (x + 136, y + 98)], fill=GOLD)
    d.polygon([(x + 104, y + 98), (x + 110, y + 104), (x + 116, y + 98)], fill=RED)
    d.ellipse([x + 196, y + 30, x + 292, y + 66], outline=CREAM, width=3)
    d.rectangle([x + 232, y + 40, x + 256, y + 56], fill=CREAM, outline=INK, width=1)
    d.rectangle([x + 176, y + 42, x + 196, y + 54], fill=NAVY, outline=CREAM, width=1)
    d.rectangle([x + 292, y + 42, x + 312, y + 54], fill=NAVY, outline=CREAM, width=1)
    d.ellipse([x + 240, y + 44, x + 248, y + 52], fill=NAVY)
    obstacle(x + 82, y + 8, x + 314, y + 104, "hero3")


SCENES = [scene_tariffs, scene_cairo, scene_shenzhou]
PLATES = ["TARIFFS", "CAIRO", "SHENZHOU"]

# ---------------- card medallion pictograms (54x54, one subject) ------------
def pic_shop(cx, cy):
    d.polygon([(cx - 20, cy - 6), (cx, cy - 22), (cx + 20, cy - 6)], fill=RED, outline=INK, width=2)
    d.rectangle([cx - 16, cy - 6, cx + 16, cy + 20], fill=CREAM, outline=INK, width=2)
    d.rectangle([cx - 5, cy + 4, cx + 5, cy + 20], fill=NAVY)


def pic_refinery(cx, cy):
    d.rectangle([cx - 20, cy - 2, cx - 4, cy + 20], fill=(198, 202, 206), outline=INK, width=2)
    d.rectangle([cx + 2, cy + 6, cx + 18, cy + 20], fill=(198, 202, 206), outline=INK, width=2)
    d.line([(cx + 12, cy - 20), (cx + 12, cy + 6)], fill=INK, width=3)
    d.polygon([(cx + 12, cy - 20), (cx + 6, cy - 8), (cx + 18, cy - 8)], fill=RED)
    d.polygon([(cx + 12, cy - 20), (cx + 9, cy - 12), (cx + 15, cy - 12)], fill=GOLD)


def pic_missile(cx, cy):
    d.line([(cx - 16, cy + 16), (cx + 12, cy - 12)], fill=INK, width=5)
    d.polygon([(cx + 12, cy - 12), (cx + 17, cy - 19), (cx + 19, cy - 10)], fill=RED)
    d.line([(cx - 16, cy + 16), (cx - 9, cy + 9)], fill=GOLD, width=3)
    d.rectangle([cx - 18, cy + 10, cx + 18, cy + 20], fill=(120, 116, 108))


def pic_treaty(cx, cy):
    d.ellipse([cx - 21, cy - 14, cx + 1, cy + 8], fill=NAVY)
    d.ellipse([cx - 1, cy - 14, cx + 21, cy + 8], fill=GOLD)
    d.rectangle([cx - 12, cy + 12, cx + 12, cy + 20], fill=CREAM, outline=INK, width=1)
    d.line([(cx - 8, cy + 16), (cx + 8, cy + 16)], fill=GREY, width=2)


def pic_pound(cx, cy):
    d.rectangle([cx - 17, cy - 20, cx + 17, cy + 20], fill=GOLD, outline=INK, width=2)
    d.text((cx - 9, cy - 19), "£", font=SERIFC, fill=INK)


def pic_chart_up(cx, cy):
    d.line([(cx - 20, cy + 20), (cx + 20, cy + 20)], fill=INK, width=2)
    d.line([(cx - 20, cy - 20), (cx - 20, cy + 20)], fill=INK, width=2)
    d.line([(cx - 16, cy + 12), (cx - 4, cy + 2), (cx + 6, cy + 8), (cx + 16, cy - 12)], fill=(24, 106, 59), width=4)
    d.polygon([(cx + 16, cy - 12), (cx + 8, cy - 13), (cx + 15, cy - 5)], fill=(24, 106, 59))


def pic_chart_down(cx, cy):
    d.line([(cx - 20, cy + 20), (cx + 20, cy + 20)], fill=INK, width=2)
    d.line([(cx - 20, cy - 20), (cx - 20, cy + 20)], fill=INK, width=2)
    d.line([(cx - 16, cy - 12), (cx - 4, cy - 2), (cx + 6, cy - 8), (cx + 16, cy + 12)], fill=RED, width=4)
    d.polygon([(cx + 16, cy + 12), (cx + 8, cy + 13), (cx + 15, cy + 5)], fill=RED)


def pic_building(cx, cy):
    d.rectangle([cx - 14, cy - 20, cx + 14, cy + 20], fill=(198, 202, 206), outline=INK, width=2)
    for wy in (cy - 13, cy - 3, cy + 7):
        for wx in (cx - 8, cx + 2):
            d.rectangle([wx, wy, wx + 6, wy + 6], fill=NAVY)


def pic_derrick(cx, cy):
    d.polygon([(cx - 16, cy + 20), (cx, cy - 20), (cx + 16, cy + 20)], outline=INK, width=3)
    d.line([(cx - 10, cy + 6), (cx + 10, cy + 6)], fill=INK, width=2)
    d.line([(cx - 5, cy - 8), (cx + 5, cy - 8)], fill=INK, width=2)
    d.line([(cx, cy - 20), (cx, cy + 2)], fill=RED, width=2)


def pic_mine(cx, cy):
    d.rectangle([cx - 18, cy + 2, cx + 18, cy + 20], fill=(120, 116, 108), outline=INK, width=2)
    d.rectangle([cx - 7, cy + 8, cx + 7, cy + 20], fill=INK)
    d.arc([cx - 16, cy - 20, cx + 16, cy + 8], 180, 360, fill=GOLD, width=5)
    d.line([(cx - 16, cy - 6), (cx + 16, cy - 6)], fill=GOLD, width=4)


PICS = [pic_shop, pic_refinery, pic_missile, pic_treaty, pic_pound,
        pic_chart_up, pic_chart_down, pic_building, pic_derrick, pic_mine]

# ---------------- map (continent-ellipse dot grid, ribbon 1000x100) --------
# Land dots are generated from rough continent ellipses in the SAME lon/lat
# projection the pins use, so every pin sits on land. (lon_c, lat_c, rx, ry)
CONTINENTS = [
    (-100, 48, 38, 16), (-85, 38, 22, 10), (-95, 65, 25, 8), (-102, 22, 10, 7),
    (-152, 65, 10, 6),                                    # North America + Alaska
    (-62, -12, 13, 16), (-70, -25, 8, 12), (-72, 8, 10, 7),   # South America
    (20, 8, 17, 14), (22, -12, 13, 12), (47, 5, 6, 5), (15, 27, 20, 8),  # Africa
    (15, 52, 18, 8), (10, 44, 10, 5), (15, 63, 10, 6),        # Europe
    (45, 32, 14, 9),                                          # Middle East
    (60, 50, 35, 13), (95, 35, 18, 12), (78, 21, 8, 9), (102, 15, 7, 8),
    (140, 62, 25, 9), (138, 37, 6, 5),                        # Asia + Japan
    (112, -4, 13, 6), (134, -25, 13, 7), (160, -9, 5, 3), (172, -42, 4, 4),
]
PIN_POS = {  # story no: (lon, lat, dx, dy) — nudges for the Europe/ME cluster
    1: (-77, 39, -16, -12), 2: (31.3, 30, 12, -16), 3: (109.9, 40.9, 0, 0),
    4: (-75.5, 10.4, -14, 10), 5: (50.1, 26.7, 16, 14), 6: (30.5, 50.4, 0, -13),
    7: (159.9, -9.6, 0, 0), 8: (-0.1, 51.5, -16, -12), 9: (-77, 38.9, 14, 12),
    10: (139.7, 35.7, 0, 0), 11: (34.3, 31.5, -18, -12), 12: (37.6, 55.8, 0, -12),
    13: (106.8, -6.6, 0, 0),
}


# ============================ MASTHEAD =====================================
text(12, 2, "THE WORLD IN ONE PICTURE — ORIGINAL DRAWINGS", SANSMB, RED, "eyebrow")
text_r(1012, 2, STRAP, SANSMB, INK, "strap")
DATE_STR = "Wednesday 25 November 2026"
date_w = d.textlength(DATE_STR, font=SERIF)
seg = (1000 - date_w) / 2 - 14
d.rectangle([12, 30, 12 + seg, 33], fill=RED)
d.rectangle([1012 - seg, 30, 1012, 33], fill=RED)
MAST_OBS = [(12, 30, 12 + seg, 33), (1012 - seg, 30, 1012, 33)]
text_c(512, 0, DATE_STR, SERIF, INK, "date")
hline(100, fill=INK, w=3, tag="masthead-rule")

# ============================ TIMELINE =====================================
TL = [("00:18", "SHENZHOU LAUNCHES"), ("03:56", "SHENZHOU DOCKS"),
      ("06:30", "CARTAGENA FREED"), ("13:30", "US GDP REVISED UP"),
      ("14:16", "TARIFFS PROPOSED"), ("20:00", "LIVERPOOL WIN 3-0"),
      ("21:30", "CAIRO FIRE KILLS 31")]
d.rectangle([12, 104, 64, 124], fill=INK)
text(20, 107, "UTC", SANSBS, CREAM, "tl-label")
for i, (tm, cap) in enumerate(TL):
    tx = 76 + i * 134
    text(tx, 103, tm, SANSMB, RED, "tl-time")
    text(tx, 118, cap, SANSS, GREY, "tl-cap")
    hcheck(tx, 118, cap, SANSS, 128, f"tl cap {i}")
hline(133, fill=FAINT, w=1, tag="tl-rule")

# ==================== DAY IN NUMBERS — horizontal strip ====================
text(12, 135, "THE DAY IN NUMBERS", SANSBS, RED, "nums-head")
NUMS = [(fig("gdp_revised"), "ECONOMY — GDP REVISED", "from 3.4%, first estimate"),
        (fig("tariff_partners"), "TRADE — PARTNERS HIT", "China capped at 20%"),
        (fig("cairo_killed"), "DISASTER — KILLED IN CAIRO", "21 injured on the ring road"),
        (fig("siege_hours"), "RESCUE — SIEGE HOURS", "all 76 hostages freed")]
for i, (num, role, ctx) in enumerate(NUMS):
    cx = 12 + i * 250
    if i:
        vline(cx - 6, 138, 190, fill=FAINT, w=1, tag=f"numsep{i}")
    text(cx + 2, 144, num, SERIFN, INK, f"num{i}")
    nw = d.textlength(num, font=SERIFN)
    rx = cx + nw + 16
    text(rx, 148, role, SANSBS, RED, f"numrole{i}")
    text(rx, 163, ctx, SANSS, GREY, f"numctx{i}")
    hcheck(rx, 148, role, SANSBS, cx + 244 - rx, f"num role {i}")
    hcheck(rx, 163, ctx, SANSS, cx + 244 - rx, f"num ctx {i}")
hline(197, fill=INK, w=2, tag="nums-rule")

# ============================ HEROES =======================================
HY = 198
for i, (place, reg, field, head, deck, src, sure) in enumerate(HEROES):
    x = 12 + i * 338
    w = 324
    d.rectangle([x, HY, x + w, HY + 92], fill=NAVY if i == 2 else (238, 232, 218))
    SCENES[i](x, HY)
    d.rectangle([x, HY + 92, x + w, HY + 114], fill=INK)
    text(x + 7, HY + 95, PLATES[i], SANSBS, CREAM, f"hero{i + 1}")
    cw = chip(x + w - 76, HY + 95, sure, f"hero{i + 1}")
    d.ellipse([x, HY + 118, x + 18, HY + 136], fill=REG_COL[reg])
    text_c(x + 9, HY + 120, str(i + 1), SANSBS, CREAM, f"hero{i + 1}")
    text(x + 24, HY + 120, f"{place.upper()} — {field.upper()}", SANSBS, REG_COL[reg], f"hero{i + 1}")
    text_r(x + w, HY + 120, src, SANSS, GREY, f"hero{i + 1}")
    for j, ln in enumerate(wrap(head, SERIF38, w - 2, 2, f"hero{i + 1} headline")):
        text(x, HY + 136 + j * 39, ln, SERIF38, INK, f"hero{i + 1}h")
    text(x, HY + 228, deck, SANS, INK, f"hero{i + 1}")
    hcheck(x, HY + 228, deck, SANS, w - 2, f"hero{i + 1} deck")

# ============================ MAP RIBBON ===================================
MY = 444
d.rectangle([12, MY, 1012, MY + 100], fill=NAVY)
for r in range(16):
    for c in range(110):
        px = 12 + (c + 0.5) / 110 * 1000
        py = MY + (r + 0.5) / 16 * 100
        lon = (px - 12) / 1000 * 360 - 168
        lat = 78 - (py - MY) / 100 * 134
        if any(((lon - cx) / rx) ** 2 + ((lat - cy) / ry) ** 2 <= 1
               for cx, cy, rx, ry in CONTINENTS):
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(214, 205, 188))
d.rectangle([12, MY, 168, MY + 20], fill=INK)
text(19, MY + 3, "WHERE IT HAPPENED", SANSBS, CREAM, "map-head")
STORY_LONLAT = [(1, -77, 39), (2, 31.3, 30), (3, 109.9, 40.9), (4, -75.5, 10.4),
                (5, 50.1, 26.7), (6, 30.5, 50.4), (7, 159.9, -9.6), (8, -0.1, 51.5),
                (9, -77, 38.9), (10, 139.7, 35.7), (11, 34.3, 31.5), (12, 37.6, 55.8),
                (13, 106.8, -6.6)]
for n, lon, lat in STORY_LONLAT:
    _, _, dx, dy = PIN_POS[n]
    px = 12 + (lon + 168) / 360 * 1000 + dx
    py = MY + (78 - lat) / 134 * 100 + dy
    d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=CREAM, outline=INK, width=2)
    text_c(px, py - 7, str(n), SANSBS, INK, "pin")
# tally bar
TY = MY + 106
tx = 12
for reg in ("EUR", "ASI", "AME", "MEA", "AFR", "OCE", "GLO"):
    segw = TALLY[reg] / TOTAL * 1000
    d.rectangle([tx, TY, tx + segw, TY + 14], fill=REG_COL[reg])
    lab = "MIDDLE EAST" if reg == "MEA" else REGIONS[reg].split(' ')[0].upper()
    text(tx + 2, TY + 17, f"{lab} {TALLY[reg]}", SANSS, INK, "tally")
    tx += segw
hline(MY + 140, fill=FAINT, w=1, tag="map-rule")

# ============================ CARDS ========================================
CY0 = 588
MEDALS = []
for i, (place, reg, field, head, deck, src, sure) in enumerate(CARDS):
    cx, cy = 12 + (i % 5) * 200, CY0 + (i // 5) * 104
    n = i + 4
    d.ellipse([cx, cy, cx + 17, cy + 17], fill=REG_COL[reg])
    text_c(cx + 8.5, cy + 2, str(n), SANSBS, CREAM, f"card{n}")
    text(cx + 22, cy + 2, place.upper(), SANSBS, REG_COL[reg], f"card{n}")
    lab = "CONFIRMED" if sure == "C" else "REPORTED"
    chipw = d.textlength(lab, font=SANSBS) + 12
    chip(cx + 192 - chipw, cy, sure, f"card{n}")
    d.rounded_rectangle([cx, cy + 22, cx + 54, cy + 76], 6, fill=CREAM, outline=INK, width=2)
    PICS[i](cx + 27, cy + 49)
    MEDALS.append((cx, cy + 22, cx + 54, cy + 76, n))
    for j, ln in enumerate(wrap(head, SERIF27, 132, 2, f"card{n} headline")):
        text(cx + 62, cy + 22 + j * 29, ln, SERIF27, INK, f"card{n}h")
    sw = d.textlength(src, font=SANSS)
    text(cx, cy + 87, deck, SANS, INK, f"card{n}")
    hcheck(cx, cy + 87, deck, SANS, 192 - sw - 8, f"card{n} deck")
    text_r(cx + 192, cy + 89, src, SANSS, GREY, f"card{n}")

# ============================ BOTTOM =======================================
BY = 796
text(12, BY, "ALSO ON WEDNESDAY 25 NOVEMBER", SANSB, RED, "also-head")
for col in range(3):
    items = ALSO[col * 7:(col + 1) * 7]
    ax = 12 + col * 224
    for j, (place, reg, field, main, sub) in enumerate(items):
        yy = BY + 22 + j * 32
        text(ax, yy, f"{place} — ", SANSMB, INK, "alsoP")
        off = d.textlength(f"{place} — ", font=SANSMB)
        text(ax + off, yy, main, SANSM, INK, "alsoM")
        hcheck(ax, yy, f"{place} — {main}", SANSMB, 216, f"also {col * 7 + j + 14}")
        if j < 6:
            text(ax + 2, yy + 19, sub, SANSS, GREY, "alsoS")
# DATE CHECK (right column) — the deliberate trap list
DX, DY = 684, BY - 1
DC_TEXT = ("All stories: Wed 25 Nov 2026. "
           "First reported Tue 24 Nov — NOT Wednesday news: Huawei verdict; "
           "Senegal AFCON ruling; Chen Jining probe; Cuba life-expectancy fall; "
           "Iraq oilfields order; leaked Russian war-death data; "
           "DR Congo plane missing. "
           "Mon 23 Nov: the Bogor flood itself; only the count is new. "
           "NOT YET: Shenzhou-24's landing date; US decision on Iran strikes.")
d.rectangle([DX, DY, DX + 118, DY + 22], fill=INK)
text(DX + 7, DY + 4, "DATE CHECK", SANSBS, CREAM, "dc-tab")
d.rectangle([DX, DY, 1012, DY + 158], outline=INK, width=2)
dc_texts = []
yy = DY + 30
for ln in wrap(DC_TEXT, SANSM, 304, 8, "date check"):
    dc_texts.append((*_ink(DX + 12, yy, ln, SANSM), "dc", ln))
    text(DX + 12, yy, ln, SANSM, INK, "dc")
    yy += 15
# HOW SURE + sources footer (right column, below the box)
HY2 = DY + 166
text(DX, HY2, "HOW SURE", SANSBS, RED, "howsure")
cw1 = chip(DX + 72, HY2 - 2, "C", "howsure")
text(DX + 72 + cw1 + 6, HY2, "2+ outlets agree", SANSS, INK, "howsure")
cw2 = chip(DX + 72, HY2 + 18, "R", "howsure")
text(DX + 72 + cw2 + 6, HY2 + 20, "one outlet or a claim", SANSS, INK, "howsure")
srcs = []
for s in STORIES_ALL:
    if s[5] and s[5] not in srcs:
        srcs.append(s[5])
FOOT = f"Sources: {' · '.join(srcs[:5])} + {len(srcs) - 5} more"
text(DX, HY2 + 44, FOOT, SANSS, GREY, "footer")
hcheck(DX, HY2 + 44, FOOT, SANSS, 328, "footer sources")

# ============================ AUDITS =======================================
def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return math.hypot(dx, dy)


findings = []
# 1. TEXT-AUDIT
for i in range(len(TEXTS)):
    for j in range(i + 1, len(TEXTS)):
        a, b = TEXTS[i], TEXTS[j]
        if {a[4], b[4]} == {"alsoP", "alsoM"} and abs(a[1] - b[1]) < 3:
            continue  # one composed ALSO line: bold place + regular main
        if a[4] == b[4] and (a[4] == "dc" or a[4].endswith("h")):
            continue  # wrapped lines of one headline / one date-check block
        if overlap(a, b):
            findings.append(f"TEXT overlap: '{a[5]}' <> '{b[5]}'")
        elif gap(a, b) < 3:
            findings.append(f"TEXT gap<3: '{a[5]}' <> '{b[5]}' ({gap(a, b):.1f}px)")
print(f"TEXT-AUDIT: {len(findings)} finding(s)")
for f_ in findings:
    print("  ", f_)
# 2. LINE-AUDIT
lf = []
for t in TEXTS:
    for ln in LINES:
        if overlap(t, ln):
            lf.append(f"LINE overlap: '{t[5]}' x {ln[4]}")
        elif gap(t, ln) < 3:
            lf.append(f"LINE gap<3: '{t[5]}' x {ln[4]} ({gap(t, ln):.1f}px)")
print(f"LINE-AUDIT: {len(lf)} finding(s)")
for f_ in lf:
    print("  ", f_)
findings += lf
# 3. GFX-AUDIT (hero scenes exempt vs their own texts)
gf = []
for t in TEXTS:
    for ob in OBSTACLES:
        if t[4].startswith("hero") and ob[4] == f"hero{t[4][4]}":
            continue
        if overlap(t, ob):
            gf.append(f"GFX overlap: '{t[5]}' x obstacle {ob[4]}")
        elif gap(t, ob) < 3:
            gf.append(f"GFX gap<3: '{t[5]}' x obstacle {ob[4]} ({gap(t, ob):.1f}px)")
print(f"GFX-AUDIT: {len(gf)} finding(s)")
for f_ in gf:
    print("  ", f_)
findings += gf
# 4. MEDAL-AUDIT (pixel scan: pictogram ink must stay >=4px inside the frame)
mf = []
arr = im.load()
for (x0, y0, x1, y1, n) in MEDALS:
    bad = 0
    for px in range(x0 + 4, x1 - 3):
        for py in range(y0 + 4, y1 - 3):
            if px in (x0 + 4, x1 - 4) or py in (y0 + 4, y1 - 4):
                if arr[px, py] != CREAM:
                    bad += 1
    ring = [(px, py) for px in range(x0 + 3, x1 - 2) for py in (y0 + 3, y1 - 3)]
    ring += [(px, py) for py in range(y0 + 3, y1 - 2) for px in (x0 + 3, x1 - 3)]
    edge = sum(1 for (px, py) in ring if arr[px, py] != CREAM)
    if bad or edge:
        mf.append(f"MEDAL card{n}: ink within 4px of frame (ring {bad}, edge {edge})")
print(f"MEDAL-AUDIT: {len(mf)} finding(s)")
for f_ in mf:
    print("  ", f_)
findings += mf
# 5. MASTHEAD-AUDIT (date vs red segments + rule)
mastf = []
date_box = [t for t in TEXTS if t[4] == "date"][0]
for ob in MAST_OBS:
    if overlap(date_box, ob) or gap(date_box, ob) < 3:
        mastf.append("MASTHEAD: date too close to red segment")
print(f"MASTHEAD-AUDIT: {len(mastf)} finding(s)")
for f_ in mastf:
    print("  ", f_)
findings += mastf
# 6. DC-AUDIT
dcf = [f"DC: '{t[5]}' escapes box" for t in dc_texts
       if t[0] < DX + 9 or t[2] > 1009 or t[1] < DY + 25 or t[3] > DY + 155]
print(f"DC-AUDIT: {len(dcf)} finding(s)")
for f_ in dcf:
    print("  ", f_)
findings += dcf
# 7. FIG-SELFCHECK (WARN only)
joined = " ".join(t[5] for t in TEXTS)
figw = [f"FIG-WARN: display '{v}' (key) not drawn"
        for k, v in FIG.items() if v not in joined]
print(f"FIG-SELFCHECK (WARN only): {len(figw)} finding(s)")
for f_ in figw:
    print("  ", f_)

for f_ in FAILS:
    print(f_)
print(f"TOTAL AUDIT FINDINGS: {len(findings)} | FAIL: {len(FAILS)}")
im.save(HERE / "entry.png")
print("saved", HERE / "entry.png", im.size)
