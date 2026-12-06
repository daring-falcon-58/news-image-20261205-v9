#!/usr/bin/env python3
"""news-image-20261205 v9 — draw entry.png (1024x1024 JPEG).

Design: "THE WORLD IN ONE PICTURE" — a globe at the centre with 8
numbered pins for the day's biggest stories, flanked by 8 story cards,
a BY THE NUMBERS band, and 21 more stories below. Genuinely different
from v8's dawn-to-night panorama strip and v7's newspaper front page:
no strip, no hero, no masthead, no map-with-dots — the globe IS the
layout, and every story is tied to its place on it.

Deterministic: fixed fonts, fixed colours, fixed JPEG quality, no
timestamps, no randomness. Two runs must be byte-identical.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


NAVY = (10, 26, 51)        # page background
NAVY2 = (16, 38, 74)       # card background
NAVY3 = (11, 32, 66)       # header background
BORDER = (42, 74, 115)     # card border
GOLD = (212, 175, 55)
GOLD_L = (232, 203, 110)
WHITE = (245, 244, 238)
GREY = (196, 205, 216)
DIM = (158, 172, 190)
RED = (215, 38, 61)
OCEAN = (38, 102, 150)
OCEAN_D = (24, 74, 112)
LAND = (216, 190, 140)
LAND_EDGE = (140, 108, 60)

# ---------------------------------------------------------------- globe data
# Simplified continent outlines as (lon, lat) polygons — schematic, not survey.
NORTH_AMERICA = [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69),
                 (-85, 66), (-80, 62), (-75, 62), (-65, 60), (-55, 52),
                 (-60, 47), (-70, 44), (-75, 38), (-80, 32), (-81, 26),
                 (-84, 30), (-90, 29), (-97, 26), (-97, 16), (-94, 17),
                 (-87, 13), (-83, 9), (-79, 9), (-86, 12), (-92, 15),
                 (-97, 16), (-105, 20), (-110, 23), (-114, 28), (-117, 33),
                 (-122, 37), (-124, 42), (-124, 48), (-130, 55), (-140, 60),
                 (-150, 61), (-158, 58), (-165, 60), (-168, 66)]
GREENLAND = [(-55, 60), (-45, 60), (-40, 64), (-32, 68), (-22, 70),
             (-20, 74), (-30, 76), (-45, 76), (-58, 74), (-60, 70), (-55, 60)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
                 (-72, -18), (-70, -23), (-70, -30), (-73, -37), (-73, -44),
                 (-74, -50), (-70, -54), (-66, -55), (-65, -48), (-62, -41),
                 (-58, -35), (-52, -32), (-48, -28), (-41, -23), (-39, -17),
                 (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0),
                 (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12),
                 (-77, 8), (-79, 9)]
AFRICA = [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36),
          (10, 37), (11, 34), (20, 32), (25, 32), (30, 31), (32, 31),
          (35, 28), (37, 22), (39, 18), (43, 12), (48, 11), (51, 12),
          (46, 5), (42, 0), (40, -5), (40, -10), (36, -18), (33, -26),
          (28, -33), (20, -35), (17, -32), (15, -27), (13, -18), (12, -12),
          (13, -6), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12), (-17, 15)]
EURASIA = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50),
           (0, 51), (3, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62),
           (10, 64), (14, 67), (18, 69), (25, 71), (30, 70), (35, 68),
           (40, 68), (45, 68), (55, 69), (65, 69), (70, 72), (75, 73),
           (80, 73), (90, 75), (100, 77), (110, 74), (120, 73), (130, 72),
           (140, 72), (150, 70), (160, 69), (170, 67), (178, 65), (178, 62),
           (170, 60), (162, 56), (158, 52), (150, 59), (142, 59), (140, 55),
           (135, 44), (130, 42), (127, 40), (122, 38), (120, 32), (118, 25),
           (110, 20), (108, 18), (105, 10), (103, 8), (100, 7), (98, 10),
           (95, 16), (92, 21), (89, 22), (86, 20), (82, 17), (80, 13),
           (77, 8), (75, 12), (72, 20), (68, 22), (65, 25), (61, 25),
           (57, 26), (54, 26), (52, 28), (50, 29), (48, 30), (44, 29),
           (40, 28), (38, 24), (35, 28), (34, 31), (33, 35), (30, 36),
           (27, 37), (23, 36), (19, 40), (15, 44), (12, 44), (8, 44),
           (3, 43), (0, 40), (-2, 37), (-6, 36), (-10, 36)]
AUSTRALIA = [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
             (146, -19), (142, -11), (136, -12), (132, -11), (130, -13),
             (126, -14), (122, -17), (118, -20), (113, -22)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-1, 51),
      (-3, 50), (-5, 50)]
JAPAN = [(130, 31), (132, 33), (135, 34), (138, 35), (140, 37), (141, 39),
         (142, 42), (144, 44), (141, 45), (139, 41), (137, 38), (135, 35),
         (132, 33), (130, 31)]
NEW_GUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9),
              (147, -9), (142, -8), (138, -7), (134, -4), (131, -1)]
BORNEO = [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (112, -3),
          (109, 0), (109, 1)]
SUMATRA = [(95, 5), (98, 2), (101, -1), (104, -4), (106, -6), (103, -5),
           (100, -1), (97, 3), (95, 5)]
CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA,
              AUSTRALIA, UK, JAPAN, NEW_GUINEA, BORNEO, SUMATRA]

# ---------------------------------------------------------------- stories
# Globe stories: (num, lat, lon, badge_dx, badge_dy, tag, headline, detail)
GLOBE = [
    (1, 50.45, 30.52, 20, -24, "UKRAINE",
     "KYIV & KANIV HIT",
     "Russia strikes Kyiv and the Kaniv dam; 12 killed, 25 missiles, 123 drones."),
    (2, 28.5, 62.5, 17, 32, "PAKISTAN",
     "REKO DIQ MINE ATTACK",
     "Gunmen storm the copper mine; 8 killed, dozens held hostage."),
    (3, 31.1, -97.8, -14, -18, "UNITED STATES",
     "FORT HOOD EXECUTION",
     "Nidal Hasan shot by firing squad; first US military execution since 1961."),
    (4, 13.4, -16.6, -18, 14, "GAMBIA",
     "GAMBIA VOTES WITH MARBLES",
     "Voters drop marbles into drums to pick the next president."),
    (5, 39.9, 116.4, -22, -18, "SPACE  ·  CHINA",
     "TIANWEN-2 TASTES AN ASTEROID",
     "China samples Kamo'oalewa; first samples at 11:59 Beijing time."),
    (6, 24.5, 54.4, -23, 20, "ABU DHABI",
     "HADJAR'S FIRST POLE",
     "Rookie takes the Abu Dhabi GP pole in 1:23.956."),
    (7, 26.0, 118.0, 24, 10, "CHINA",
     "FUJIAN TUNNEL FIRE",
     "26 dead in a highway tunnel blaze."),
    (8, 53.5, -2.2, -26, -26, "ENGLAND",
     "UNITED 3-1 COVENTRY",
     "Fans block the team bus; kick-off delayed 95 minutes."),
]
# Listed stories: (num, headline, detail)
LISTED = [
    (9, "INTER 4-4 FROSINONE", "eight-goal Serie A thriller"),
    (10, "MARCHAND 3:52.23", "400m medley world record"),
    (11, "DOUGLASS, TWICE", "50m freestyle world record, twice in a day"),
    (12, "CANADA 3-1 JAMAICA", "Concacaf W champions"),
    (13, "MI6 CHIEF'S AI WARNING", "Metreweli at the Doha Forum"),
    (14, "IRAN: US BASES 'LEGITIMATE'", "Araghchi warns the region"),
    (15, "FRANCE HALVES RUSSIAN VISAS", "tourist visas cut by 2027"),
    (16, "GOOGLE & MOZILLA DITCH P-256", "crypto standard dropped"),
    (17, "AI FINDS MATH FLAWS", "models break data-protection math"),
    (18, "HUANG: 'I DON'T RECALL'", "200+ times under oath"),
    (19, "ICE SHOOTING IN SAN ANTONIO", "man shot, critical but stable"),
    (20, "OPERATION WHALE", "37 villages freed in Ukraine"),
    (21, "MACHADO CONVOY STONED", "Venezuela opposition attacked"),
    (22, "SYDNEY SIXERS TAKE WBBL", "women's Big Bash title"),
    (23, "BEIRUT PROTESTS", "Hezbollah campaign stirs streets"),
    (24, "US STORM", "tornadoes in the South, snow in the Rockies"),
    (25, "GHANA & SOUTH AFRICA ADVANCE", "Women's World Cup playoffs"),
    (26, "GEORGIA 34-17 TEXAS", "Bulldogs take the SEC title"),
    (27, "IRAN: F-16 'FRIENDLY FIRE'", "Iran blames a US jet"),
    (28, "FIDE: SINDAROV HOLDS LEAD", "game 9 draw with Gukesh"),
    (29, "CIA CHIEF: NO END THIS WINTER", "Ratcliffe on Ukraine war"),
]
# By-the-numbers band: (big, label)
NUMBERS = [
    ("12", "KILLED IN\nKYIV STRIKES"),
    ("8", "KILLED AT\nREKO DIQ MINE"),
    ("26", "DEAD IN FUJIAN\nTUNNEL FIRE"),
    ("1:23.956", "HADJAR'S FIRST\nF1 POLE"),
    ("3:52.23", "MARCHAND 400M\nMEDLEY WR"),
    ("34-17", "GEORGIA BEATS\nTEXAS, SEC TITLE"),
]

GX, GY, GR = 512, 344, 170  # globe centre + radius


def lonlat_to_xy(lon, lat):
    return (GX + lon / 180.0 * GR, GY - lat / 90.0 * GR)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_globe(img):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # ocean
    d.ellipse([GX - GR, GY - GR, GX + GR, GY + GR], fill=OCEAN + (255,))
    # daylight highlight, top-left
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.ellipse([GX - GR, GY - GR - 30, GX + 20, GY + 40],
               fill=(120, 180, 220, 60))
    layer = Image.alpha_composite(layer, hl)
    d = ImageDraw.Draw(layer)
    # graticule
    for lon in range(-150, 181, 30):
        x = GX + lon / 180.0 * GR
        d.line([(x, GY - GR), (x, GY + GR)], fill=(255, 255, 255, 40), width=1)
    for lat in (-60, -30, 0, 30, 60):
        y = GY - lat / 90.0 * GR
        d.line([(GX - GR, y), (GX + GR, y)], fill=(255, 255, 255, 40), width=1)
    # continents
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND + (255,), outline=LAND_EDGE + (255,))
    # clip everything to the circle
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([GX - GR, GY - GR, GX + GR, GY + GR], fill=255)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(layer, (0, 0), mask)
    img.paste(out, (0, 0), out)
    d = ImageDraw.Draw(img)
    # rim + equator emphasis
    d.ellipse([GX - GR, GY - GR, GX + GR, GY + GR],
              outline=(232, 203, 110, 255), width=3)
    return d


def draw_pins(d):
    fb = f(SANS_B, 15)
    for num, lat, lon, dx, dy, tag, head, detail in GLOBE:
        x, y = lonlat_to_xy(lon, lat)
        # true-location dot
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=RED, outline=WHITE, width=1)
        bx, by = x + dx, y + dy
        # leader line from dot to badge
        d.line([(x, y), (bx, by)], fill=(255, 255, 255, 180), width=1)
        # numbered badge
        d.ellipse([bx - 13, by - 13, bx + 13, by + 13], fill=RED,
                  outline=WHITE, width=2)
        tw = d.textlength(str(num), font=fb)
        d.text((bx - tw / 2, by - 10), str(num), font=fb, fill=WHITE)


def draw_cards(d):
    fb15 = f(SANS_B, 15)
    fb11 = f(SANS_B, 11)
    fr12 = f(SANS, 12)
    fbadge = f(SANS_B, 14)
    card_w, card_h, gap = 280, 100, 8
    y0 = 132
    left_x, right_x = 20, 724
    for i, (num, lat, lon, dx, dy, tag, head, detail) in enumerate(GLOBE):
        col = i % 2  # 0 = left column, 1 = right column
        row = i // 2
        x = left_x if col == 0 else right_x
        y = y0 + row * (card_h + gap)
        d.rounded_rectangle([x, y, x + card_w, y + card_h], radius=8,
                            fill=NAVY2, outline=BORDER, width=1)
        # number badge
        bx, by = x + 20, y + 20
        d.ellipse([bx - 13, by - 13, bx + 13, by + 13], fill=GOLD,
                  outline=NAVY, width=1)
        tw = d.textlength(str(num), font=fbadge)
        d.text((bx - tw / 2, by - 10), str(num), font=fbadge, fill=NAVY)
        # tag + headline
        d.text((x + 40, y + 8), tag, font=fb11, fill=GOLD_L)
        hl = wrap(d, head, fb15, card_w - 52)
        yy = y + 26
        for line in hl[:2]:
            d.text((x + 12, yy), line, font=fb15, fill=WHITE)
            yy += 18
        dl = wrap(d, detail, fr12, card_w - 24)
        for line in dl[:2]:
            d.text((x + 12, yy), line, font=fr12, fill=GREY)
            yy += 15


def draw_numbers_band(d):
    y0, y1 = 566, 634
    d.rectangle([20, y0, 1004, y1], fill=(20, 32, 58), outline=BORDER, width=1)
    fb24 = f(SANS_B, 24)
    fb11 = f(SANS_B, 11)
    lab = f(SANS_B, 12)
    d.text((34, y0 + 8), "BY THE NUMBERS", font=lab, fill=GOLD_L)
    bw = (1004 - 20 - 170) / 6.0
    for i, (big, label) in enumerate(NUMBERS):
        x = 20 + 170 + i * bw
        d.line([(x, y0 + 8), (x, y1 - 8)], fill=BORDER, width=1)
        cx = x + bw / 2
        tw = d.textlength(big, font=fb24)
        d.text((cx - tw / 2, y0 + 6), big, font=fb24, fill=GOLD)
        yy = y0 + 36
        for line in label.split("\n"):
            tw = d.textlength(line, font=fb11)
            d.text((cx - tw / 2, yy), line, font=fb11, fill=GREY)
            yy += 13


def draw_list(d):
    fb16 = f(SANS_B, 16)
    fb14 = f(SANS_B, 14)
    fr12 = f(SANS, 12)
    d.text((20, 646), "THE REST OF THE DAY — 21 MORE STORIES",
           font=fb16, fill=GOLD_L)
    d.line([(20, 668), (1004, 668)], fill=GOLD, width=2)
    col_w = 482
    row_h = 27
    for i, (num, head, detail) in enumerate(LISTED):
        col = i % 2
        row = i // 2
        x = 20 if col == 0 else 522
        y = 676 + row * row_h
        nb = "%d" % num
        d.text((x, y), nb, font=fb14, fill=GOLD)
        nx = x + 26
        # headline (bold) + detail (regular) on one line; measure each part
        # in its own font and trim the detail until the whole line fits.
        rest = "  —  " + detail
        truncated = False
        while (d.textlength(head, font=fb14)
               + d.textlength(rest, font=fr12) > col_w - 26) and len(rest) > 4:
            rest = rest[:-1]
            truncated = True
        # only if the line was actually cut: never end mid-word
        if truncated and rest and rest[-1] not in " ." and " " in rest:
            rest = rest[:rest.rfind(" ")].rstrip()
        hw = d.textlength(head, font=fb14)
        d.text((nx, y), head, font=fb14, fill=WHITE)
        d.text((nx + hw, y + 1), rest, font=fr12, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    # ---- header
    d.rectangle([0, 0, W, 96], fill=NAVY3)
    title = f(SERIF_B, 36)
    sub = f(SANS_B, 17)
    t = "THE WORLD IN ONE PICTURE"
    tw = d.textlength(t, font=title)
    d.text(((W - tw) / 2, 12), t, font=title, fill=WHITE)
    s = "SATURDAY 5 DECEMBER 2026  ·  29 STORIES FROM ONE DAY"
    sw = d.textlength(s, font=sub)
    d.text(((W - sw) / 2, 60), s, font=sub, fill=GOLD_L)
    d.line([(0, 96), (W, 96)], fill=GOLD, width=3)
    # ---- globe label + globe + pins
    lab = f(SANS_B, 13)
    s2 = "EIGHT STORIES THAT DEFINED THE DAY — FIND EACH NUMBER ON THE GLOBE"
    sw = d.textlength(s2, font=lab)
    d.text(((W - sw) / 2, 104), s2, font=lab, fill=DIM)
    d = draw_globe(img)
    draw_pins(d)
    draw_cards(d)
    draw_numbers_band(d)
    draw_list(d)
    # ---- footer
    ff = f(SANS, 12)
    fb12 = f(SANS_B, 12)
    d.line([(20, 970), (1004, 970)], fill=BORDER, width=1)
    l1 = ("EVERY STORY FIRST REPORTED SATURDAY 5 DECEMBER 2026.  "
          "29 STORIES · 8 ON THE GLOBE · 21 BELOW.")
    d.text((20, 978), l1, font=fb12, fill=GREY)
    l2 = ("LEFT OUT (DEC 4 OR EARLIER): WALTZ NAMING · US JOBS REPORT · "
          "BOLTON SENTENCE · SIEGEL DEATH · FAA GROUND STOP · TUNISIA BOAT SINKING.")
    d.text((20, 996), l2, font=ff, fill=DIM)
    img.save(OUT, "JPEG", quality=88, optimize=False)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
