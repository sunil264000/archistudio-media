"""Plates for cd29 (Le Corbusier Centre, Sector 19), db18 (levels +0.00), ae17 (Aranya, Indore).
python3 tools/v3/infog9.py cd29|db18|ae17
Graphics stay in the plate bands (orig y 860-1060 and 1345-1500); headlines come from the overlay."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infog import *   # base, label, arrow, human, save, colours, fonts, paper, plab, PAPER, INKC, RED2
from infog7 import BRICK, CONC, STONE, NAVY, BLU, SUN, COOLF
from infog8 import WATER, GREEN, easel, palette

TILE = (196, 120, 90); JUTE = (196, 160, 100); SKY = (250, 230, 160)

# ---------------- cd29 Le Corbusier Centre (blueprint) ----------------
def office(d, x0, gy, L=520, Hh=110, col=WH, glow=False):
    """Low office block: brick walls, mono-pitch roof on beams, concrete porch shell."""
    d.rectangle([x0, gy - Hh, x0 + L, gy], fill=BRICK, outline=col, width=3)
    for k in range(5):
        wx = x0 + 30 + k * (L - 60) / 5
        d.rectangle([wx, gy - Hh + 25, wx + (L - 60) / 5 - 22, gy - 35], fill=SKY if glow else (10, 18, 34), outline=col, width=2)
    d.polygon([(x0 - 15, gy - Hh), (x0 + L + 15, gy - Hh - 30), (x0 + L + 15, gy - Hh - 18), (x0 - 15, gy - Hh + 12)], fill=CONC, outline=col)
    for k in range(7):
        bx = x0 + k * L / 6; d.line([(bx, gy - Hh - k * 5 + 4), (bx, gy - Hh - k * 5 + 12)], fill=NAVY, width=3)
    # porch shell
    px = x0 + L + 15
    d.arc([px - 10, gy - 90, px + 130, gy + 10], 180, 360, fill=CONC, width=10)
    d.line([(px + 120, gy - 40), (px + 120, gy)], fill=CONC, width=6)

def city_grid(d, x0, y0, cols=6, rows=2, cw=90, ch=62, gap=15, hl=None, txt=None):
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * (cw + gap), y0 + r * (ch + gap)
            on = hl == (r, c)
            d.rectangle([x, y, x + cw, y + ch], fill=GOLD if on else (30, 46, 72), outline=WH if on else DIM, width=3)
            if on and txt: d.text((x + cw / 2, y + ch / 2), txt, font=F(ANTON, 34), fill=NAVY, anchor="mm")

def drawing_sheet(d, cx, cy, w=170, h=120):
    d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=(230, 236, 245), outline=GOLD, width=4)
    for k in range(3):
        for j in range(4):
            d.rectangle([cx - w / 2 + 14 + j * 38, cy - h / 2 + 14 + k * 33, cx - w / 2 + 44 + j * 38, cy - h / 2 + 40 + k * 33], outline=NAVY, width=2)

def ig_cd29_hook():
    im, d = base()
    office(d, 210, 1050, L=480, Hh=105)
    human(d, 760, 1050, 60, WH)
    label(d, (450, 885), "EK CHHOTA DAFTAR", WH, 26, IB, "mm")
    # lower band: office -> whole city grid
    d.rectangle([150, 1385, 280, 1460], fill=BRICK, outline=WH, width=3)
    arrow(d, (300, 1422), (400, 1422), GOLD, 6, 20)
    city_grid(d, 430, 1350, cols=5, rows=2, cw=80, ch=55, gap=12)
    label(d, (215, 1488), "1 OFFICE", WH, 22, IB, "mm"); label(d, (668, 1488), "POORA SHEHER", GOLD, 22, IB, "mm")
    save(im, "ig_cd29_hook")

def ig_cd29_office():
    im, d = base()
    office(d, 170, 1050, L=520, Hh=110)
    for k, x in enumerate((300, 420, 540)): human(d, x, 1050, 55, GOLD if k == 1 else WH)
    label(d, (430, 885), "OLD ARCHITECTS' OFFICE", WH, 24, IB, "mm")
    # lower band: sector grid, 19 highlighted + drawing sheets
    city_grid(d, 160, 1355, cols=4, rows=2, cw=80, ch=55, gap=12, hl=(1, 2), txt="19")
    drawing_sheet(d, 760, 1420)
    label(d, (760, 1495), "SHEHER KE PLAN", GOLD, 22, IB, "mm")
    save(im, "ig_cd29_office")

def ig_cd29_1965():
    im, d = base()
    office(d, 150, 1050, L=280, Hh=90)
    label(d, (290, 885), "SECTOR 19", WH, 24, IB, "mm")
    d.rectangle([640, 900, 920, 1050], fill=CONC, outline=WH, width=3)
    for r in range(4):
        for c in range(6): d.rectangle([655 + c * 44, 915 + r * 34, 683 + c * 44, 937 + r * 34], fill=(10, 18, 34))
    label(d, (780, 885), "SECRETARIAT · SEC 9", GOLD, 24, IB, "mm")
    arrow(d, (585, 1000), (630, 1000), GOLD, 6, 16)
    # lower band: timeline to 1965
    d.line([(200, 1420), (880, 1420)], fill=WH, width=5)
    d.rectangle([200, 1405, 760, 1435], fill=(48, 62, 84))
    d.line([(760, 1390), (760, 1450)], fill=GOLD, width=7); label(d, (760, 1480), "1965", GOLD, 32, ANTON, "mm")
    label(d, (480, 1380), "yahin kaam chala", DIM, 22, IB, "mm")
    save(im, "ig_cd29_1965")

def ig_cd29_shell():
    im, d = base()
    # upper band: section: precast beams on mono-pitch roof + porch shell
    gy = 1050
    d.line([(150, gy), (930, gy)], fill=DIM, width=4)
    d.rectangle([200, 940, 230, gy], fill=BRICK, outline=WH); d.rectangle([600, 905, 630, gy], fill=BRICK, outline=WH)
    for k in range(5):
        x = 190 + k * 90; y = 940 - (x - 190) * 0.08
        d.rectangle([x, y - 18, x + 70, y], fill=CONC, outline=WH, width=2)
    label(d, (420, 885), "PRECAST BEAM", GOLD, 22, IB, "mm")
    d.arc([660, 930, 900, 1170], 180, 360, fill=CONC, width=12); d.line([(890, 1050), (890, 1000)], fill=CONC, width=6)
    label(d, (800, 895), "CONCRETE SHELL", GOLD, 22, IB, "mm")
    human(d, 760, gy, 60, WH)
    # lower band: factory-made beam arriving
    d.rectangle([300, 1400, 640, 1435], fill=CONC, outline=WH, width=3)
    arrow(d, (660, 1418), (780, 1418), GOLD, 5, 18)
    d.line([(800, 1360), (800, 1490)], fill=WH, width=4); label(d, (860, 1470), "SITE", WH, 24, IB, "mm")
    label(d, (470, 1475), "pehle se bana", DIM, 22, IB, "mm")
    save(im, "ig_cd29_shell")

def ig_cd29_material():
    im, d = base()
    # upper band: brick tile floor pattern + jute panel door
    for r in range(4):
        for c in range(9):
            x = 170 + c * 52 + (26 if r % 2 else 0); y = 900 + r * 38
            d.rectangle([x, y, x + 46, y + 32], fill=TILE, outline=NAVY, width=2)
    label(d, (420, 1060), "BRICK TILE FARSH", WH, 22, IB, "mm")
    d.rectangle([740, 880, 880, 1050], fill=JUTE, outline=WH, width=4)
    for k in range(0, 160, 12): d.line([(745, 885 + k), (875, 885 + k)], fill=(170, 130, 80), width=2)
    for k in range(0, 130, 12): d.line([(745 + k, 885), (745 + k, 1045)], fill=(170, 130, 80), width=1)
    label(d, (810, 1060), "JUTE PANEL", WH, 22, IB, "mm")
    # lower band: three tags
    for x, t, c in ((250, "SASTA", GOLD), (540, "LOCAL", CY), (830, "EXPERIMENT", WH)):
        d.rounded_rectangle([x - 120, 1390, x + 120, 1450], radius=14, outline=c, width=4)
        label(d, (x, 1420), t, c, 30, ANTON, "mm")
    save(im, "ig_cd29_material")

def ig_cd29_climate():
    im, d = base()
    gy = 1050
    d.line([(150, gy), (930, gy)], fill=DIM, width=4)
    d.rectangle([330, 930, 760, gy], outline=WH, width=4)
    d.polygon([(300, 930), (800, 905), (800, 917), (300, 942)], fill=CONC, outline=WH)
    # sun rays blocked by overhang
    d.ellipse([150, 870, 210, 930], fill=SUN)
    for k in range(3): arrow(d, (215, 905 + k * 14), (300 + k * 10, 935 + k * 6), SUN, 4, 12)
    d.line([(295, 925), (325, 955)], fill=RED, width=5); d.line([(325, 925), (295, 955)], fill=RED, width=5)
    # soft daylight + cross air
    for x in (430, 540, 650): d.polygon([(x - 15, 945), (x + 15, 945), (x + 35, gy - 5), (x - 35, gy - 5)], fill=(48, 62, 84))
    arrow(d, (250, 1010), (850, 1010), CY, 5, 18)
    # lower band: icons
    d.ellipse([200, 1380, 270, 1450], fill=SUN); d.line([(190, 1375), (280, 1455)], fill=RED, width=6)
    label(d, (235, 1485), "TEZ DHOOP", WH, 22, IB, "mm")
    d.polygon([(510, 1370), (570, 1370), (600, 1455), (480, 1455)], fill=(250, 230, 160))
    label(d, (540, 1485), "NARAM ROSHNI", WH, 22, IB, "mm")
    for k in range(3): arrow(d, (760, 1385 + k * 30), (900, 1385 + k * 30), CY, 4, 14)
    label(d, (830, 1485), "AAR PAAR HAWA", WH, 22, IB, "mm")
    save(im, "ig_cd29_climate")

def ig_cd29_centre():
    im, d = base()
    office(d, 150, 1050, L=420, Hh=100, glow=True)
    label(d, (360, 885), "LE CORBUSIER CENTRE", GOLD, 24, IB, "mm")
    # cake / date card
    d.rectangle([700, 905, 900, 1050], fill=WH, outline=GOLD, width=4); d.rectangle([700, 905, 900, 945], fill=RED)
    d.text((800, 925), "OCT 2008", font=F(IB, 22), fill=WH, anchor="mm"); d.text((800, 1000), "6", font=F(ANTON, 64), fill=NAVY, anchor="mm")
    # lower band: table + chair + sketches
    d.rectangle([180, 1400, 420, 1418], fill=JUTE, outline=WH, width=2)
    for x in (195, 400): d.line([(x, 1418), (x, 1490)], fill=WH, width=5)
    d.rectangle([470, 1405, 530, 1425], fill=STONE, outline=WH); d.line([(475, 1425), (470, 1490)], fill=WH, width=4); d.line([(525, 1425), (530, 1490)], fill=WH, width=4)
    d.line([(525, 1405), (535, 1360)], fill=WH, width=4)
    drawing_sheet(d, 770, 1420, w=200, h=130)
    save(im, "ig_cd29_centre")

def ig_cd29_free():
    im, d = base()
    office(d, 200, 1050, L=460, Hh=100, glow=True)
    for k, x in enumerate((720, 790, 860)): human(d, x, 1050, 55, GOLD if k == 1 else WH)
    # lower band: ticket FREE
    d.rounded_rectangle([330, 1370, 750, 1480], radius=16, fill=GOLD, outline=WH, width=4)
    for y in (1395, 1425, 1455): d.ellipse([320, y - 8, 336, y + 8], fill=NAVY); d.ellipse([744, y - 8, 760, y + 8], fill=NAVY)
    d.text((540, 1425), "ENTRY FREE", font=F(ANTON, 54), fill=NAVY, anchor="mm")
    save(im, "ig_cd29_free")

def ig_cd29_ask():
    im, d = base()
    office(d, 230, 1050, L=420, Hh=100, glow=True)
    for k in range(3): human(d, 400 + k * 140, 1495, 110, GOLD if k == 1 else WH)
    save(im, "ig_cd29_ask")

# ---------------- db18 Levels +0.00 (paper) ----------------
def level_tag(d, x, y, txt, col=INKC, size=28, left=False):
    """Section level symbol: small filled triangle on the line + value."""
    d.polygon([(x - 14, y - 22), (x + 14, y - 22), (x, y)], fill=col)
    d.line([(x - 40, y), (x + 40, y)], fill=col, width=3)
    plab(d, (x - 50 if left else x + 50, y - 12), txt, size, col, "rm" if left else "lm", ANTON)

def house_section(d, x0, x1, gy, plinth=36, storey=150, floors=1, tiles=True):
    """Section: ground line, plinth, floor slab(s), walls. Returns y of ground FFL."""
    ffl = gy - plinth
    d.rectangle([x0 - 120, gy, x1 + 120, gy + 6], fill=INKC)                       # ground/road
    for k in range(0, int(x1 - x0 + 240), 24): d.line([(x0 - 120 + k, gy + 6), (x0 - 132 + k, gy + 18)], fill=INKC, width=2)
    d.rectangle([x0, ffl, x1, gy], fill=(205, 200, 190), outline=INKC, width=3)    # plinth
    if tiles: d.rectangle([x0, ffl - 6, x1, ffl], fill=TILE)
    for f in range(floors):
        top = ffl - storey * (f + 1)
        d.rectangle([x0, top, x0 + 18, ffl - storey * f - 6], fill=(180, 120, 100), outline=INKC)
        d.rectangle([x1 - 18, top, x1, ffl - storey * f - 6], fill=(180, 120, 100), outline=INKC)
        d.rectangle([x0 - 10, top - 18, x1 + 10, top], fill=(205, 200, 190), outline=INKC, width=3)
    return ffl

def ig_db18_hook():
    im, d = paper()
    ffl = house_section(d, 330, 750, 1040, plinth=40, storey=130)
    level_tag(d, 820, ffl, "+0.00", RED2, 34)
    d.line([(150, 1040), (300, 1040)], fill=INKC, width=3)
    plab(d, (225, 1010), "ZAMEEN?", 26, INKC, "mm", ANTON)
    # lower band: big cross on "zameen = 0"
    plab(d, (420, 1420), "ZAMEEN = 0", 50, INKC, "mm", ANTON)
    d.line([(270, 1450), (570, 1390)], fill=RED2, width=8)
    plab(d, (780, 1420), "FFL = 0", 50, BLU, "mm", ANTON)
    save(im, "ig_db18_hook")

def ig_db18_datum():
    im, d = paper()
    # upper band: one reference line, heights measured from it
    d.line([(160, 1030), (920, 1030)], fill=RED2, width=5)
    plab(d, (170, 1052), "DATUM (reference)", 22, RED2, "lm", ANTON)
    for x, h in ((300, 60), (460, 110), (620, 150), (780, 90)):
        arrow(d, (x, 1030), (x, 1030 - h), BLU, 4, 14); arrow(d, (x, 1030 - h), (x, 1030), BLU, 4, 14)
        d.line([(x - 30, 1030 - h), (x + 30, 1030 - h)], fill=INKC, width=3)
    # lower band: measuring tape from one zero
    d.rectangle([220, 1395, 860, 1445], fill=(250, 220, 90), outline=INKC, width=4)
    for k in range(17): d.line([(240 + k * 37, 1395), (240 + k * 37, 1415 if k % 4 else 1430)], fill=INKC, width=3)
    plab(d, (240, 1475), "0", 34, RED2, "mm", ANTON)
    save(im, "ig_db18_datum")

def ig_db18_ffl():
    im, d = paper()
    ffl = house_section(d, 300, 780, 1040, plinth=46, storey=130)
    level_tag(d, 860, ffl, "+0.00 FFL", BLU, 30)
    human(d, 540, ffl - 6, 80, INKC)
    # lower band: zoom: finished floor top surface
    d.rectangle([260, 1440, 820, 1490], fill=(205, 200, 190), outline=INKC, width=3)
    d.rectangle([260, 1420, 820, 1440], fill=TILE, outline=INKC, width=2)
    for x in range(260, 820, 70): d.line([(x, 1420), (x, 1440)], fill=INKC, width=2)
    arrow(d, (540, 1360), (540, 1415), BLU, 5, 16)
    plab(d, (560, 1370), "finished floor ka TOP", 24, BLU, "lm", ANTON)
    save(im, "ig_db18_ffl")

def ig_db18_minus():
    im, d = paper()
    ffl = house_section(d, 440, 800, 1045, plinth=60, storey=110)
    level_tag(d, 870, ffl, "+0.00", BLU, 30)
    level_tag(d, 250, 1045, "-0.45", RED2, 30, left=True)
    d.line([(400, ffl), (400, 1045)], fill=RED2, width=3)
    for y in (ffl, 1045): d.line([(388, y), (412, y)], fill=RED2, width=3)
    plab(d, (380, ffl + 30), "45 cm", 22, RED2, "rm", ANTON)
    plab(d, (250, 1075), "ROAD", 20, INKC, "mm", ANTON)
    # lower band: number line
    d.line([(220, 1420), (860, 1420)], fill=INKC, width=4)
    for x, t, c in ((300, "-0.45", RED2), (560, "0.00", BLU), (820, "+3.30", INKC)):
        d.line([(x, 1400), (x, 1440)], fill=c, width=6); plab(d, (x, 1475), t, 30, c, "mm", ANTON)
    plab(d, (430, 1380), "neeche = minus", 22, RED2, "mm")
    save(im, "ig_db18_minus")

def ig_db18_plinth():
    im, d = paper()
    ffl = house_section(d, 360, 760, 1045, plinth=60, storey=110)
    # rain + water stopped at plinth
    for x in range(180, 900, 60):
        for k in range(2): d.line([(x + k * 25, 880 + k * 30), (x - 8 + k * 25, 900 + k * 30)], fill=WATER, width=3)
    d.rectangle([150, 1030, 355, 1045], fill=WATER)
    arrow(d, (260, 1022), (340, 1022), WATER, 4, 12)
    d.line([(350, 1000), (370, 1030)], fill=RED2, width=5); d.line([(370, 1000), (350, 1030)], fill=RED2, width=5)
    # lower band: min 45 cm dimension
    d.rectangle([420, 1360, 660, 1480], fill=(205, 200, 190), outline=INKC, width=4)
    d.line([(700, 1360), (700, 1480)], fill=RED2, width=4)
    for y in (1360, 1480): d.line([(685, y), (715, y)], fill=RED2, width=4)
    plab(d, (730, 1420), "min 45 cm", 30, RED2, "lm", ANTON)
    plab(d, (540, 1420), "PLINTH", 30, INKC, "mm", ANTON)
    save(im, "ig_db18_plinth")

def ig_db18_slab():
    im, d = paper()
    # upper band: zoomed floor build-up
    d.rectangle([200, 990, 880, 1050], fill=(205, 200, 190), outline=INKC, width=4)
    plab(d, (540, 1020), "SLAB", 26, INKC, "mm", ANTON)
    d.rectangle([200, 955, 880, 990], fill=(225, 220, 205), outline=INKC, width=2)
    plab(d, (540, 972), "masala (bedding)", 20, INKC, "mm")
    d.rectangle([200, 935, 880, 955], fill=TILE, outline=INKC, width=2)
    for x in range(200, 880, 85): d.line([(x, 935), (x, 955)], fill=INKC, width=2)
    level_tag(d, 930, 935, "FFL", BLU, 26)
    level_tag(d, 930, 990, "SLAB", RED2, 22)
    d.line([(910, 935), (910, 990)], fill=INKC, width=2)
    # lower band: two arrows with labels
    plab(d, (330, 1400), "FFL", 46, BLU, "mm", ANTON); plab(d, (330, 1455), "tiles ke upar", 22, INKC, "mm")
    plab(d, (750, 1400), "SLAB", 46, RED2, "mm", ANTON); plab(d, (750, 1455), "thoda neeche", 22, INKC, "mm")
    plab(d, (540, 1420), "vs", 44, INKC, "mm", ANTON)
    save(im, "ig_db18_slab")

def ig_db18_upper():
    im, d = paper()
    ffl = house_section(d, 330, 750, 1050, plinth=30, storey=75, floors=2)
    level_tag(d, 830, ffl, "+0.00", BLU, 26)
    level_tag(d, 830, ffl - 75, "+3.30", BLU, 26)
    level_tag(d, 830, ffl - 150, "+6.60", INKC, 22)
    d.line([(260, ffl), (260, ffl - 75)], fill=RED2, width=3)
    for y in (ffl, ffl - 75): d.line([(248, y), (272, y)], fill=RED2, width=3)
    plab(d, (250, ffl - 38), "3.30", 22, RED2, "rm", ANTON)
    # lower band: sum
    plab(d, (540, 1420), "0.00 + 3.30 = +3.30", 46, INKC, "mm", ANTON)
    plab(d, (540, 1475), "floor to floor height (example)", 22, INKC, "mm")
    save(im, "ig_db18_upper")

def ig_db18_symbol():
    im, d = paper()
    # upper band: section line with symbol
    d.line([(200, 1000), (560, 1000)], fill=INKC, width=4)
    level_tag(d, 420, 1000, "+0.00", BLU, 34)
    plab(d, (380, 1045), "SECTION", 22, INKC, "mm", ANTON)
    # plan spot level in a box
    d.rectangle([640, 900, 900, 1040], outline=INKC, width=6)
    d.line([(700, 960), (720, 980)], fill=INKC, width=3); d.line([(720, 960), (700, 980)], fill=INKC, width=3)
    d.rectangle([735, 950, 870, 990], outline=BLU, width=3); plab(d, (802, 970), "+0.00", 26, BLU, "mm", ANTON)
    plab(d, (770, 1060), "PLAN", 22, INKC, "mm", ANTON)
    # lower band: two symbols big
    d.polygon([(330, 1390), (390, 1390), (360, 1430)], fill=INKC); d.line([(280, 1430), (440, 1430)], fill=INKC, width=4)
    d.rectangle([640, 1385, 840, 1445], outline=BLU, width=4); plab(d, (740, 1415), "+3.30", 34, BLU, "mm", ANTON)
    save(im, "ig_db18_symbol")

def ig_db18_pay():
    im, d = paper()
    ffl = house_section(d, 330, 750, 1055, plinth=50, storey=65, floors=2)
    for y, t in ((1055, "-0.45"), (ffl, "+0.00"), (ffl - 65, "+3.30"), (ffl - 130, "+6.60")):
        c = RED2 if t == "-0.45" else BLU
        d.line([(760, y), (885, y)], fill=c, width=2); plab(d, (895, y + (4 if t == "-0.45" else -6)), t, 24, c, "lm", ANTON)
    d.line([(250, ffl), (760, ffl)], fill=RED2, width=2)
    # lower band: tick
    d.line([(440, 1420), (510, 1480)], fill=GREEN, width=14); d.line([(510, 1480), (650, 1360)], fill=GREEN, width=14)
    save(im, "ig_db18_pay")

def ig_db18_save():
    im, d = paper()
    ffl = house_section(d, 360, 720, 1050, plinth=36, storey=120)
    level_tag(d, 800, ffl, "+0.00", BLU, 30)
    # lower band: bookmark + next topic hint (bed outline)
    d.polygon([(470, 1350), (610, 1350), (610, 1495), (540, 1450), (470, 1495)], fill=BLU)
    d.rectangle([700, 1370, 860, 1480], outline=INKC, width=4); d.rectangle([710, 1380, 850, 1410], outline=INKC, width=3)
    save(im, "ig_db18_save")

# ---------------- ae17 Aranya incremental housing (blueprint) ----------------
def plot_lines(d, x0, gy, w=150):
    for k in range(0, int(w), 16): d.line([(x0 + k, gy), (x0 + k + 8, gy)], fill=GOLD, width=4)
    d.line([(x0, gy), (x0, gy - 8)], fill=GOLD, width=4); d.line([(x0 + w, gy), (x0 + w, gy - 8)], fill=GOLD, width=4)

def grow_house(d, x0, gy, stage, w=150, col=WH):
    """stage 0 plot, 1 plinth, 2 + core, 3 + one room, 4 + second room, 5 + upper floor."""
    plot_lines(d, x0, gy, w)
    c = w * 0.28; r1 = w * 0.41
    if stage >= 1: d.rectangle([x0, gy - 16, x0 + w, gy], fill=CONC, outline=col, width=2)
    if stage >= 2: d.rectangle([x0 + w - c, gy - 76, x0 + w, gy - 16], fill=CY, outline=col, width=2)
    if stage >= 3: d.rectangle([x0, gy - 86, x0 + r1, gy - 16], fill=BRICK, outline=col, width=2)
    if stage >= 4: d.rectangle([x0 + r1, gy - 86, x0 + w - c, gy - 16], fill=BRICK, outline=col, width=2)
    if stage >= 5: d.rectangle([x0, gy - 150, x0 + w - c, gy - 86], fill=(200, 110, 75), outline=col, width=2)

def ig_ae17_hook():
    im, d = base()
    grow_house(d, 300, 1050, 3, w=220)
    for y in (900, 960): d.line([(300, y), (520, y)], fill=DIM, width=2)
    d.rectangle([300, 880, 520, 965], outline=DIM, width=2)
    for k in range(0, 220, 20): d.line([(300 + k, 880), (300 + k + 10, 880)], fill=GOLD, width=3)
    label(d, (410, 850 + 30), "?", GOLD, 34, ANTON, "mm")
    # trophy
    d.polygon([(700, 900), (800, 900), (785, 980), (715, 980)], fill=GOLD, outline=WH)
    d.rectangle([735, 980, 765, 1020], fill=GOLD); d.rectangle([705, 1020, 795, 1045], fill=GOLD, outline=WH)
    label(d, (750, 1060), "INAAM", GOLD, 24, IB, "mm")
    # lower band: half built vs full
    grow_house(d, 260, 1495, 2, w=160); label(d, (340, 1370), "ADHOORA", WH, 26, IB, "mm")
    arrow(d, (460, 1450), (600, 1450), GOLD, 6, 20)
    grow_house(d, 650, 1495, 4, w=160); label(d, (730, 1370), "BADHTA", GOLD, 26, IB, "mm")
    save(im, "ig_ae17_hook")

def ig_ae17_indore():
    im, d = base()
    # upper band: township of small houses, varied stages
    for k in range(5):
        grow_house(d, 150 + k * 160, 1050, [3, 4, 2, 5, 4][k], w=140)
    label(d, (540, 885), "ARANYA · INDORE", GOLD, 26, IB, "mm")
    # lower band: two family groups
    for k in range(3): human(d, 270 + k * 60, 1495, 100, WH)
    for k in range(3): human(d, 690 + k * 60, 1495, 100, GOLD)
    label(d, (330, 1365), "GARIB", WH, 24, IB, "mm"); label(d, (750, 1365), "MIDDLE CLASS", GOLD, 24, IB, "mm")
    save(im, "ig_ae17_indore")

def ig_ae17_kit():
    im, d = base()
    # upper band: the 4 things, built left to right
    for k, (st, t) in enumerate(((0, "PLOT"), (1, "PLINTH"), (2, "CORE"), (3, "1 KAMRA"))):
        x = 150 + k * 205; grow_house(d, x, 1030, st, w=160)
        label(d, (x + 80, 1060), t, GOLD if k == 3 else WH, 22, IB, "mm")
    for k in range(3): label(d, (150 + k * 205 + 182, 990), "+", GOLD, 34, ANTON, "mm")
    # lower band: core detail: toilet + tap
    d.rectangle([380, 1360, 520, 1490], fill=CY, outline=WH, width=3)
    d.ellipse([415, 1420, 485, 1470], outline=NAVY, width=5); d.rectangle([425, 1385, 475, 1415], outline=NAVY, width=4)
    label(d, (450, 1345), "", WH, 10)
    d.line([(600, 1380), (700, 1380)], fill=WH, width=8); d.line([(700, 1380), (700, 1420)], fill=WH, width=8)
    for k in range(3): d.ellipse([694, 1432 + k * 18, 706, 1444 + k * 18], fill=WATER)
    label(d, (650, 1485), "TOILET + PAANI", WH, 22, IB, "mm")
    save(im, "ig_ae17_kit")

def ig_ae17_grow():
    im, d = base()
    for k, st in enumerate((3, 4, 5)):
        x = 170 + k * 270; grow_house(d, x, 1050, st, w=190)
        label(d, (x + 95, 875), ["SAAL 1", "SAAL 5", "SAAL 10"][k], DIM, 22, IB, "mm")
    for k in range(2): arrow(d, (370 + k * 270, 990), (430 + k * 270, 990), GOLD, 5, 16)
    # lower band: coins -> bricks
    for k in range(4): d.ellipse([260 + k * 22, 1430 - k * 14, 320 + k * 22, 1460 - k * 14], fill=GOLD, outline=NAVY, width=2)
    arrow(d, (420, 1420), (560, 1420), WH, 5, 18)
    for r in range(3):
        for c in range(4 - r): d.rectangle([620 + c * 62 + r * 31, 1460 - r * 34, 676 + c * 62 + r * 31, 1490 - r * 34], fill=BRICK, outline=WH, width=2)
    label(d, (370, 1495), "jab paisa aaye", DIM, 22, IB, "mm")
    save(im, "ig_ae17_grow")

def ig_ae17_core():
    im, d = base()
    # upper band: section: plinth + core with pipes to drain, rooms added above dashed
    gy = 1050
    d.line([(150, gy), (930, gy)], fill=DIM, width=4)
    d.rectangle([220, gy - 20, 860, gy], fill=CONC, outline=WH, width=2)
    d.rectangle([700, 920, 860, gy - 20], fill=CY, outline=WH, width=3)
    d.line([(780, gy - 20), (780, gy + 10)], fill=WATER, width=6)
    for k in range(0, 400, 20): d.line([(240 + k, 920), (250 + k, 920)], fill=DIM, width=3)
    for x in (240, 460, 680):
        for k in range(0, 110, 20): d.line([(x, gy - 22 - k), (x, gy - 32 - k)], fill=DIM, width=3)
    label(d, (450, 890), "baad mein: kuch bhi", DIM, 22, IB, "mm")
    label(d, (780, 890), "PEHLE SE", GOLD, 22, IB, "mm")
    # lower band: drainage line under row of houses
    d.line([(180, 1470), (900, 1470)], fill=WATER, width=8)
    for k in range(4):
        x = 230 + k * 175; d.rectangle([x, 1370, x + 120, 1440], outline=WH, width=3); d.line([(x + 100, 1440), (x + 100, 1470)], fill=WATER, width=5)
    save(im, "ig_ae17_core")

def ig_ae17_court():
    im, d = base()
    # upper band: plan: cluster of houses round a courtyard, narrow lanes
    d.rectangle([380, 920, 700, 1030], fill=(40, 90, 60), outline=WH, width=2)
    label(d, (540, 975), "AANGAN", WH, 24, IB, "mm")
    for k in range(5):
        d.rectangle([300 + k * 96, 880, 380 + k * 96, 915], fill=BRICK, outline=WH, width=2)
        d.rectangle([300 + k * 96, 1035, 380 + k * 96, 1065], fill=BRICK, outline=WH, width=2)
    d.rectangle([180, 880, 270, 1065], fill=(48, 62, 84)); label(d, (225, 975), "GALI", WH, 20, IB, "mm")
    human(d, 470, 1025, 40, GOLD); human(d, 600, 1025, 40, WH)
    # lower band: kids + neighbours
    for k in range(2): human(d, 330 + k * 70, 1495, 70, GOLD)
    d.ellipse([480, 1460, 510, 1490], fill=WH)
    for k in range(2): human(d, 700 + k * 80, 1495, 110, WH)
    save(im, "ig_ae17_court")

def ig_ae17_numbers():
    im, d = base()
    for c in range(9):
        grow_house(d, 150 + c * 88, 1050, [3, 4, 5, 2, 4, 5, 3, 4, 5][c], w=74)
    # lower band: people
    for k in range(9): human(d, 190 + k * 88, 1495, 95, GOLD if k % 3 == 1 else WH)
    save(im, "ig_ae17_numbers")

def ig_ae17_award():
    im, d = base()
    for k, (x, t) in enumerate(((330, "AGA KHAN"), (750, "PRITZKER 2018"))):
        d.polygon([(x - 60, 890), (x + 60, 890), (x + 45, 980), (x - 45, 980)], fill=GOLD, outline=WH)
        d.rectangle([x - 15, 980, x + 15, 1015], fill=GOLD); d.rectangle([x - 55, 1015, x + 55, 1040], fill=GOLD, outline=WH)
        label(d, (x, 1060), t, GOLD if k else WH, 24, IB, "mm")
    # lower band: India + 1st
    d.rectangle([380, 1370, 700, 1480], outline=WH, width=3)
    d.rectangle([380, 1370, 700, 1406], fill=(255, 153, 51)); d.rectangle([380, 1444, 700, 1480], fill=(19, 136, 8))
    d.ellipse([522, 1407, 558, 1443], outline=NAVY, width=3)
    label(d, (800, 1425), "1st", GOLD, 44, ANTON, "mm")
    save(im, "ig_ae17_award")

def ig_ae17_pay():
    im, d = base()
    for k, st in enumerate((1, 2, 3, 4, 5)):
        grow_house(d, 130 + k * 170, 1050, st, w=140)
    for k in range(4): arrow(d, (275 + k * 170, 900), (295 + k * 170, 900), GOLD, 4, 12)
    # lower band: frame with arrows outward = room to grow
    d.rectangle([440, 1380, 640, 1470], outline=GOLD, width=5)
    for a, b in (((640, 1425), (760, 1425)), ((540, 1380), (540, 1340)), ((440, 1425), (320, 1425))): arrow(d, a, b, CY, 5, 16)
    save(im, "ig_ae17_pay")

def ig_ae17_ask():
    im, d = base()
    grow_house(d, 380, 1050, 5, w=320)
    for k in range(3): human(d, 400 + k * 140, 1495, 110, GOLD if k == 1 else WH)
    save(im, "ig_ae17_ask")

if __name__ == "__main__":
    which = sys.argv[1:] or ["cd29", "db18", "ae17"]
    for k, f in list(globals().items()):
        if k.startswith("ig_") and any(k.startswith(f"ig_{w}_") for w in which): f()
