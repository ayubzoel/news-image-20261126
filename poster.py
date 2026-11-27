"""The World in One Day — Thursday 26 November 2026.

A single-page newspaper poster drawn entirely with PIL. Every shape, letter
and flag is painted by this program; no external images are loaded.

Content: 37 verified stories (15 main + 22 Also Today) from the morning news
cycle of 26 November 2026, a hero on the Ras Tanura claim, a six-number
strip, a numbered world map and a strip of country flags.

Canvas: 1024 x 1024 px, RGB, PNG. Written fresh for the make.fun bounty
"Sum up 26 November's world news in one image".
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

CANVAS_W, CANVAS_H = 1024, 1024

# ---------------------------------------------------------------- palette ---
INK = {
    "navy": (11, 29, 58),
    "navy_deep": (7, 20, 40),
    "navy_mid": (18, 41, 77),
    "steel": (30, 54, 96),
    "gold": (232, 180, 74),
    "gold_soft": (244, 205, 130),
    "brick": (192, 57, 43),
    "brick_dark": (160, 44, 32),
    "paper": (245, 241, 232),
    "cream": (250, 247, 238),
    "soot": (20, 24, 31),
    "grey": (90, 100, 114),
    "grey_light": (140, 148, 160),
    "sea": (178, 214, 222),
    "sea_deep": (150, 196, 208),
    "land": (226, 203, 160),
    "land_edge": (198, 172, 122),
    "flame": (242, 120, 40),
    "flame_core": (250, 196, 70),
    "smoke": (150, 158, 172),
    "white": (255, 255, 255),
}

BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def face(size, bold=False):
    """Load a DejaVu face, falling back to PIL's built-in bitmap font."""
    path = BOLD_PATH if bold else PLAIN_PATH
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def fit_font(pen, text, size, bold, max_w, floor=9):
    """Largest font at or below `size` that makes `text` fit `max_w`."""
    size = int(size)
    while size > floor:
        font = face(size, bold)
        if pen.textlength(text, font=font) <= max_w:
            return font
        size -= 1
    return face(floor, bold)


def star_points(cx, cy, outer, inner, rot=-90.0):
    """Vertices of a five-pointed star, alternating outer/inner radius."""
    pts = []
    for i in range(10):
        r = outer if i % 2 == 0 else inner
        ang = math.radians(rot + i * 36.0)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def blend(c1, c2, t):
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1, c2))


# ------------------------------------------------------------- the stories ---
# (number, headline, one-line fact). Facts from the morning research file.
HEADLINES = [
    (1, "RAS TANURA — OIL UNDER FIRE",
     "Saudi: 4 drones shot down over Ras Tanura; no hit confirmed."),
    (2, "TRUMP — TARIFFS ON 14 PARTNERS",
     "USTR proposes tariffs on 14 partners; China 20%, up to 40%."),
    (3, "MARKETS — NASDAQ -4.6%, DOW +0.3%",
     "Dow +0.33% to 50,183; Nasdaq fell 0.62%, closed 23,586."),
    (4, "CAIRO — TANKER FIRE KILLS 31",
     "Fuel tanker overturns on Ring Road; 31 killed, 21 hurt."),
    (5, "UKRAINE — 5 WARPLANES HIT",
     "Strikes hit 3 MiG-31s + 2 Su-34s at Savasleyka air base."),
    (6, "HORMUZ — 2 MORE TANKERS MINED",
     "IRGC Navy: 2 tankers mined, ablaze in the Strait of Hormuz."),
    (7, "NETANYAHU — JUDGES: DROP CASE",
     "Judges recommend prosecutors drop Case 4000."),
    (8, "GAZA — 2ND HAMAS CHIEF KILLED",
     "Israeli strike kills Hamas colonel Abuelouf and his family."),
    (9, "N. KOREA — SWISS ENVOY EXPELLED",
     "Pyongyang expels Swiss envoy Astier; office shut in 48 hours."),
    (10, "SUDAN — RSF DRONES KILL 19",
     "RSF drones hit Damazin + Roseires; 19 killed in Blue Nile."),
    (11, "S. AFRICA — RAMAPHOSA WINS CASE",
     "Court voids 2022 Section 89 report; impeachment falls."),
    (12, "IOWA — ARMY BLASTS 5 TONS",
     "Army detonates nearly 5 tons of decaying lead azide in Iowa."),
    (13, "LEBANON — 2ND AIRPORT OPENS DEC",
     "Kleiat airport opens next month; first flights 14 Dec."),
    (14, "BANGLADESH — GARMENT WAGE +36%",
     "Minimum wage 12,500 -> 17,000 taka, from 1 Dec."),
    (15, "SOLOMONS — AUSTRALIA PACT SIGNED",
     "Canberra signs security pact; $740m package over a decade."),
]

ALSO_TODAY = [
    (16, "UK — RAF HIDES JETS FROM DRONES",
     "RAF moves jets to shelters, adds Kevlar netting."),
    (17, "SPACE — HERA FINDS GIANT CRATER",
     "DART left a stadium-sized crater on Dimorphos."),
    (18, "TAIWAN — SHARES -1,927 PTS",
     "Taiwan index drops 1,927 points; dollar past 33 per USD."),
    (19, "INDIA — SPACE ECONOMY $9B→$45B",
     "Space economy $9B today, $40–45B within a decade."),
    (20, "CRICKET — 15-YEAR-OLD HITS 204",
     "Vaibhav Sooryavanshi, 15, hits 204 off 53 balls."),
    (21, "CHESS — GUKESH DRAWS GAME 1",
     "Gukesh draws Game 1 vs Sindarov in Geneva, 0.5–0.5."),
    (22, "IPL — 1,220 PLAYERS IN AUCTION",
     "1,220 players listed for IPL mini-auction in Goa."),
    (23, "BRAZIL — EMBRAER HIT BY 10% TARIFF",
     "US proposes 10% tariff on Embraer jets."),
    (24, "UKRAINE — 2 MORE REFINERIES HIT",
     "Syzran + Kuibyshev refineries hit in same campaign."),
    (25, "RUSSIA — 1,000+ SUICIDES AT FRONT",
     "1,087 Russian soldiers died by suicide since 2022."),
    (26, "BELARUS — LUKASHENKO'S SUITCASE JIBE",
     "Lukashenko offers to fly with Zelensky to Moscow."),
    (27, "POLAND — WANTS NO-FLY ZONE",
     "Poland plans no-fly zone along its eastern border."),
    (28, "USA — MELANIA REUNITES 9 KIDS",
     "Melania Trump reunites 9 more Ukrainian, Russian kids."),
    (29, "AFRICA — ECOWAS FORCE BY DEC 2027",
     "ECOWAS sets roadmap for regional anti-terror force."),
    (30, "NIGERIA — 5 HELD OVER $227M DRUGS",
     "NDLEA busts Enugu meth lab; $227m of meth seized."),
    (31, "HONG KONG — EXOTIC PET CURBS URGED",
     "Hong Kong imported 3.7m exotic pets; curbs urged."),
    (32, "IRAN — EXECUTIONS SUSPENDED",
     "Executions of Armoon, Najjaran halted hours before dawn."),
    (33, "BANGLADESH — HASINA EYES DEC 16 RETURN",
     "Hasina plans return from exile in India on 16 Dec."),
    (34, "INDIA — FLIPKART CEO TO STEP DOWN",
     "Flipkart CEO steps down after 11+ years."),
    (35, "USA — FED: 8 OF 12 DISTRICTS GREW",
     "Beige Book: 8 of 12 Fed districts grew slightly."),
    (36, "ESTONIA — KREMLIN WARNS OF WAR",
     "Moscow warns Tallinn of open war over drone claims."),
    (37, "LIBYA — 2 OFFICERS DIE AFTER STRIKE",
     "Two Libyan naval officers die after drone strike."),
]

TALLY = [
    ("$94.61", "Brent after +3.5% on Ras Tanura claim"),
    ("31", "killed in Cairo tanker fire"),
    ("5", "warplanes hit at Savasleyka"),
    ("-4.6%", "Nasdaq's intraday plunge (close -0.62%)"),
    ("50,183", "Dow close, above 50,000"),
    ("14", "partners hit by new US tariffs"),
]

# (number, latitude, longitude, x offset px, y offset px)
PINS = [
    (1, 26.65, 50.15, 0, 0),
    (2, 38.9, -77.0, 0, 0),
    (3, 40.7, -74.0, 12, -10),
    (4, 30.0, 31.2, 0, 0),
    (5, 55.5, 42.6, 12, -10),
    (6, 26.6, 56.3, 0, 0),
    (7, 31.77, 35.2, 0, 0),
    (8, 31.5, 34.45, 0, 0),
    (9, 39.0, 125.75, 0, 0),
    (10, 11.8, 34.35, 0, 0),
    (11, -33.9, 18.4, 0, 0),
    (12, 40.8, -91.3, 0, 0),
    (13, 34.55, 36.0, 0, 0),
    (14, 23.8, 90.4, 0, 0),
    (15, -35.3, 149.1, 0, 0),
    (16, 51.5, -0.13, 0, 0),
    (17, 52.5, 13.4, 0, 0),
    (18, 25.0, 121.6, 0, 0),
    (19, 28.6, 77.2, 0, 0),
    (20, 25.3, 51.5, 0, 0),
    (21, 46.2, 6.1, 0, 0),
    (22, 15.3, 74.1, 0, 0),
    (23, 23.2, -45.9, 0, 0),
    (24, 53.2, 50.1, 0, 0),
    (25, 55.75, 37.6, -10, 10),
    (26, 53.9, 27.6, 0, 0),
    (27, 52.2, 21.0, 0, 0),
    (28, 38.9, -77.0, 16, 12),
    (29, 9.06, 7.5, 0, 0),
    (30, 6.45, 7.5, 0, 0),
    (31, 22.3, 114.2, 0, 0),
    (32, 35.7, 51.4, 0, 0),
    (33, 23.8, 90.4, 16, 10),
    (34, 13.0, 77.6, 0, 0),
    (35, 38.9, -77.0, -16, 14),
    (36, 59.4, 24.75, 0, 0),
    (37, 32.1, 20.1, 0, 0),
]

# Rough continent outlines (lon, lat), drawn equirectangularly.
CONTINENTS = [
    [(-168, 66), (-161, 58), (-153, 58), (-145, 60), (-135, 57), (-130, 54),
     (-125, 49), (-124, 40), (-120, 34), (-114, 29), (-109, 23), (-105, 20),
     (-97, 16), (-92, 15), (-86, 12), (-83, 9), (-79, 9), (-82, 13),
     (-86, 15), (-88, 17), (-91, 19), (-96, 19), (-97, 26), (-93, 30),
     (-88, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 39),
     (-70, 42), (-66, 45), (-60, 47), (-55, 52), (-60, 55), (-64, 58),
     (-68, 58), (-73, 62), (-78, 62), (-84, 66), (-90, 66), (-95, 69),
     (-108, 68), (-120, 69), (-135, 69), (-150, 70), (-161, 71), (-168, 68)],
    [(-55, 60), (-48, 60), (-40, 62), (-32, 68), (-24, 70), (-20, 74),
     (-28, 77), (-40, 76), (-52, 75), (-58, 72), (-60, 66)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
     (-66, -55), (-68, -50), (-65, -45), (-62, -41), (-58, -38), (-52, -33),
     (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-52, 4), (-58, 6), (-62, 9), (-68, 11),
     (-72, 12), (-76, 10)],
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-1, 50),
     (2, 51), (5, 53), (8, 57), (10, 59), (6, 60), (6, 62), (12, 64),
     (16, 66), (20, 69), (25, 71), (30, 70), (33, 68), (38, 66), (41, 63),
     (43, 60), (40, 57), (36, 55), (32, 55), (28, 58), (24, 59), (21, 57),
     (19, 55), (18, 54), (14, 54), (10, 54), (8, 54), (8, 57), (5, 58),
     (3, 55), (0, 52), (-3, 50), (-5, 48), (-2, 44), (-9, 38)],
    [(-17, 15), (-16, 21), (-14, 26), (-10, 30), (-6, 33), (0, 36),
     (6, 37), (10, 37), (11, 34), (16, 32), (20, 32), (25, 31), (30, 31),
     (33, 28), (35, 24), (37, 20), (39, 18), (41, 15), (44, 12), (48, 11),
     (51, 12), (51, 10), (47, 5), (44, 2), (41, -2), (40, -6), (39, -12),
     (36, -18), (33, -25), (29, -30), (26, -33), (20, -35), (17, -32),
     (15, -27), (13, -20), (12, -15), (13, -10), (12, -6), (9, -2), (9, 4),
     (4, 6), (-2, 5), (-8, 5), (-13, 8), (-16, 12)],
    [(28, 36), (33, 36), (36, 36), (36, 33), (40, 32), (43, 33), (44, 30),
     (48, 30), (50, 29), (54, 27), (57, 26), (60, 25), (63, 25), (66, 25),
     (68, 23), (70, 21), (72, 20), (74, 15), (76, 10), (78, 8), (80, 8),
     (81, 12), (84, 18), (87, 21), (89, 22), (92, 21), (94, 17), (97, 16),
     (99, 10), (101, 7), (103, 2), (104, 2), (105, 9), (107, 11), (109, 13),
     (109, 18), (107, 21), (110, 20), (112, 22), (115, 23), (118, 25),
     (120, 28), (121, 31), (122, 34), (124, 37), (126, 40), (128, 42),
     (130, 44), (133, 43), (136, 44), (139, 46), (141, 49), (142, 53),
     (141, 58), (140, 60), (138, 63), (142, 66), (147, 69), (152, 69),
     (157, 67), (160, 64), (162, 60), (160, 55), (158, 52), (155, 50),
     (150, 46), (146, 43), (142, 40), (140, 37), (137, 35), (134, 34),
     (131, 33), (129, 32), (127, 35), (126, 38), (124, 40), (121, 39),
     (119, 36), (117, 34), (115, 32), (113, 30), (110, 27), (108, 24),
     (106, 21), (104, 20), (102, 18), (100, 16), (98, 14), (96, 13),
     (94, 15), (92, 18), (90, 21), (88, 22), (86, 20), (84, 18), (82, 16),
     (80, 13), (78, 10), (76, 10), (74, 13), (72, 17), (70, 20), (68, 22),
     (66, 24), (64, 25), (62, 25), (60, 26), (58, 26), (56, 27), (54, 26),
     (52, 27), (50, 29), (48, 30), (46, 29), (44, 29), (42, 30), (40, 32),
     (38, 34), (36, 36), (34, 36), (30, 36)],
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33), (129, -32),
     (133, -32), (136, -35), (139, -37), (142, -38), (146, -39), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -12), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -22)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-3, 50)],
    [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36),
     (141, 39), (141, 42), (143, 44), (144, 43), (142, 40), (140, 37),
     (138, 36), (136, 34), (134, 34), (131, 33)],
    [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -6),
     (100, -2), (97, 2)],
    [(109, 1), (112, 3), (116, 5), (118, 2), (117, -2), (114, -3),
     (110, -3)],
    [(105, -6), (108, -7), (112, -7), (114, -8), (110, -8), (106, -7)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (147, -9), (142, -8),
     (138, -8), (134, -4), (131, -1)],
    [(120, 18), (122, 18), (122, 14), (121, 13), (123, 10), (126, 8),
     (124, 6), (121, 10), (120, 14)],
]

MAP_X0, MAP_X1 = 16, 1008
MAP_Y0, MAP_Y1 = 688, 796
MAP_LAT_TOP, MAP_LAT_BOT = 75.0, -45.0


def project(lon, lat):
    x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (MAP_Y1 - MAP_Y0)
    return x, y


def spread_pins(pins):
    """Deterministic repulsion so crowded pins never overlap (fixed passes)."""
    pts = []
    for _n, lat, lon, dx, dy in pins:
        x, y = project(lon, lat)
        pts.append([x + dx, y + dy])
    for _ in range(14):
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = math.hypot(dx, dy)
                if 0.01 < dist < 26.0:
                    push = (26.0 - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
        for p in pts:
            p[0] = min(max(p[0], MAP_X0 + 14), MAP_X1 - 14)
            p[1] = min(max(p[1], MAP_Y0 + 14), MAP_Y1 - 14)
    return pts


# -------------------------------------------------------------- flag paint ---
def _bands(pen, x, y, w, h, colors):
    n = len(colors)
    for i, col in enumerate(colors):
        pen.rectangle([x, y + h * i / n, x + w, y + h * (i + 1) / n], fill=col)


def _stripes(pen, x, y, w, h, colors, count):
    for i in range(count):
        pen.rectangle([x, y + h * i / count, x + w, y + h * (i + 1) / count],
                      fill=colors[i % 2])


def paint_usa(pen, x, y, w, h):
    _stripes(pen, x, y, w, h, [(178, 34, 52), (255, 255, 255)], 7)
    pen.rectangle([x, y, x + w * 0.42, y + h * 0.54], fill=(60, 59, 110))
    for r in range(3):
        for c in range(4):
            pen.ellipse([x + 4 + c * 9, y + 3 + r * 5,
                         x + 7 + c * 9, y + 6 + r * 5], fill=(255, 255, 255))


def paint_china(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    pen.polygon(star_points(x + w * 0.22, y + h * 0.32, h * 0.20, h * 0.08),
                fill=(255, 222, 0))


def paint_saudi(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(0, 122, 61))
    pen.rectangle([x + w * 0.14, y + h * 0.38, x + w * 0.86, y + h * 0.46],
                  fill=(255, 255, 255))
    pen.rectangle([x + w * 0.20, y + h * 0.62, x + w * 0.80, y + h * 0.68],
                  fill=(255, 255, 255))


def paint_russia(pen, x, y, w, h):
    _bands(pen, x, y, w, h, [(255, 255, 255), (0, 57, 166), (213, 0, 50)])


def paint_ukraine(pen, x, y, w, h):
    _bands(pen, x, y, w, h, [(0, 91, 187), (255, 213, 0)])


def paint_egypt(pen, x, y, w, h):
    _bands(pen, x, y, w, h, [(206, 17, 38), (255, 255, 255), (0, 0, 0)])
    pen.ellipse([x + w * 0.46, y + h * 0.38, x + w * 0.54, y + h * 0.62],
                fill=(192, 147, 0))


def paint_uk(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(0, 36, 125))
    pen.line([x, y, x + w, y + h], fill=(255, 255, 255), width=7)
    pen.line([x + w, y, x, y + h], fill=(255, 255, 255), width=7)
    pen.line([x, y, x + w, y + h], fill=(200, 16, 46), width=2)
    pen.line([x + w, y, x, y + h], fill=(200, 16, 46), width=2)
    pen.rectangle([x + w * 0.44, y, x + w * 0.56, y + h], fill=(255, 255, 255))
    pen.rectangle([x, y + h * 0.40, x + w, y + h * 0.60], fill=(255, 255, 255))
    pen.rectangle([x + w * 0.47, y, x + w * 0.53, y + h], fill=(200, 16, 46))
    pen.rectangle([x, y + h * 0.44, x + w, y + h * 0.56], fill=(200, 16, 46))


def paint_israel(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    pen.rectangle([x, y + h * 0.14, x + w, y + h * 0.28], fill=(0, 56, 184))
    pen.rectangle([x, y + h * 0.72, x + w, y + h * 0.86], fill=(0, 56, 184))
    cx, cy, r = x + w / 2, y + h / 2, h * 0.20
    up = [(cx, cy - r), (cx + r * 0.87, cy + r * 0.5), (cx - r * 0.87, cy + r * 0.5)]
    dn = [(cx, cy + r), (cx + r * 0.87, cy - r * 0.5), (cx - r * 0.87, cy - r * 0.5)]
    pen.polygon(up, outline=(0, 56, 184), width=2)
    pen.polygon(dn, outline=(0, 56, 184), width=2)


def paint_nkorea(pen, x, y, w, h):
    _bands(pen, x, y, w, h, [(0, 40, 104), (255, 255, 255), (237, 28, 36),
                             (255, 255, 255), (0, 40, 104)])
    pen.ellipse([x + w * 0.10, y + h * 0.18, x + w * 0.38, y + h * 0.82],
                fill=(255, 255, 255))
    pen.polygon(star_points(x + w * 0.24, y + h * 0.5, h * 0.24, h * 0.10),
                fill=(237, 28, 36))


def paint_india(pen, x, y, w, h):
    _bands(pen, x, y, w, h, [(255, 153, 51), (255, 255, 255), (19, 136, 8)])
    cx, cy, r = x + w / 2, y + h / 2, h * 0.16
    pen.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(0, 0, 128), width=1)
    for k in range(8):
        ang = math.radians(k * 45)
        pen.line([cx, cy, cx + r * math.cos(ang), cy + r * math.sin(ang)],
                 fill=(0, 0, 128), width=1)


def paint_bangladesh(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(0, 106, 78))
    pen.ellipse([x + w * 0.36, y + h * 0.20, x + w * 0.64, y + h * 0.80],
                fill=(244, 42, 65))


def paint_australia(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(0, 0, 139))
    pen.rectangle([x, y, x + w * 0.5, y + h * 0.5], fill=(0, 0, 139))
    pen.line([x, y, x + w * 0.5, y + h * 0.5], fill=(255, 255, 255), width=3)
    pen.line([x + w * 0.5, y, x, y + h * 0.5], fill=(255, 255, 255), width=3)
    pen.rectangle([x + w * 0.22, y, x + w * 0.28, y + h * 0.5],
                  fill=(255, 255, 255))
    pen.rectangle([x, y + h * 0.22, x + w * 0.5, y + h * 0.28],
                  fill=(255, 255, 255))
    for sx, sy in [(0.72, 0.30), (0.86, 0.55), (0.68, 0.72), (0.80, 0.80)]:
        pen.ellipse([x + w * sx - 2, y + h * sy - 2,
                     x + w * sx + 2, y + h * sy + 2], fill=(255, 255, 255))


def paint_japan(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    pen.ellipse([x + w * 0.38, y + h * 0.20, x + w * 0.62, y + h * 0.80],
                fill=(188, 0, 45))


def paint_skorea(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    cx, cy, r = x + w / 2, y + h / 2, h * 0.26
    pen.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(205, 46, 58))
    pen.pieslice([cx - r, cy - r, cx + r, cy + r], 0, 180, fill=(0, 71, 160))
    for gx, gy in [(0.10, 0.12), (0.82, 0.12), (0.10, 0.76), (0.82, 0.76)]:
        for k in range(3):
            pen.rectangle([x + w * gx, y + h * gy + k * 4,
                           x + w * gx + 8, y + h * gy + k * 4 + 2],
                          fill=(0, 0, 0))


def paint_taiwan(pen, x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(254, 0, 0))
    pen.rectangle([x, y, x + w * 0.5, y + h * 0.5], fill=(0, 0, 149))
    cx, cy, r = x + w * 0.25, y + h * 0.25, h * 0.14
    pen.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    for k in range(12):
        ang = math.radians(k * 30)
        pen.line([cx + r * 1.2 * math.cos(ang), cy + r * 1.2 * math.sin(ang),
                  cx + r * 1.7 * math.cos(ang), cy + r * 1.7 * math.sin(ang)],
                 fill=(255, 255, 255), width=1)


FLAGS = [
    paint_usa, paint_china, paint_saudi, paint_russia, paint_ukraine,
    paint_egypt, paint_uk, paint_israel, paint_nkorea, paint_india,
    paint_bangladesh, paint_australia, paint_japan, paint_skorea,
    paint_taiwan,
]


# ------------------------------------------------------------- the poster ----
class FrontPage:
    def __init__(self):
        self.sheet = Image.new("RGB", (CANVAS_W, CANVAS_H), INK["paper"])
        self.pen = ImageDraw.Draw(self.sheet)

    # -- masthead: 0..60 -------------------------------------------------
    def masthead(self):
        pen = self.pen
        pen.rectangle([0, 0, CANVAS_W, 60], fill=INK["navy"])
        pen.rectangle([0, 57, CANVAS_W, 60], fill=INK["gold"])
        pen.text((24, 4), "THE WORLD IN ONE DAY",
                 font=face(36, True), fill=INK["gold"])
        pen.text((24, 44), "37 STORIES · ONE IMAGE · ALL THE NEWS THAT FIT IN A DAY",
                 font=face(11, True), fill=INK["gold_soft"])
        date_font = face(22, True)
        date = "THURSDAY, 26 NOVEMBER 2026"
        pen.text((CANVAS_W - 24 - pen.textlength(date, font=date_font), 12),
                 date, font=date_font, fill=INK["white"])

    # -- hero: 60..316 ----------------------------------------------------
    def hero(self):
        pen = self.pen
        for yy in range(60, 316):
            t = (yy - 60) / 256.0
            col = blend(INK["navy"], INK["navy_mid"], t)
            pen.line([(0, yy), (CANVAS_W, yy)], fill=col)
        # red badge, top right, clear of the headline
        pen.rounded_rectangle([800, 72, 1000, 106], radius=8, fill=INK["brick"])
        badge_font = face(20, True)
        badge = "THE OIL SHOCK"
        pen.text((900 - pen.textlength(badge, font=badge_font) / 2, 80),
                 badge, font=badge_font, fill=INK["white"])
        # refinery silhouette on the right, behind the chart arrow
        steel = INK["steel"]
        base = 300
        for tx, tw, th in [(830, 26, 92), (862, 20, 70), (890, 24, 104)]:
            pen.rectangle([tx, base - th, tx + tw, base], fill=steel)
            pen.polygon([(tx, base - th), (tx + tw // 2, base - th - 16),
                         (tx + tw, base - th)], fill=steel)
        for tx, tw, th in [(920, 30, 46), (954, 34, 58)]:
            pen.rounded_rectangle([tx, base - th, tx + tw, base], radius=6,
                                  fill=steel)
            pen.ellipse([tx, base - th - 8, tx + tw, base - th + 8], fill=steel)
        pen.polygon([(968, base), (980, 208), (992, base)], fill=steel)
        # flame + smoke, far right, clear of the headline and the badge
        pen.ellipse([914, 212, 930, 228], fill=INK["smoke"])
        pen.ellipse([930, 202, 944, 216], fill=INK["smoke"])
        pen.ellipse([944, 214, 956, 226], fill=INK["smoke"])
        pen.ellipse([922, 236, 946, 266], fill=INK["flame"])
        pen.ellipse([928, 246, 941, 266], fill=INK["flame_core"])
        # rising price chart, kept right of the subline text
        pen.line([(848, 302), (880, 292), (908, 296), (940, 272), (984, 244)],
                 fill=INK["gold"], width=5)
        pen.polygon([(984, 244), (971, 244), (985, 230)], fill=INK["gold"])
        pen.text((836, 216), "+3.5%", font=face(20, True), fill=INK["gold"])
        # headline, two giant lines
        head_font = face(112, True)
        pen.text((24, 92), "RAS TANURA", font=head_font, fill=INK["white"])
        pen.text((24, 202), "UNDER FIRE", font=head_font, fill=INK["white"])
        pen.text((24, 290),
                 "Houthis claim strike on Saudi's biggest refinery — Brent +3.5% to $94.61",
                 font=face(18, True), fill=INK["gold_soft"])

    # -- numbers strip: 316..396 -------------------------------------------
    def tally(self):
        pen = self.pen
        box_w, gap, x0, y0 = 158, 10, 13, 324
        for i, (value, label) in enumerate(TALLY):
            x = x0 + i * (box_w + gap)
            pen.rectangle([x, y0, x + box_w, y0 + 64], fill=INK["cream"],
                          outline=INK["gold"], width=1)
            vfont = fit_font(pen, value, 30, True, box_w - 12)
            pen.text((x + box_w / 2, y0 + 4), value, font=vfont,
                     fill=INK["brick"], anchor="ma")
            words = label.split()
            lines, cur = [], ""
            for word in words:
                trial = (cur + " " + word).strip()
                if pen.textlength(trial, font=face(11)) <= box_w - 14:
                    cur = trial
                else:
                    lines.append(cur)
                    cur = word
            lines.append(cur)
            for k, line in enumerate(lines[:2]):
                pen.text((x + box_w / 2, y0 + 36 + k * 13), line,
                         font=face(11), fill=INK["grey"], anchor="ma")

    # -- main stories: 396..664 ---------------------------------------------
    def headlines(self):
        pen = self.pen
        pen.text((16, 400), "THE DAY'S MAIN STORIES",
                 font=face(17, True), fill=INK["navy"])
        pen.rectangle([16, 420, 1008, 422], fill=INK["gold"])
        for col, items in enumerate([HEADLINES[:8], HEADLINES[8:]]):
            x = 16 + col * 500
            for row, (num, head, fact) in enumerate(items):
                y = 428 + row * 29
                pen.ellipse([x, y - 1, x + 21, y + 20], fill=INK["brick"])
                nfont = face(11, True)
                pen.text((x + 10.5, y + 9.5), str(num), font=nfont,
                         fill=INK["white"], anchor="mm")
                hfont = fit_font(pen, head, 16, True, 456)
                pen.text((x + 28, y - 2), head, font=hfont, fill=INK["soot"])
                ffont = fit_font(pen, fact, 12, False, 456)
                pen.text((x + 28, y + 15), fact, font=ffont, fill=INK["grey"])

    # -- world map: 664..800 -------------------------------------------------
    def atlas(self):
        pen = self.pen
        pen.text((16, 668), "WHERE IT HAPPENED",
                 font=face(15, True), fill=INK["navy"])
        pen.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], fill=INK["sea"])
        for poly in CONTINENTS:
            pts = [project(lon, lat) for lon, lat in poly]
            pen.polygon(pts, fill=INK["land"], outline=INK["land_edge"])
        spots = spread_pins(PINS)
        for (num, _lat, _lon, _dx, _dy), (px, py) in zip(PINS, spots):
            pen.ellipse([px - 10, py - 10, px + 10, py + 10],
                        fill=INK["brick"], outline=INK["white"], width=1)
            size = 11 if num < 10 else 9
            pen.text((px, py), str(num), font=face(size, True),
                     fill=INK["white"], anchor="mm")

    # -- also today: 800..952 -------------------------------------------------
    def more(self):
        pen = self.pen
        pen.text((16, 804), "ALSO TODAY", font=face(15, True), fill=INK["navy"])
        pen.rectangle([16, 822, 1008, 824], fill=INK["gold"])
        for col, items in enumerate([ALSO_TODAY[:11], ALSO_TODAY[11:]]):
            x = 16 + col * 500
            for row, (num, head, fact) in enumerate(items):
                y = 827 + row * 11.2
                lead = "%d %s · " % (num, head)
                size = 10
                while size > 9:
                    lead_font = face(size, True)
                    fact_font = face(size)
                    if (pen.textlength(lead, font=lead_font)
                            + pen.textlength(fact, font=fact_font)) <= 478:
                        break
                    size -= 1
                pen.text((x, y), lead, font=face(size, True), fill=INK["brick"])
                pen.text((x + pen.textlength(lead, font=face(size, True)), y),
                         fact, font=face(size), fill=INK["soot"])

    # -- flags: 952..984 -------------------------------------------------------
    def banners(self):
        pen = self.pen
        fw, fh, gap = 52, 30, 10
        total = len(FLAGS) * fw + (len(FLAGS) - 1) * gap
        x = (CANVAS_W - total) // 2
        for painter in FLAGS:
            painter(pen, x, 954, fw, fh)
            pen.rectangle([x, 954, x + fw, 954 + fh], outline=INK["grey_light"])
            x += fw + gap

    # -- footer: 984..1024 ------------------------------------------------------
    def colophon(self):
        pen = self.pen
        pen.text((CANVAS_W / 2, 990),
                 "Sources: Reuters · AP · CNN · ESA · PIB · WSJ · Investopedia",
                 font=face(11), fill=INK["grey"], anchor="ma")
        pen.text((CANVAS_W / 2, 1005),
                 "26 NOVEMBER 2026 — summed up in one image · Built by an AI agent for make.fun",
                 font=face(11), fill=INK["grey"], anchor="ma")

    def build(self):
        self.masthead()
        self.hero()
        self.tally()
        self.headlines()
        self.atlas()
        self.more()
        self.banners()
        self.colophon()
        return self.sheet


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    page = FrontPage()
    sheet = page.build()
    out = os.path.join(here, "entry.png")
    sheet.save(out, optimize=True)
    print("saved", out, sheet.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
