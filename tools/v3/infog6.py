"""Plates for cd26 (Neelam theatre) and db15 (bubble diagram). python3 tools/v3/infog6.py cd26|db15
Graphics stay in the plate bands (orig y 860-1060 and 1345-1500); headlines come from the overlay."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infog import *   # base, label, arrow, human, save, colours, fonts, paper, plab, PAPER, INKC, RED2

BRICK = (178, 92, 62); BRICKD = (120, 60, 40); TILE = (70, 120, 200); MET = (200, 205, 215)

# ---------------- cd26 Neelam theatre (blueprint style) ----------------
def waves(d, cx, cy, w, amp, n=4, col=CY, width=5, gap=26):
    for k in range(n):
        pts = [(cx - w / 2 + i, cy + k * gap + amp * math.sin(i / 38.0 + k * 0.6)) for i in range(0, int(w), 6)]
        d.line(pts, fill=col, width=width)

def theatre_side(d, x0, gy, L=520, Hh=150, curve=True, col=WH):
    """Side elevation: brick box, curve on top front (left), no windows."""
    d.line([(x0 - 40, gy), (x0 + L + 40, gy)], fill=DIM, width=4)
    d.rectangle([x0, gy - Hh, x0 + L, gy], fill=BRICK, outline=col, width=4)
    for y in range(int(gy - Hh) + 18, int(gy), 18): d.line([(x0 + 4, y), (x0 + L - 4, y)], fill=BRICKD, width=1)
    if curve:
        pts = [(x0 + i, gy - Hh - 46 * math.sin(math.pi * i / 260)) for i in range(0, 261, 5)]
        d.line(pts, fill=GOLD, width=7)
    return x0, gy - Hh

def ig_cd26_waves():
    im, d = base()
    # upper band: wall with sound-wave metal pieces
    d.rectangle([170, 880, 910, 1050], fill=(34, 48, 70), outline=DIM, width=2)
    waves(d, 540, 905, 700, 16, n=5, col=MET, width=7, gap=30)
    # lower band: speaker -> waves
    d.polygon([(220, 1390), (260, 1390), (300, 1360), (300, 1480), (260, 1450), (220, 1450)], fill=GOLD)
    for r in (50, 90, 130):
        d.arc([300 - r, 1420 - r, 300 + r, 1420 + r], -45, 45, fill=CY, width=6)
    human(d, 760, 1495, 120, WH)
    d.arc([520, 1360, 860, 1500], 200, 340, fill=CY, width=3)
    save(im, "ig_cd26_waves")

def ig_cd26_team():
    im, d = base()
    # upper band: three name cards, middle highlighted
    for k, (x, nm) in enumerate(((305, "LE CORBUSIER"), (540, "ADITYA PRAKASH"), (775, "P. JEANNERET"))):
        on = k == 1
        d.rounded_rectangle([x - 112, 900, x + 112, 1020], radius=14, fill=(255, 196, 54) if on else (30, 44, 62), outline=GOLD if on else DIM, width=3)
        d.text((x, 960), nm, font=F(ANTON, 28 if on else 24), fill=(8, 14, 26) if on else WH, anchor="mm")
    # lower band: drafting table + ruler
    d.line([(300, 1480), (780, 1400)], fill=WH, width=6)
    d.line([(400, 1464), (400, 1500)], fill=WH, width=5); d.line([(700, 1414), (700, 1500)], fill=WH, width=5)
    d.rectangle([420, 1380, 640, 1440], outline=CY, width=3)
    label(d, (540, 1366), "Sector 17 · 1950s", GOLD, 30, IB, "mm")
    save(im, "ig_cd26_team")

def ig_cd26_box():
    im, d = base()
    theatre_side(d, 280, 1040, curve=False)
    for x in (280, 800): d.line([(x, 1040), (x, 890)], fill=GOLD, width=6)
    label(d, (540, 965), "NO WINDOWS", WH, 34, ANTON, "mm")
    # lower band: plan = 2 long brick walls
    d.rectangle([230, 1370, 850, 1395], fill=BRICK, outline=WH, width=2)
    d.rectangle([230, 1465, 850, 1490], fill=BRICK, outline=WH, width=2)
    for x in range(300, 800, 70): d.line([(x, 1405), (x, 1455)], fill=DIM, width=2)
    label(d, (540, 1430), "HALL", CY, 34, ANTON, "mm")
    label(d, (260, 1430), "SCREEN", GOLD, 22, IB, "lm")
    save(im, "ig_cd26_box")

def ig_cd26_curve():
    im, d = base()
    x0, top = theatre_side(d, 280, 1045, Hh=130)
    label(d, (410, 1040), "BAHAR", WH, 26, IB, "mm")
    # lower band: section through hall: sloped seats + curved ceiling continuing outside
    gy = 1495
    d.line([(200, gy), (880, gy)], fill=DIM, width=3)
    for k in range(9):
        x = 300 + k * 60; y = gy - 6 - k * 9
        d.rectangle([x, y - 14, x + 40, y], fill=(60, 80, 110))
    pts = [(180 + i, 1450 - 95 * math.sin(math.pi * (i + 80) / 900)) for i in range(0, 721, 6)]
    d.line(pts, fill=GOLD, width=7)
    d.rectangle([840, 1380, 870, gy], fill=WH)
    label(d, (855, 1366), "SCREEN", WH, 20, IB, "mm")
    for k in range(3): arrow(d, (230, 1440 - k * 20), (420 + k * 60, 1395 - k * 10), CY, 3, 12)
    save(im, "ig_cd26_curve")

def ig_cd26_metal():
    im, d = base()
    # upper band: wall panels with metal waves and tile stripes
    d.rectangle([170, 880, 910, 1055], fill=(30, 44, 62), outline=DIM, width=2)
    for k, y in enumerate(range(890, 1050, 22)): d.line([(180, y), (900, y)], fill=TILE, width=8)
    for x in (300, 540, 780):
        pts = [(x + 70 * math.sin(t / 9.0), 885 + t * 1.0) for t in range(0, 166, 4)]
        d.line(pts, fill=MET, width=12)
    # lower band: close-up wave piece
    waves(d, 540, 1380, 620, 28, n=3, col=MET, width=12, gap=42)
    save(im, "ig_cd26_metal")

def ig_cd26_home():
    im, d = base()
    theatre_side(d, 280, 1045, Hh=130)
    for r in (60, 110, 160):
        d.arc([540 - r, 960 - r, 540 + r, 960 + r], 200, 340, fill=CY, width=4)
    waves(d, 540, 1380, 640, 18, n=4, col=GOLD, width=5, gap=28)
    save(im, "ig_cd26_home")

def ig_cd26_ask():
    im, d = base()
    # upper band: ticket
    d.rounded_rectangle([300, 900, 780, 1030], radius=18, fill=GOLD)
    for y in range(910, 1030, 16): d.ellipse([292, y, 304, y + 8], fill=(10, 18, 34)); d.ellipse([776, y, 788, y + 8], fill=(10, 18, 34))
    d.text((540, 965), "NEELAM · SECTOR 17", font=F(ANTON, 40), fill=(8, 14, 26), anchor="mm")
    # lower band: rows of seats
    for r in range(3):
        for c in range(10):
            x = 250 + c * 60 + (r % 2) * 20; y = 1370 + r * 42
            d.rounded_rectangle([x, y, x + 44, y + 30], radius=6, fill=(60, 80, 110), outline=DIM)
    save(im, "ig_cd26_ask")

# ---------------- db15 Bubble diagram (paper style) ----------------
BLU = (40, 110, 200); GRN2 = (60, 150, 90); WARM = (240, 170, 90); COOL = (120, 160, 220); GREY = (170, 170, 165)
# room: name -> (x, y, r, zone) ; zones: pub, pri, ser
ROOMS = {"LIVING": (330, 960, 82, "pub"), "DINING": (520, 975, 58, "pub"), "KITCHEN": (660, 925, 48, "ser"),
         "BED 1": (800, 990, 62, "pri"), "TOILET": (690, 1030, 30, "ser")}
ZC = {"pub": WARM, "pri": COOL, "ser": GREY}

def bubbles(d, fill=False, sizes=True, labels=True, only=None):
    for n, (x, y, r, z) in ROOMS.items():
        if only and n not in only: continue
        rr = r if sizes else 44
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=ZC[z] if fill else None, outline=INKC, width=4)
        if labels: plab(d, (x, y), n, 21 if rr < 50 else 26, INKC, "mm", ANTON)

def link(d, a, b, w, dash=False):
    (x1, y1, r1, _), (x2, y2, r2, _) = ROOMS[a], ROOMS[b]
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    p, q = (x1 + ux * r1, y1 + uy * r1), (x2 - ux * r2, y2 - uy * r2)
    if not dash: d.line([p, q], fill=RED2, width=w); return
    n = int(math.hypot(q[0] - p[0], q[1] - p[1]) // 16)
    for k in range(0, n, 2):
        d.line([(p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n), (p[0] + (q[0] - p[0]) * (k + 1) / n, p[1] + (q[1] - p[1]) * (k + 1) / n)], fill=RED2, width=w)

def ig_db15_hook():
    im, d = paper()
    # upper band: a plan with a red cross vs bubbles
    d.rectangle([200, 900, 440, 1040], outline=INKC, width=6); d.line([(320, 900), (320, 1040)], fill=INKC, width=4)
    d.line([(190, 890), (450, 1050)], fill=RED2, width=8); d.line([(190, 1050), (450, 890)], fill=RED2, width=8)
    plab(d, (540, 970), ">", 70, INKC, "mm", ANTON)
    for (x, y, r) in ((700, 940, 55), (820, 990, 42), (690, 1030, 26)):
        d.ellipse([x - r, y - r, x + r, y + r], outline=BLU, width=5)
    plab(d, (540, 1420), "PEHLE BUBBLES", 56, BLU, "mm", ANTON)
    save(im, "ig_db15_hook")

def ig_db15_circles():
    im, d = paper()
    bubbles(d, sizes=False)
    plab(d, (540, 1400), "1 ROOM = 1 CIRCLE", 48, INKC, "mm", ANTON)
    plab(d, (540, 1465), "no scale · no walls", 34, RED2, "mm")
    save(im, "ig_db15_circles")

def ig_db15_size():
    im, d = paper()
    bubbles(d)
    # lower band: size legend
    for x, r, t in ((330, 55, "BADA"), (560, 36, "MEDIUM"), (760, 20, "CHHOTA")):
        d.ellipse([x - r, 1420 - r, x + r, 1420 + r], outline=INKC, width=4)
        plab(d, (x, 1490), t, 26, INKC, "mm", ANTON)
    save(im, "ig_db15_size")

def ig_db15_zones():
    im, d = paper()
    bubbles(d, fill=True)
    for x, c, t in ((290, WARM, "PUBLIC"), (540, COOL, "PRIVATE"), (790, GREY, "SERVICE")):
        d.rounded_rectangle([x - 110, 1385, x + 110, 1455], radius=12, fill=c, outline=INKC, width=3)
        plab(d, (x, 1420), t, 34, INKC, "mm", ANTON)
    save(im, "ig_db15_zones")

def ig_db15_links():
    im, d = paper()
    bubbles(d, fill=True)
    link(d, "KITCHEN", "DINING", 12); link(d, "DINING", "LIVING", 12)
    link(d, "BED 1", "TOILET", 6)
    pts = [(330 + 470 * u, 1028 + 30 * math.sin(math.pi * u)) for u in [k / 40 for k in range(41)]]
    for k in range(0, 40, 2): d.line([pts[k], pts[k + 1]], fill=RED2, width=3)
    d.line([(300, 1400), (440, 1400)], fill=RED2, width=12); plab(d, (460, 1400), "= saath chahiye", 34, INKC, "lm")
    for k in range(0, 140, 32): d.line([(300 + k, 1465), (316 + k, 1465)], fill=RED2, width=3)
    plab(d, (460, 1465), "= door bhi chalega", 32, INKC, "lm")
    save(im, "ig_db15_links")

def ig_db15_flow():
    im, d = paper()
    bubbles(d, fill=True)
    link(d, "KITCHEN", "DINING", 12); link(d, "DINING", "LIVING", 12)
    arrow(d, (205, 1050), (262, 1005), GRN2, 6, 20); plab(d, (200, 1062), "ENTRY", 24, GRN2, "la", ANTON)
    arrow(d, (410, 950), (460, 960), GRN2, 5, 16); arrow(d, (575, 975), (735, 990), GRN2, 5, 16)
    plab(d, (540, 1420), "ENTRY > LIVING > DINING", 44, GRN2, "mm", ANTON)
    save(im, "ig_db15_flow")

def ig_db15_rooms():
    im, d = paper()
    # upper band: bubbles faint
    bubbles(d, labels=True)
    # lower band: the same layout as a rough plan
    y0, y1 = 1350, 1495
    d.rectangle([200, y0, 880, y1], outline=INKC, width=8)
    for x in (430, 590, 740): d.line([(x, y0), (x, y1)], fill=INKC, width=5)
    d.line([(590, 1430), (740, 1430)], fill=INKC, width=5)
    for x, t in ((315, "LIVING"), (510, "DINING"), (665, "KITCHEN"), (810, "BED 1")): plab(d, (x, 1395), t, 24, INKC, "mm", ANTON)
    plab(d, (665, 1465), "TOILET", 20, INKC, "mm", ANTON)
    save(im, "ig_db15_rooms")

CD26 = [ig_cd26_waves, ig_cd26_team, ig_cd26_box, ig_cd26_curve, ig_cd26_metal, ig_cd26_home, ig_cd26_ask]
DB15 = [ig_db15_hook, ig_db15_circles, ig_db15_size, ig_db15_zones, ig_db15_links, ig_db15_flow, ig_db15_rooms]
if __name__ == "__main__":
    for a in sys.argv[1:] or ["cd26", "db15"]:
        for f in {"cd26": CD26, "db15": DB15}.get(a, []): f()
