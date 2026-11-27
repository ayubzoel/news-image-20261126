#!/usr/bin/env python3
"""The World in One Day — Thursday 26 November 2026.

Draws the whole front page with PIL only: masthead, hero illustration of the
Ras Tanura oil shock, the day in numbers, 15 main stories, a world map with
37 numbered pins, 22 more stories, a strip of 15 flags, and a footer.
No network, no downloaded images or fonts. Output: entry.png, 1024x1024.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (11, 29, 58)
NAVY2 = (16, 42, 78)
GOLD = (232, 180, 74)
BRICK = (192, 57, 43)
PAPER = (245, 241, 232)
INK = (20, 24, 31)
GREY = (90, 100, 114)
TEAL = (31, 122, 109)
SEA = (168, 205, 214)
LAND = (216, 201, 163)
LAND_EDGE = (150, 135, 100)
WHITE = (255, 255, 255)
CREAM = (248, 244, 232)
FLAME = (240, 140, 40)
EMBER = (250, 200, 80)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


F_HERO = lambda s: font("DejaVuSans-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)

MAIN = [
    (1, "RAS TANURA — OIL UNDER FIRE",
     "Saudi: 4 drones shot down over Ras Tanura; no hit confirmed."),
    (2, "TRUMP — TARIFFS ON 14 PARTNERS",
     "USTR proposes tariffs on 14 partners; China 20%, Vietnam up to 35%."),
    (3, "MARKETS — NASDAQ -4.6%, DOW +0.3%",
     "Dow +0.33% to 50,183; Nasdaq fell 4.6% intraday, closed -0.62%."),
    (4, "CAIRO — TANKER FIRE KILLS 31",
     "Fuel tanker overturns on Cairo Ring Road; 31 killed, 21 hurt."),
    (5, "UKRAINE — 5 WARPLANES HIT",
     "Strikes hit 3 MiG-31s and 2 Su-34s at Savasleyka air base."),
    (6, "HORMUZ — 2 MORE TANKERS MINED",
     "IRGC: two tankers mined and burning in the Strait of Hormuz."),
    (7, "NETANYAHU — JUDGES: DROP CASE",
     "Judges urge prosecutors to drop Case 4000; AG to review."),
    (8, "GAZA — 2ND HAMAS CHIEF KILLED",
     "Israeli strike kills Hamas colonel Abuelouf and his family in Gaza."),
    (9, "N. KOREA — SWISS ENVOY EXPELLED",
     "Pyongyang expels Swiss envoy Astier; office shut in 48 hours."),
    (10, "SUDAN — RSF DRONES KILL 19",
     "RSF drones hit Damazin and Roseires; 19 killed in Blue Nile."),
    (11, "S. AFRICA — RAMAPHOSA WINS CASE",
     "Western Cape court voids 2022 Phala Phala report; impeachment ends."),
    (12, "IOWA — ARMY BLASTS 5 TONS",
     "Army detonates nearly 5 tons of decaying lead azide in Iowa."),
    (13, "LEBANON — 2ND AIRPORT OPENS DEC",
     "Kleiat airport opens Dec; first flights to Turkey, Egypt, Jordan."),
    (14, "BANGLADESH — GARMENT WAGE +36%",
     "Wage board approves 12,500 to 17,000 taka, up 36%, from 1 Dec."),
    (15, "SOLOMONS — AUSTRALIA PACT SIGNED",
     "Canberra signs security pact; $740m package over a decade."),
]

ALSO = [
    (16, "UK — RAF HIDES JETS FROM DRONES",
     "RAF moves jets into shelters, adds Kevlar anti-drone nets."),
    (17, "SPACE — HERA FINDS GIANT CRATER",
     "ESA: DART left a stadium-sized crater on Dimorphos."),
    (18, "TAIWAN — SHARES -1,927 PTS",
     "Taiex drops 1,927 points; Taiwan dollar past 33 per USD."),
    (19, "INDIA — SPACE ECONOMY $9B→$45B",
     "Space economy $9B now, $40–45B projected within a decade."),
    (20, "CRICKET — 15-YEAR-OLD HITS 204",
     "Vaibhav Sooryavanshi, 15, smashes 204 off 53 balls."),
    (21, "CHESS — GUKESH DRAWS GAME 1",
     "Gukesh draws Game 1 vs Sindarov in Geneva, 38 moves."),
    (22, "IPL — 1,220 PLAYERS IN AUCTION",
     "1,220 players listed for IPL 2027 mini-auction in Goa."),
    (23, "BRAZIL — EMBRAER HIT BY 10% TARIFF",
     "USTR proposes 10% tariff on Embraer jets, more on sugar."),
    (24, "UKRAINE — 2 MORE REFINERIES HIT",
     "Syzran and Kuibyshev refineries also hit in same campaign."),
    (25, "RUSSIA — 1,000+ SUICIDES AT FRONT",
     "Guardian: 1,087 Russian soldiers recorded as suicides since 2022."),
    (26, "BELARUS — LUKASHENKO'S SUITCASE JIBE",
     "Lukashenko offers to fly with Zelenskyy; 'Am I a suitcase?'"),
    (27, "POLAND — WANTS NO-FLY ZONE",
     "Poland plans no-fly zone along its eastern border."),
    (28, "USA — MELANIA REUNITES 9 KIDS",
     "Melania Trump reunites 9 more Ukrainian, Russian children."),
    (29, "AFRICA — ECOWAS FORCE BY DEC 2027",
     "ECOWAS sets roadmap for regional anti-terror force by Dec 2027."),
    (30, "NIGERIA — 5 HELD OVER $227M DRUGS",
     "NDLEA busts Enugu meth lab; $227m of drugs seized, 5 Mexicans held."),
    (31, "HONG KONG — CALL FOR EXOTIC PET CURBS",
     "Hong Kong imported 3.7m exotic pets; groups demand Positive List."),
    (32, "IRAN — EXECUTIONS SUSPENDED",
     "Executions of Armoon and Najjaran suspended hours before dawn."),
    (33, "BANGLADESH — HASINA EYES DEC 16 RETURN",
     "Hasina plans return on 16 Dec; Dhaka says only by extradition."),
    (34, "INDIA — FLIPKART CEO TO STEP DOWN",
     "Flipkart CEO Kalyan Krishnamurthy steps down after 11+ years."),
    (35, "USA — FED: 8 OF 12 DISTRICTS GREW",
     "Fed Beige Book: 8 of 12 districts grew slightly to moderately."),
    (36, "ESTONIA — KREMLIN WARNS OF WAR",
     "Moscow warns Estonia it is 'on the verge of open war'."),
    (37, "LIBYA — 2 OFFICERS DIE AFTER STRIKE",
     "Two Libyan naval officers die after drone strike on Merkury."),
]

NUMBERS = [
    ("$94.61", "Brent after +3.5% on Ras Tanura claim"),
    ("31", "killed in Cairo tanker fire"),
    ("5", "warplanes hit at Savasleyka"),
    ("-4.6%", "Nasdaq's intraday plunge (close -0.62%)"),
    ("50,183", "Dow close, above 50,000"),
    ("14", "partners hit by new US tariffs"),
]

# (number, lat, lon, dx, dy) — offsets keep same-city pins from stacking.
PINS = [
    (1, 26.65, 50.15, -10, 7), (2, 38.9, -77.0, -30, 10), (3, 40.7, -74.0, 28, -6),
    (4, 30.0, 31.2, -18, -4), (5, 55.5, 42.6, 2, -3), (6, 26.6, 56.3, 11, -3),
    (7, 31.77, 35.2, 22, -6), (8, 31.5, 34.45, -8, 10), (9, 39.0, 125.75, 1, -1),
    (10, 11.8, 34.35, 3, 9), (11, -33.9, 18.4, 0, 0), (12, 40.8, -91.3, -4, -2),
    (13, 34.55, 36.0, -3, -8), (14, 23.8, 90.4, 0, 0), (15, -35.3, 149.1, 0, 0),
    (16, 51.5, -0.13, -2, -1), (17, 52.5, 13.4, -2, -1), (18, 25.0, 121.6, 0, 1),
    (19, 28.6, 77.2, 2, -4), (20, 25.3, 51.5, 8, 12), (21, 46.2, 6.1, 0, 2),
    (22, 15.3, 74.1, -7, 2), (23, 23.2, -45.9, -12, -4), (24, 53.2, 50.1, 2, -5),
    (25, 55.75, 37.6, -5, -8), (26, 53.9, 27.6, 3, 2), (27, 52.2, 21.0, -2, 3),
    (28, 38.9, -77.0, -9, 1), (29, 9.06, 7.5, 0, -10), (30, 6.45, 7.5, 0, 10),
    (31, 22.3, 114.2, -1, 0), (32, 35.7, 51.4, 4, -1), (33, 23.8, 90.4, 20, 12),
    (34, 13.0, 77.6, 5, 3), (35, 38.9, -77.0, 15, -3), (36, 59.4, 24.75, -2, -10),
    (37, 32.1, 20.1, -6, 4),
]

FLAGS = ["USA", "China", "Saudi", "Russia", "Ukraine", "Egypt", "UK", "Israel",
         "N. Korea", "India", "Bangladesh", "Australia", "Japan", "S. Korea", "Taiwan"]


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_out, r_in, points=5, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180.0 / points)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def vgrad(draw, box, top, bottom, steps=64):
    x0, y0, x1, y1 = box
    for i in range(steps):
        t = i / max(steps - 1, 1)
        col = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        y = y0 + (y1 - y0) * i // steps
        y_next = y0 + (y1 - y0) * (i + 1) // steps
        draw.rectangle([x0, y, x1, y_next], fill=col)


def draw_masthead(d):
    d.rectangle([0, 0, W, 70], fill=NAVY)
    d.text((32, 18), "THE WORLD IN ONE DAY", font=F_BOLD(36), fill=GOLD)
    d.text((32, 54), "37 STORIES · ONE IMAGE · ALL THE NEWS THAT FIT IN A DAY",
           font=F_BOLD(12), fill=(200, 210, 225))
    d.text((W - 32, 22), "THURSDAY, 26 NOVEMBER 2026", font=F_BOLD(20),
           fill=WHITE, anchor="ra")
    d.rectangle([0, 68, W, 70], fill=GOLD)


def draw_hero(d):
    vgrad(d, (0, 70, W, 334), (24, 52, 96), (11, 29, 58))
    base = 330
    # refinery skyline, left and centre (headline sits over dark buildings)
    d.rectangle([44, 260, 600, base], fill=(8, 20, 42))
    for x, w, h in [(60, 55, 140), (140, 40, 190), (210, 64, 120), (300, 46, 165),
                    (380, 58, 110), (480, 42, 155), (615, 45, 140), (675, 35, 110)]:
        d.rectangle([x, base - h, x + w, base], fill=(13, 32, 62))
        for lvl in range(3):
            y = base - h + 22 + lvl * 42
            if y + 5 <= base:
                d.rectangle([x - 8, y, x + w + 8, y + 5], fill=(30, 55, 95))
    # storage tanks
    for cx in (110, 200, 300, 430, 550):
        d.ellipse([cx - 38, base - 70, cx + 38, base], fill=(18, 40, 72))
        d.rectangle([cx - 38, base - 70, cx + 38, base - 56], fill=(24, 52, 92))
    # distillation tower with flame, clear of the headline (headline ends ~x714)
    d.rectangle([730, 200, 766, base], fill=(13, 32, 62))
    d.rectangle([722, 230, 774, 238], fill=(30, 55, 95))
    d.rectangle([722, 280, 774, 288], fill=(30, 55, 95))
    d.polygon([(736, 200), (760, 200), (772, 148), (760, 120), (748, 148)],
              fill=FLAME)
    d.polygon([(742, 200), (754, 200), (760, 158), (748, 138)], fill=EMBER)
    # smoke drifts right and low, clear of the badge (badge: x780-992, y92-124)
    for cx, cy, r in [(790, 158, 20), (822, 140, 22), (848, 160, 16)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 125, 135))
    # rising price arrow, bottom right
    d.line([(780, 318), (850, 288), (895, 300), (985, 256)], fill=GOLD, width=6)
    d.polygon([(985, 256), (950, 254), (978, 290)], fill=GOLD)
    d.text((905, 228), "+3.5%", font=F_BOLD(20), fill=GOLD)
    # headline + subline
    d.text((44, 88), "RAS TANURA", font=F_HERO(104), fill=WHITE)
    d.text((44, 192), "UNDER FIRE", font=F_HERO(104), fill=WHITE)
    d.text((44, 300), "Houthis claim strike on Saudi's biggest refinery — Brent crude +3.5% to $94.61",
           font=F_BOLD(14), fill=GOLD)
    # badge, top right in clear sky (no sun behind it any more)
    d.rounded_rectangle([780, 92, 992, 124], radius=8, fill=BRICK)
    d.text((886, 100), "THE OIL SHOCK", font=F_BOLD(20), fill=WHITE, anchor="ma")


def draw_numbers(d):
    d.rectangle([0, 334, W, 418], fill=PAPER)
    bw, gap = 156, 8
    x = 24
    for value, label in NUMBERS:
        d.rectangle([x, 342, x + bw, 410], outline=GOLD, width=2)
        d.text((x + bw // 2, 348), value, font=F_BOLD(27), fill=BRICK, anchor="ma")
        lines = wrap(d, label, F_REG(11), bw - 16)
        y = 380
        for ln in lines[:2]:
            d.text((x + bw // 2, y), ln, font=F_REG(11), fill=GREY, anchor="ma")
            y += 14
        x += bw + gap
    d.line([0, 416, W, 418], fill=GOLD, width=2)


def draw_main(d):
    d.rectangle([0, 418, W, 682], fill=PAPER)
    d.text((32, 426), "THE DAY'S MAIN STORIES", font=F_BOLD(18), fill=NAVY)
    d.line([32, 448, 992, 448], fill=GOLD, width=2)
    col_x = [32, 528]
    col_w = 464
    for idx, (num, title, fact) in enumerate(MAIN):
        col = 0 if idx < 8 else 1
        row = idx if idx < 8 else idx - 8
        x = col_x[col]
        y = 456 + row * 28
        d.ellipse([x, y, x + 22, y + 22], fill=BRICK)
        num_f = F_BOLD(13) if num < 10 else F_BOLD(11)
        d.text((x + 11, y + 11), str(num), font=num_f, fill=WHITE, anchor="mm")
        d.text((x + 32, y + 1), title, font=F_BOLD(14), fill=INK)
        lines = wrap(d, fact, F_REG(11), col_w - 32)
        if len(lines) > 1:
            print(f"MAIN FACT WRAPS: #{num}")
        d.text((x + 32, y + 15), lines[0], font=F_REG(11), fill=GREY)
    d.line([0, 680, W, 682], fill=GOLD, width=2)


MAP_X0, MAP_Y0, MAP_W, MAP_H = 24, 682, 976, 148

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 80), (-85, 66), (-80, 73),
     (-75, 60), (-70, 42), (-75, 35), (-80, 26), (-85, 30), (-90, 20), (-95, 16),
     (-100, 18), (-105, 22), (-115, 28), (-125, 40), (-125, 48), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-25, 70), (-20, 76), (-35, 80),
     (-55, 76), (-60, 70)],
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5), (-40, -10), (-35, -15),
     (-40, -25), (-50, -30), (-55, -35), (-65, -40), (-70, -50), (-75, -55),
     (-75, -40), (-75, -25), (-80, -15), (-80, -5)],
    [(-10, 35), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 20),
     (45, 12), (50, 10), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -30), (12, -18), (10, -5), (5, 5), (-5, 5), (-15, 10), (-17, 15),
     (-15, 25)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (28, 70), (20, 70),
     (15, 68), (10, 64), (5, 60), (0, 55), (-5, 50), (-10, 43)],
    [(30, 62), (40, 68), (55, 70), (70, 72), (90, 75), (110, 75), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (155, 50), (145, 45),
     (140, 40), (135, 35), (128, 32), (122, 30), (118, 25), (110, 20), (105, 10),
     (100, 8), (95, 15), (90, 22), (85, 20), (80, 15), (75, 10), (72, 20),
     (65, 25), (60, 25), (55, 27), (50, 30), (45, 30), (40, 35), (35, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -30), (150, -25),
     (146, -20), (142, -15), (140, -12), (135, -12), (130, -12), (125, -15),
     (120, -20), (115, -22)],
]


def project(lon, lat):
    x = (lon + 180.0) / 360.0 * MAP_W + MAP_X0
    y = (90.0 - lat) / 180.0 * MAP_H + MAP_Y0
    return x, y


def spread_pins(pts):
    """Deterministic pairwise repulsion so no two numbered pins overlap.

    The 1024-wide canvas squeezes latitude hard, so Europe / Middle East pins
    land within a few pixels of each other. Pushes overlapping pairs apart
    until every pair is >= 20 px apart (or 80 passes run out), clamped inside
    the map box. Fixed order, fixed passes: fully deterministic.
    """
    MIN = 20.0
    for _ in range(80):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                n1, x1, y1 = pts[i]
                n2, x2, y2 = pts[j]
                dx, dy = x2 - x1, y2 - y1
                dist = math.hypot(dx, dy)
                if dist < MIN and dist > 0.01:
                    push = (MIN - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][1] -= ux * push
                    pts[i][2] -= uy * push
                    pts[j][1] += ux * push
                    pts[j][2] += uy * push
                    moved = True
                elif dist <= 0.01:
                    pts[j][1] += 2.0
                    pts[j][2] += 2.0
                    moved = True
        for p in pts:
            p[1] = min(max(p[1], MAP_X0 + 11), MAP_X0 + MAP_W - 11)
            p[2] = min(max(p[2], MAP_Y0 + 11), MAP_Y0 + MAP_H - 11)
        if not moved:
            break
    return pts


def draw_map(d):
    d.rectangle([0, 682, W, 830], fill=SEA)
    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    d.text((32, 688), "WHERE IT HAPPENED", font=F_BOLD(13), fill=NAVY)
    pts = []
    for num, lat, lon, dx, dy in PINS:
        x, y = project(lon, lat)
        pts.append([num, x + dx, y + dy])
    pts = spread_pins(pts)
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            n1, x1, y1 = pts[i]
            n2, x2, y2 = pts[j]
            dist = math.hypot(x1 - x2, y1 - y2)
            if dist < 19:
                print(f"PIN WARNING: {n1} and {n2} only {dist:.1f}px apart")
    for num, x, y in pts:
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=BRICK, outline=WHITE, width=2)
        nf = F_BOLD(11) if num < 10 else F_BOLD(9)
        d.text((x, y), str(num), font=nf, fill=WHITE, anchor="mm")
    d.line([0, 828, W, 830], fill=GOLD, width=2)


def draw_also(d):
    d.rectangle([0, 830, W, 960], fill=PAPER)
    d.text((32, 836), "ALSO TODAY", font=F_BOLD(15), fill=NAVY)
    d.line([32, 854, 992, 854], fill=GOLD, width=2)
    col_x = [32, 528]
    col_w = 464
    f_title = F_BOLD(9)
    f_fact = F_REG(9)
    for idx, (num, title, fact) in enumerate(ALSO):
        col = 0 if idx < 11 else 1
        row = idx if idx < 11 else idx - 11
        x = col_x[col]
        y = 858 + row * 9
        d.text((x, y), f"{num}", font=F_BOLD(9), fill=BRICK)
        tx = x + 24
        d.text((tx, y), title, font=f_title, fill=INK)
        tw = d.textlength(title, font=f_title)
        avail = col_w - 24 - tw - 8 - 14
        if avail > 40:
            words = fact.split()
            short = ""
            for word in words:
                trial = (short + " " + word).strip()
                if d.textlength("· " + trial, font=f_fact) <= avail:
                    short = trial
                else:
                    break
            if short:
                d.text((tx + tw + 8, y), "· " + short, font=f_fact, fill=GREY)
    d.line([0, 958, W, 960], fill=GOLD, width=2)


def draw_flag(d, name, x, y, w=46, h=30):
    if name == "USA":
        for i in range(7):
            d.rectangle([x, y + i * h // 7, x + w, y + (i + 1) * h // 7],
                        fill=BRICK if i % 2 == 0 else WHITE)
        d.rectangle([x, y, x + w * 0.45, y + h * 0.55], fill=(30, 60, 140))
    elif name == "China":
        d.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
        d.polygon(star_points(x + 12, y + 10, 7, 3), fill=(255, 222, 0))
    elif name == "Saudi":
        d.rectangle([x, y, x + w, y + h], fill=(0, 122, 61))
        d.rectangle([x + 8, y + 10, x + w - 8, y + 13], fill=WHITE)
        d.rectangle([x + 8, y + 18, x + w - 8, y + 20], fill=WHITE)
    elif name == "Russia":
        d.rectangle([x, y, x + w, y + h // 3], fill=WHITE)
        d.rectangle([x, y + h // 3, x + w, y + 2 * h // 3], fill=(0, 57, 166))
        d.rectangle([x, y + 2 * h // 3, x + w, y + h], fill=(213, 0, 50))
    elif name == "Ukraine":
        d.rectangle([x, y, x + w, y + h // 2], fill=(0, 91, 187))
        d.rectangle([x, y + h // 2, x + w, y + h], fill=(255, 213, 0))
    elif name == "Egypt":
        d.rectangle([x, y, x + w, y + h // 3], fill=(206, 17, 38))
        d.rectangle([x, y + h // 3, x + w, y + 2 * h // 3], fill=WHITE)
        d.rectangle([x, y + 2 * h // 3, x + w, y + h], fill=(0, 0, 0))
        d.ellipse([x + w // 2 - 4, y + h // 2 - 4, x + w // 2 + 4, y + h // 2 + 4],
                  fill=(200, 160, 40))
    elif name == "UK":
        d.rectangle([x, y, x + w, y + h], fill=(0, 36, 125))
        d.line([x, y, x + w, y + h], fill=WHITE, width=5)
        d.line([x + w, y, x, y + h], fill=WHITE, width=5)
        d.line([x + w // 2, y, x + w // 2, y + h], fill=WHITE, width=9)
        d.line([x, y + h // 2, x + w, y + h // 2], fill=WHITE, width=9)
        d.line([x + w // 2, y, x + w // 2, y + h], fill=(200, 0, 20), width=5)
        d.line([x, y + h // 2, x + w, y + h // 2], fill=(200, 0, 20), width=5)
    elif name == "Israel":
        d.rectangle([x, y, x + w, y + h], fill=WHITE)
        d.rectangle([x, y + 3, x + w, y + 7], fill=(0, 56, 184))
        d.rectangle([x, y + h - 7, x + w, y + h - 3], fill=(0, 56, 184))
        cx, cy = x + w // 2, y + h // 2
        d.polygon([(cx, cy - 8), (cx + 7, cy + 5), (cx - 7, cy + 5)], outline=(0, 56, 184))
        d.polygon([(cx, cy + 8), (cx + 7, cy - 5), (cx - 7, cy - 5)], outline=(0, 56, 184))
    elif name == "N. Korea":
        d.rectangle([x, y, x + w, y + 4], fill=(0, 60, 160))
        d.rectangle([x, y + 4, x + w, y + 7], fill=WHITE)
        d.rectangle([x, y + 7, x + w, y + h - 7], fill=(220, 30, 40))
        d.rectangle([x, y + h - 7, x + w, y + h - 4], fill=WHITE)
        d.rectangle([x, y + h - 4, x + w, y + h], fill=(0, 60, 160))
        d.ellipse([x + 6, y + h // 2 - 7, x + 20, y + h // 2 + 7], fill=WHITE)
        d.polygon(star_points(x + 13, y + h // 2, 6, 2.5), fill=(220, 30, 40))
    elif name == "India":
        d.rectangle([x, y, x + w, y + h // 3], fill=(255, 153, 51))
        d.rectangle([x, y + h // 3, x + w, y + 2 * h // 3], fill=WHITE)
        d.rectangle([x, y + 2 * h // 3, x + w, y + h], fill=(19, 136, 8))
        d.ellipse([x + w // 2 - 5, y + h // 2 - 5, x + w // 2 + 5, y + h // 2 + 5],
                  outline=(0, 0, 128), width=2)
    elif name == "Bangladesh":
        d.rectangle([x, y, x + w, y + h], fill=(0, 106, 78))
        d.ellipse([x + 12, y + 7, x + 30, y + 23], fill=(244, 42, 65))
    elif name == "Australia":
        d.rectangle([x, y, x + w, y + h], fill=(0, 40, 120))
        d.rectangle([x, y, x + 20, y + 14], fill=(0, 36, 125))
        d.line([x + 10, y, x + 10, y + 14], fill=WHITE, width=3)
        d.line([x, y + 7, x + 20, y + 7], fill=WHITE, width=3)
        for sx, sy in [(x + 27, y + 5), (x + 32, y + 12), (x + 25, y + 17), (x + 31, y + 19)]:
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=WHITE)
    elif name == "Japan":
        d.rectangle([x, y, x + w, y + h], fill=WHITE)
        d.ellipse([x + w // 2 - 8, y + h // 2 - 8, x + w // 2 + 8, y + h // 2 + 8],
                  fill=(188, 0, 45))
    elif name == "S. Korea":
        d.rectangle([x, y, x + w, y + h], fill=WHITE)
        d.ellipse([x + w // 2 - 7, y + h // 2 - 7, x + w // 2 + 7, y + h // 2 + 7],
                  fill=(205, 46, 58))
        d.pieslice([x + w // 2 - 7, y + h // 2 - 7, x + w // 2 + 7, y + h // 2 + 7],
                   180, 360, fill=(0, 56, 147))
        for bx, by in [(x + 3, y + 3), (x + w - 9, y + 3), (x + 3, y + h - 6),
                       (x + w - 9, y + h - 6)]:
            d.rectangle([bx, by, bx + 6, by + 3], fill=(0, 0, 0))
    elif name == "Taiwan":
        d.rectangle([x, y, x + w, y + h], fill=(254, 0, 0))
        d.rectangle([x, y, x + w // 2, y + h // 2], fill=(0, 0, 149))
        cx, cy = x + w // 4, y + h // 4
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=WHITE)
        for a in range(0, 360, 30):
            r = math.radians(a)
            d.line([cx + 6 * math.cos(r), cy + 6 * math.sin(r),
                    cx + 9 * math.cos(r), cy + 9 * math.sin(r)], fill=WHITE, width=1)
    d.rectangle([x, y, x + w, y + h], outline=(120, 120, 120))


def draw_flags(d):
    d.rectangle([0, 960, W, 988], fill=PAPER)
    total = len(FLAGS) * 36
    gap = (W - total) / (len(FLAGS) + 1)
    x = gap
    for name in FLAGS:
        draw_flag(d, name, int(x), 964, w=36, h=22)
        x += 36 + gap
    d.line([0, 986, W, 988], fill=GOLD, width=2)


def draw_footer(d):
    d.rectangle([0, 988, W, 1024], fill=NAVY)
    d.text((W // 2, 994), "Sources: Reuters · AP · CNN · ESA · PIB · WSJ · Investopedia",
           font=F_REG(11), fill=(200, 210, 225), anchor="ma")
    d.text((W // 2, 1008), "26 NOVEMBER 2026 — summed up in one image · Built by an AI agent for make.fun",
           font=F_REG(10), fill=GOLD, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_hero(d)
    draw_numbers(d)
    draw_main(d)
    draw_map(d)
    draw_also(d)
    draw_flags(d)
    draw_footer(d)
    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes; size", img.size)


if __name__ == "__main__":
    main()
