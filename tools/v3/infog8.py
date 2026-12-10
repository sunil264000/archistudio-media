"""Plates for cd28 (Government College of Art), db17 (roof plan + terrace slope), ae16 (Lotus Temple).
python3 tools/v3/infog8.py cd28|db17|ae16
Graphics stay in the plate bands (orig y 860-1060 and 1345-1500); headlines come from the overlay."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infog import *   # base, label, arrow, human, save, colours, fonts, paper, plab, PAPER, INKC, RED2
from infog7 import museum_elev, BRICK, CONC, STONE, NAVY, BLU, SUN, COOLF

WATER = (70, 150, 220); MARBLE = (236, 236, 230); GREEN = (90, 170, 110)

# ---------------- cd28 Government College of Art (blueprint) ----------------
def book(d, cx, cy, w=230, h=120, col=WH):
    d.polygon([(cx, cy - h / 2 + 10), (cx - w / 2, cy - h / 2), (cx - w / 2, cy + h / 2), (cx, cy + h / 2 + 10)], fill=(40, 90, 60), outline=col)
    d.polygon([(cx, cy - h / 2 + 10), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx, cy + h / 2 + 10)], fill=(40, 90, 60), outline=col)
    d.line([(cx, cy - h / 2 + 10), (cx, cy + h / 2 + 10)], fill=col, width=4)
    for k in range(4):
        y = cy - h / 2 + 30 + k * 22
        d.line([(cx - w / 2 + 20, y), (cx - 20, y + 4)], fill=(200, 220, 200), width=3)
        d.line([(cx + 20, y + 4), (cx + w / 2 - 20, y)], fill=(200, 220, 200), width=3)

def palette(d, cx, cy, r=70):
    d.ellipse([cx - r, cy - r * 0.75, cx + r, cy + r * 0.75], fill=(200, 160, 110), outline=WH, width=3)
    d.ellipse([cx + r * 0.25, cy + r * 0.1, cx + r * 0.55, cy + r * 0.4], fill=(10, 18, 34))
    for k, c in enumerate((RED, GOLD, CY, GREEN, WH)):
        a = math.radians(200 + k * 32); x = cx + r * 0.6 * math.cos(a); y = cy + r * 0.45 * math.sin(a)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=c)

def easel(d, cx, gy, h=120, canvas=GOLD):
    d.line([(cx, gy - h), (cx - h * 0.35, gy)], fill=STONE, width=5); d.line([(cx, gy - h), (cx + h * 0.35, gy)], fill=STONE, width=5)
    d.line([(cx, gy - h * 0.9), (cx, gy)], fill=STONE, width=4)
    d.rectangle([cx - h * 0.3, gy - h * 0.95, cx + h * 0.3, gy - h * 0.5], fill=canvas, outline=WH, width=3)

def school_facade(d, x0, gy, L=420, Hh=130, col=BRICK):
    d.rectangle([x0, gy - Hh, x0 + L, gy], fill=col, outline=WH, width=3)
    for k in range(6):
        ax = x0 + 25 + k * (L - 50) / 6; aw = (L - 50) / 6 - 14
        d.rectangle([ax, gy - 80, ax + aw, gy], fill=(10, 18, 34))
        d.pieslice([ax, gy - 80 - aw / 2, ax + aw, gy - 80 + aw / 2], 180, 360, fill=(10, 18, 34))
    d.polygon([(x0 - 10, gy - Hh), (x0 + L + 10, gy - Hh), (x0 + L - 20, gy - Hh - 26), (x0 + 20, gy - Hh - 26)], fill=(120, 60, 40), outline=WH)

def portrait(d, cx, cy, s=60, col=WH):
    d.rectangle([cx - s, cy - s * 1.1, cx + s, cy + s * 1.1], outline=GOLD, width=5)
    d.ellipse([cx - s * 0.32, cy - s * 0.75, cx + s * 0.32, cy - s * 0.1], outline=col, width=4)
    d.arc([cx - s * 0.7, cy - s * 0.05, cx + s * 0.7, cy + s * 1.3], 180, 360, fill=col, width=4)

def hills(d, x0, x1, gy, col=(40, 80, 70)):
    pts = [(x0, gy)]
    for k in range(9): pts.append((x0 + (x1 - x0) * (k + 0.5) / 9, gy - (60 if k % 2 else 130) - (k % 3) * 15)); pts.append((x0 + (x1 - x0) * (k + 1) / 9, gy - 40))
    pts.append((x1, gy)); d.polygon(pts, fill=col, outline=WH)

def ig_cd28_hook():
    im, d = base()
    book(d, 400, 965); palette(d, 720, 965)
    arrow(d, (540, 965), (630, 965), GOLD, 6, 20)
    label(d, (400, 1050), "JUNGLE BOOK", WH, 26, IB, "mm")
    # lower band: Lahore -> Chandigarh
    d.ellipse([255, 1405, 285, 1435], fill=WH); label(d, (270, 1470), "LAHORE", WH, 30, IB, "mm")
    d.ellipse([795, 1405, 825, 1435], fill=GOLD); label(d, (810, 1470), "CHANDIGARH", GOLD, 30, IB, "mm")
    for k in range(0, 24, 2): d.line([(300 + k * 20, 1420), (300 + (k + 1) * 20, 1420)], fill=CY, width=5)
    label(d, (540, 1380), "?", GOLD, 44, ANTON, "mm")
    save(im, "ig_cd28_hook")

def ig_cd28_mayo():
    im, d = base()
    school_facade(d, 160, 1050)
    label(d, (370, 885), "MAYO SCHOOL OF ART", WH, 24, IB, "mm")
    portrait(d, 790, 960, 62)
    label(d, (790, 1050), "LOCKWOOD KIPLING", GOLD, 24, IB, "mm")
    # lower band: family link
    label(d, (330, 1395), "LOCKWOOD", WH, 32, ANTON, "mm"); label(d, (750, 1395), "RUDYARD", GOLD, 32, ANTON, "mm")
    arrow(d, (430, 1395), (650, 1395), CY, 5, 18)
    label(d, (330, 1450), "pita · founder principal", DIM, 22, IB, "mm"); label(d, (750, 1450), "beta · Jungle Book", DIM, 22, IB, "mm")
    save(im, "ig_cd28_mayo")

def ig_cd28_split():
    im, d = base()
    # upper band: border line between Lahore and Amritsar
    for y in range(870, 1060, 24): d.line([(540, y), (540, y + 12)], fill=RED, width=6)
    label(d, (330, 885), "PAKISTAN", DIM, 26, IB, "mm"); label(d, (750, 885), "INDIA", DIM, 26, IB, "mm")
    school_facade(d, 220, 1050, L=230, Hh=90)
    label(d, (335, 1060), "", WH, 10)
    d.ellipse([735, 975, 765, 1005], fill=WH); label(d, (750, 1035), "AMRITSAR", WH, 26, IB, "mm")
    # lower band: arrow blocked at the border
    arrow(d, (250, 1420), (500, 1420), WH, 6, 20)
    d.line([(540, 1360), (540, 1490)], fill=RED, width=8)
    d.line([(585, 1385), (645, 1455)], fill=RED, width=8); d.line([(645, 1385), (585, 1455)], fill=RED, width=8)
    label(d, (800, 1420), "SCHOOL", WH, 32, ANTON, "mm"); label(d, (800, 1465), "wahin reh gaya", DIM, 22, IB, "mm")
    save(im, "ig_cd28_split")

def ig_cd28_shimla():
    im, d = base()
    hills(d, 150, 930, 1055)
    d.rectangle([505, 935, 575, 985], fill=BRICK, outline=WH, width=3); d.polygon([(495, 935), (585, 935), (540, 905)], fill=(120, 60, 40), outline=WH)
    label(d, (540, 885), "SHIMLA", GOLD, 28, IB, "mm")
    # lower band: calendar page
    d.rectangle([420, 1350, 660, 1495], fill=WH, outline=GOLD, width=4)
    d.rectangle([420, 1350, 660, 1395], fill=RED)
    d.text((540, 1372), "AUGUST 1951", font=F(IB, 24), fill=WH, anchor="mm")
    d.text((540, 1448), "16", font=F(ANTON, 70), fill=NAVY, anchor="mm")
    easel(d, 800, 1495, 130)
    save(im, "ig_cd28_shimla")

def ig_cd28_sector10():
    im, d = base()
    museum_elev(d, 150, 1050, L=330, Hh=95, lift=40)
    label(d, (315, 885), "MUSEUM", WH, 24, IB, "mm")
    d.rectangle([560, 960, 930, 1050], fill=BRICK, outline=GOLD, width=4)
    for x in range(580, 920, 45): d.rectangle([x, 975, x + 30, 1015], fill=(250, 230, 160))
    label(d, (745, 935), "COLLEGE OF ART", GOLD, 24, IB, "mm")
    human(d, 530, 1050, 60, WH)
    # lower band: sector grid with 10 highlighted
    for r in range(2):
        for c in range(6):
            x, y = 230 + c * 105, 1355 + r * 75
            hl = (r, c) == (0, 2)
            d.rectangle([x, y, x + 90, y + 62], fill=GOLD if hl else (30, 46, 72), outline=WH if hl else DIM, width=3)
    d.text((230 + 2 * 105 + 45, 1386), "10", font=F(ANTON, 36), fill=NAVY, anchor="mm")
    save(im, "ig_cd28_sector10")

def ig_cd28_complex():
    im, d = base()
    # upper band: site plan: museum square + college block + green + linking path
    d.rectangle([180, 890, 900, 1050], outline=DIM, width=2)
    d.rectangle([220, 905, 400, 1035], fill=(60, 80, 110), outline=WH, width=3); label(d, (310, 970), "MUSEUM", WH, 22, IB, "mm")
    d.rectangle([640, 905, 870, 960], fill=BRICK, outline=WH, width=3); d.rectangle([800, 960, 870, 1035], fill=BRICK, outline=WH, width=3)
    label(d, (720, 932), "COLLEGE", WH, 22, IB, "mm")
    d.ellipse([450, 930, 600, 1030], fill=(40, 90, 60), outline=WH, width=2)
    for k in range(0, 12, 2): d.line([(400 + k * 20, 1000), (400 + (k + 1) * 20, 1000)], fill=GOLD, width=5)
    for k in range(0, 4, 2): d.line([(600 + k * 10, 935), (600 + (k + 1) * 10, 935)], fill=GOLD, width=5)
    # lower band: equation
    d.rectangle([240, 1385, 400, 1455], fill=(60, 80, 110), outline=WH, width=3)
    label(d, (460, 1420), "+", WH, 50, ANTON, "mm")
    d.rectangle([520, 1385, 680, 1455], fill=BRICK, outline=WH, width=3)
    label(d, (740, 1420), "=", WH, 50, ANTON, "mm")
    d.ellipse([790, 1370, 880, 1470], outline=GOLD, width=6); label(d, (835, 1420), "1", GOLD, 44, ANTON, "mm")
    save(im, "ig_cd28_complex")

def ig_cd28_studio():
    im, d = base()
    # upper band: studio section with high windows, light rays, easels
    gy = 1055
    d.line([(160, gy), (920, gy)], fill=DIM, width=4)
    d.rectangle([200, 885, 880, gy], outline=WH, width=4)
    for x in range(230, 860, 90): d.rectangle([x, 892, x + 60, 925], fill=(250, 230, 160))
    for x in range(260, 860, 90):
        d.polygon([(x - 20, 925), (x + 20, 925), (x + 70, gy - 4), (x + 10, gy - 4)], fill=(48, 62, 84))
    for x in (330, 560, 780): easel(d, x, gy, 95, canvas=(250, 230, 160))
    # lower band: palette + brush
    palette(d, 420, 1420, 80)
    d.line([(600, 1480), (760, 1370)], fill=STONE, width=8); d.polygon([(760, 1370), (790, 1345), (775, 1385)], fill=GOLD)
    save(im, "ig_cd28_studio")

def ig_cd28_journey():
    im, d = base()
    pts = [(220, 1000, "LAHORE", "1875", WH), (540, 920, "SHIMLA", "1951", WH), (860, 1000, "CHD", "1962", GOLD)]
    for (x1, y1, *_), (x2, y2, *_) in zip(pts, pts[1:]):
        for k in range(0, 20, 2):
            d.line([(x1 + (x2 - x1) * k / 20, y1 + (y2 - y1) * k / 20), (x1 + (x2 - x1) * (k + 1) / 20, y1 + (y2 - y1) * (k + 1) / 20)], fill=CY, width=5)
    for x, y, n, t, c in pts:
        d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=c, outline=NAVY, width=3)
        label(d, (x, y + 45 if y > 960 else y - 40), n, c, 28, IB, "mm")
        label(d, (x, y - 42 if y > 960 else y + 45), t, GOLD, 26, ANTON, "mm")
    # lower band: bar 1875 ... 1962
    d.line([(220, 1430), (860, 1430)], fill=WH, width=5)
    for x, t in ((220, "1875"), (751, "1951"), (860, "1962")):
        d.line([(x, 1405), (x, 1455)], fill=GOLD, width=6); label(d, (x, 1485), t, GOLD, 28, ANTON, "mm")
    save(im, "ig_cd28_journey")

def ig_cd28_ask():
    im, d = base()
    palette(d, 540, 965, 90)
    for k, c in enumerate((GOLD, CY, RED)): easel(d, 330 + k * 210, 1495, 130, canvas=c)
    save(im, "ig_cd28_ask")

# ---------------- db17 Roof plan + terrace slope (paper) ----------------
def roof_plan(d, x0, y0, x1, y1, tank=True, mumty=True, w=10):
    d.rectangle([x0, y0, x1, y1], outline=INKC, width=w)                  # parapet outer
    d.rectangle([x0 + 18, y0 + 18, x1 - 18, y1 - 18], outline=INKC, width=3)   # parapet inner line
    if mumty:
        mx0, my0 = x0 + 30, y0 + 30
        d.rectangle([mx0, my0, mx0 + 110, my0 + 70], fill=(225, 220, 205), outline=INKC, width=5)
        for k in range(1, 6): d.line([(mx0 + k * 18, my0 + 6), (mx0 + k * 18, my0 + 64)], fill=INKC, width=2)
    if tank:
        tx0 = x1 - 130; d.rectangle([tx0, y0 + 30, tx0 + 90, y0 + 90], fill=(205, 225, 240), outline=BLU, width=5)

def outlet(d, x, y, col=INKC, r=14, blocked=False):
    d.ellipse([x - r, y - r, x + r, y + r], fill=PAPER, outline=col, width=5); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col)
    if blocked: d.line([(x - r - 8, y - r - 8), (x + r + 8, y + r + 8)], fill=RED2, width=7); d.line([(x + r + 8, y - r - 8), (x - r - 8, y + r + 8)], fill=RED2, width=7)

def slab_section(d, x0, x1, y, fall=0, col=INKC, thick=26):
    d.polygon([(x0, y), (x1, y + fall), (x1, y + fall + thick), (x0, y + thick)], fill=(205, 200, 190), outline=col)
    d.rectangle([x0 - 26, y - 70, x0, y + thick], fill=(180, 120, 100), outline=col); d.rectangle([x1, y + fall - 70, x1 + 26, y + fall + thick], fill=(180, 120, 100), outline=col)

def ig_db17_hook():
    im, d = paper()
    slab_section(d, 220, 860, 990)
    d.ellipse([430, 975, 650, 998], fill=WATER)
    for x in (480, 540, 600):
        for k in range(3): d.line([(x - 30 + k * 18, 890 + k * 20), (x - 36 + k * 18, 905 + k * 20)], fill=WATER, width=4)
    plab(d, (540, 1052), "PAANI RUKA", 30, RED2, "mm", ANTON)
    roof_plan(d, 330, 1355, 750, 1495, tank=False, mumty=False)
    d.ellipse([470, 1395, 610, 1455], fill=WATER)
    save(im, "ig_db17_hook")

def ig_db17_what():
    im, d = paper()
    roof_plan(d, 230, 880, 850, 1055)
    plab(d, (305, 1012), "MUMTY", 22, INKC, "mm", ANTON); plab(d, (765, 1012), "TANKI", 22, BLU, "mm", ANTON)
    plab(d, (540, 975), "PARAPET (chaaron taraf)", 22, INKC, "mm", ANTON); arrow(d, (540, 990), (540, 1030), INKC, 3, 10)
    # lower band: eye looking down
    d.ellipse([470, 1355, 610, 1405], outline=INKC, width=5); d.ellipse([522, 1362, 558, 1398], fill=INKC)
    for x in (480, 540, 600): arrow(d, (x, 1415), (x, 1490), INKC, 4, 14)
    save(im, "ig_db17_what")

def ig_db17_flat():
    im, d = paper()
    slab_section(d, 200, 880, 950, fall=60)
    arrow(d, (300, 930), (780, 980), BLU, 5, 18)
    plab(d, (540, 1060), "(slope bada karke dikhaya)", 20, INKC, "mm")
    # lower band: spirit level tilted
    d.rounded_rectangle([340, 1400, 740, 1450], radius=10, outline=INKC, width=5, fill=(250, 248, 240))
    d.rounded_rectangle([500, 1410, 580, 1440], radius=12, outline=INKC, width=3, fill=(200, 230, 150))
    d.ellipse([548, 1415, 572, 1435], fill=PAPER, outline=INKC, width=2)
    save(im, "ig_db17_flat")

def ig_db17_ratio():
    im, d = paper()
    # upper band: triangle 1 m run, 1 cm drop (exaggerated)
    d.polygon([(220, 930), (860, 930), (860, 1010)], fill=(205, 225, 240), outline=INKC)
    d.line([(220, 1045), (860, 1045)], fill=INKC, width=3)
    for x in (220, 860): d.line([(x, 1035), (x, 1055)], fill=INKC, width=3)
    plab(d, (540, 1030), "1 METRE", 26, INKC, "mm", ANTON)
    d.line([(900, 930), (900, 1010)], fill=RED2, width=4); plab(d, (950, 970), "1 cm", 26, RED2, "mm", ANTON)
    # lower band: scale ratio
    d.rectangle([260, 1390, 820, 1440], outline=INKC, width=4)
    for k in range(11): d.line([(260 + k * 56, 1390), (260 + k * 56, 1415 if k % 5 else 1440)], fill=INKC, width=3)
    plab(d, (540, 1475), "1 : 100", 34, BLU, "mm", ANTON)
    save(im, "ig_db17_ratio")

def fall_arrows(d, x0, y0, x1, y1, outs, n=4, col=BLU):
    for ox, oy in outs:
        for k in range(n):
            sx = x0 + 60 + k * (x1 - x0 - 120) / max(1, n - 1); sy = y0 + 60 if oy > (y0 + y1) / 2 else y1 - 60
            sx = sx * 0.5 + (x0 + x1) / 2 * 0.5 if len(outs) > 1 else sx
            ex = sx + (ox - sx) * 0.7; ey = sy + (oy - sy) * 0.7
            arrow(d, (sx, sy), (ex, ey), col, 4, 14)

def ig_db17_arrows():
    im, d = paper()
    x0, y0, x1, y1 = 230, 880, 850, 1055
    roof_plan(d, x0, y0, x1, y1, tank=False, mumty=False)
    outs = [(x0 + 45, y1 - 40), (x1 - 45, y1 - 40)]
    for ox, oy in outs: outlet(d, ox, oy)
    for sx in (330, 430, 540):
        arrow(d, (sx, 920), (sx - 60, 990), BLU, 4, 14)
    for sx in (650, 750):
        arrow(d, (sx, 920), (sx + 50, 990), BLU, 4, 14)
    # lower band: legend
    arrow(d, (300, 1420), (420, 1420), BLU, 5, 18); plab(d, (440, 1420), "= paani kidhar", 26, INKC, "lm")
    outlet(d, 780, 1420); plab(d, (780, 1470), "OUTLET", 22, INKC, "mm", ANTON)
    save(im, "ig_db17_arrows")

def ig_db17_pipe():
    im, d = paper()
    x0, y0, x1, y1 = 220, 880, 860, 1055
    d.rectangle([x0, y0, x1, y1], outline=INKC, width=8)
    for k in range(1, 3):
        x = x0 + k * (x1 - x0) / 3
        for y in range(y0, y1, 16): d.line([(x, y), (x, y + 8)], fill=INKC, width=2)
    for k in range(3):
        cx = x0 + (k + 0.5) * (x1 - x0) / 3
        plab(d, (cx, 940), "~40 m²", 26, INKC, "mm", ANTON); outlet(d, cx, 1010)
    # lower band: pipe cross-section 100 mm
    d.ellipse([470, 1360, 610, 1500], outline=INKC, width=8); d.ellipse([490, 1380, 590, 1480], fill=(205, 225, 240))
    d.line([(470, 1430), (610, 1430)], fill=RED2, width=3); plab(d, (700, 1430), "100 mm", 32, RED2, "lm", ANTON)
    save(im, "ig_db17_pipe")

def ig_db17_two():
    im, d = paper()
    x0, y0, x1, y1 = 230, 880, 850, 1055
    roof_plan(d, x0, y0, x1, y1, tank=False, mumty=False)
    outlet(d, x0 + 45, y1 - 40, blocked=True); outlet(d, x1 - 45, y1 - 40, col=GREEN)
    for sx in (360, 480, 600, 720): arrow(d, (sx, 930), (sx + 90, 990), BLU, 4, 14)
    # lower band: leaf blocking vs open
    d.ellipse([300, 1380, 400, 1470], outline=INKC, width=6); d.ellipse([315, 1400, 395, 1450], fill=(120, 160, 80))
    plab(d, (350, 1490), "BAND", 22, RED2, "mm", ANTON)
    d.ellipse([680, 1380, 780, 1470], outline=INKC, width=6)
    arrow(d, (730, 1360), (730, 1440), BLU, 5, 18); plab(d, (730, 1490), "CHALU", 22, GREEN, "mm", ANTON)
    save(im, "ig_db17_two")

def ig_db17_pay():
    im, d = paper()
    x0, y0, x1, y1 = 230, 880, 850, 1055
    roof_plan(d, x0, y0, x1, y1, tank=True, mumty=True)
    outs = [(x0 + 45, y1 - 40), (x1 - 45, y1 - 40)]
    for ox, oy in outs: outlet(d, ox, oy)
    for sx in (420, 500): arrow(d, (sx, 960), (sx - 90, 1010), BLU, 4, 14)
    for sx in (580, 660): arrow(d, (sx, 960), (sx + 90, 1010), BLU, 4, 14)
    # lower band: section, water running off to the pipe + tick
    slab_section(d, 260, 760, 1400, fall=30)
    d.rectangle([786, 1430, 806, 1500], fill=(205, 225, 240), outline=INKC)
    d.line([(860, 1430), (890, 1465), (950, 1385)], fill=GREEN, width=10)
    save(im, "ig_db17_pay")

def ig_db17_save():
    im, d = paper()
    roof_plan(d, 300, 895, 780, 1045, tank=False, mumty=False)
    outlet(d, 340, 1005); outlet(d, 740, 1005)
    for sx in (460, 540, 620): arrow(d, (sx, 930), (sx + (-80 if sx < 540 else 80 if sx > 540 else 0), 990), BLU, 4, 14)
    # lower band: level marker teaser
    d.line([(300, 1440), (780, 1440)], fill=INKC, width=4)
    d.polygon([(520, 1440), (560, 1440), (540, 1410)], fill=INKC)
    plab(d, (600, 1405), "+0.00", 34, RED2, "lm", ANTON)
    save(im, "ig_db17_save")

# ---------------- ae16 Lotus Temple (blueprint) ----------------
def petal(d, cx, gy, w, h, fill=MARBLE, outline=NAVY, lean=0.0):
    """Pointed petal elevation: full width at the base, curving in to a sharp tip."""
    L, R = [], []
    for k in range(31):
        t = k / 30; hw = w / 2 * (1 - t ** 1.7) ** 0.75 * (1 + 0.18 * math.sin(math.pi * t))
        x = cx + lean * h * t * t; y = gy - h * t
        L.append((x - hw, y)); R.append((x + hw, y))
    d.polygon(L + R[::-1], fill=fill, outline=outline)

def lotus_elev(d, cx, gy, s=1.0, fill=MARBLE):
    """Simplified elevation: podium, outer flared petals, middle ring, inner tall petals."""
    d.rectangle([cx - 300 * s, gy - 14 * s, cx + 300 * s, gy], fill=(190, 150, 120))
    for k in (-2, -1, 0, 1, 2):   # inner tall
        petal(d, cx + k * 48 * s, gy - 14 * s, 90 * s, 170 * s, fill, lean=k * 0.05)
    for k in (-3, -1, 1, 3):      # middle
        petal(d, cx + k * 60 * s, gy - 14 * s, 120 * s, 120 * s, (225, 225, 218), lean=k * 0.06)
    for k in (-1, 1):             # outer flared (entrance)
        petal(d, cx + k * 230 * s, gy - 14 * s, 150 * s, 80 * s, (215, 215, 208), lean=k * 0.4)

def ig_ae16_hook():
    im, d = base()
    # upper band: petal cut: thick grey concrete band + thin white marble skin (quarter ellipse)
    cx, gy = 700, 1050
    def q(rx, ry): return [(cx - rx * math.cos(math.pi / 2 * t / 40), gy - ry * math.sin(math.pi / 2 * t / 40)) for t in range(41)]
    d.polygon(q(330, 180) + q(318, 172)[::-1], fill=MARBLE)
    d.polygon(q(318, 172) + q(280, 140)[::-1], fill=CONC, outline=WH)
    label(d, (300, 890), "MARBLE (chaadar)", WH, 26, IB, "mm"); arrow(d, (330, 910), (408, 950), WH, 3, 12)
    label(d, (640, 1010), "CONCRETE", GOLD, 32, ANTON, "mm"); arrow(d, (560, 1005), (470, 990), GOLD, 4, 14)
    # lower band: slab comparison
    d.rectangle([260, 1400, 500, 1412], fill=MARBLE); label(d, (380, 1450), "chaadar", WH, 26, IB, "mm")
    d.rectangle([600, 1370, 840, 1430], fill=CONC, outline=WH, width=3); label(d, (720, 1460), "structure", GOLD, 26, IB, "mm")
    save(im, "ig_ae16_hook")

def ig_ae16_petals():
    im, d = base()
    # upper band: 9 groups of 3 petals on a ring (front ones lower)
    cx, cy = 540, 960
    order = sorted(range(9), key=lambda g: math.sin(2 * math.pi * g / 9 + math.pi / 2))
    for g in order:
        a = 2 * math.pi * g / 9 + math.pi / 2
        x, y = cx + 330 * math.cos(a), cy + 78 * math.sin(a) + 20
        for j in (-1, 0, 1): petal(d, x + j * 24, y + 20, 30, 62 if j == 0 else 50, GOLD if g == 0 else MARBLE)
    # lower band: 3 x 9 = 27
    for j in range(3): petal(d, 260 + j * 45, 1480, 40, 90, GOLD)
    label(d, (420, 1440), "x 9 =", WH, 44, ANTON, "mm")
    label(d, (640, 1440), "27", GOLD, 80, ANTON, "mm")
    save(im, "ig_ae16_petals")

def ig_ae16_shell():
    im, d = base()
    petal(d, 540, 1055, 300, 185, CONC, WH)
    for t in (0.2, 0.45, 0.7):
        y = 1055 - 185 * t; x = 540 - 150 * (1 - t) ** 0.5
        arrow(d, (x - 10, y - 40), (x + 10, y + 30), GOLD, 4, 14)
        x2 = 540 + 150 * (1 - t) ** 0.5; arrow(d, (x2 + 10, y - 40), (x2 - 10, y + 30), GOLD, 4, 14)
    # lower band: egg
    d.ellipse([480, 1350, 600, 1500], outline=WH, width=5, fill=(230, 220, 200))
    arrow(d, (540, 1330), (540, 1365), GOLD, 5, 16)
    label(d, (720, 1430), "patla, par mazboot", WH, 26, IB, "lm")
    save(im, "ig_ae16_shell")

def ig_ae16_cast():
    im, d = base()
    petal(d, 540, 1040, 300, 165, CONC, WH)
    for x in range(400, 690, 30): d.line([(x, 1055), (x, 1040 - 165 * max(0, 1 - ((x - 540) / 150) ** 2) ** 0.5 + 8)], fill=(190, 140, 80), width=4)
    d.line([(360, 1055), (720, 1055)], fill=(190, 140, 80), width=8)
    label(d, (820, 905), "SITE PE", GOLD, 26, ANTON, "mm")
    # lower band: bare concrete texture inside
    d.rectangle([300, 1360, 780, 1490], fill=CONC, outline=WH, width=3)
    import random; rnd = random.Random(16)
    for _ in range(160):
        x = rnd.randint(305, 775); y = rnd.randint(1365, 1485); d.point((x, y), fill=(110, 115, 125))
    for x in range(300, 780, 80): d.line([(x, 1360), (x, 1490)], fill=(125, 130, 140), width=2)
    save(im, "ig_ae16_cast")

def ig_ae16_marble():
    im, d = base()
    petal(d, 540, 1055, 300, 185, MARBLE, NAVY)
    for t in range(1, 6):
        y = 1055 - 185 * t / 6; half = 150 * (1 - (t / 6) ** 2) ** 0.6
        d.line([(540 - half, y), (540 + half, y)], fill=(170, 170, 165), width=2)
    for x in range(-100, 101, 50): d.line([(540 + x, 1055), (540 + x * 0.3, 900)], fill=(170, 170, 165), width=2)
    # lower band: Greece -> India
    d.ellipse([255, 1405, 285, 1435], fill=WH); label(d, (270, 1470), "GREECE", WH, 30, IB, "mm")
    d.ellipse([795, 1405, 825, 1435], fill=GOLD); label(d, (810, 1470), "DELHI", GOLD, 30, IB, "mm")
    arrow(d, (300, 1420), (775, 1420), CY, 6, 22)
    save(im, "ig_ae16_marble")

def ig_ae16_air():
    im, d = base()
    gy = 1060
    lotus_elev(d, 540, gy, 0.8)
    for x in (300, 780):
        arrow(d, (x - (60 if x < 540 else -60), gy - 8), (x + (60 if x < 540 else -60), gy - 8), CY, 5, 18)
    arrow(d, (540, 960), (540, 880), RED, 6, 20)
    arrow(d, (480, 1000), (520, 950), (255, 150, 90), 4, 14); arrow(d, (600, 1000), (560, 950), (255, 150, 90), 4, 14)
    # lower band: chimney icon
    d.rectangle([500, 1380, 580, 1495], fill=BRICK, outline=WH, width=3)
    for k in range(3): arrow(d, (540 + (k - 1) * 18, 1470), (540 + (k - 1) * 18, 1360), RED, 3, 12)
    label(d, (300, 1440), "THANDI ANDAR", CY, 26, ANTON, "mm"); label(d, (780, 1440), "GARAM BAHAR", RED, 26, ANTON, "mm")
    save(im, "ig_ae16_air")

def ig_ae16_pools():
    im, d = base()
    cx, cy = 540, 965
    for g in range(9):
        a = 2 * math.pi * g / 9 - math.pi / 2
        x, y = cx + 150 * math.cos(a), cy + 72 * math.sin(a)
        d.ellipse([x - 42, y - 20, x + 42, y + 20], fill=WATER, outline=WH, width=2)
    d.ellipse([cx - 70, cy - 40, cx + 70, cy + 40], fill=MARBLE, outline=NAVY, width=3)
    # lower band: elevation reflected in water
    lotus_elev(d, 540, 1420, 0.42)
    d.rectangle([300, 1422, 780, 1500], fill=(40, 90, 150))
    for y in range(1435, 1495, 14): d.line([(360, y), (720, y)], fill=(90, 150, 210), width=2)
    save(im, "ig_ae16_pools")

def ig_ae16_pay():
    im, d = base()
    lotus_elev(d, 540, 1060, 0.85)
    # lower band: curve + wind icons
    d.arc([230, 1370, 430, 1530], 180, 360, fill=GOLD, width=8); label(d, (330, 1485), "TAAKAT", GOLD, 26, ANTON, "mm")
    for k in range(3): d.arc([620 + k * 20, 1370 + k * 22, 820 + k * 20, 1420 + k * 22], 200, 340, fill=CY, width=5)
    label(d, (740, 1485), "HAWA", CY, 26, ANTON, "mm")
    save(im, "ig_ae16_pay")

def ig_ae16_ask():
    im, d = base()
    lotus_elev(d, 540, 1060, 0.85)
    human(d, 880, 1060, 60, WH)
    for k in range(3): human(d, 400 + k * 140, 1495, 110, GOLD if k == 1 else WH)
    save(im, "ig_ae16_ask")

if __name__ == "__main__":
    which = sys.argv[1:] or ["cd28", "db17", "ae16"]
    for k, f in list(globals().items()):
        if k.startswith("ig_") and any(k.startswith(f"ig_{w}_") for w in which): f()
