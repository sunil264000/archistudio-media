"""Plates for cd25 (Sector 17 plaza). python3 tools/v3/infog5.py [name ...]
Graphics stay in the plate bands (orig y 860-1060 and 1345-1500); headlines come from the overlay."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infog import *   # base, label, arrow, human, save, colours, fonts

GRN = (70, 180, 100); DGRN = (40, 120, 70); CONC = (175, 175, 168); SHOP = (255, 214, 120); BLDG = (58, 68, 88); WATER = (70, 150, 230)

def tree(d, x, ground, s=1.0, col=GRN):
    d.line([(x, ground), (x, ground - 26 * s)], fill=(120, 90, 60), width=max(2, int(4 * s)))
    d.ellipse([x - 18 * s, ground - 58 * s, x + 18 * s, ground - 20 * s], fill=col, outline=DGRN, width=2)

def car(d, x, y, col=RED, s=1.0):
    d.rounded_rectangle([x - 26 * s, y - 12 * s, x + 26 * s, y + 12 * s], radius=6, fill=col)
    d.rounded_rectangle([x - 14 * s, y - 22 * s, x + 12 * s, y - 10 * s], radius=4, fill=col)
    for dx in (-15, 15): d.ellipse([x + dx * s - 6 * s, y + 6 * s, x + dx * s + 6 * s, y + 18 * s], fill=(20, 20, 24))

def dot_person(d, x, y, col=WH, r=7):
    d.ellipse([x - r, y - r - 12, x + r, y + r - 12], fill=col); d.line([(x, y - 4), (x, y + 14)], fill=col, width=4)

def grid_city(d, y0=880, hi=(2, 1)):
    """Small schematic sector grid (upper band), sector 17 highlighted in the middle row."""
    cw, ch, gap = 92, 54, 10; cols, rows = 7, 3
    x0 = 540 - (cols * cw + (cols - 1) * gap) // 2
    for r in range(rows):
        for c in range(cols):
            x = x0 + c * (cw + gap); y = y0 + r * (ch + gap)
            on = (c, r) == (3, 1)
            d.rectangle([x, y, x + cw, y + ch], fill=(255, 196, 54, 255) if on else (30, 44, 62), outline=GOLD if on else DIM, width=3 if on else 1)
    x = x0 + 3 * (cw + gap); y = y0 + 1 * (ch + gap)
    label(d, (x + cw // 2, y + ch // 2), "17", (8, 14, 26), 30, IB, "mm")

def plaza_plan(d, y0=1350, y1=1495, people=True, fountain=True, trees=True):
    """Plan of the plaza: building blocks with arcades on 3 sides, open square in the middle."""
    x0, x1 = 170, 910
    d.rectangle([x0, y0, x1, y1], fill=(36, 42, 50), outline=DIM, width=2)
    # blocks top + bottom + left
    for bx in range(x0 + 10, x1 - 90, 120):
        d.rectangle([bx, y0 + 6, bx + 104, y0 + 34], fill=BLDG, outline=SHOP, width=2)
        d.rectangle([bx, y1 - 34, bx + 104, y1 - 6], fill=BLDG, outline=SHOP, width=2)
    d.line([(x0 + 10, y0 + 40), (x1 - 100, y0 + 40)], fill=SHOP, width=3)      # arcade edge
    d.line([(x0 + 10, y1 - 40), (x1 - 100, y1 - 40)], fill=SHOP, width=3)
    if trees:
        for tx, ty in ((300, 1405), (330, 1440), (700, 1405), (730, 1440), (760, 1415)):
            d.ellipse([tx - 16, ty - 16, tx + 16, ty + 16], fill=GRN, outline=DGRN, width=2)
    if fountain:
        d.ellipse([500, 1395, 580, 1455], fill=WATER, outline=CY, width=3)
    if people:
        random.seed(3)
        for _ in range(14):
            x = random.uniform(380, 660); y = random.uniform(1375, 1470)
            if 495 < x < 585 and 1390 < y < 1460: continue
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=WH)

def ig_cd25_piazza():
    im, d = base()
    grid_city(d)
    plaza_plan(d)
    save(im, "ig_cd25_piazza")

def ig_cd25_cars():
    im, d = base()
    # upper band: car stopped at a line, crossed entry
    d.line([(540, 870), (540, 1060)], fill=GOLD, width=6)
    for k, y in enumerate((910, 980, 1040)):
        car(d, 330 + (k % 2) * 40, y, RED)
        arrow(d, (390 + (k % 2) * 40, y), (500, y), RED, 4, 14)
    for x in (620, 690, 760, 830):
        dot_person(d, x, 960 + (x % 3) * 20)
    d.line([(470, 890), (520, 940)], fill=RED, width=8); d.line([(470, 940), (520, 890)], fill=RED, width=8)
    # lower band: plan with parking strips at edges
    plaza_plan(d, fountain=False, trees=False)
    for y in (1360, 1470):
        for x in range(800, 900, 26): d.rectangle([x, y - 8, x + 18, y + 8], fill=RED)
    label(d, (850, 1418), "P", GOLD, 44, ANTON, "mm")
    save(im, "ig_cd25_cars")

def ig_cd25_blocks():
    im, d = base()
    # elevation of a block: ground shops (warm), upper floors offices (cool windows)
    x0, x1, gy = 180, 900, 1058
    d.rectangle([x0, 875, x1, gy], fill=BLDG, outline=WH, width=3)
    fl = (gy - 875) / 4
    for f in range(4):
        y = gy - (f + 1) * fl
        d.line([(x0, y), (x1, y)], fill=DIM, width=2)
        for x in range(x0 + 20, x1 - 50, 60):
            if f == 0: d.rectangle([x, y + 8, x + 44, gy - 4], fill=SHOP)
            else: d.rectangle([x + 6, y + 10, x + 38, y + fl - 10], fill=(120, 170, 220))
    label(d, (x1 + 6, gy - fl / 2), "", WH, 1)
    # lower band legend chips
    for cx, col, t in ((330, SHOP, "neeche: DUKAAN"), (720, (120, 170, 220), "upar: OFFICE + BANK")):
        d.rounded_rectangle([cx - 185, 1380, cx + 185, 1450], radius=16, fill=(20, 30, 46), outline=col, width=4)
        label(d, (cx, 1415), t, col, 32, IB, "mm")
    save(im, "ig_cd25_blocks")

def ig_cd25_arcade():
    im, d = base()
    # section: building, overhang arcade with columns, sun rays + rain blocked, person under
    gy = 1055
    d.rectangle([600, 880, 900, gy], fill=BLDG, outline=WH, width=3)
    d.rectangle([380, 930, 600, 948], fill=CONC)               # arcade roof slab
    for x in (392, 492): d.rectangle([x, 948, x + 14, gy], fill=CONC)
    d.line([(150, gy), (930, gy)], fill=WH, width=4)
    human(d, 540, gy, 70, GOLD)
    d.rectangle([606, 975, 650, gy - 2], fill=SHOP)              # shop front
    for k in range(4): arrow(d, (210 + k * 40, 870), (330 + k * 40, 922), GOLD, 4, 14)   # sun rays hitting the slab
    d.ellipse([150, 860, 200, 910], fill=GOLD)
    label(d, (448, 985), "chhaya", CY, 26, IB, "mm")
    # lower band: rain + section repeated small
    for x in range(200, 600, 30):
        for y in (1360, 1400): d.line([(x, y), (x - 8, y + 22)], fill=CY, width=3)
    d.rectangle([600, 1350, 880, 1495], fill=BLDG, outline=WH, width=2)
    d.rectangle([380, 1420, 600, 1434], fill=CONC); d.rectangle([392, 1434, 404, 1495], fill=CONC)
    human(d, 520, 1495, 50, GOLD)
    save(im, "ig_cd25_arcade")

def ig_cd25_fountain():
    im, d = base()
    # upper band: tree clumps + fountain jets
    for x, g in ((230, 1050), (280, 1030), (330, 1050), (750, 1050), (800, 1030), (850, 1050)): tree(d, x, g, 1.1)
    d.ellipse([440, 1010, 640, 1058], fill=WATER, outline=CY, width=4)
    for k, h in enumerate((70, 120, 150, 120, 70)):
        x = 470 + k * 35
        d.line([(x, 1030), (x, 1030 - h)], fill=CY, width=5)
        d.ellipse([x - 7, 1030 - h - 10, x + 7, 1030 - h + 4], fill=(170, 225, 255))
    # lower band: plan with people around
    plaza_plan(d)
    save(im, "ig_cd25_fountain")

def ig_cd25_lesson():
    im, d = base()
    # upper: road full of cars, crossed
    d.rectangle([180, 900, 900, 1040], fill=(40, 44, 52), outline=DIM, width=2)
    for x in range(230, 880, 90): car(d, x, 950, (200, 80, 70), 0.9); car(d, x + 40, 1005, (170, 90, 80), 0.9)
    d.line([(200, 880), (880, 1058)], fill=RED, width=10); d.line([(200, 1058), (880, 880)], fill=RED, width=10)
    # lower: plaza with people, tick
    plaza_plan(d)
    d.line([(820, 1470), (850, 1495), (905, 1430)], fill=GRN, width=12)
    save(im, "ig_cd25_lesson")

ALL = [ig_cd25_piazza, ig_cd25_cars, ig_cd25_blocks, ig_cd25_arcade, ig_cd25_fountain, ig_cd25_lesson]
if __name__ == "__main__":
    names = sys.argv[1:]
    for f in ALL:
        if not names or f.__name__ in names: f()

# ---------------- db14 Plan se 3D sochna (paper style) ----------------
from infog import PAPER, INKC, RED2, paper, plab
BLU = (40, 110, 200)

def iso(cx, cy, s):
    def P(x, y, z):   # x right, y depth, z up (metres) -> screen
        return (cx + (x - y) * s * 0.866, cy + (x + y) * s * 0.5 - z * s)
    return P

def iso_box(d, P, L=6, Wd=4, Hh=3, col=INKC, w=3, fill=None):
    top = [P(0, 0, Hh), P(L, 0, Hh), P(L, Wd, Hh), P(0, Wd, Hh)]
    fr = [P(0, Wd, 0), P(L, Wd, 0), P(L, Wd, Hh), P(0, Wd, Hh)]
    sd = [P(L, 0, 0), P(L, Wd, 0), P(L, Wd, Hh), P(L, 0, Hh)]
    for poly, f in ((top, (246, 243, 235)), (fr, (232, 226, 212)), (sd, (220, 213, 198))):
        d.polygon(poly, fill=fill or f, outline=col)
        d.line(poly + [poly[0]], fill=col, width=w)
    return top, fr, sd

def mini_plan(d, x0, y0, w, h, t=8):
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=INKC, width=t)
    d.line([(x0 + w * 0.6, y0), (x0 + w * 0.6, y0 + h * 0.4)], fill=INKC, width=t // 2 + 1)
    d.line([(x0 + w * 0.6, y0 + h * 0.65), (x0 + w * 0.6, y0 + h)], fill=INKC, width=t // 2 + 1)
    d.rectangle([x0 + w * 0.2, y0 - t / 2, x0 + w * 0.4, y0 + t / 2], fill=PAPER)
    for k in (-3, 3): d.line([(x0 + w * 0.2, y0 + k), (x0 + w * 0.4, y0 + k)], fill=INKC, width=2)

def mini_section(d, x0, gy, w, h):
    d.line([(x0 - 20, gy), (x0 + w + 20, gy)], fill=INKC, width=5)
    for x in (x0, x0 + w * 0.6, x0 + w): d.rectangle([x - 6, gy - h, x + 6, gy], fill=INKC)
    d.rectangle([x0 - 12, gy - h - 12, x0 + w + 12, gy - h], fill=INKC)

def mini_elev(d, x0, gy, w, h):
    d.line([(x0 - 20, gy), (x0 + w + 20, gy)], fill=INKC, width=5)
    d.rectangle([x0, gy - h, x0 + w, gy], outline=INKC, width=4)
    d.rectangle([x0 + w * 0.15, gy - h * 0.7, x0 + w * 0.4, gy - h * 0.3], outline=INKC, width=3)
    d.rectangle([x0 + w * 0.6, gy - h * 0.75, x0 + w * 0.78, gy], outline=INKC, width=3)

def ig_db14_q():
    im, d = paper()
    mini_plan(d, 330, 880, 420, 170)
    plab(d, (800, 965), "?", 90, RED2, "mm", ANTON)
    plab(d, (540, 1420), "oonchai = ?", 52, RED2, "mm", ANTON)
    save(im, "ig_db14_q")

def ig_db14_cut():
    im, d = paper()
    P = iso(470, 975, 30)
    iso_box(d, P, 6, 4, 3)
    z = 1.2; pl = [P(-0.8, -0.8, z), P(6.8, -0.8, z), P(6.8, 4.8, z), P(-0.8, 4.8, z)]
    d.polygon(pl, outline=RED2); d.line(pl + [pl[0]], fill=RED2, width=4)
    arrow(d, (760, 905), (700, 945), BLU, 4, 14); plab(d, (760, 880), "upar se", 30, BLU, "mm")
    # lower band: floor + cut height dimension
    d.line([(260, 1490), (820, 1490)], fill=INKC, width=5)
    d.line([(260, 1380), (820, 1380)], fill=RED2, width=4)
    arrow(d, (330, 1485), (330, 1386), INKC, 3, 12); arrow(d, (330, 1386), (330, 1485), INKC, 3, 12)
    plab(d, (560, 1435), "lagbhag 4 ft (1.2 m)", 40, INKC, "mm", ANTON)
    save(im, "ig_db14_cut")

def ig_db14_lw():
    im, d = paper()
    x0, y0, w, h = 330, 912, 420, 140
    mini_plan(d, x0, y0, w, h)
    d.line([(x0, y0 - 18), (x0 + w, y0 - 18)], fill=RED2, width=3); plab(d, (x0 + w / 2, y0 - 22), "LAMBAI", 28, RED2, "mb", ANTON)
    d.line([(x0 + w + 22, y0), (x0 + w + 22, y0 + h)], fill=RED2, width=3); plab(d, (x0 + w + 34, y0 + h / 2), "CHAUDAI", 28, RED2, "lm", ANTON)
    plab(d, (420, 1420), "L x W", 56, INKC, "mm", ANTON)
    plab(d, (700, 1420), "H NAHI", 56, RED2, "mm", ANTON)
    save(im, "ig_db14_lw")

def ig_db14_sec():
    im, d = paper()
    P = iso(470, 975, 30)
    iso_box(d, P, 6, 4, 3)
    x = 3.6; pl = [P(x, -0.8, -0.3), P(x, 4.8, -0.3), P(x, 4.8, 3.8), P(x, -0.8, 3.8)]
    d.polygon(pl, outline=RED2); d.line(pl + [pl[0]], fill=RED2, width=4)
    mini_section(d, 330, 1490, 420, 120)
    d.line([(800, 1490), (800, 1370)], fill=RED2, width=3); plab(d, (812, 1430), "H", 40, RED2, "lm", ANTON)
    save(im, "ig_db14_sec")

def ig_db14_elev():
    im, d = paper()
    mini_elev(d, 290, 1055, 350, 160)
    arrow(d, (810, 975), (680, 975), BLU, 5, 18); plab(d, (745, 935), "bahar se", 30, BLU, "mm")
    plab(d, (540, 1420), "FRONT ELEVATION", 48, INKC, "mm", ANTON)
    save(im, "ig_db14_elev")

def ig_db14_join():
    im, d = paper()
    mini_plan(d, 170, 920, 190, 110, 6); plab(d, (265, 1058), "PLAN", 24, INKC, "ma", ANTON)
    plab(d, (395, 975), "+", 50, RED2, "mm", ANTON)
    mini_section(d, 450, 1035, 180, 100); plab(d, (540, 1058), "SECTION", 24, INKC, "ma", ANTON)
    plab(d, (690, 975), "+", 50, RED2, "mm", ANTON)
    mini_elev(d, 740, 1035, 180, 100); plab(d, (830, 1058), "ELEV", 24, INKC, "ma", ANTON)
    P = iso(470, 1395, 16)
    iso_box(d, P, 6, 4, 3, col=RED2)
    plab(d, (760, 1420), "= 3D", 52, RED2, "mm", ANTON)
    save(im, "ig_db14_join")

def ig_db14_rule():
    im, d = paper()
    mini_section(d, 200, 1050, 260, 140)
    mini_elev(d, 620, 1050, 260, 140)
    y = 1050 - 140
    for x in range(170, 910, 26): d.line([(x, y - 6), (x + 14, y - 6)], fill=RED2, width=3)
    plab(d, (540, 1420), "+3.00  =  +3.00", 52, RED2, "mm", ANTON)
    save(im, "ig_db14_rule")

ALL += [ig_db14_q, ig_db14_cut, ig_db14_lw, ig_db14_sec, ig_db14_elev, ig_db14_join, ig_db14_rule]
if __name__ == "__main__" and any(n.startswith("ig_db14") or n == "db14" for n in sys.argv[1:]):
    for f in ALL:
        if f.__name__.startswith("ig_db14"): f()
