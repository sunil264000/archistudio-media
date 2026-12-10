"""Plates for cd27 (Government Museum, Sector 10) and db16 (north arrow). python3 tools/v3/infog7.py cd27|db16
Graphics stay in the plate bands (orig y 860-1060 and 1345-1500); headlines come from the overlay."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infog import *   # base, label, arrow, human, save, colours, fonts, paper, plab, PAPER, INKC, RED2

BRICK = (178, 92, 62); CONC = (150, 156, 165); STONE = (196, 178, 150); NAVY = (8, 14, 26)

# ---------------- cd27 Government Museum (blueprint style) ----------------
def statue(d, cx, base_y, h, col=STONE, glow=None):
    """Simple seated Buddha-like silhouette (Gandhara style figure, generic)."""
    s = h / 100.0
    if glow: d.ellipse([cx - 34 * s, base_y - 104 * s, cx + 34 * s, base_y - 36 * s], outline=glow, width=max(2, int(3 * s)))
    d.ellipse([cx - 13 * s, base_y - 96 * s, cx + 13 * s, base_y - 70 * s], fill=col)            # head
    d.ellipse([cx - 6 * s, base_y - 104 * s, cx + 6 * s, base_y - 92 * s], fill=col)             # top knot
    d.polygon([(cx - 22 * s, base_y - 68 * s), (cx + 22 * s, base_y - 68 * s), (cx + 30 * s, base_y - 24 * s), (cx - 30 * s, base_y - 24 * s)], fill=col)
    d.ellipse([cx - 44 * s, base_y - 34 * s, cx + 44 * s, base_y - 8 * s], fill=col)              # crossed legs
    d.rectangle([cx - 40 * s, base_y - 10 * s, cx + 40 * s, base_y], fill=(120, 110, 95))        # plinth

def museum_elev(d, x0, gy, L=560, Hh=120, lift=48, col=WH, glow_ramp=False):
    """Elevation: brick-clad box lifted on thin pilotis, slim roof-light strip under the roof."""
    d.line([(x0 - 50, gy), (x0 + L + 50, gy)], fill=DIM, width=4)
    for x in range(x0 + 30, x0 + L, 70): d.rectangle([x - 5, gy - lift, x + 5, gy], fill=CONC)
    top = gy - lift - Hh
    d.rectangle([x0, top, x0 + L, gy - lift], fill=BRICK, outline=col, width=4)
    for y in range(int(top) + 16, int(gy - lift), 16): d.line([(x0 + 4, y), (x0 + L - 4, y)], fill=(130, 66, 46), width=1)
    d.rectangle([x0, top - 16, x0 + L, top], fill=(30, 44, 62), outline=col, width=3)   # roof-light band
    for x in range(x0 + 12, x0 + L, 26): d.line([(x, top - 14), (x + 10, top - 2)], fill=GOLD, width=3)
    return top

def ig_cd27_split():
    im, d = base()
    # upper band: one bar split 60 / 40
    d.rectangle([150, 920, 930, 1010], outline=WH, width=3)
    d.rectangle([153, 923, 150 + 0.6 * 780, 1007], fill=(60, 80, 110))
    d.rectangle([150 + 0.6 * 780, 923, 927, 1007], fill=GOLD)
    d.line([(150 + 0.6 * 780, 900), (150 + 0.6 * 780, 1030)], fill=WH, width=5)
    label(d, (150 + 0.3 * 780, 965), "60%", WH, 54, ANTON, "mm")
    d.text((150 + 0.8 * 780, 965), "40%", font=F(ANTON, 54), fill=NAVY, anchor="mm")
    # lower band: row of figures, last 4 golden (India share)
    for k in range(10):
        statue(d, 165 + k * 83, 1490, 120, col=GOLD if k >= 6 else (110, 125, 150))
    save(im, "ig_cd27_split")

def ig_cd27_627():
    im, d = base()
    # upper band: grid of tiny figures = collection
    for r in range(2):
        for c in range(13):
            statue(d, 150 + c * 65, 955 + r * 95, 70, col=STONE)
    # lower band: Lahore -> Chandigarh arrow
    d.ellipse([255, 1400, 285, 1430], fill=WH); label(d, (270, 1460), "LAHORE", WH, 30, IB, "mm")
    d.ellipse([795, 1400, 825, 1430], fill=GOLD); label(d, (810, 1460), "CHANDIGARH", GOLD, 30, IB, "mm")
    arrow(d, (300, 1415), (775, 1415), CY, 6, 26)
    save(im, "ig_cd27_627")

def ig_cd27_journey():
    im, d = base()
    # upper band: route with stops
    pts = [(240, 1000, "LAHORE", WH), (440, 930, "AMRITSAR", WH), (650, 1000, "SHIMLA", WH), (850, 930, "CHD", GOLD)]
    for (x1, y1, _, _), (x2, y2, _, _) in zip(pts, pts[1:]):
        for k in range(0, 20, 2):
            d.line([(x1 + (x2 - x1) * k / 20, y1 + (y2 - y1) * k / 20), (x1 + (x2 - x1) * (k + 1) / 20, y1 + (y2 - y1) * (k + 1) / 20)], fill=CY, width=5)
    for x, y, n, c in pts:
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=c, outline=NAVY, width=3)
        label(d, (x, y + (40 if y < 960 else -40)), n, c, 28, IB, "mm")
    # lower band: timeline 1948 ... 1968
    d.line([(230, 1430), (850, 1430)], fill=WH, width=5)
    for x, t in ((230, "1948"), (850, "1968")):
        d.line([(x, 1405), (x, 1455)], fill=GOLD, width=6); label(d, (x, 1485), t, GOLD, 34, ANTON, "mm")
    for x in range(290, 820, 60): d.line([(x, 1420), (x, 1440)], fill=DIM, width=3)
    label(d, (540, 1385), "~20 SAAL", WH, 34, ANTON, "mm")
    save(im, "ig_cd27_journey")

def ig_cd27_museum():
    im, d = base()
    museum_elev(d, 260, 1050)
    human(d, 230, 1050, 70, WH)
    label(d, (540, 935), "SECTOR 10 · 1968", WH, 30, IB, "mm")
    # lower band: Corbusier's 3 museums
    for k, (x, nm) in enumerate(((270, "AHMEDABAD"), (540, "CHANDIGARH"), (810, "TOKYO"))):
        on = k == 1
        d.rounded_rectangle([x - 120, 1370, x + 120, 1480], radius=14, fill=GOLD if on else (30, 44, 62), outline=GOLD if on else DIM, width=3)
        d.text((x, 1425), nm, font=F(ANTON, 34 if on else 30), fill=NAVY if on else WH, anchor="mm")
    save(im, "ig_cd27_museum")

def ig_cd27_pilotis():
    im, d = base()
    # upper band: section, box on columns, people walking under
    gy = 1050
    d.line([(150, gy), (930, gy)], fill=DIM, width=4)
    d.rectangle([200, 890, 880, 960], fill=BRICK, outline=WH, width=4)
    for x in (240, 380, 520, 660, 800): d.rectangle([x - 7, 960, x + 7, gy], fill=CONC)
    human(d, 310, gy, 70, GOLD); human(d, 590, gy, 70, GOLD)
    arrow(d, (420, 1025), (500, 1025), CY, 4, 14)
    # lower band: plan column grid
    for r in range(3):
        for c in range(8):
            x, y = 250 + c * 83, 1370 + r * 55
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=CONC, outline=WH, width=2)
    d.rectangle([215, 1345, 865, 1495], outline=DIM, width=2)
    save(im, "ig_cd27_pilotis")

def ig_cd27_ramp():
    im, d = base()
    # upper band: section with 2 floors and a ramp between them
    d.line([(160, 1050), (920, 1050)], fill=DIM, width=4)
    d.line([(160, 960), (560, 960)], fill=WH, width=6); d.line([(760, 960), (920, 960)], fill=WH, width=6)
    d.line([(160, 875), (920, 875)], fill=WH, width=6)
    d.line([(560, 1050), (760, 960)], fill=GOLD, width=10)
    d.line([(760, 960), (560, 880)], fill=GOLD, width=10)
    human(d, 650, 1010, 55, CY)
    # lower band: plan, ramp as long band with arrows
    d.rectangle([200, 1360, 880, 1490], outline=WH, width=3)
    d.rectangle([380, 1395, 700, 1455], fill=(60, 80, 110), outline=GOLD, width=3)
    for x in range(410, 690, 60): arrow(d, (x, 1425), (x + 40, 1425), GOLD, 4, 14)
    label(d, (540, 1375), "RAMP", WH, 24, IB, "mm")
    save(im, "ig_cd27_ramp")

def ig_cd27_light():
    im, d = base()
    # upper band: roof with louvers, sun rays hit louvers, soft light inside
    d.rectangle([170, 940, 910, 960], fill=WH)
    for x in range(200, 900, 50): d.line([(x, 960), (x + 22, 990)], fill=GOLD, width=6)
    for k in range(4):
        x = 240 + k * 170; arrow(d, (x - 60, 880), (x, 935), GOLD, 5, 16)
    for x in range(230, 880, 90): d.line([(x, 1000), (x - 20, 1050)], fill=(130, 170, 210), width=2)
    # lower band: statue lit softly, no direct sun
    statue(d, 540, 1495, 150, col=STONE, glow=CY)
    label(d, (780, 1420), "SEEDHI DHOOP: NAHI", CY, 26, IB, "mm")
    save(im, "ig_cd27_light")

def ig_cd27_home():
    im, d = base()
    museum_elev(d, 260, 1050)
    for k in range(5): statue(d, 340 + k * 100, 1490, 120, col=GOLD if k == 2 else STONE)
    save(im, "ig_cd27_home")

def ig_cd27_ask():
    im, d = base()
    d.rounded_rectangle([250, 900, 830, 1030], radius=18, fill=GOLD)
    for y in range(910, 1030, 16): d.ellipse([242, y, 254, y + 8], fill=(10, 18, 34)); d.ellipse([826, y, 838, y + 8], fill=(10, 18, 34))
    d.text((540, 965), "GOVT MUSEUM · SECTOR 10", font=F(ANTON, 40), fill=NAVY, anchor="mm")
    for k in range(3): statue(d, 380 + k * 160, 1490, 130, col=STONE)
    save(im, "ig_cd27_ask")

# ---------------- db16 North arrow (paper style) ----------------
BLU = (40, 110, 200); SUN = (235, 150, 30); WARMF = (250, 205, 150); COOLF = (190, 215, 240)

def narrow(d, cx, cy, r, rot=0.0, col=INKC, lab=True):
    """North arrow: circle + half-filled arrow, rotated rot degrees clockwise."""
    a = math.radians(rot)
    def P(x, y): return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=4)
    tip, bl, br, mid = P(0, -r * 0.95), P(-r * 0.38, r * 0.6), P(r * 0.38, r * 0.6), P(0, r * 0.25)
    d.polygon([tip, mid, bl], fill=col); d.line([tip, br, mid, tip], fill=col, width=3)
    if lab: n = P(0, -r * 1.3); d.text(n, "N", font=F(ANTON, int(r * 0.55)), fill=col, anchor="mm")

def plan_box(d, x0, y0, x1, y1, col=INKC, w=12):
    d.rectangle([x0, y0, x1, y1], outline=col, width=w)
    d.line([((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1)], fill=col, width=w // 2)

def ig_db16_hook():
    im, d = paper()
    plan_box(d, 260, 895, 740, 1050)
    d.rectangle([380, 1040, 440, 1056], fill=PAPER)   # door gap
    d.ellipse([800, 920, 900, 1020], outline=RED2, width=5)
    plab(d, (850, 970), "?", 70, RED2, "mm", ANTON)
    # lower band: arrow drawn
    narrow(d, 540, 1430, 55)
    save(im, "ig_db16_hook")

def ig_db16_true():
    im, d = paper()
    # upper band: site with road, arrow pointing true north
    d.rectangle([220, 890, 860, 1050], outline=INKC, width=4)
    for x in range(230, 860, 40): d.line([(x, 1050), (x + 20, 1062)], fill=INKC, width=2)
    plab(d, (540, 1035), "ROAD", 24, INKC, "mm")
    narrow(d, 780, 960, 48)
    plab(d, (380, 960), "SITE", 34, INKC, "mm", ANTON)
    # lower band: compass
    narrow(d, 540, 1430, 58, col=BLU)
    for t, (x, y) in (("E", (640, 1430)), ("W", (440, 1430)), ("S", (540, 1505))): plab(d, (x, y), t, 28, BLU, "mm", ANTON)
    save(im, "ig_db16_true")

def ig_db16_every():
    im, d = paper()
    for k, (x, nm) in enumerate(((290, "FLOOR"), (540, "SITE"), (790, "ROOF"))):
        d.rectangle([x - 100, 900, x + 100, 1045], outline=INKC, width=3)
        d.rectangle([x - 70, 925, x + 30, 1015], outline=INKC, width=6)
        narrow(d, x + 65, 948, 20, lab=False)
        plab(d, (x - 20, 1030), nm, 20, INKC, "mm", ANTON)
    # lower band: sheet with N pointing up
    d.rectangle([330, 1350, 750, 1495], outline=INKC, width=3)
    narrow(d, 540, 1428, 42, col=RED2)
    arrow(d, (690, 1480), (690, 1365), RED2, 4, 14)
    save(im, "ig_db16_every")

def ig_db16_two():
    im, d = paper()
    # upper band: tilted building on site, two arrows
    cx, cy = 400, 968; a = math.radians(-20)
    pts = [(-150, -60), (150, -60), (150, 60), (-150, 60)]
    R = [(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    d.polygon(R, outline=INKC, width=8)
    narrow(d, 680, 968, 42, rot=0, col=BLU, lab=False); plab(d, (680, 1040), "TRUE N", 22, BLU, "mm", ANTON)
    narrow(d, 800, 968, 42, rot=-20, col=RED2, lab=False); plab(d, (800, 1040), "PLAN N", 22, RED2, "mm", ANTON)
    # lower band: same plan straightened on sheet
    d.rectangle([300, 1370, 640, 1480], outline=INKC, width=8)
    narrow(d, 760, 1425, 40, rot=20, col=BLU, lab=False)
    save(im, "ig_db16_two")

def sun_plan(d, cx, cy, hot=("E", "W"), cool=("N",), r=170):
    """Plan box with sun arc on the south side, coloured walls."""
    x0, y0, x1, y1 = cx - 110, cy - 55, cx + 110, cy + 55
    walls = {"N": [(x0, y0), (x1, y0)], "S": [(x0, y1), (x1, y1)], "E": [(x1, y0), (x1, y1)], "W": [(x0, y0), (x0, y1)]}
    d.rectangle([x0, y0, x1, y1], fill=(250, 248, 240))
    for k, seg in walls.items():
        col = RED2 if k in hot else (BLU if k in cool else INKC)
        d.line(seg, fill=col, width=14)

def ig_db16_sun():
    im, d = paper()
    # upper band: sun path arc south of house (north up)
    sun_plan(d, 540, 960, hot=(), cool=())
    d.arc([300, 860, 780, 1100], 20, 160, fill=SUN, width=5)
    for t in (0.15, 0.5, 0.85):
        ang = math.radians(20 + 140 * t); x = 540 + 240 * math.cos(ang); y = 980 + 120 * math.sin(ang)
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=SUN)
    narrow(d, 860, 930, 34, lab=True)
    # lower band: E rise, W set labels
    plab(d, (270, 1420), "SHAAM: WEST", 30, SUN, "lm", ANTON)
    plab(d, (810, 1420), "SUBAH: EAST", 30, SUN, "rm", ANTON)
    arrow(d, (660, 1470), (420, 1470), SUN, 4, 16)
    plab(d, (540, 1500), "(north upar ho to east daayein)", 20, INKC, "mm")
    save(im, "ig_db16_sun")

def ig_db16_north():
    im, d = paper()
    sun_plan(d, 540, 975, hot=(), cool=("N",))
    for x in range(450, 640, 40): arrow(d, (x, 880), (x, 915), BLU, 3, 12)
    narrow(d, 820, 950, 34)
    plab(d, (540, 1052), "SOFT LIGHT", 24, BLU, "mm", ANTON)
    # lower band: studio-like window, diffuse light
    d.rectangle([380, 1360, 700, 1480], outline=INKC, width=6)
    for x in range(400, 690, 30): d.line([(x, 1370), (x, 1470)], fill=COOLF, width=10)
    save(im, "ig_db16_north")

def ig_db16_ew():
    im, d = paper()
    sun_plan(d, 540, 975, hot=("E", "W"), cool=())
    for y in (940, 975, 1010):
        arrow(d, (290, y), (410, y), SUN, 4, 14); arrow(d, (790, y), (670, y), SUN, 4, 14)
    narrow(d, 900, 900, 28)
    # lower band: small window + fins (shading)
    d.rectangle([380, 1370, 700, 1480], outline=INKC, width=4)
    d.rectangle([500, 1395, 580, 1455], fill=COOLF, outline=INKC, width=3)
    for x in (470, 610): d.rectangle([x, 1385, x + 12, 1465], fill=INKC)
    d.rectangle([480, 1380, 600, 1392], fill=INKC)
    save(im, "ig_db16_ew")

def ig_db16_pay():
    im, d = paper()
    narrow(d, 540, 960, 75, col=RED2)
    sun_plan(d, 540, 1425, hot=("E", "W"), cool=("N",))
    save(im, "ig_db16_pay")

def ig_db16_save():
    im, d = paper()
    # upper band: roof plan teaser with slope arrows
    d.rectangle([300, 900, 780, 1045], outline=INKC, width=8)
    for x in (380, 540, 700): arrow(d, (x, 930), (x, 1010), BLU, 4, 14)
    d.ellipse([530, 1018, 550, 1038], fill=INKC)
    narrow(d, 860, 940, 30)
    narrow(d, 540, 1430, 50)
    save(im, "ig_db16_save")

# ---------------- ae15 IIM Ahmedabad: brick arch + concrete tie (blueprint style) ----------------
def brick_wall_arch(d, x0, x1, y0, gy, ax0, ax1, rise, tie=True, thrust=False, bcol=BRICK):
    """Brick wall elevation (x0..x1, top y0, ground gy) with a segmental arch opening between ax0..ax1."""
    d.rectangle([x0, y0, x1, gy], fill=bcol, outline=WH, width=3)
    for y in range(int(y0) + 14, int(gy), 14): d.line([(x0 + 3, y), (x1 - 3, y)], fill=(130, 66, 46), width=1)
    spring = gy - 70 if tie else gy - 40
    cx = (ax0 + ax1) / 2; half = (ax1 - ax0) / 2
    pts = [(cx + half * math.cos(math.pi * t / 40), spring - rise * math.sin(math.pi * t / 40)) for t in range(41)]
    d.polygon(pts + [(ax0, gy), (ax1, gy)], fill=(10, 18, 34))
    for k in range(0, 41, 3):   # voussoirs
        a = math.pi * k / 40; d.line([(cx + half * math.cos(a), spring - rise * math.sin(a)), (cx + (half + 26) * math.cos(a), spring - (rise + 26) * math.sin(a))], fill=(240, 200, 170), width=2)
    if tie:
        d.rectangle([ax0 - 20, spring, ax1 + 20, spring + 18], fill=CONC, outline=WH, width=2)
    if thrust:
        arrow(d, (ax0 - 10, spring + 6), (ax0 - 90, spring + 6), RED, 7, 22); arrow(d, (ax1 + 10, spring + 6), (ax1 + 90, spring + 6), RED, 7, 22)
    return spring

def ig_ae15_hook():
    im, d = base()
    brick_wall_arch(d, 200, 880, 880, 1055, 400, 680, 70, tie=False)
    # lower band: single brick + speech bubble
    d.rectangle([330, 1400, 520, 1460], fill=BRICK, outline=WH, width=3)
    d.rounded_rectangle([600, 1360, 830, 1440], radius=20, outline=GOLD, width=4)
    d.polygon([(610, 1430), (560, 1460), (640, 1438)], fill=GOLD)
    d.text((715, 1400), "ARCH!", font=F(ANTON, 44), fill=GOLD, anchor="mm")
    save(im, "ig_ae15_hook")

def ig_ae15_campus():
    im, d = base()
    for k in range(3): brick_wall_arch(d, 160 + k * 260, 400 + k * 260, 900, 1055, 210 + k * 260, 350 + k * 260, 40, tie=True)
    for x in range(180, 900, 70): d.rectangle([x, 1385, x + 60, 1410], fill=BRICK, outline=WH, width=1)
    for x in range(215, 880, 70): d.rectangle([x, 1415, x + 60, 1440], fill=BRICK, outline=WH, width=1)
    label(d, (540, 1480), "LOCAL LAAL EENT · 1962+", GOLD, 28, IB, "mm")
    save(im, "ig_ae15_campus")

def ig_ae15_thrust():
    im, d = base()
    brick_wall_arch(d, 220, 860, 885, 1055, 380, 700, 80, tie=False, thrust=True)
    # lower band: force diagram: load down, push out
    arrow(d, (540, 1350), (540, 1420), GOLD, 7, 22)
    d.arc([400, 1400, 680, 1560], 180, 360, fill=WH, width=8)
    arrow(d, (395, 1480), (290, 1480), RED, 7, 22); arrow(d, (685, 1480), (790, 1480), RED, 7, 22)
    label(d, (230, 1440), "DHAKKA", RED, 26, ANTON, "mm"); label(d, (850, 1440), "DHAKKA", RED, 26, ANTON, "mm")
    save(im, "ig_ae15_thrust")

def ig_ae15_tie():
    im, d = base()
    brick_wall_arch(d, 220, 860, 885, 1055, 380, 700, 80, tie=True)
    arrow(d, (360, 1060), (430, 1060), CY, 5, 16); arrow(d, (720, 1060), (650, 1060), CY, 5, 16)
    # lower band: compression vs tension legend
    d.rectangle([230, 1370, 500, 1440], fill=BRICK, outline=WH, width=3)
    arrow(d, (250, 1470), (330, 1470), GOLD, 5, 16); arrow(d, (480, 1470), (400, 1470), GOLD, 5, 16)
    label(d, (365, 1405), "DABAAV", WH, 30, ANTON, "mm")
    d.rectangle([580, 1385, 850, 1425], fill=CONC, outline=WH, width=3)
    arrow(d, (680, 1470), (600, 1470), CY, 5, 16); arrow(d, (750, 1470), (830, 1470), CY, 5, 16)
    d.text((715, 1405), "KHINCHAAV", font=F(ANTON, 30), fill=NAVY, anchor="mm")
    save(im, "ig_ae15_tie")

def ig_ae15_shade():
    im, d = base()
    # upper band: section: thick wall with deep opening, sun blocked, shade inside
    gy = 1055
    d.line([(150, gy), (930, gy)], fill=DIM, width=4)
    d.rectangle([380, 885, 470, gy], fill=BRICK, outline=WH, width=3)
    d.rectangle([380, 960, 470, 1010], fill=(10, 18, 34))
    for k in range(3): arrow(d, (200 + k * 40, 880 + k * 10), (370, 950 + k * 15), GOLD, 5, 16)
    d.polygon([(470, 960), (470, 1010), (760, 1055), (620, 1055)], fill=(30, 50, 80))
    for y in (980, 1000): arrow(d, (480, y), (620, y), CY, 3, 12)
    human(d, 700, gy, 80, WH)
    # lower band: courtyard plan with shaded arches
    d.rectangle([260, 1360, 820, 1490], outline=WH, width=3)
    for x in range(290, 800, 60): d.arc([x, 1440, x + 50, 1490], 180, 360, fill=GOLD, width=4)
    label(d, (540, 1400), "CHHAON + HAWA", CY, 30, ANTON, "mm")
    save(im, "ig_ae15_shade")

def ig_ae15_ask():
    im, d = base()
    brick_wall_arch(d, 200, 880, 880, 1055, 400, 680, 70, tie=True)
    for k in range(3): brick_wall_arch(d, 230 + k * 210, 400 + k * 210, 1380, 1495, 270 + k * 210, 360 + k * 210, 25, tie=True)
    save(im, "ig_ae15_ask")

if __name__ == "__main__":
    which = sys.argv[1:] or ["cd27", "db16"]
    for k, f in list(globals().items()):
        if k.startswith("ig_") and any(k.startswith(f"ig_{w}_") for w in which): f()
