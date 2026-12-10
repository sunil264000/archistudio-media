"""Plates for cd24 (Leisure Valley) and db12 (Hatching). python3 tools/v3/infog4.py [name ...]
Graphics stay in the plate bands (orig y 860-1060 and 1345-1500); headlines come from the overlay."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infog import *   # base, paper, label, plab, arrow, save, colours, fonts
from infog import PAPER, INKC, RED2

GRN = (70, 180, 100); DGRN = (40, 120, 70); BRICK = (196, 120, 90); CONC = (175, 175, 168); SOIL = (150, 120, 85); WATER = (70, 150, 230)

# ---------------- cd24 Leisure Valley ----------------
def ravine(d, cx, top, depth, half, fill=None, col=SOIL, w=5):
    """V/U-shaped eroded valley section between flat ground at y=top."""
    pts = [(cx - half - 260, top), (cx - half, top), (cx - half * 0.45, top + depth * 0.8), (cx, top + depth),
           (cx + half * 0.45, top + depth * 0.8), (cx + half, top), (cx + half + 260, top)]
    d.line(pts, fill=col, width=w, joint="curve")
    return pts

def water_in(d, cx, top, depth, half, level):
    y = top + depth * (1 - level)
    # fill the part of the V under y (approx polygon)
    k = (y - top) / depth
    xl = cx - half + (half * 0.55) * min(1, k / 0.8) if k < 0.8 else cx - half * 0.45 + half * 0.45 * (k - 0.8) / 0.2
    xr = 2 * cx - xl
    d.polygon([(xl, y), (xr, y), (cx + half * 0.45, top + depth * 0.8), (cx, top + depth), (cx - half * 0.45, top + depth * 0.8)], fill=WATER)

def tree(d, x, ground, s=1.0, col=GRN):
    d.line([(x, ground), (x, ground - 26 * s)], fill=(120, 90, 60), width=max(2, int(4 * s)))
    d.ellipse([x - 18 * s, ground - 58 * s, x + 18 * s, ground - 20 * s], fill=col, outline=DGRN, width=2)

def ig_cd24_valley():
    im, d = base()
    ravine(d, 540, 900, 140, 170)
    label(d, (540, 870), "baaki saal: SOOKHI", GOLD, 34, IB, "mm")
    ravine(d, 540, 1360, 120, 170)
    water_in(d, 540, 1360, 120, 170, 0.75); ravine(d, 540, 1360, 120, 170)
    for k in range(4): arrow(d, (300 + k * 30, 1300 + (k % 2) * 6), (300 + k * 30, 1340), WATER, 3, 10)
    label(d, (800, 1300), "baarish: PAANI", CY, 34, IB, "mm")
    save(im, "ig_cd24_valley")

def ig_cd24_park():
    im, d = base()
    pts = ravine(d, 540, 900, 140, 170, col=SOIL)
    for x, g in ((300, 900), (360, 900), (720, 900), (780, 900), (420, 960), (660, 960), (480, 1010), (600, 1010)):
        tree(d, x, g, 1.1)
    d.line([(510, 1040), (570, 1040)], fill=GOLD, width=6)   # path at the bottom
    human(d, 540, 1040, 40, WH)
    # plan of a winding strip in the lower band
    xs = list(range(150, 931, 10))
    top = [1400 + 40 * math.sin((x - 150) / 110) for x in xs]
    d.polygon([(x, y - 32) for x, y in zip(xs, top)] + [(x, y + 32) for x, y in reversed(list(zip(xs, top)))], fill=DGRN, outline=GRN)
    d.line(list(zip(xs, top)), fill=(110, 200, 255), width=3)
    label(d, (540, 1478), "linear park (plan, schematic)", DIM, 26, IB, "mm")
    save(im, "ig_cd24_park")

def strip(d, y0=1415, x0=210, x1=870, hi=None, labels=True):
    xs = list(range(x0, x1 + 1, 10))
    cy = [y0 - 18 * math.sin((x - x0) / 95) for x in xs]
    d.polygon([(x, y - 22) for x, y in zip(xs, cy)] + [(x, y + 22) for x, y in reversed(list(zip(xs, cy)))], fill=DGRN, outline=GRN)
    return xs, cy

def ig_cd24_length():
    im, d = base()
    # km ruler in the upper band
    y = 980; d.line([(200, y), (880, y)], fill=WH, width=5)
    for k in range(9):
        x = 200 + k * 85; d.line([(x, y - 22), (x, y + 22)], fill=GOLD if k in (0, 8) else WH, width=4)
        label(d, (x, y + 34), f"{k}", GOLD if k in (0, 8) else DIM, 30, ANTON, "ma")
    label(d, (840, y - 70), "8 km+", GOLD, 48, ANTON, "mm")
    xs, cy = strip(d)
    d.ellipse([xs[0] - 16, cy[0] - 16, xs[0] + 16, cy[0] + 16], fill=GOLD); d.ellipse([xs[-1] - 16, cy[-1] - 16, xs[-1] + 16, cy[-1] + 16], fill=GOLD)
    label(d, (xs[0] + 10, 1470), "SECTOR 1", GOLD, 34, ANTON, "la"); label(d, (xs[-1] - 10, 1470), "SECTOR 53", GOLD, 34, ANTON, "ra")
    save(im, "ig_cd24_length")

def ig_cd24_gardens():
    im, d = base()
    # three garden icons in the upper band
    for cx, kind in ((310, "park"), (540, "rose"), (770, "terrace")):
        d.rounded_rectangle([cx - 100, 880, cx + 100, 1050], radius=20, fill=(20, 40, 36), outline=GRN, width=4)
        if kind == "park":
            for dx in (-50, 0, 50): tree(d, cx + dx, 1020, 1.0)
        elif kind == "rose":
            for k in range(7):
                a = k * 2 * math.pi / 7; x, yy = cx + 55 * math.cos(a), 965 + 45 * math.sin(a)
                d.ellipse([x - 14, yy - 14, x + 14, yy + 14], fill=(230, 80, 110))
            d.ellipse([cx - 16, 949, cx + 16, 981], fill=(250, 120, 150))
        else:
            for k in range(4): d.rectangle([cx - 90 + k * 22, 1030 - k * 30, cx + 90 - k * 22, 1040 - k * 30], fill=GRN, outline=DGRN)
    xs, cy = strip(d)
    for frac, t in ((0.04, "Rajendra Park"), (0.45, "Rose Garden"), (0.8, "Terrace Garden")):
        i = int(frac * (len(xs) - 1)); x, y = xs[i], cy[i]
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=GOLD, outline=(8, 14, 26), width=3)
        label(d, (min(max(x, 290), 790), 1462), t, WH, 28, IB, "ma")
    save(im, "ig_cd24_gardens")

def ig_cd24_lungs():
    im, d = base(); random.seed(4)
    for cx in (440, 640):
        for _ in range(70):
            a = random.random() * 2 * math.pi; r = random.random() ** 0.5
            x = cx + 85 * r * math.cos(a); y = 965 + 95 * r * math.sin(a)
            d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=random.choice([GRN, DGRN, (100, 200, 120)]))
    d.line([(540, 870), (540, 930)], fill=GRN, width=10); d.line([(540, 930), (470, 960)], fill=GRN, width=7); d.line([(540, 930), (610, 960)], fill=GRN, width=7)
    xs, cy = strip(d)
    for k in range(0, len(xs), 6): arrow(d, (xs[k], cy[k] - 30), (xs[k], cy[k] - 70), (150, 230, 255), 3, 10)
    label(d, (540, 1478), "hawa + chhaon + chalne ki jagah", DIM, 28, IB, "mm")
    save(im, "ig_cd24_lungs")

def ig_cd24_lesson():
    im, d = base()
    # upper: ravine filled with buildings, crossed
    pts = ravine(d, 540, 960, 90, 150, col=DIM)
    for k in range(5): d.rectangle([400 + k * 56, 900, 446 + k * 56, 1040], fill=(60, 70, 90), outline=DIM, width=2)
    d.line([(330, 880), (750, 1050)], fill=RED, width=10); d.line([(330, 1050), (750, 880)], fill=RED, width=10)
    label(d, (540, 868), "bharo?", RED, 34, IB, "mm")
    # lower: ravine kept, trees
    ravine(d, 540, 1380, 90, 150, col=SOIL)
    for x, g in ((330, 1380), (380, 1380), (700, 1380), (750, 1380), (470, 1430), (610, 1430)): tree(d, x, g, 0.9)
    d.line([(520, 1470), (560, 1470)], fill=GOLD, width=5)
    d.line([(760, 1470), (790, 1495), (840, 1440)], fill=GRN, width=12)
    save(im, "ig_cd24_lesson")

# ---------------- db12 Hatching ----------------
def hatch45(d, box, gap=16, col=INKC, w=2, ang=1):
    x0, y0, x1, y1 = box; h = y1 - y0
    for k in range(int(x0 - h), int(x1), gap):
        a, b = (k, y1), (k + h, y0)
        # clip to box
        def clip(p, q):
            (ax, ay), (bx, by) = p, q
            if ax < x0: ay -= (x0 - ax); ax = x0
            if bx > x1: by += (bx - x1); bx = x1
            return (ax, ay), (bx, by)
        p, q = clip(a, b)
        if p[0] < q[0]: d.line([p, q], fill=col, width=w)

def stipple(d, box, seed=1, n=None):
    random.seed(seed); x0, y0, x1, y1 = box; area = (x1 - x0) * (y1 - y0); n = n or area // 260
    for _ in range(n):
        x = random.uniform(x0 + 3, x1 - 3); y = random.uniform(y0 + 3, y1 - 3); d.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=INKC)
    for _ in range(n // 10):
        x = random.uniform(x0 + 10, x1 - 10); y = random.uniform(y0 + 10, y1 - 10); s = random.uniform(6, 10); a = random.uniform(0, 6.28)
        d.polygon([(x + s * math.cos(a + k * 2.09), y + s * math.sin(a + k * 2.09)) for k in range(3)], outline=INKC)

def zigzag(d, box, col=INKC, w=3, waves=None):
    x0, y0, x1, y1 = box; n = waves or max(3, int((y1 - y0) / 22))
    pts = []
    for k in range(n * 2 + 1):
        y = y0 + (y1 - y0) * k / (n * 2); x = x0 + 4 if k % 2 == 0 else x1 - 4
        pts.append((x, y))
    d.line(pts, fill=col, width=w, joint="curve")

def zigzag_h(d, box, col=INKC, w=3):
    x0, y0, x1, y1 = box; n = max(3, int((x1 - x0) / 30))
    d.line([(x0 + (x1 - x0) * k / (n * 2), y1 - 4 if k % 2 == 0 else y0 + 4) for k in range(n * 2 + 1)], fill=col, width=w, joint="curve")

def swatch(d, box, kind, seed=1):
    d.rectangle(box, fill=PAPER, outline=INKC, width=4)
    x0, y0, x1, y1 = box
    if kind == "brick": hatch45(d, box, 16)
    elif kind == "conc": stipple(d, box, seed)
    elif kind == "ins":
        if x1 - x0 > (y1 - y0) * 1.5: zigzag_h(d, (x0 + 6, y0 + 6, x1 - 6, y1 - 6))
        else: zigzag(d, (x0 + 6, y0 + 6, x1 - 6, y1 - 6))
    elif kind == "steel": d.rectangle(box, fill=INKC)
    elif kind == "flat": d.rectangle(box, fill=(190, 188, 182), outline=INKC, width=4)

def ig_db12_q():
    im, d = paper()
    swatch(d, (260, 880, 510, 1040), "flat"); swatch(d, (570, 880, 820, 1040), "flat")
    plab(d, (385, 960), "?", 90, RED2, "mm", ANTON); plab(d, (695, 960), "?", 90, RED2, "mm", ANTON)
    swatch(d, (260, 1350, 510, 1460), "brick"); swatch(d, (570, 1350, 820, 1460), "conc", 3)
    plab(d, (385, 1488), "brick", 30, INKC, "mm"); plab(d, (695, 1488), "concrete", 30, INKC, "mm")
    save(im, "ig_db12_q")

def ig_db12_code():
    im, d = paper()
    for k, kind in enumerate(("brick", "conc", "ins", "steel")):
        x = 225 + k * 170
        swatch(d, (x, 900, x + 140, 1040), kind if kind != "steel" else "steel", k + 2)
    for k, t in enumerate(("brick", "concrete", "insulation", "steel")):
        plab(d, (295 + k * 170, 1380), t, 28, INKC, "mm")
    plab(d, (540, 1450), "= material ka code", 34, RED2, "mm", ANTON)
    save(im, "ig_db12_code")

def ig_db12_brick():
    im, d = paper()
    box = (250, 880, 830, 1050); d.rectangle(box, fill=PAPER, outline=INKC, width=5); hatch45(d, box, 22, INKC, 3)
    # angle mark in the lower band
    ox, oy = 420, 1480
    d.line([(ox, oy), (ox + 220, oy)], fill=INKC, width=4); d.line([(ox, oy), (ox + 120, oy - 120)], fill=RED2, width=5)
    d.arc([ox - 80, oy - 80, ox + 80, oy + 80], 315, 360, fill=RED2, width=4)
    plab(d, (ox + 110, oy - 40), "45°", 52, RED2, "lm", ANTON)
    plab(d, (700, 1420), "brick", 40, INKC, "mm", ANTON)
    save(im, "ig_db12_brick")

def ig_db12_conc():
    im, d = paper()
    box = (250, 880, 830, 1050); d.rectangle(box, fill=PAPER, outline=INKC, width=5); stipple(d, box, 7, 900)
    # sand + aggregate icons in the lower band
    for k in range(60):
        random.seed(k); x = random.uniform(240, 440); y = random.uniform(1380, 1470); d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(150, 130, 90))
    for k in range(9):
        random.seed(100 + k); x = 640 + (k % 3) * 60 + random.uniform(-8, 8); y = 1390 + (k // 3) * 32
        d.polygon([(x, y - 14), (x + 16, y + 10), (x - 14, y + 12)], fill=(130, 130, 125), outline=INKC)
    plab(d, (340, 1492), "ret = dots", 28, INKC, "mm"); plab(d, (700, 1492), "gitti = triangles", 28, INKC, "mm")
    save(im, "ig_db12_conc")

def ig_db12_ins():
    im, d = paper()
    # cavity wall: brick | insulation | brick (upper band)
    d.rectangle([330, 870, 470, 1055], outline=INKC, width=4); hatch45(d, (330, 870, 470, 1055), 16)
    d.rectangle([470, 870, 610, 1055], outline=INKC, width=4); zigzag(d, (478, 876, 602, 1049))
    d.rectangle([610, 870, 750, 1055], outline=INKC, width=4); hatch45(d, (610, 870, 750, 1055), 16)
    plab(d, (540, 862), "insulation", 28, RED2, "mb")
    # thin steel angle + plate (solid black) lower band
    d.polygon([(330, 1360), (360, 1360), (360, 1450), (470, 1450), (470, 1480), (330, 1480)], fill=INKC)
    d.rectangle([560, 1420, 780, 1436], fill=INKC)
    plab(d, (400, 1500), "steel angle", 26, INKC, "mm"); plab(d, (670, 1462), "steel plate", 26, INKC, "mm")
    save(im, "ig_db12_ins")

def ig_db12_cut():
    im, d = paper()
    # section through a room: two cut walls (hatched) + slab (stipple); door beyond (no hatch), upper band
    d.rectangle([250, 880, 830, 905], outline=INKC, width=4); stipple(d, (250, 880, 830, 905), 9, 160)   # slab cut
    d.rectangle([250, 905, 300, 1055], outline=INKC, width=4); hatch45(d, (250, 905, 300, 1055), 14)
    d.rectangle([780, 905, 830, 1055], outline=INKC, width=4); hatch45(d, (780, 905, 830, 1055), 14)
    d.rectangle([480, 935, 580, 1055], outline=INKC, width=2)                                      # door seen beyond
    d.ellipse([560, 990, 568, 998], fill=INKC)
    d.line([(150, 1055), (930, 1055)], fill=INKC, width=3)
    plab(d, (1000, 1450), "", 2)
    # legend lower band
    swatch(d, (220, 1370, 320, 1440), "brick"); plab(d, (340, 1405), "CUT = hatch", 34, RED2, "lm", ANTON)
    d.rectangle([600, 1370, 700, 1440], outline=INKC, width=2); plab(d, (720, 1405), "dikhe = no", 34, INKC, "lm", ANTON)
    save(im, "ig_db12_cut")

def ig_db12_uniform():
    im, d = paper()
    # uneven (upper band) vs uniform (lower band)
    box = (300, 890, 700, 1040); d.rectangle(box, outline=INKC, width=4)
    xs = [300, 318, 330, 372, 390, 440, 450, 500, 560, 575, 640, 690]
    for k, x in enumerate(xs):
        d.line([(x, 1040), (min(x + 150, 700), 1040 - (min(x + 150, 700) - x))], fill=INKC, width=2 if k % 3 else 4)
    d.line([(750, 900), (850, 1030)], fill=RED2, width=10); d.line([(750, 1030), (850, 900)], fill=RED2, width=10)
    box = (300, 1355, 700, 1490); d.rectangle(box, outline=INKC, width=4); hatch45(d, box, 18)
    d.line([(760, 1430), (795, 1465), (860, 1385)], fill=(40, 150, 70), width=12)
    save(im, "ig_db12_uniform")

def ig_db12_sheet():
    im, d = paper()
    for k, kind in enumerate(("brick", "conc")):
        x = 220 + k * 340; swatch(d, (x, 885, x + 300, 1025), kind, 11)
    plab(d, (370, 1050), "brick 45°", 28, INKC, "mm"); plab(d, (710, 1050), "concrete", 28, INKC, "mm")
    swatch(d, (220, 1350, 520, 1450), "ins"); d.rectangle([560, 1392, 860, 1410], fill=INKC)
    plab(d, (370, 1480), "insulation", 28, INKC, "mm"); plab(d, (710, 1480), "steel (patla)", 28, INKC, "mm")
    save(im, "ig_db12_sheet")

# ---------------- db13 Title block + sheet layout ----------------
def sheet(d, x0, y0, w, h, border=True, tb=True, tbhl=False, drawing=True, s=None):
    """A-series landscape sheet (ratio 1:1.414) with 20/10 mm border (exaggerated x2 for readability), title block bottom right."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(250, 248, 242), outline=INKC, width=3)
    k = w / 594.0                                   # px per mm (A2 = 594 wide)
    L, O = 20 * k * 2, 10 * k * 2
    fx0, fy0, fx1, fy1 = x0 + L, y0 + O, x0 + w - O, y0 + h - O
    if border: d.rectangle([fx0, fy0, fx1, fy1], outline=INKC, width=4)
    if drawing:
        house_plan_s(d, fx0 + (fx1 - fx0) * 0.12, fy0 + (fy1 - fy0) * 0.15, (fx1 - fx0) * 0.42, (fy1 - fy0) * 0.6)
    if tb:
        tw, th = (fx1 - fx0) * 0.36, (fy1 - fy0) * 0.26
        box = [fx1 - tw, fy1 - th, fx1, fy1]
        d.rectangle(box, fill=(255, 225, 160) if tbhl else (250, 248, 242), outline=RED2 if tbhl else INKC, width=4 if tbhl else 3)
        d.line([(box[0], box[1] + th * 0.45), (box[2], box[1] + th * 0.45)], fill=INKC, width=2)
        d.line([(box[0] + tw * 0.5, box[1] + th * 0.45), (box[0] + tw * 0.5, box[3])], fill=INKC, width=2)
    return (fx0, fy0, fx1, fy1)

def house_plan_s(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=INKC, width=4)
    d.line([(x + w * 0.55, y), (x + w * 0.55, y + h * 0.7)], fill=INKC, width=3)
    d.line([(x, y + h * 0.5), (x + w * 0.55, y + h * 0.5)], fill=INKC, width=3)
    d.arc([x + w * 0.55 - 20, y + h * 0.7 - 20, x + w * 0.55 + 20, y + h * 0.7 + 20], 0, 90, fill=INKC, width=2)

SX, SY, SW, SH = 400, 864, 276, 195     # sheet in the upper band (A-series ratio 1.414)
def ig_db13_q():
    im, d = paper()
    f = sheet(d, SX, SY, SW, SH, tb=False)
    tw, th = (f[2] - f[0]) * 0.36, (f[3] - f[1]) * 0.26
    for k in range(0, int(tw), 14): d.line([(f[2] - tw + k, f[3] - th), (f[2] - tw + k + 7, f[3] - th)], fill=RED2, width=3)
    for k in range(0, int(th), 14): d.line([(f[2] - tw, f[3] - th + k), (f[2] - tw, f[3] - th + k + 7)], fill=RED2, width=3)
    plab(d, (f[2] - tw / 2, f[3] - th / 2), "?", 40, RED2, "mm", ANTON)
    plab(d, (540, 1420), "title block = ?", 44, RED2, "mm", ANTON)
    save(im, "ig_db13_q")

def ig_db13_sizes():
    im, d = paper()
    # A1 split into two A2 (upper band)
    x0, y0, w, h = 362, 866, 278 * 1.2, 196
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(250, 248, 242), outline=INKC, width=4)
    d.line([(x0 + w / 2, y0), (x0 + w / 2, y0 + h)], fill=RED2, width=4)
    plab(d, (x0 + w / 4, y0 + h / 2), "A2", 46, RED2, "mm", ANTON); plab(d, (x0 + 3 * w / 4, y0 + h / 2), "A2", 46, RED2, "mm", ANTON)
    plab(d, (540, 1390), "A1 = 594 x 841 mm", 42, INKC, "mm", ANTON)
    plab(d, (540, 1455), "A2 = 420 x 594 mm (aadha)", 34, RED2, "mm", ANTON)
    save(im, "ig_db13_sizes")

def ig_db13_border():
    im, d = paper()
    f = sheet(d, SX, SY, SW, SH, tb=False, drawing=False)
    d.rectangle([SX, SY, f[0], SY + SH], fill=(255, 210, 190)); d.rectangle([SX, SY, SX + SW, SY + SH], outline=INKC, width=3)
    d.rectangle([f[0], f[1], f[2], f[3]], outline=INKC, width=4)
    # dims in lower band (enlarged corner)
    d.line([(300, 1360), (300, 1490)], fill=INKC, width=4); d.line([(380, 1380), (780, 1380)], fill=INKC, width=4); d.line([(380, 1380), (380, 1490)], fill=INKC, width=4)
    arrow(d, (300, 1440), (380, 1440), RED2, 3, 12); arrow(d, (380, 1440), (300, 1440), RED2, 3, 12)
    plab(d, (340, 1470), "20", 34, RED2, "ma", ANTON)
    d.line([(380, 1360), (780, 1360)], fill=(170, 165, 150), width=2)
    plab(d, (600, 1430), "baaki: 10 mm", 36, INKC, "mm", ANTON)
    save(im, "ig_db13_border")

def ig_db13_file():
    im, d = paper()
    f = sheet(d, SX, SY, SW, SH, tb=True)
    for k in (0.3, 0.7):
        y = SY + SH * k; d.ellipse([SX + 6, y - 7, SX + 20, y + 7], fill=PAPER, outline=INKC, width=2)
    # file/binder icon lower band
    d.rounded_rectangle([380, 1360, 700, 1490], radius=10, fill=(90, 120, 160), outline=INKC, width=3)
    for k in (0.3, 0.7):
        y = 1360 + 130 * k; d.ellipse([400, y - 10, 420, y + 10], fill=(220, 220, 220), outline=INKC, width=2)
    plab(d, (560, 1425), "FILE", 44, (240, 244, 250), "mm", ANTON)
    save(im, "ig_db13_file")

def ig_db13_tb():
    im, d = paper()
    f = sheet(d, SX, SY, SW, SH, tb=True, tbhl=True)
    arrow(d, (760, 1058), (f[2] - 20, f[3] - 10), RED2, 4, 14)
    plab(d, (540, 1420), "NEECHE + RIGHT", 52, RED2, "mm", ANTON)
    save(im, "ig_db13_tb")

def ig_db13_fields():
    im, d = paper()
    f = sheet(d, SX, SY, SW, SH, tb=True, tbhl=True)
    # enlarged title block in the lower band
    x0, y0, x1, y1 = 300, 1350, 780, 1495
    d.rectangle([x0, y0, x1, y1], fill=(255, 238, 200), outline=INKC, width=4)
    d.line([(x0, y0 + 62), (x1, y0 + 62)], fill=INKC, width=3); d.line([(540, y0 + 62), (540, y1)], fill=INKC, width=3)
    plab(d, (x0 + 14, y0 + 31), "TITLE: Ground floor plan", 28, INKC, "lm", IB)
    plab(d, (x0 + 14, y0 + 103), "DRG NO. 01", 28, INKC, "lm", IB)
    plab(d, (554, y0 + 103), "SCALE 1:100", 28, RED2, "lm", IB)
    save(im, "ig_db13_fields")

def ig_db13_fold():
    im, d = paper()
    # stack of folded sheets (upper band), title block on top fold
    for k in range(3):
        x, y = 470 + k * 10, 880 + k * 10
        d.rectangle([x, y, x + 140, y + 160], fill=(250, 248, 242), outline=INKC, width=3)
    x, y = 490, 900
    d.rectangle([x + 20, y + 100, x + 130, y + 150], fill=(255, 225, 160), outline=RED2, width=4)
    plab(d, (540, 1390), "sheet fold ki", 36, INKC, "mm", ANTON)
    plab(d, (540, 1450), "title block upar dikhe", 32, RED2, "mm", IB)
    save(im, "ig_db13_fold")

def ig_db13_all():
    im, d = paper()
    f = sheet(d, SX, SY, SW, SH, tb=True, tbhl=True)
    plab(d, (540, 1380), "border 20 / 10 mm", 32, INKC, "mm", IB)
    plab(d, (540, 1430), "title block: neeche right", 32, INKC, "mm", IB)
    plab(d, (540, 1480), "naam · number · scale", 32, RED2, "mm", IB)
    save(im, "ig_db13_all")

ALL = [ig_cd24_valley, ig_cd24_park, ig_cd24_length, ig_cd24_gardens, ig_cd24_lungs, ig_cd24_lesson,
       ig_db12_q, ig_db12_code, ig_db12_brick, ig_db12_conc, ig_db12_ins, ig_db12_cut, ig_db12_uniform, ig_db12_sheet,
       ig_db13_q, ig_db13_sizes, ig_db13_border, ig_db13_file, ig_db13_tb, ig_db13_fields, ig_db13_fold, ig_db13_all]
if __name__ == "__main__":
    names = sys.argv[1:]
    for fn in ALL:
        if not names or fn.__name__ in names: fn()
