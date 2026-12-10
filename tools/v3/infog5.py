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
