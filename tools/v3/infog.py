"""Full-frame infographic plates (1080x1920) for v3 reels: blueprint style, used as photo plates.
python3 tools/v3/infog.py  -> writes r3d/ig_*.jpg"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{ROOT}/pipeline/fx")
from fx import F, ANTON, IK, IB, IS
W, H = 1080, 1920
GOLD = (255, 196, 54); CY = (90, 210, 255); RED = (255, 90, 80); WH = (240, 244, 250); DIM = (120, 140, 170)

def base(seed=0):
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.zeros((H, W, 3), np.float32)
    g[..., 0] = 10 + 14 * (1 - yy / H); g[..., 1] = 18 + 22 * (1 - yy / H); g[..., 2] = 34 + 40 * (1 - yy / H)
    im = Image.fromarray(g.astype(np.uint8)); d = ImageDraw.Draw(im)
    for x in range(0, W, 54): d.line([(x, 0), (x, H)], fill=(30, 46, 72), width=1)
    for y in range(0, H, 54): d.line([(0, y), (W, y)], fill=(30, 46, 72), width=1)
    return im, d

def arrow(d, a, b, col, w=6, head=22):
    d.line([a, b], fill=col, width=w); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45)); p2 = (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))
    d.polygon([b, p1, p2], fill=col)

def label(d, xy, s, col=WH, size=40, font=IB, anchor="la"):
    if abs(xy[0] - W / 2) < 1 and xy[1] in (230, 340, 360, 370): return   # headline comes from the overlay
    d.text(xy, s, font=F(font, size), fill=col, anchor=anchor, stroke_width=3, stroke_fill=(8, 14, 26))

def human(d, x, ground, h, col=WH):
    head = h * 0.13; d.ellipse([x - head / 2, ground - h, x + head / 2, ground - h + head], outline=col, width=3)
    d.line([(x, ground - h + head), (x, ground - h * 0.45)], fill=col, width=3)
    d.line([(x, ground - h * 0.45), (x - h * 0.12, ground)], fill=col, width=3); d.line([(x, ground - h * 0.45), (x + h * 0.12, ground)], fill=col, width=3)
    d.line([(x - h * 0.15, ground - h * 0.7), (x + h * 0.15, ground - h * 0.7)], fill=col, width=3)

def save(im, name):
    im = im.filter(ImageFilter.SMOOTH); im.save(f"{ROOT}/r3d/{name}.jpg", quality=92); print("IG", name)

def ig_openhand_scale():
    im, d = base(); ground = 1500; px = 1100 / 28   # px per metre
    d.line([(60, ground), (W - 60, ground)], fill=DIM, width=3)
    x = 640; top = ground - 26 * px
    d.rectangle([x - 8, ground - 12 * px, x + 8, ground], fill=(150, 160, 175))
    hand = [(-6, 0), (-6.5, 4), (-8.5, 9.5), (-7.2, 10.2), (-5.2, 7), (-4.4, 12.5), (-2.8, 12.6), (-2.2, 7.8), (-1, 13.4), (0.8, 13.3), (0.8, 7.8), (2.2, 12.6), (3.8, 12.2), (3.2, 7), (5.6, 9.8), (7, 8.6), (5.4, 3.2), (4.2, 0)]
    s = px * 14 / 13.4; pts = [(x + hx * s * 0.9, ground - 12 * px - hy * s) for hx, hy in hand]
    d.polygon(pts, fill=(255, 196, 54), outline=(255, 230, 150))
    for yy, t in ((ground, "0"), (ground - 12 * px, "12 m"), (top, "26 m")):
        d.line([(170, yy), (230, yy)], fill=GOLD, width=4); label(d, (240, yy - 24), t, GOLD, 40)
    d.line([(200, ground), (200, top)], fill=GOLD, width=3)
    human(d, 900, ground, 1.7 * px, CY); label(d, (860, ground + 20), "insaan 1.7 m", CY, 34)
    label(d, (W / 2, 230), "OPEN HAND", WH, 96, ANTON, "ma"); label(d, (W / 2, 340), "haath 14 m · ~50 ton · hawa se ghoomta", GOLD, 40, IB, "ma")
    save(im, "ig_openhand_scale")

def ig_highcourt_section():
    im, d = base(); y0 = 1250
    d.line([(60, y0), (W - 60, y0)], fill=DIM, width=3)
    d.rectangle([140, y0 - 420, 940, y0], outline=WH, width=5)            # office block
    for i in range(5): d.line([(140, y0 - 84 * (i + 1)), (940, y0 - 84 * (i + 1))], fill=(70, 90, 120), width=2)
    d.rectangle([140, y0 - 430, 940, y0 - 420], fill=WH)                  # lower roof
    # parasol roof: row of shallow arches
    for i in range(5):
        x0 = 100 + i * 176; d.arc([x0, y0 - 640, x0 + 176, y0 - 520], 180, 360, fill=GOLD, width=6)
    d.rectangle([90, y0 - 585, 990, y0 - 570], fill=GOLD)
    for x in (150, 540, 930): d.line([(x, y0 - 570), (x, y0 - 430)], fill=GOLD, width=6)
    for k in range(3): arrow(d, (60, y0 - 500 + k * 22), (1010, y0 - 500 + k * 22), CY, 4, 18)
    for k in range(4): arrow(d, (260 + k * 150, 520), (200 + k * 150, y0 - 650), (255, 170, 60), 5, 20)
    label(d, (W / 2, 230), "DO CHHATEIN", WH, 110, ANTON, "ma")
    label(d, (W / 2, 360), "upar chhatri dhoop rokti hai", GOLD, 42, IB, "ma")
    label(d, (W / 2, y0 - 500 - 70), "hawa ka raasta", CY, 38, IB, "ma"); label(d, (W / 2, y0 + 40), "neeche: court rooms + offices", WH, 38, IB, "ma")
    save(im, "ig_highcourt_section")

def ig_shadows_plan():
    im, d = base(); cx, cy = W / 2, 1000; s = 300
    d.rectangle([cx - s, cy - s, cx + s, cy + s], outline=WH, width=4)
    for side in ("E", "S", "W"):
        for k in range(9):
            o = -s + k * (2 * s / 8)
            if side == "S": d.line([(cx + o, cy + s), (cx + o, cy + s + 60)], fill=GOLD, width=8)
            if side == "E": d.line([(cx + s, cy + o), (cx + s + 60, cy + o)], fill=GOLD, width=8)
            if side == "W": d.line([(cx - s, cy + o), (cx - s - 60, cy + o)], fill=GOLD, width=8)
    d.arc([cx - 470, cy - 120, cx + 470, cy + 820], 200, 340, fill=(255, 170, 60), width=0)
    d.arc([cx - 470, cy + 0, cx + 470, cy + 900], 0, 180, fill=(255, 170, 60), width=6)
    d.ellipse([cx - 30, cy + 870, cx + 30, cy + 930], fill=(255, 190, 70))
    label(d, (cx, cy - s - 90), "N  · khula", CY, 46, IB, "ma"); arrow(d, (cx, cy - s - 30), (cx, cy - s - 150), CY, 5)
    label(d, (cx, cy + s + 90), "S", GOLD, 46, IB, "ma"); label(d, (cx + s + 90, cy - 20), "E", GOLD, 46); label(d, (cx - s - 130, cy - 20), "W", GOLD, 46)
    label(d, (cx, cy + 960), "suraj ka raasta: E → S → W", (255, 190, 90), 38, IB, "ma")
    label(d, (W / 2, 230), "TOWER OF SHADOWS", WH, 92, ANTON, "ma"); label(d, (W / 2, 340), "plan: teen taraf sun-breakers", GOLD, 42, IB, "ma")
    save(im, "ig_shadows_plan")

def ig_secretariat_blocks():
    im, d = base(); y = 980; x0, x1 = 60, 1020
    for i in range(6):
        a = x0 + i * (x1 - x0) / 6 + 4; b = x0 + (i + 1) * (x1 - x0) / 6 - 4
        d.rectangle([a, y - 260, b, y], fill=(170, 175, 185), outline=WH, width=3)
        for f in range(8): d.line([(a, y - 32 * (f + 1)), (b, y - 32 * (f + 1))], fill=(90, 100, 120), width=2)
    for i in range(1, 6):
        xj = x0 + i * (x1 - x0) / 6; d.line([(xj, y - 300), (xj, y + 20)], fill=RED, width=4)
    label(d, (W / 2, y - 360), "6 blocks · 5 expansion joints", RED, 42, IB, "ma")
    arrow(d, (W / 2, y + 90), (x1, y + 90), GOLD, 5); arrow(d, (W / 2, y + 90), (x0, y + 90), GOLD, 5)
    label(d, (W / 2, y + 120), "254 m", GOLD, 110, ANTON, "ma")
    human(d, 1000, y, 260 / 42 * 1.7, CY)
    label(d, (W / 2, 230), "SECRETARIAT", WH, 110, ANTON, "ma"); label(d, (W / 2, 360), "42 m ooncha · 8 manzil", GOLD, 44, IB, "ma")
    save(im, "ig_secretariat_blocks")

def ig_assembly_section():
    im, d = base(); y0 = 1350; cx = W / 2
    d.rectangle([90, y0 - 330, 990, y0], outline=WH, width=4)
    for i in range(10): d.line([(130 + i * 85, y0 - 330), (130 + i * 85, y0)], fill=(80, 100, 130), width=3)   # hypostyle columns
    # hyperbolic chamber
    pts_l, pts_r = [], []
    for k in range(41):
        t = k / 40; yy = y0 - t * 820; r = 230 - 120 * math.sin(math.pi * min(1, t * 1.15)) ** 1.2 + 40 * t
        pts_l.append((cx - r, yy)); pts_r.append((cx + r, yy))
    d.line(pts_l, fill=GOLD, width=7); d.line(pts_r, fill=GOLD, width=7)
    d.line([pts_l[-1], (pts_r[-1][0], pts_r[-1][1] - 60)], fill=GOLD, width=7)
    for k in range(5): arrow(d, (cx - 120 + k * 60, y0 - 900), (cx - 140 + k * 60, y0 - 360), (255, 220, 120), 3, 16)
    d.arc([cx - 230, y0 - 120, cx + 230, y0 + 40], 180, 360, fill=CY, width=5)
    label(d, (cx, y0 - 180), "assembly chamber", CY, 36, IB, "ma"); label(d, (cx + 260, y0 - 760), "skylight", (255, 220, 120), 36)
    label(d, (W / 2, 230), "HYPERBOLIC TOWER", WH, 92, ANTON, "ma"); label(d, (W / 2, 340), "section: roshni upar se andar", GOLD, 42, IB, "ma")
    save(im, "ig_assembly_section")

def ig_periphery():
    im, d = base(); cx, cy = W / 2, 1000
    for r, col, t in ((420, (60, 160, 90), "periphery belt"), (190, GOLD, "Chandigarh")):
        d.ellipse([cx - r, cy - r * 1.2, cx + r, cy + r * 1.2], outline=col, width=8 if r < 300 else 5)
    for k in range(0, 360, 12):
        a = math.radians(k); d.line([(cx + 230 * math.cos(a), cy + 276 * math.sin(a)), (cx + 400 * math.cos(a), cy + 480 * math.sin(a))], fill=(40, 110, 60), width=3)
    label(d, (cx, cy - 20), "CHANDIGARH", GOLD, 60, ANTON, "ma"); label(d, (cx, cy - 600), "controlled belt · 1952", (120, 220, 140), 44, IB, "ma")
    label(d, (cx - 470, cy + 560), "Mohali", WH, 44); label(d, (cx + 300, cy - 560), "Panchkula", WH, 44)
    label(d, (W / 2, 230), "INVISIBLE DEEWAR", WH, 104, ANTON, "ma")
    save(im, "ig_periphery")

def ig_edict():
    im, d = base(); cx = W / 2
    d.rounded_rectangle([150, 560, 930, 1360], 30, outline=GOLD, width=6)
    label(d, (cx, 610), "EDICT OF CHANDIGARH", GOLD, 64, ANTON, "ma")
    for i, s in enumerate(["personal statues ka zamana gaya", "parks mein koi statue nahi", "yaad = bronze plaque", "sheher khud monument"]):
        label(d, (180, 768 + i * 130), "OK" if i >= 2 else "NO", RED if i < 2 else CY, 44, IK)
        label(d, (300, 768 + i * 130), s, WH, 44)
    label(d, (W / 2, 230), "RULE BOOK", WH, 120, ANTON, "ma")
    save(im, "ig_edict")

def ig_rose():
    im, d = base(); cx = W / 2
    for i, (n, t) in enumerate((("1967", "shuru hua"), ("30 ACRE", "phailav"), ("50,000+", "gulab ke paudhe"))):
        y = 620 + i * 330; d.rounded_rectangle([140, y, 940, y + 260], 30, outline=(255, 120, 150), width=5)
        label(d, (cx, y + 30), n, (255, 150, 170), 120, ANTON, "ma"); label(d, (cx, y + 180), t, WH, 44, IB, "ma")
    label(d, (W / 2, 230), "ROSE GARDEN", WH, 120, ANTON, "ma"); label(d, (W / 2, 370), "Sector 16 · Asia ka sabse bada", GOLD, 44, IB, "ma")
    save(im, "ig_rose")

def ig_chair_auction():
    im, d = base(); cx = W / 2
    # simple generic chair line drawing (V-legs + cane seat) - not a copy of any specific artwork
    x, y = cx, 1050
    d.line([(x - 220, y + 260), (x + 40, y - 60)], fill=GOLD, width=16); d.line([(x + 220, y + 260), (x - 40, y - 60)], fill=GOLD, width=16)
    d.rounded_rectangle([x - 240, y - 40, x + 240, y + 30], 14, outline=WH, width=8)
    for k in range(-220, 230, 24): d.line([(x + k, y - 36), (x + k, y + 26)], fill=(200, 180, 140), width=2)
    d.rounded_rectangle([x - 200, y - 330, x + 200, y - 150], 14, outline=WH, width=8)
    for k in range(-180, 190, 24): d.line([(x + k, y - 326), (x + k, y - 154)], fill=(200, 180, 140), width=2)
    d.line([(x - 200, y - 150), (x - 220, y - 40)], fill=GOLD, width=10); d.line([(x + 200, y - 150), (x + 220, y - 40)], fill=GOLD, width=10)
    label(d, (cx, 560), "₹1.14 CRORE", (120, 230, 140), 120, ANTON, "ma"); label(d, (cx, 700), "ek jodi kursi · Chicago auction", WH, 42, IB, "ma")
    label(d, (W / 2, 230), "KABAAD → HERITAGE", WH, 92, ANTON, "ma")
    save(im, "ig_chair_auction")

def ig_daynight():
    im, d = base(); cx, cy = W / 2, 1000
    d.line([(100, cy), (W - 100, cy)], fill=DIM, width=4)
    d.arc([cx - 380, cy - 380, cx + 380, cy + 380], 180, 360, fill=GOLD, width=10)
    d.arc([cx - 380, cy - 380, cx + 380, cy + 380], 0, 180, fill=CY, width=10)
    for k in range(13):
        a = math.pi + k * math.pi / 12; x, y = cx + 380 * math.cos(a), cy + 380 * math.sin(a)
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=GOLD)
    d.ellipse([cx - 50, cy - 430, cx + 50, cy - 330], fill=GOLD); d.ellipse([cx - 40, cy + 340, cx + 40, cy + 420], outline=CY, width=8)
    label(d, (cx, cy - 520), "DIN · 12 GHANTE", GOLD, 56, ANTON, "ma"); label(d, (cx, cy + 470), "RAAT · 12 GHANTE", CY, 56, ANTON, "ma")
    label(d, (cx, cy + 600), "24 ghante ka rhythm", WH, 42, IB, "ma")
    save(im, "ig_daynight")

def ig_chair_timeline():
    im, d = base(); x = 200
    rows = (("1950s", "sarkari daftar ke liye bani", WH), ("80s-90s", "kabaad mein nikali", RED), ("2000s", "auction houses tak", CY), ("2011", "bechne pe rok", GOLD), ("AAJ", "crore mein bikti", (120, 230, 140)))
    d.line([(x, 560), (x, 1560)], fill=DIM, width=6)
    for i, (y0, t, c) in enumerate(rows):
        y = 580 + i * 230; d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=c)
        label(d, (x + 60, y - 50), y0, c, 76, ANTON); label(d, (x + 60, y + 40), t, WH, 40, IB)
    save(im, "ig_chair_timeline")

# ---------------- Drawing Basics plates (paper-drawing look) ----------------
PAPER = (238, 234, 224); INKC = (28, 32, 40); RED2 = (210, 60, 50)
def paper():
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill=(226, 222, 210), width=1)
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill=(226, 222, 210), width=1)
    return im, d
def plab(d, xy, s, size=40, col=INKC, anchor="la", font=IB): d.text(xy, s, font=F(font, size), fill=col, anchor=anchor)
def house_plan(d, ox, oy, s, thick=14):
    # 10 x 8 m house: living, bed, kitchen, toilet
    def wall(x0, y0, x1, y1): d.rectangle([ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s], fill=INKC)
    t = thick / s
    wall(0, 0, 10, t); wall(0, 8 - t, 10, 8); wall(0, 0, t, 8); wall(10 - t, 0, 10, 8)
    wall(6, 0, 6 + t, 3.2); wall(6, 4.2, 6 + t, 8); wall(6, 4.6, 10, 4.6 + t); wall(0, 5, 2.6, 5 + t); wall(3.6, 5, 6, 5 + t)
    for (x0, x1, y) in ((2, 4, 0), (7.5, 9, 0), (1.5, 3.5, 8), (7.2, 8.8, 8)):   # windows: gap + thin lines
        d.rectangle([ox + x0 * s, oy + y * s - thick, ox + x1 * s, oy + y * s + thick], fill=PAPER)
        for k in (-6, 0, 6): d.line([(ox + x0 * s, oy + y * s + k), (ox + x1 * s, oy + y * s + k)], fill=INKC, width=2)
    d.arc([ox + 2.6 * s - 1.0 * s, oy + 5 * s - 1.0 * s, ox + 2.6 * s + 1.0 * s, oy + 5 * s + 1.0 * s], 0, 90, fill=INKC, width=2)   # door swing
    d.rectangle([ox + 7 * s, oy + 5.4 * s, ox + 9.4 * s, oy + 7.6 * s], outline=INKC, width=2)            # bed
    d.rectangle([ox + 0.4 * s, oy + 0.4 * s, ox + 0.9 * s, oy + 3 * s], outline=INKC, width=2)            # kitchen counter
    for name, x, y in (("LIVING", 3, 2.4), ("BED", 8, 2.2), ("KITCHEN", 1.5, 6.5), ("TOILET", 4.5, 6.6)):
        plab(d, (ox + x * s, oy + y * s), name, 30, INKC, "mm")
def ig_db_plan():
    im, d = paper(); house_plan(d, 140, 640, 80)
    plab(d, (W / 2, 1360), "GROUND FLOOR PLAN   1:100", 40, INKC, "ma", ANTON)
    plab(d, (W / 2, 1430), "cut at 1.2 m, seen from above", 34, (90, 90, 90), "ma")
    save(im, "ig_db_plan")
def ig_db_cutline():
    im, d = paper(); house_plan(d, 140, 640, 80)
    y = 640 + 2.8 * 80; d.line([(80, y), (W - 80, y)], fill=RED2, width=5)
    for x in (80, W - 80):
        d.polygon([(x, y), (x - 18, y - 60), (x + 18, y - 60)], fill=RED2); plab(d, (x, y - 130), "A", 56, RED2, "ma", ANTON)
    plab(d, (W / 2, 1360), "SECTION LINE  A - A", 44, RED2, "ma", ANTON)
    save(im, "ig_db_cutline")
def ig_db_section():
    im, d = paper(); ox, oy, s = 140, 1250, 80
    d.rectangle([ox - 40, oy, ox + 10 * s + 40, oy + 20], fill=INKC)                         # ground
    for x0 in (0, 6, 10):
        d.rectangle([ox + x0 * s - 8, oy - 3.0 * s, ox + x0 * s + 8, oy], fill=INKC)            # cut walls
    d.rectangle([ox - 20, oy - 3.15 * s, ox + 10 * s + 20, oy - 3.0 * s], fill=INKC)           # cut slab
    for k in range(0, 10 * s, 24): d.line([(ox + k, oy - 3.15 * s), (ox + k + 12, oy - 3.0 * s)], fill=PAPER, width=2)
    d.rectangle([ox + 2 * s, oy - 2.1 * s, ox + 3.6 * s, oy - 0.9 * s], outline=(120, 120, 120), width=2)   # window beyond (thin)
    d.rectangle([ox + 7 * s, oy - 2.1 * s, ox + 7.9 * s, oy], outline=(120, 120, 120), width=2)              # door beyond
    for lvl, y in (("+0.00", oy), ("+3.00", oy - 3.0 * s)):
        d.line([(ox + 10 * s + 50, y), (ox + 10 * s + 110, y)], fill=INKC, width=2); plab(d, (ox + 10 * s + 60, y - 44), lvl, 30)
    plab(d, (W / 2, oy + 90), "SECTION A-A   1:100", 44, INKC, "ma", ANTON)
    plab(d, (W / 2, oy + 160), "moti line = kata hua · patli = peeche", 32, (90, 90, 90), "ma")
    save(im, "ig_db_section")
def ig_db_elevation():
    im, d = paper(); ox, oy, s = 140, 1200, 80
    d.line([(ox - 60, oy), (ox + 10 * s + 60, oy)], fill=INKC, width=6)
    d.rectangle([ox, oy - 3.2 * s, ox + 10 * s, oy], outline=INKC, width=4)
    d.polygon([(ox - 30, oy - 3.2 * s), (ox + 5 * s, oy - 5.0 * s), (ox + 10 * s + 30, oy - 3.2 * s)], outline=INKC, width=4)
    for x0 in (1.2, 6.6): d.rectangle([ox + x0 * s, oy - 2.3 * s, ox + (x0 + 1.8) * s, oy - 1.0 * s], outline=INKC, width=3)
    d.rectangle([ox + 4.2 * s, oy - 2.2 * s, ox + 5.4 * s, oy], outline=INKC, width=3)
    plab(d, (W / 2, oy + 70), "FRONT ELEVATION   1:100", 44, INKC, "ma", ANTON)
    for i, t in enumerate(("FRONT", "REAR", "LEFT", "RIGHT")):
        x = 150 + i * 200; d.rounded_rectangle([x, 520, x + 170, 600], 12, outline=INKC, width=3); plab(d, (x + 85, 540), t, 30, INKC, "ma")
    save(im, "ig_db_elevation")
def ig_db_lines():
    im, d = paper(); x0, x1 = 150, 930
    for i, (w, dash, name, note) in enumerate(((14, 0, "SABSE MOTI", "jo cut hua: diwar, slab"), (7, 0, "MEDIUM", "cut ke peeche dikhta"),
                                                (2, 0, "PATLI", "dimension, hatching"), (4, 1, "DASHED", "chhupa / upar: beam, loft"))):
        y = 560 + i * 260
        if dash:
            for k in range(x0, x1, 50): d.line([(k, y), (k + 28, y)], fill=INKC, width=w)
        else: d.line([(x0, y), (x1, y)], fill=INKC, width=w)
        plab(d, (x0, y + 30), name, 44, INKC, "la", ANTON); plab(d, (x0 + 330, y + 40), note, 34, (80, 80, 80))
    save(im, "ig_db_lines")
def ig_db_scale():
    im, d = paper(); cx = W / 2
    d.line([(140, 800), (940, 800)], fill=INKC, width=8)
    for k in range(9): d.line([(140 + k * 100, 780), (140 + k * 100, 820)], fill=INKC, width=3)
    plab(d, (cx, 700), "1 cm  =  1 m", 90, RED2, "ma", ANTON); plab(d, (cx, 850), "paper pe 8 cm  →  asli 8 m", 38, INKC, "ma")
    for i, (sc, use) in enumerate((("1:100", "plan"), ("1:50", "plan / section"), ("1:10", "detail"), ("1:5", "detail"))):
        y = 1040 + i * 130; d.rounded_rectangle([200, y, 880, y + 100], 16, outline=INKC, width=3)
        plab(d, (250, y + 22), sc, 52, INKC, "la", ANTON); plab(d, (520, y + 32), use, 38)
    save(im, "ig_db_scale")

# ---------------- India: Rani ki Vav + Jaali ----------------
def ig_vav_section():
    im, d = base(); x0, y0 = 90, 640
    for k in range(7):                                                       # 7 stepped levels going down
        x = x0 + k * 120; y = y0 + k * 120
        d.rectangle([x, y, x + 120, y + 14], fill=GOLD)
        d.rectangle([x + 100, y, x + 112, y + 120], fill=GOLD)
        for c in range(2): d.rectangle([x + 20 + c * 40, y - 100, x + 26 + c * 40, y], fill=(200, 170, 110))   # pillared pavilion
    d.rectangle([x0 + 7 * 120, y0 + 7 * 120 - 300, x0 + 7 * 120 + 80, y0 + 7 * 120 + 140], outline=CY, width=6)   # well shaft
    d.rectangle([x0 + 7 * 120 + 6, y0 + 7 * 120 + 40, x0 + 7 * 120 + 74, y0 + 7 * 120 + 134], fill=(40, 120, 200))
    label(d, (W / 2, 1640), "7 levels · neeche paani", GOLD, 46, IB, "ma"); label(d, (900, y0 + 7 * 120 - 360), "kuan", CY, 38, IB, "ma")
    save(im, "ig_vav_section")
def ig_vav_numbers():
    im, d = base(); cx = W / 2
    for i, (n, t) in enumerate((("11vi sadi", "Patan, Gujarat"), ("500+", "badi murtiyan"), ("2014", "UNESCO World Heritage"), ("₹100", "naye note pe"))):
        y = 520 + i * 300; d.rounded_rectangle([140, y, 940, y + 240], 28, outline=GOLD, width=5)
        label(d, (cx, y + 26), n, GOLD, 100, ANTON, "ma"); label(d, (cx, y + 160), t, WH, 42, IB, "ma")
    save(im, "ig_vav_numbers")
def ig_jaali_light():
    im, d = base(); wx = 300
    d.rectangle([wx, 420, wx + 60, 1500], fill=(190, 150, 100))
    for k in range(14):
        y = 470 + k * 74; d.ellipse([wx + 8, y, wx + 52, y + 44], fill=(20, 26, 40))
        d.polygon([(wx + 60, y + 10), (wx + 60, y + 34), (W - 60, y + 34 + 60), (W - 60, y + 10 - 60)], fill=(255, 220, 140, 60))
    for k in range(6): arrow(d, (80, 520 + k * 170), (wx - 20, 520 + k * 170), (255, 190, 70), 6, 22)
    label(d, (150, 420), "TEZ DHOOP", (255, 190, 70), 40, IB, "ma"); label(d, (760, 1560), "naram roshni + hawa", CY, 44, IB, "ma")
    save(im, "ig_jaali_light")
def ig_jaali_pattern():
    im, d = base(); cx, cy = W / 2, 1000
    d.arc([cx - 420, cy - 620, cx + 420, cy + 220], 180, 360, fill=GOLD, width=10)
    d.line([(cx - 420, cy - 200), (cx - 420, cy + 520)], fill=GOLD, width=10); d.line([(cx + 420, cy - 200), (cx + 420, cy + 520)], fill=GOLD, width=10)
    d.line([(cx - 420, cy + 520), (cx + 420, cy + 520)], fill=GOLD, width=10)
    for k in range(-6, 7):
        a = math.radians(90 + k * 13); r0 = 60; r1 = 360 + 40 * math.cos(k)
        d.line([(cx, cy + 480), (cx + r1 * math.cos(a) * 1.0, cy + 480 - r1 * 1.6 * math.sin(a))], fill=(220, 200, 150), width=6)
    for k in range(40):
        a = math.radians(30 + k * 3); r = 320 + 120 * math.sin(k * 1.7)
        d.ellipse([cx + r * math.cos(a) * (1 if k % 2 else -1) - 14, cy + 420 - r * 1.4 * math.sin(a) - 14, cx + r * math.cos(a) * (1 if k % 2 else -1) + 14, cy + 420 - r * 1.4 * math.sin(a) + 14], outline=(220, 200, 150), width=4)
    label(d, (cx, cy + 580), "ped wali jaali (simplified)", WH, 40, IB, "ma")
    save(im, "ig_jaali_pattern")

if __name__ == "__main__":
    os.makedirs(f"{ROOT}/r3d", exist_ok=True)
    for fn in (ig_openhand_scale, ig_highcourt_section, ig_shadows_plan, ig_secretariat_blocks, ig_assembly_section, ig_periphery, ig_edict, ig_rose, ig_chair_auction, ig_daynight, ig_chair_timeline, ig_db_plan, ig_db_cutline, ig_db_section, ig_db_elevation, ig_db_lines, ig_db_scale, ig_vav_section, ig_vav_numbers, ig_jaali_light, ig_jaali_pattern): fn()
