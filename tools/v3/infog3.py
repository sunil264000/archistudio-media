"""Plates for cd23 (Sector 22), db10 (Detailing), db11 (Wall section). python3 tools/v3/infog3.py [name ...]
Graphics stay in the plate bands (orig y 860-1060 and 1345-1500); headlines come from the overlay."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infog import *   # base, paper, label, plab, arrow, save, colours, fonts
from infog import PAPER, INKC, RED2

GRN = (70, 180, 100); BRICK = (196, 120, 90); CONC = (175, 175, 168); SOIL = (150, 120, 85)

# ---------------- cd23 Sector 22 ----------------
def grid(d, hi=None, show17=True, x0=250, y0=868, cw=110, ch=62, cols=5, rows=3):
    """Schematic sector grid (not to scale, not rotated). Cell (2,1) = Sector 22, cell above = Sector 17."""
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * (cw + 12), y0 + r * (ch + 10)
            is22 = (c, r) == (2, 2); is17 = (c, r) == (2, 1)
            fill = (28, 40, 62)
            if is22 and hi: fill = (120, 90, 20)
            d.rectangle([x, y, x + cw, y + ch], fill=fill, outline=GOLD if (is22 and hi) else CY, width=5 if (is22 and hi) else 2)
            if is22: label(d, (x + cw / 2, y + ch / 2), "22", GOLD if hi else WH, 34, ANTON, "mm")
            if is17 and show17: label(d, (x + cw / 2, y + ch / 2), "17", DIM, 28, ANTON, "mm")

def ig_cd23_first():
    im, d = base(); grid(d, hi=True)
    # timeline in the lower band
    y = 1420; d.line([(170, y), (910, y)], fill=DIM, width=4)
    for x, t, col in ((230, "1950s", GOLD), (540, "Capitol", DIM), (850, "aaj", DIM)):
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=col); label(d, (x, y + 30), t, col, 30, IB, "ma")
    label(d, (230, y - 70), "SECTOR 22", GOLD, 34, ANTON, "ma")
    save(im, "ig_cd23_first")

def _card(d, cx, cy, top, bot, col):
    d.rounded_rectangle([cx - 300, cy - 70, cx + 300, cy + 70], radius=18, fill=(20, 30, 50), outline=col, width=5)
    label(d, (cx, cy - 22), top, col, 46, ANTON, "mm"); label(d, (cx, cy + 34), bot, WH, 28, IB, "mm")

def ig_cd23_drew():
    im, d = base(); grid(d, hi=True)
    _card(d, 540, 1420, "JANE DREW", "sector ka design", GOLD)
    save(im, "ig_cd23_drew")

def ig_cd23_fry():
    im, d = base()
    # row of simple houses in the upper band
    for k in range(6):
        x = 190 + k * 120; y = 1050
        d.rectangle([x, y - 90, x + 96, y], fill=(40, 56, 84), outline=CY, width=3)
        d.rectangle([x + 14, y - 66, x + 40, y - 40], outline=WH, width=2); d.rectangle([x + 56, y - 60, x + 82, y], outline=WH, width=2)
        d.line([(x - 6, y - 90), (x + 102, y - 90)], fill=CY, width=6)
    d.line([(150, 1055), (930, 1055)], fill=DIM, width=3)
    _card(d, 540, 1420, "MAXWELL FRY", "ghar ka design", CY)
    save(im, "ig_cd23_fry")

def ig_cd23_cinema():
    im, d = base()
    # screen + seat rows (generic cinema icon, not the building facade)
    d.rectangle([300, 880, 780, 960], fill=(230, 236, 245)); d.rectangle([292, 872, 788, 968], outline=GOLD, width=4)
    for r in range(3):
        for k in range(9 - r):
            x = 330 + r * 28 + k * 50; y = 985 + r * 24
            d.rounded_rectangle([x, y, x + 36, y + 18], radius=5, fill=(170, 60, 60))
    label(d, (540, 1395), "1950s", GOLD, 64, ANTON, "mm"); label(d, (540, 1460), "kaam shuru", WH, 30, IB, "mm")
    save(im, "ig_cd23_cinema")

def ig_cd23_heritage():
    im, d = base()
    # shield
    cx, cy = 540, 960
    d.polygon([(cx - 90, cy - 90), (cx + 90, cy - 90), (cx + 90, cy + 10), (cx, cy + 95), (cx - 90, cy + 10)], fill=(20, 60, 40), outline=GRN)
    d.line([(cx - 40, cy), (cx - 10, cy + 30), (cx + 45, cy - 35)], fill=GRN, width=12)
    # multiplex crossed out in the lower band
    x0 = 330; d.rectangle([x0, 1360, x0 + 420, 1470], outline=DIM, width=4)
    for k in range(4): d.rectangle([x0 + 20 + k * 100, 1385, x0 + 90 + k * 100, 1445], outline=DIM, width=3)
    d.line([(x0 - 20, 1350), (x0 + 440, 1480)], fill=RED, width=10); d.line([(x0 - 20, 1480), (x0 + 440, 1350)], fill=RED, width=10)
    label(d, (x0 + 210, 1495), "multiplex", RED, 26, IB, "ma")
    save(im, "ig_cd23_heritage")

def ig_cd23_grid():
    im, d = base(); grid(d, hi=True)
    label(d, (540, 1410), "SECTOR 22", GOLD, 70, ANTON, "mm"); label(d, (540, 1470), "Chandigarh ka pehla din", WH, 30, IB, "mm")
    save(im, "ig_cd23_grid")

# ---------------- db10 Detailing ----------------
def room(d, ox, oy, s, win=True, t=6):
    """tiny room plan (4 x 3 m) at scale s px/m, window on the top wall."""
    w, h = 4 * s, 3 * s
    d.rectangle([ox, oy, ox + w, oy + h], outline=INKC, width=t)
    if win:
        wx = ox + 1.4 * s; d.rectangle([wx, oy - t, wx + 1.2 * s, oy + t], fill=PAPER, outline=INKC, width=2)
        d.line([(wx, oy), (wx + 1.2 * s, oy)], fill=INKC, width=2)
    d.rectangle([ox + w - 3, oy + h - 0.9 * s - 3, ox + w + 3, oy + h - 0.1 * s], fill=PAPER)   # door gap
    return ox + 2.0 * s, oy                    # window centre

def sill_detail(d, x0=600, y0=870, sc=1.0, hl=None):
    """window sill section (schematic, not to scale): wall below, sill with slope + drip, frame above."""
    # brick wall below
    d.rectangle([x0, y0 + 90 * sc, x0 + 120 * sc, y0 + 190 * sc], fill=BRICK, outline=INKC, width=3)
    for yy in range(int(y0 + 110 * sc), int(y0 + 190 * sc), int(20 * sc)): d.line([(x0, yy), (x0 + 120 * sc, yy)], fill=(150, 90, 70), width=1)
    # mortar bed
    d.rectangle([x0 - 10 * sc, y0 + 80 * sc, x0 + 130 * sc, y0 + 90 * sc], fill=(205, 200, 190), outline=INKC, width=2)
    # sill stone with slope outward (left = outside) and drip groove
    d.polygon([(x0 - 40 * sc, y0 + 80 * sc), (x0 - 40 * sc, y0 + 62 * sc), (x0 + 130 * sc, y0 + 52 * sc), (x0 + 130 * sc, y0 + 80 * sc)],
              fill=(120, 120, 128) if hl != "sill" else (210, 80, 60), outline=INKC)
    d.rectangle([x0 - 30 * sc, y0 + 76 * sc, x0 - 24 * sc, y0 + 80 * sc], fill=PAPER)
    # window frame (section)
    d.rectangle([x0 + 50 * sc, y0, x0 + 80 * sc, y0 + 54 * sc], fill=(150, 110, 70), outline=INKC, width=3)
    d.rectangle([x0 + 60 * sc, y0, x0 + 66 * sc, y0 + 50 * sc], fill=(170, 210, 230))

def ig_db10_q():
    im, d = paper(); cx, cy = room(d, 330, 880, 105)
    d.ellipse([cx - 80, cy - 60, cx + 80, cy + 60], outline=RED2, width=5)
    plab(d, (cx, 1420), "?", 150, RED2, "mm", ANTON)
    plab(d, (320, 1420), "1:100", 40, INKC, "mm", ANTON)
    save(im, "ig_db10_q")

def ig_db10_zoom():
    im, d = paper(); cx, cy = room(d, 150, 900, 70)
    d.ellipse([cx - 55, cy - 40, cx + 55, cy + 40], outline=RED2, width=4)
    arrow(d, (cx + 70, cy + 20), (560, 960), RED2, 5, 22)
    sill_detail(d, 640, 860, 1.0)
    plab(d, (300, 1420), "1:100", 48, INKC, "mm", ANTON); arrow(d, (390, 1420), (640, 1420), RED2, 6, 26); plab(d, (760, 1420), "1:5", 60, RED2, "mm", ANTON)
    save(im, "ig_db10_zoom")

def ig_db10_scales():
    im, d = paper()
    for k, (t, L) in enumerate((("1 : 100", 80), ("1 : 50", 160))):
        y = 890 + k * 80; d.rectangle([330, y, 330 + L, y + 26], fill=INKC); plab(d, (300, y + 13), t, 34, INKC, "rm", ANTON)
    plab(d, (760, 930), "PLAN", 50, INKC, "mm", ANTON)
    for k, (t, L) in enumerate((("1 : 10", 160), ("1 : 5", 320), ("1 : 1", 560))):
        y = 1355 + k * 52; d.rectangle([330, y, 330 + L * 0.95, y + 22], fill=RED2); plab(d, (300, y + 11), t, 30, RED2, "rm", ANTON)
    plab(d, (900, 1250 + 120), "DETAIL", 40, RED2, "rm", ANTON)
    save(im, "ig_db10_scales")

def ig_db10_20x():
    im, d = paper()
    d.rectangle([250, 1010, 260, 1020], fill=INKC); plab(d, (255, 1040), "1:100", 30, INKC, "ma", ANTON)
    d.rectangle([420, 860, 620, 1060], outline=RED2, width=6); plab(d, (700, 960), "1:5", 60, RED2, "lm", ANTON)
    plab(d, (540, 1420), "x 20", 120, RED2, "mm", ANTON)
    save(im, "ig_db10_20x")

def ig_db10_sill():
    im, d = paper(); sill_detail(d, 560, 860, 1.05, hl="sill")
    for (x, y, t) in ((380, 900, "frame"), (380, 980, "sill · slope"), (380, 1040, "mortar")):
        plab(d, (x, y), t, 26, INKC, "rm"); d.line([(x + 10, y), (600, y)], fill=INKC, width=2)
    plab(d, (760, 1040), "eent", 26, INKC, "lm")
    for k, t in enumerate(("MATERIAL", "MOTAI", "JOD")): plab(d, (310 + k * 230, 1420), t, 50, RED2 if k == 2 else INKC, "mm", ANTON)
    save(im, "ig_db10_sill")

def ig_db10_callout():
    im, d = paper(); cx, cy = room(d, 300, 880, 100)
    d.ellipse([cx - 50, cy - 40, cx + 50, cy + 40], outline=RED2, width=3)
    bx, by = 860, 960; d.line([(cx + 50, cy), (bx - 60, by)], fill=RED2, width=3)
    d.ellipse([bx - 60, by - 60, bx + 60, by + 60], outline=RED2, width=5); d.line([(bx - 60, by), (bx + 60, by)], fill=RED2, width=4)
    plab(d, (bx, by - 28), "3", 40, RED2, "mm", ANTON); plab(d, (bx, by + 28), "A-05", 26, RED2, "mm", ANTON)
    plab(d, (400, 1400), "3 = detail no.", 34, INKC, "mm"); plab(d, (760, 1460), "A-05 = sheet", 34, RED2, "mm")
    save(im, "ig_db10_callout")

def ig_db10_kya():
    im, d = paper(); room(d, 140, 900, 70); sill_detail(d, 700, 870, 0.9)
    plab(d, (280, 1420), "KYA", 90, INKC, "mm", ANTON); plab(d, (760, 1420), "KAISE", 90, RED2, "mm", ANTON)
    d.line([(540, 1360), (540, 1480)], fill=INKC, width=3)
    save(im, "ig_db10_kya")

# ---------------- db11 Wall section ----------------
def wall_section(d, hl=None, labels=True):
    """Schematic wall section in two parts with a break line (standard drafting convention):
    upper band = parapet, slab, lintel + chhajja, top of window; lower band = sill, floor/plinth + DPC, ground, footing."""
    X = 470; T = 70                      # wall x and thickness (px, schematic)
    G = {"sill": ("sill", "lintel"), "parapet": ("parapet", "slab")}
    def H(part, col): return (220, 70, 50) if part in G.get(hl, (hl,)) else col
    # ---- upper band (860-1060)
    d.rectangle([X, 862, X + T, 922], fill=H("parapet", BRICK), outline=INKC, width=3)            # parapet
    d.rectangle([X - 6, 856, X + T + 6, 864], fill=CONC, outline=INKC, width=2)                    # coping
    d.rectangle([X, 922, X + 330, 948], fill=H("slab", CONC), outline=INKC, width=3)               # slab (inside to the right)
    d.rectangle([X, 948, X + T, 978], fill=H("wall", BRICK), outline=INKC, width=3)
    d.rectangle([X, 978, X + T, 1000], fill=H("lintel", CONC), outline=INKC, width=3)              # lintel
    d.polygon([(X, 978), (X - 120, 984), (X - 120, 992), (X, 1000)], fill=H("lintel", CONC), outline=INKC)  # chhajja
    d.rectangle([X + 25, 1000, X + 45, 1060], fill=(170, 210, 230), outline=INKC, width=2)         # window (top)
    # ---- break line
    for y in (1066, 1338):
        d.line([(X - 30, y), (X + 30, y - 10), (X + 40, y + 10), (X + T + 30, y)], fill=INKC, width=3)
    # ---- lower band (1345-1500)
    d.rectangle([X + 25, 1345, X + 45, 1358], fill=(170, 210, 230), outline=INKC, width=2)         # window (bottom)
    d.polygon([(X - 24, 1366), (X - 24, 1360), (X + T, 1356), (X + T, 1366)], fill=H("sill", (120, 120, 128)), outline=INKC)  # sill
    d.rectangle([X, 1366, X + T, 1420], fill=H("wall", BRICK), outline=INKC, width=3)
    d.rectangle([X, 1420, X + T + 70, 1430], fill=CONC, outline=INKC, width=2)                         # floor
    d.rectangle([X - 4, 1430, X + T + 4, 1436], fill=H("dpc", (40, 40, 40)), outline=INKC)          # DPC
    d.rectangle([X, 1436, X + T, 1470], fill=H("plinth", BRICK), outline=INKC, width=3)             # plinth
    d.line([(150, 1462), (X, 1462)], fill=SOIL, width=4)                                             # ground line outside
    d.rectangle([X - 50, 1470, X + T + 50, 1500], fill=H("footing", CONC), outline=INKC, width=3)   # footing
    if not labels: return
    L = {"parapet": (892, "parapet ~1 m"), "slab": (935, "slab"), "lintel": (989, "lintel + chhajja"),
         "sill": (1362, "sill"), "dpc": (1402, "DPC"), "plinth": (1452, "plinth 45 cm+"), "footing": (1490, "footing")}
    for k, (y, t) in L.items():
        on = hl in (None, "all") or k in G.get(hl, (hl,))
        col = RED2 if k in G.get(hl, (hl,)) else (INKC if on else (170, 165, 150))
        ya = 1433 if k == "dpc" else y
        d.line([(X + T + 8, ya), (X + T + 120 if k not in ("slab",) else X + 350, y)], fill=col, width=2)
        plab(d, (X + T + 130 if k != "slab" else X + 360, y), t, 26, col, "lm", IB)
    plab(d, (190, 1484), "GL", 24, SOIL, "lm", ANTON)

def ig_db11_all():
    im, d = paper(); wall_section(d, "all"); save(im, "ig_db11_all")
def ig_db11_nolab():
    im, d = paper(); wall_section(d, None, labels=False)
    plab(d, (250, 960), "PARAPET", 34, RED2, "mm", ANTON); plab(d, (250, 1450), "NEEV", 34, RED2, "mm", ANTON)
    arrow(d, (250, 1410), (250, 1000), RED2, 4, 20)
    save(im, "ig_db11_nolab")
for _p in ("footing", "plinth", "dpc", "sill", "parapet"):
    def _f(p=_p):
        im, d = paper(); wall_section(d, p); save(im, f"ig_db11_{p}")
    _f.__name__ = f"ig_db11_{_p}"; globals()[_f.__name__] = _f

ALL = [ig_cd23_first, ig_cd23_drew, ig_cd23_fry, ig_cd23_cinema, ig_cd23_heritage, ig_cd23_grid,
       ig_db10_q, ig_db10_zoom, ig_db10_scales, ig_db10_20x, ig_db10_sill, ig_db10_callout, ig_db10_kya,
       ig_db11_all, ig_db11_nolab, ig_db11_footing, ig_db11_plinth, ig_db11_dpc, ig_db11_sill, ig_db11_parapet]
if __name__ == "__main__":
    names = sys.argv[1:]
    for fn in ALL:
        if not names or fn.__name__ in names: fn()
