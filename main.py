#!/usr/bin/env python3
"""The World Today - Sunday 29 November 2026 (v2, Satellite Briefing).

Draws one 1024x1024 PNG summing up the day's world news as an
analyst's satellite-briefing sheet: a schematic world plate in
analyst grey, white hairline marks, one amber reading (the lead),
one flat-blue claim chip (Spain's election), measured readouts, a
numbered 41-story index and a UTC timeline of the day.

Python 3.13, standard library only. No network, no clock, no
randomness: two runs write byte-identical bytes.
"""
import os
import struct
import zlib

W = H = 1024

# --- palette (Satellite Briefing contract, DESIGN.md) ---
GROUND = (12, 16, 19)        # blue-black field
GRATICULE = (21, 27, 33)
LAND = (35, 43, 51)          # cool silver-grey plate fill
COAST = (154, 164, 173)      # hairline coast
WHITE = (242, 245, 246)      # measured marks
SILVER = (199, 205, 210)     # secondary text
GREY = (126, 136, 145)       # instruments
AMBER = (255, 190, 85)       # the one reading
BLUE = (46, 112, 206)        # claim layer only

FB = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        FB[i] = c[0]
        FB[i + 1] = c[1]
        FB[i + 2] = c[2]


def fill_rect(x, y, w, h, c):
    for yy in range(y, y + h):
        if 0 <= yy < H:
            base = (yy * W) * 3
            for xx in range(max(x, 0), min(x + w, W)):
                i = base + xx * 3
                FB[i] = c[0]
                FB[i + 1] = c[1]
                FB[i + 2] = c[2]


def hline(x, y, w, c):
    fill_rect(x, y, w, 1, c)


def vline(x, y, h, c):
    fill_rect(x, y, 1, h, c)


def line(x0, y0, x1, y1, c):
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        px(x0, y0, c)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def poly_fill(pts, c):
    ys = [p[1] for p in pts]
    y0, y1 = max(min(ys), 0), min(max(ys), H - 1)
    n = len(pts)
    for y in range(y0, y1 + 1):
        xs = []
        for i in range(n):
            ax, ay = pts[i]
            bx, by = pts[(i + 1) % n]
            if (ay <= y < by) or (by <= y < ay):
                xs.append(ax + (y - ay) * (bx - ax) / (by - ay))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            xa, xb = int(xs[i]), int(xs[i + 1])
            for x in range(max(xa, 0), min(xb, W - 1) + 1):
                px(x, y, c)


def poly_outline(pts, c):
    n = len(pts)
    for i in range(n):
        ax, ay = pts[i]
        bx, by = pts[(i + 1) % n]
        line(ax, ay, bx, by, c)


# --- 5x7 bitmap font, caps only (hand-built, stdlib only) ---
FONT = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": (".###.", "#...#", "....#", "..##.", "....#", "#...#", ".###."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ".": (".....", ".....", ".....", ".....", ".....", ".....", "..#.."),
    ",": (".....", ".....", ".....", ".....", ".....", "..#..", ".#..."),
    "-": (".....", ".....", ".....", ".####", ".....", ".....", "....."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    ":": (".....", "..#..", ".....", ".....", ".....", "..#..", "....."),
    "/": ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    "$": ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    "+": (".....", "..#..", "..#..", ".####", "..#..", "..#..", "....."),
    "%": ("##..#", "##.#.", "....#", "...#.", "..#..", ".#...", "#.##."),
    "(": ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ")": (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    "!": ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    "?": (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "&": (".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"),
}


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(x, y, s, scale, c, halo=None):
    cells = []
    for ci, ch in enumerate(s):
        glyph = FONT.get(ch, FONT[" "])
        gx = x + ci * 6 * scale
        for ry, row in enumerate(glyph):
            for rx, cell in enumerate(row):
                if cell == "#":
                    cells.append((gx + rx * scale, y + ry * scale))
    if halo is not None:
        for cx, cy in cells:
            fill_rect(cx - 1, cy - 1, scale + 2, scale + 2, halo)
    for cx, cy in cells:
        fill_rect(cx, cy, scale, scale, c)


def draw_text_right(x_right, y, s, scale, c):
    draw_text(x_right - text_w(s, scale), y, s, scale, c)


# --- schematic world plate (coarse coasts, lon/lat; no borders) ---
def proj(lon, lat):
    x = 36 + (lon + 180) * 952 / 360
    y = 148 + (84 - lat) * 368 / 142
    return int(round(x)), int(round(y))


def land(pts):
    p = [proj(lon, lat) for lon, lat in pts]
    poly_fill(p, LAND)
    poly_outline(p, COAST)


NORTH_AMERICA = [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69),
                 (-85, 66), (-80, 73), (-75, 62), (-65, 60), (-55, 52),
                 (-65, 50), (-70, 44), (-74, 40), (-76, 35), (-80, 32),
                 (-80, 26), (-84, 30), (-90, 21), (-97, 16), (-105, 20),
                 (-110, 23), (-114, 29), (-120, 34), (-124, 40), (-124, 47),
                 (-130, 55), (-150, 60), (-165, 60)]
GREENLAND = [(-45, 60), (-30, 68), (-22, 70), (-20, 76), (-30, 82),
             (-50, 80), (-55, 70), (-53, 64)]
SOUTH_AMERICA = [(-78, 7), (-70, 11), (-62, 10), (-50, 0), (-44, -3),
                 (-35, -8), (-40, -20), (-48, -26), (-55, -33), (-58, -39),
                 (-62, -41), (-65, -45), (-67, -50), (-68, -54), (-71, -54),
                 (-73, -46), (-73, -37), (-70, -30), (-70, -20), (-75, -15),
                 (-79, -8), (-80, -4), (-78, 2)]
AFRICA = [(-17, 15), (-10, 29), (-6, 35), (3, 37), (10, 37), (20, 32),
          (30, 31), (35, 28), (38, 22), (43, 12), (48, 11), (51, 12),
          (45, 5), (40, -5), (40, -15), (36, -22), (33, -26), (28, -33),
          (20, -35), (17, -32), (15, -27), (13, -18), (12, -6), (9, -1),
          (9, 4), (-8, 5), (-13, 8), (-17, 12)]
EURASIA = [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (-2, 50),
           (1, 51), (5, 53), (8, 55), (7, 57), (10, 58), (18, 56),
           (20, 54), (24, 58), (28, 60), (24, 65), (22, 70), (32, 70),
           (45, 68), (60, 69), (75, 72), (90, 75), (105, 77), (120, 73),
           (135, 72), (150, 70), (165, 70), (178, 66), (178, 62),
           (170, 60), (162, 58), (156, 51), (150, 45), (143, 42),
           (141, 40), (137, 35), (129, 33), (126, 34), (122, 30),
           (121, 25), (114, 22), (108, 16), (107, 12), (103, 6),
           (100, 7), (98, 10), (97, 15), (93, 20), (88, 22), (80, 21),
           (72, 20), (69, 22),
           (66, 25), (61, 25), (57, 26), (52, 29), (48, 30), (44, 29),
           (40, 31), (36, 36), (33, 36), (30, 36), (27, 37), (22, 37),
           (19, 40), (15, 38), (12, 44), (10, 44), (5, 43), (0, 39),
           (-2, 37)]
ARABIA = [(35, 29), (38, 22), (43, 12), (45, 12), (52, 15), (56, 18),
          (59, 22), (57, 24), (54, 26), (51, 29), (48, 30), (44, 29),
          (39, 31), (36, 32), (35, 29)]
INDIA = [(71, 21), (88, 22), (80, 13), (78, 8), (75, 12), (71, 18)]
UK = [(-5, 50), (-3, 53), (-5, 55), (-3, 57), (-2, 58), (-5, 58),
      (-7, 55), (-8, 52), (-6, 50)]
JAPAN = [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40),
         (142, 44), (140, 45), (138, 38), (135, 34), (131, 32)]
SUMATRA = [(95, 5), (100, 0), (105, -5), (106, -6), (102, 0), (97, 4)]
BORNEO = [(109, 1), (113, 3), (117, 5), (119, 2), (116, -2), (112, -3),
          (109, -1)]
JAVA = [(106, -6), (110, -7), (114, -8), (114, -9), (107, -8)]
NEW_GUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9),
              (147, -9), (141, -8), (136, -4), (132, -3)]
AUSTRALIA = [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -36), (140, -38),
             (145, -38), (147, -38), (150, -37), (153, -31), (153, -27),
             (151, -24), (146, -19), (142, -11), (142, -14), (140, -18),
             (136, -15), (135, -12), (132, -11), (130, -13), (126, -14),
             (122, -17), (118, -20), (114, -22)]
NEW_ZEALAND = [(167, -45), (171, -42), (173, -39), (176, -38), (174, -41),
               (171, -44), (168, -46)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24),
              (45, -25), (44, -22), (43, -18)]
FALKLANDS = [(-59, -51), (-57, -51), (-57, -52.5), (-59, -52.5)]

# pins: (number, lon, lat, label, label_dx, label_dy)
PINS = [
    ("17", -3, 40, "SPAIN", -64, -22),
    ("08", 71, 34.5, "KUNAR", 14, -4),
    ("01", 58, 24.5, "GULF OF OMAN", -176, 34),
    ("02", 46.7, 24.6, "RIYADH", 16, 12),
    ("04", 48, 29.3, "KUWAIT", -76, -14),
    ("11", 36.8, 46.8, "BERDIANSK", -30, -24),
    ("13", 34.3, 31.4, "GAZA", -64, 10),
    ("09", 97.5, 21, "MOE BYE", 14, -2),
    ("15", 37.5, 0.5, "KENYA", 14, -2),
    ("18", 121, 23.7, "TAIPEI", 14, -2),
    ("33", 158.7, 53, "KAMCHATKA", -96, -6),
    ("34", -88.5, 14.8, "HONDURAS", -104, 4),
    ("32", -118.2, 34, "LOS ANGELES", -30, -24),
    ("36", -58, -51.7, "SEA LION", 14, -2),
]


def reticle(x, y, c):
    a, b = 11, 4  # bracket arm, bracket gap
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x0 = x + sx * b
        x1 = x + sx * a
        hline(min(x0, x1), y + sy * a, abs(x1 - x0), c)
        y0 = y + sy * b
        y1 = y + sy * a
        vline(x + sx * a, min(y0, y1), abs(y1 - y0), c)
    fill_rect(x - 1, y - 1, 3, 3, c)


def draw_map():
    for pts in (NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA,
                ARABIA, INDIA, UK, JAPAN, SUMATRA, BORNEO, JAVA, NEW_GUINEA,
                AUSTRALIA, NEW_ZEALAND, MADAGASCAR, FALKLANDS):
        land(pts)
    for num, lon, lat, label, dx, dy in PINS:
        x, y = proj(lon, lat)
        c = AMBER if num == "08" else WHITE
        reticle(x, y, c)
        draw_text(x + 14, y - 12, num, 1, c, halo=GROUND)
        lx, ly = x + dx, y + dy
        if dx < 0:
            draw_text(lx, ly, label, 1, WHITE, halo=GROUND)
            line(lx + text_w(label, 1) + 4, ly + 3, x - 12, y, COAST)
        else:
            draw_text(lx, ly, label, 1, WHITE, halo=GROUND)
            line(x + 12, y, lx - 4, ly + 3, COAST)


MEASUREMENTS = [
    (182, "BRENT CRUDE", "$91 WALL ST UP", WHITE),
    (158, "BLACK FRIDAY", "$13.1BN +11%", WHITE),
    (140, "TAIWAN NUCLEAR REF", "62% YES", WHITE),
    (290, "KUNAR - AS REPORTED", "22 DEAD, 147 HURT", AMBER),
    (150, "SPAIN - TO GOVERN", "176 OF 350", WHITE),
]

INDEX_COLS = [
    (36, [
        ("GULF", None),
        (None, "01 PACIFIC ARCHER - US DISABLES BLOCKADE RUNNER"),
        (None, "02 RIYADH MISSILE - HOUTHI MISSILE INTERCEPTED"),
        (None, "03 HORMUZ MINES - 2 TANKERS HIT MINES, AFIRE"),
        (None, "04 KUWAIT DRONES - 2 ITALIANS KILLED"),
        (None, "05 TEHRAN VOWS - IRAN VOWS TO BREAK BLOCKADE"),
        (None, "06 STARLINK - IRAN USED IT VS US: REPORT"),
        (None, "07 JAZAN ALERTS - SAUDI DANGER ALERTS, SW"),
        ("CONFLICT", None),
        (None, "08 KUNAR BLAST - TOLL RISES 22 DEAD 147 HURT"),
        (None, "09 MOE BYE - WEDDING STRIKE, 21+ DEAD"),
        (None, "10 UKRAINE - RUSSIA DRONES KILL 10"),
        (None, "11 BERDIANSK - UKRAINE HITS DRONE BASE"),
        (None, "12 BLACK SEA - KYIV PROPOSES CEASEFIRE"),
        (None, "13 GAZA - 2 MSF STAFF KILLED, UN CONDEMNS"),
        (None, "14 AL-HAYYA - ISRAEL TRIED TO KILL HIM"),
        (None, "15 KENYA CULT - LEADER JAILED, 190 DEAD"),
        (None, "16 KHAN YOUNIS - FOOTBALL AMID RUBBLE"),
    ]),
    (356, [
        ("VOTES", None),
        (None, "17 SPAIN VOTES - SNAP ELECTION TODAY"),
        (None, "18 TAIWAN - KMT WINS 11 OF 22 POSTS"),
        (None, "19 NUCLEAR YES - REFERENDUM 62% YES"),
        (None, "20 TAIPEI - CHIANG RE-ELECTED MAYOR"),
        (None, "21 TAIWAN TALKS - DIALOGUE, NO TERMS"),
        (None, "22 EISENKOT - NETANYAHU OFFERS 1ST TERM"),
        (None, "23 PALESTINE - 8 NATIONS URGE 2027 VOTE"),
        (None, "24 GREENLAND - US ACCESS OKAYED 109-0"),
        ("WORLD", None),
        (None, "32 LA QUAKE - M5.0, NO MAJOR DAMAGE"),
        (None, "33 KAMCHATKA - M6.7 QUAKE, YELIZOVO"),
        (None, "34 HONDURAS - BUS CRASH KILLS 9"),
        (None, "35 ALBANESE - BARRED, FLIES TO MEXICO"),
        (None, "36 SEA LION - ARGENTINA OIL BID DENIED"),
    ]),
    (676, [
        ("MONEY", None),
        (None, "25 BLACK FRIDAY - RECORD $13.1BN, +11%"),
        (None, "26 WORLD LIBERTY - TRUMP TOKEN -50%"),
        (None, "27 FRANCE - GDP -0.2%, RECESSION"),
        (None, "28 BRENT $91 - OIL HOLDS, STOCKS UP"),
        (None, "29 EU BUDGET - TALKS FAIL AGAIN"),
        (None, "30 GAZPROM - 3-YEAR GAS DEAL, BOTAS"),
        (None, "31 AMAZON - WORKERS STRIKE WORLDWIDE"),
        ("TECH", None),
        (None, "37 UK CYBER - PENSIONS DEPT ATTACK"),
        (None, "38 CLOUD ONE - USAF CLOUD BREACHED"),
        (None, "39 CHINA - GREEN POWER MARKET BUILT"),
        (None, "40 OPENAI V APPLE - COUNTERSUIT FILED"),
        (None, "41 ANTHROPIC - DENIES SABOTAGE CLAIM"),
        ("SPORT", None),
        (None, "DAVIS CUP - SPAIN BEAT BRITAIN 2-0"),
    ]),
]


def draw_sheet():
    fill_rect(0, 0, W, H, GROUND)
    # graticule
    for gx in range(64, W, 64):
        vline(gx, 0, H, GRATICULE)
    for gy in range(64, H, 64):
        hline(0, gy, W, GRATICULE)

    # header
    draw_text(36, 24, "THE WORLD TODAY", 4, WHITE)
    draw_text(36, 64, "SUNDAY 29 NOVEMBER 2026", 2, SILVER)
    draw_text_right(988, 24, "PLATE: WORLD - SCHEMATIC COASTS", 1, GREY)
    draw_text_right(988, 40, "MARKS: REPORTED POSITIONS", 1, GREY)
    draw_text_right(988, 56, "GRADE: ANALYST GREY - 29 NOV", 1, GREY)

    # lead strip (the one amber reading)
    hline(36, 102, 952, AMBER)
    draw_text(36, 112, "LEAD - KUNAR, AFGHANISTAN: TOLL RISES TO 22 DEAD, "
                       "147 HURT - AL JAZEERA", 2, AMBER)
    hline(36, 136, 952, AMBER)

    # map plate frame + map
    draw_map()

    # Spain claim chip (flat map blue; measures nothing)
    fill_rect(36, 428, 232, 80, BLUE)
    draw_text(48, 438, "CLAIM - SPAIN VOTES TODAY", 1, WHITE)
    draw_text(48, 456, "PP 31.4 - PSOE 29.1 - VOX 17.9", 1, WHITE)
    draw_text(48, 474, "PP+VOX NEAR 190 SEATS", 1, WHITE)
    draw_text(48, 492, "176 OF 350 TO GOVERN", 1, WHITE)

    # measurements band
    mx = 36
    for wdt, label, value, vc in MEASUREMENTS:
        vline(mx, 532, 64, GREY)
        vline(mx + wdt, 532, 64, GREY)
        hline(mx, 532, wdt, GREY)
        hline(mx, 596, wdt, GREY)
        for tx in range(mx + 8, mx + wdt - 4, 16):
            vline(tx, 532, 5, GREY)
        draw_text(mx + 10, 544, label, 1, GREY)
        draw_text(mx + 10, 562, value, 2, vc)
        mx += wdt + 8

    # index columns
    for cx, rows in INDEX_COLS:
        y = 620
        for header, entry in rows:
            if header is not None:
                draw_text(cx, y, header, 1, SILVER)
                hline(cx, y + 10, 312, GREY)
                y += 16
            else:
                draw_text(cx, y, entry, 1, WHITE)
                y += 13

    # timeline: the day in UTC
    ty = 916
    hline(36, ty, 952, WHITE)
    for hr in range(25):
        tx = 36 + int(hr * 952 / 24)
        vline(tx, ty - 4, 8, WHITE)
        if hr % 6 == 0:
            draw_text(tx - 6, ty + 10, "%02d" % hr, 1, GREY)
    for hr, label, c, shift in ((5.5, "05:30 KUNAR BLAST", AMBER, -58),
                                (8.0, "08:00 SPAIN POLLS OPEN", WHITE, 6),
                                (19.0, "19:00 SPAIN POLLS CLOSE", WHITE, 0)):
        tx = 36 + int(hr * 952 / 24)
        vline(tx, ty - 16, 12, c)
        lx = min(max(tx - text_w(label, 1) // 2 + shift, 36),
                 988 - text_w(label, 1))
        draw_text(lx, ty - 28, label, 1, c, halo=GROUND)
    draw_text(36, 942, "THE DAY IN UTC - MARKERS AS REPORTED", 1, GREY)

    # footer
    draw_text(36, 962, "SOURCES: REUTERS - AP - AL JAZEERA - BBC - CNN - "
                       "WIRE ROUND-UPS", 1, GREY)
    draw_text_right(988, 962, "MEASURED FROM THE DAY'S REPORTS", 1, GREY)
    draw_text_right(988, 978, "SUNDAY 29 NOVEMBER 2026", 1, SILVER)
    # scale bar (instrument, bottom-left)
    hline(36, 984, 120, WHITE)
    for i in range(5):
        vline(36 + i * 30, 980, 8, WHITE)
    draw_text(36, 994, "SCALE: SCHEMATIC - NOT TO DISTANCE", 1, GREY)


def png_bytes():
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += FB[y * W * 3:(y + 1) * W * 3]

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def main():
    draw_sheet()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(png_bytes())
    print("wrote", path)


if __name__ == "__main__":
    main()


