"""More infographic plates (cd21 Modulor, db06 Dimensioning). python3 tools/v3/infog2.py [name ...]
Graphics stay in the plate bands (orig y 860-1060 and 1345-1500); headlines come from the overlay."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infog import *   # base, paper, label, plab, arrow, human, save, colours, fonts
from infog import PAPER, INKC, RED2

BLUE = (80, 150, 255)

def fig(d, x, ground, h, col, arm=False, w=4):
    """Simple standing figure (generic, not the Modulor artwork). h = head-top height in px."""
    head = h * 0.13
    d.ellipse([x - head / 2, ground - h, x + head / 2, ground - h + head], outline=col, width=w)
    d.line([(x, ground - h + head), (x, ground - h * 0.47)], fill=col, width=w)
    d.line([(x, ground - h * 0.47), (x - h * 0.11, ground)], fill=col, width=w)
    d.line([(x, ground - h * 0.47), (x + h * 0.11, ground)], fill=col, width=w)
    sh = ground - h * 0.80
    d.line([(x, sh), (x - h * 0.2, ground - h * 0.5)], fill=col, width=w)
    if arm: d.line([(x, sh), (x + h * 0.06, ground - h * 1.235)], fill=col, width=w)
    else: d.line([(x, sh), (x + h * 0.2, ground - h * 0.5)], fill=col, width=w)

def tick(d, x, y, col, size=26, w=3, h=60):
    d.line([(x, y - h / 2), (x, y + h / 2)], fill=col, width=2)

def ig_modulor_man():
    im, d = base(); g = 1055; s = 190 / 2.26                       # 2.26 m -> 190 px (upper band)
    fig(d, 470, g, 1.83 * s, WH, arm=True, w=4)
    d.line([(300, g), (780, g)], fill=DIM, width=3)
    for hgt, col, t in ((2.26, BLUE, "226"), (1.83, WH, "183"), (1.13, RED, "113")):
        y = g - hgt * s; d.line([(520, y), (640, y)], fill=col, width=3); label(d, (650, y - 16), t, col, 30)
    # lower band: red + blue bars (golden ratio steps)
    x0 = 120
    for row, (col, vals) in enumerate(((RED, (113, 70, 43, 27)), (BLUE, (226, 140, 86, 53)))):
        x = x0; y = 1360 + row * 75
        for v in vals:
            wpx = v * 1.6 if col == RED else v * 1.6 / 2
            d.rectangle([x, y, x + wpx, y + 44], fill=col); label(d, (x + 8, y + 6), str(v), (10, 16, 30), 26)
            x += wpx + 10
    save(im, "ig_modulor_man")

def ig_modulor_height():
    im, d = base(); g = 1055; s = 175 / 1.83
    d.line([(200, g), (880, g)], fill=DIM, width=3)
    fig(d, 380, g, 1.75 * s, DIM, w=4); fig(d, 700, g, 1.83 * s, GOLD, w=5)
    for x, hgt, col in ((380, 1.75, DIM), (700, 1.83, GOLD)):
        y = g - hgt * s; d.line([(x - 70, y), (x + 70, y)], fill=col, width=2)
    label(d, (440, g - 1.75 * s - 4), "1.75", DIM, 30); label(d, (760, g - 1.83 * s - 4), "1.83", GOLD, 30)
    # lower band: 6 ft = 1.83 m ruler
    x0, x1 = 150, 930; y = 1420
    d.line([(x0, y), (x1, y)], fill=GOLD, width=6)
    for k in range(7):
        x = x0 + (x1 - x0) * k / 6; d.line([(x, y - 22), (x, y + 22)], fill=GOLD, width=4); label(d, (x - 8, y + 30), f"{k}'", WH, 28)
    save(im, "ig_modulor_height")

def ig_modulor_relief():
    # concrete wall with an incised generic figure + grid lines (simplified illustration)
    im = Image.new("RGB", (W, H), (150, 148, 142)); d = ImageDraw.Draw(im)
    rnd = np.random.default_rng(3); n = (rnd.normal(0, 9, (H, W))).astype(np.int16)
    a = np.array(im).astype(np.int16) + n[..., None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for y in range(0, H, 160): d.line([(0, y), (W, y)], fill=(120, 118, 112), width=3)          # board-mark lines
    for x in range(0, W, 360): d.line([(x, 0), (x, H)], fill=(125, 123, 117), width=2)
    g = 1500; s = 600 / 2.26
    fig(d, 540, g, 1.83 * s, (70, 68, 64), arm=True, w=14)
    fig(d, 543, g + 3, 1.83 * s, (185, 183, 176), arm=True, w=4)
    save(im, "ig_modulor_relief")

def ig_modulor_ratio():
    im, d = base()
    # upper band: golden rectangle split (1 : 1.618)
    x0, y0, hh = 220, 870, 180; ww = hh * 1.618 * 2
    d.rectangle([x0, y0, x0 + ww, y0 + hh], outline=GOLD, width=5)
    a = ww / 1.618; d.line([(x0 + a, y0), (x0 + a, y0 + hh)], fill=GOLD, width=4)
    label(d, (x0 + a / 2, y0 + hh + 10), "1.618", GOLD, 30, IB, "ma"); label(d, (x0 + a + (ww - a) / 2, y0 + hh + 10), "1", WH, 30, IB, "ma")
    for i, (col, v) in enumerate(((RED, 113), (BLUE, 226))):
        y = 1370 + i * 70; d.rectangle([150, y, 150 + v * 3.3, y + 40], fill=col)
    save(im, "ig_modulor_ratio")

# ---------- Drawing Basics 06: dimensioning ----------
def dimline(d, xa, xb, y, txt, col=INKC, size=32, ext_from=None, gap=14, over=18, ticklen=18):
    d.line([(xa - over, y), (xb + over, y)], fill=col, width=2)
    for x in (xa, xb):
        if ext_from is not None:
            d.line([(x, ext_from - gap), (x, y - over)], fill=col, width=2) if ext_from > y else d.line([(x, ext_from + gap), (x, y + over)], fill=col, width=2)
        d.line([(x - ticklen / 2, y + ticklen / 2), (x + ticklen / 2, y - ticklen / 2)], fill=col, width=5)
    plab(d, ((xa + xb) / 2, y - 10), txt, size, col, "md")

def ig_db_dim_ext():
    im, d = paper()
    d.rectangle([220, 960, 860, 1040], fill=INKC)                     # wall in plan, upper band
    dimline(d, 220, 860, 900, "4500", ext_from=960)
    # lower band: zoom of the gap + overshoot
    d.rectangle([380, 1460, 700, 1500], fill=INKC)
    d.line([(380, 1440), (380, 1350)], fill=RED2, width=4); d.line([(700, 1440), (700, 1350)], fill=RED2, width=4)
    d.line([(350, 1375), (730, 1375)], fill=INKC, width=3)
    plab(d, (395, 1430), "gap", 26, RED2); plab(d, (712, 1345), "aage", 26, RED2)
    save(im, "ig_db_dim_ext")

def ig_db_dim_tick():
    im, d = paper()
    dimline(d, 200, 880, 980, "3000", size=40, ticklen=30)
    # lower band: tick (architecture) vs arrow (engineering)
    y = 1420
    d.line([(150, y), (480, y)], fill=INKC, width=3); d.line([(300, y + 22), (344, y - 22)], fill=INKC, width=6)
    plab(d, (315, y + 30), "tick 45°", 28, RED2, "ma")
    d.line([(600, y), (930, y)], fill=(150, 150, 150), width=3); d.polygon([(930, y), (900, y - 12), (900, y + 12)], fill=(150, 150, 150))
    plab(d, (765, y + 30), "arrow", 28, (150, 150, 150), "ma")
    save(im, "ig_db_dim_tick")

def ig_db_dim_text():
    im, d = paper()
    dimline(d, 180, 900, 960, "3600", size=44, ticklen=26)
    d.line([(540, 900), (540, 930)], fill=RED2, width=3)
    # lower band: vertical dimension read from the right
    x = 900
    d.line([(x, 1345), (x, 1500)], fill=INKC, width=2)
    for yy in (1360, 1485): d.line([(x - 10, yy + 10), (x + 10, yy - 10)], fill=INKC, width=5)
    tim = Image.new("RGBA", (150, 50), (0, 0, 0, 0)); ImageDraw.Draw(tim).text((75, 25), "1500", font=F(IB, 34), fill=INKC, anchor="mm")
    tim = tim.rotate(90, expand=True); im.paste(tim, (x - 55, 1345 + 75 - 75), tim)
    d = ImageDraw.Draw(im); plab(d, (200, 1410), "neeche / right se padho", 30, RED2)
    save(im, "ig_db_dim_text")

def ig_db_dim_chain():
    im, d = paper(); s = 60; ox = 270; oy = 920
    for i, wv in enumerate((3.0, 3.6, 2.4)):
        x0 = ox + sum((3.0, 3.6, 2.4)[:i]) * s
        d.rectangle([x0, oy, x0 + wv * s, oy + 130], outline=INKC, width=8)
    xs = [ox, ox + 3.0 * s, ox + 6.6 * s, ox + 9.0 * s]
    for a, b, t in zip(xs, xs[1:], ("3000", "3600", "2400")): dimline(d, a, b, 880, t, size=30)
    dimline(d, xs[0], xs[-1], 1420, "9000", size=40, col=RED2)
    plab(d, (W / 2, 1470), "3000 + 3600 + 2400 = 9000", 30, INKC, "ma")
    save(im, "ig_db_dim_chain")

def ig_db_dim_mm():
    im, d = paper()
    dimline(d, 200, 880, 980, "2400", size=44, ticklen=26)
    d.rectangle([220, 1370, 860, 1480], outline=INKC, width=4)
    plab(d, (540, 1425), "ALL DIMENSIONS IN mm", 40, INKC, "mm", ANTON)
    save(im, "ig_db_dim_mm")

# ---------- Drawing Basics 07: doors + windows in plan ----------
def wallseg(d, x0, x1, y, t=40, gaps=()):
    xs = [x0] + [v for g in gaps for v in g] + [x1]
    for a, b in zip(xs[::2], xs[1::2]): d.rectangle([a, y, b, y + t], fill=INKC)

def door(d, hx, y, w, col=INKC, up=True, t=40):
    yy = y if up else y + t
    ex = yy - w if up else yy + w
    d.line([(hx, yy), (hx, ex)], fill=col, width=6)
    box = [hx - w, yy - w, hx + w, yy + w]
    d.arc(box, 270, 360, fill=col, width=3) if up else d.arc(box, 0, 90, fill=col, width=3)
    d.ellipse([hx - 8, yy - 8, hx + 8, yy + 8], outline=RED2, width=3)

def ig_db_door_arc():
    im, d = paper(); y = 1020
    wallseg(d, 120, 960, y, gaps=((300, 500),))
    door(d, 300, y, 200)
    d.rectangle([440, 880, 640, 1015], outline=RED2, width=4); plab(d, (560, 948), "almari", 26, RED2, "mm")
    d.line([(440, 880), (640, 1015)], fill=RED2, width=2)
    wallseg(d, 120, 960, 1440, gaps=((420, 620),)); door(d, 420, 1440, 200, up=False)
    save(im, "ig_db_door_arc")

def ig_db_door_parts():
    im, d = paper(); y = 1030
    wallseg(d, 120, 960, y, gaps=((380, 600),)); door(d, 380, y, 220)
    plab(d, (360, y + 50), "kabza", 28, RED2, "ra"); plab(d, (395, y - 230), "palla", 28, INKC)
    plab(d, (560, 880), "swing", 28, (110, 110, 110))
    for k in range(3): d.rectangle([250 + k * 200, 1380, 330 + k * 200, 1460], outline=INKC, width=3)   # furniture blocks lower band
    save(im, "ig_db_door_parts")

def ig_db_sliding():
    im, d = paper(); y = 980
    wallseg(d, 120, 960, y, gaps=((300, 780),))
    d.rectangle([300, y + 4, 560, y + 16], fill=INKC); d.rectangle([520, y + 24, 780, y + 36], fill=INKC)
    arrow(d, (620, 900), (430, 900), RED2, 5, 20)
    wallseg(d, 120, 960, 1420, gaps=((380, 700),))
    for k in (0, 14, 28): d.line([(380, 1424 + k), (700, 1424 + k)], fill=INKC, width=3)
    save(im, "ig_db_sliding")

def ig_db_window():
    im, d = paper(); y = 960; t = 60
    wallseg(d, 120, 960, y, t=t, gaps=((360, 720),))
    d.line([(360, y), (720, y)], fill=INKC, width=3); d.line([(360, y + t), (720, y + t)], fill=INKC, width=3)
    d.line([(360, y + t / 2), (720, y + t / 2)], fill=(60, 140, 220), width=4)
    d.line([(340, y + t + 18), (740, y + t + 18)], fill=INKC, width=2)
    plab(d, (740, y + t / 2 - 16), "glass", 26, (60, 140, 220)); plab(d, (750, y + t + 6), "sill", 26, INKC)
    # lower band: elevation strip with cut line at window height
    d.rectangle([300, 1360, 780, 1500], outline=INKC, width=3); d.rectangle([420, 1380, 660, 1450], outline=(60, 140, 220), width=3)
    for x in range(200, 880, 40): d.line([(x, 1415), (x + 22, 1415)], fill=RED2, width=4)
    plab(d, (190, 1400), "cut", 26, RED2, "ra")
    save(im, "ig_db_window")

def ig_db_tags():
    im, d = paper(); y = 980
    wallseg(d, 120, 960, y, gaps=((220, 400), (600, 860)))
    door(d, 220, y, 180)
    for x0, x1 in ((600, 860),):
        for k in (0, 20, 40): d.line([(x0, y + k), (x1, y + k)], fill=INKC, width=2)
    for cx, cy, t in ((310, 880, "D1"), (730, 900, "W1")):
        d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], outline=RED2, width=4); plab(d, (cx, cy), t, 32, RED2, "mm", ANTON)
    # lower band: mini schedule
    d.rectangle([200, 1360, 880, 1490], outline=INKC, width=3)
    d.line([(200, 1405), (880, 1405)], fill=INKC, width=2); d.line([(200, 1448), (880, 1448)], fill=INKC, width=2); d.line([(340, 1360), (340, 1490)], fill=INKC, width=2)
    for yy, a, b in ((1382, "TAG", "SIZE (mm)"), (1426, "D1", "900 x 2100"), (1469, "W1", "1500 x 1200")): plab(d, (270, yy), a, 26, INKC, "mm"); plab(d, (610, yy), b, 26, INKC, "mm")
    save(im, "ig_db_tags")

ALL = [ig_db_door_arc, ig_db_door_parts, ig_db_sliding, ig_db_window, ig_db_tags, ig_modulor_man, ig_modulor_height, ig_modulor_relief, ig_modulor_ratio, ig_db_dim_ext, ig_db_dim_tick, ig_db_dim_text, ig_db_dim_chain, ig_db_dim_mm]

# ---------- Chandigarh Decoded 22: the sector ----------
GRN = (70, 180, 100)
def sector(d, stage, x0=380, y0=862, w=320, h=196):
    """Schematic sector plan, long axis (1200 m) horizontal. stage adds layers."""
    x1, y1 = x0 + w, y0 + h
    if stage >= 2:   # V3 ring road
        d.rectangle([x0 - 18, y0 - 14, x1 + 18, y1 + 14], outline=GOLD, width=10)
    d.rectangle([x0, y0, x1, y1], fill=(28, 40, 62), outline=CY, width=4)
    if stage >= 4:   # green strip along the long axis
        d.rectangle([x0 + 6, y0 + h / 2 - 16, x1 - 6, y0 + h / 2 + 16], fill=GRN)
    if stage >= 5:   # bazaar street across the short axis
        cx = x0 + w / 2; d.rectangle([cx - 10, y0 + 4, cx + 10, y1 - 4], fill=RED)
        for yy in list(range(int(y0 + 10), int(y0 + h / 2 - 22), 18)) + list(range(int(y0 + h / 2 + 22), int(y1 - 12), 18)):
            d.rectangle([cx - 26, yy, cx - 14, yy + 12], fill=(255, 150, 120)); d.rectangle([cx + 14, yy, cx + 26, yy + 12], fill=(255, 150, 120))
    # house blocks (backs to the ring road)
    for bx in range(int(x0 + 16), int(x1 - 20), 30):
        if stage >= 5 and abs(bx + 8 - (x0 + w / 2)) < 34: continue
        for by in (y0 + 12, y1 - 28):
            d.rectangle([bx, by, bx + 18, by + 16], fill=(120, 140, 170))
    if stage >= 3:   # four entries, one per side
        cx, cy = x0 + w / 2, y0 + h / 2
        for a, b in (((cx - 60, y0 - 60), (cx - 60, y0 + 6)), ((cx + 60, y1 + 60), (cx + 60, y1 - 6)), ((x0 - 70, cy - 50), (x0 + 6, cy - 50)), ((x1 + 70, cy + 50), (x1 - 6, cy + 50))):
            arrow(d, a, b, WH, 6, 20)
    if stage == 2:   # no doors onto V3
        for (x, y) in ((x0 + 60, y0 - 14), (x1 - 60, y1 + 14), (x0 - 18, y0 + 70)):
            d.line([(x - 14, y - 14), (x + 14, y + 14)], fill=RED, width=6); d.line([(x - 14, y + 14), (x + 14, y - 14)], fill=RED, width=6)

def _icons(d, y=1400):
    # shop, school, temple: simple glyphs in the lower band
    xs = (300, 540, 780)
    d.rectangle([xs[0] - 50, y - 10, xs[0] + 50, y + 60], outline=GOLD, width=5); d.polygon([(xs[0] - 60, y - 10), (xs[0] + 60, y - 10), (xs[0] + 40, y - 45), (xs[0] - 40, y - 45)], outline=GOLD, width=5)
    d.rectangle([xs[1] - 60, y - 20, xs[1] + 60, y + 60], outline=CY, width=5); d.polygon([(xs[1] - 70, y - 20), (xs[1], y - 60), (xs[1] + 70, y - 20)], outline=CY, width=5)
    d.rectangle([xs[1] - 14, y + 20, xs[1] + 14, y + 60], outline=CY, width=4)
    d.rectangle([xs[2] - 40, y + 5, xs[2] + 40, y + 60], outline=RED, width=5); d.polygon([(xs[2] - 40, y + 5), (xs[2], y - 55), (xs[2] + 40, y + 5)], outline=RED, width=5)
    for x, t in zip(xs, ("dukaan", "school", "mandir · gurudwara")): label(d, (x, y + 72), t, WH, 26, IB, "ma")

def ig_sector_dims():
    im, d = base(); sector(d, 0)
    y = 1420; x0, x1 = 200, 880
    d.line([(x0, y), (x1, y)], fill=GOLD, width=5)
    for x in (x0, x1): d.line([(x, y - 20), (x, y + 20)], fill=GOLD, width=5)
    label(d, ((x0 + x1) / 2, y - 52), "1200 m", GOLD, 34, IB, "ma"); label(d, ((x0 + x1) / 2, y + 26), "800 m chauda", WH, 28, IB, "ma")
    save(im, "ig_sector_dims")
def ig_sector_inside():
    im, d = base(); sector(d, 1); _icons(d); save(im, "ig_sector_inside")
def ig_sector_v3():
    im, d = base(); sector(d, 2)
    y = 1420; d.rectangle([200, y - 8, 880, y + 8], fill=GOLD); label(d, (540, y + 22), "V3 · tez traffic", GOLD, 28, IB, "ma")
    for x in (330, 540, 750):
        d.rectangle([x - 30, y - 80, x + 30, y - 24], fill=(120, 140, 170))
        d.line([(x - 12, y - 22), (x + 12, y - 2)], fill=RED, width=5); d.line([(x - 12, y - 2), (x + 12, y - 22)], fill=RED, width=5)
    save(im, "ig_sector_v3")
def ig_sector_entries():
    im, d = base(); sector(d, 3)
    for k in range(4):
        x = 270 + k * 180; arrow(d, (x, 1490), (x, 1380), WH, 8, 26)
    save(im, "ig_sector_entries")
def ig_sector_green():
    im, d = base(); sector(d, 4)
    d.rectangle([160, 1395, 920, 1440], fill=GRN)
    for x in range(200, 900, 90): d.ellipse([x - 16, 1375, x + 16, 1407], fill=(40, 130, 70))
    for x in (380, 700): d.line([(x - 14, 1400), (x + 14, 1436)], fill=RED, width=6); d.line([(x - 14, 1436), (x + 14, 1400)], fill=RED, width=6)
    label(d, (540, 1452), "gaadi mana", RED, 28, IB, "ma")
    save(im, "ig_sector_green")
def ig_sector_bazaar():
    im, d = base(); sector(d, 5)
    for k in range(6):
        x = 220 + k * 110; d.rectangle([x, 1380, x + 90, 1460], outline=(255, 150, 120), width=5); d.line([(x - 6, 1380), (x + 96, 1380)], fill=RED, width=8)
    save(im, "ig_sector_bazaar")

# ---------- Drawing Basics 08: stairs in plan ----------
def stair_plan(d, stage, x0=170, x1=900, y0=905, y1=1035, n=13, dn=False):
    d.rectangle([x0 - 10, y0 - 22, x1 + 10, y0], fill=INKC); d.rectangle([x0 - 10, y1, x1 + 10, y1 + 22], fill=INKC)
    step = (x1 - x0) / n; xb = x0 + step * 7.4          # break position (cut at ~4.5 ft)
    for k in range(n + 1):
        x = x0 + k * step
        if stage >= 1 and not dn and x > xb + 30:
            if stage >= 3:
                for yy in range(int(y0), int(y1), 16): d.line([(x, yy), (x, yy + 8)], fill=(150, 150, 150), width=2)
            continue
        d.line([(x, y0), (x, y1)], fill=INKC, width=3)
    if stage >= 1 and not dn:   # diagonal break line with zig-zag
        a, b = (xb - 20, y1), (xb + 40, y0); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        d.line([a, (m[0] - 6, m[1] + 14)], fill=RED2, width=5); d.line([(m[0] - 6, m[1] + 14), (m[0] + 12, m[1] - 4)], fill=RED2, width=5)
        d.line([(m[0] + 12, m[1] - 4), (m[0] - 2, m[1] - 10)], fill=RED2, width=5); d.line([(m[0] - 2, m[1] - 10), b], fill=RED2, width=5)
    yc = (y0 + y1) / 2
    if stage >= 4 or dn:
        if dn:
            d.line([(x1 - step / 2, yc), (x0 + 20, yc)], fill=RED2, width=4); d.polygon([(x0 + 4, yc), (x0 + 30, yc - 12), (x0 + 30, yc + 12)], fill=RED2)
            plab(d, (x1 - 20, yc - 50), "DN", 40, RED2, "rm", ANTON); d.ellipse([x1 - step / 2 - 8, yc - 8, x1 - step / 2 + 8, yc + 8], fill=RED2)
        else:
            d.ellipse([x0 + step / 2 - 8, yc - 8, x0 + step / 2 + 8, yc + 8], fill=RED2)
            d.line([(x0 + step / 2, yc), (xb - 30, yc)], fill=RED2, width=4); d.polygon([(xb - 10, yc), (xb - 36, yc - 12), (xb - 36, yc + 12)], fill=RED2)
            plab(d, (x0 + 10, yc - 50), "UP", 40, RED2, "lm", ANTON)
    if stage >= 5 and not dn:
        for k in range(7): plab(d, (x0 + step * (k + 0.5), y1 - 22), str(k + 1), 24, INKC, "mm")
def _stair_side(d, cut=True):
    # side view strip in the lower band: steps rising left->right, cut line at ~4.5 ft
    x0, yb, n = 200, 1495, 13; sw, sh = 52, 11
    pts = [(x0, yb)]
    for k in range(n): pts += [(x0 + k * sw, yb - (k + 1) * sh), (x0 + (k + 1) * sw, yb - (k + 1) * sh)]
    pts += [(x0 + n * sw, yb)]; d.polygon(pts, outline=INKC, fill=(215, 210, 196), width=3)
    if cut:
        yc = yb - 7.4 * sh
        for x in range(150, 900, 36): d.line([(x, yc), (x + 20, yc)], fill=RED2, width=4)
        plab(d, (140, yc), "cut", 26, RED2, "rm")
def ig_db_stair_cut():
    im, d = paper(); stair_plan(d, 0); _stair_side(d); save(im, "ig_db_stair_cut")
def ig_db_stair_break():
    im, d = paper(); stair_plan(d, 1); _stair_side(d); save(im, "ig_db_stair_break")
def ig_db_stair_dashed():
    im, d = paper(); stair_plan(d, 3); _stair_side(d); save(im, "ig_db_stair_dashed")
def ig_db_stair_arrow():
    im, d = paper(); stair_plan(d, 4)
    plab(d, (540, 1420), "UP", 90, RED2, "mm", ANTON); arrow(d, (640, 1420), (860, 1420), RED2, 6, 26)
    save(im, "ig_db_stair_arrow")
def ig_db_stair_num():
    im, d = paper(); stair_plan(d, 5)
    for k in range(7):
        x = 220 + k * 95; d.rectangle([x, 1380, x + 80, 1460], outline=INKC, width=3); plab(d, (x + 40, 1420), str(k + 1), 36, INKC, "mm", ANTON)
    save(im, "ig_db_stair_num")
def ig_db_stair_dn():
    im, d = paper(); stair_plan(d, 0, dn=True)
    plab(d, (540, 1380), "UPAR WALI FLOOR", 34, INKC, "mm", ANTON); plab(d, (540, 1450), "same seedhi · DN", 30, RED2, "mm")
    save(im, "ig_db_stair_dn")

ALL += [ig_sector_dims, ig_sector_inside, ig_sector_v3, ig_sector_entries, ig_sector_green, ig_sector_bazaar,
        ig_db_stair_cut, ig_db_stair_break, ig_db_stair_dashed, ig_db_stair_arrow, ig_db_stair_num, ig_db_stair_dn]

# ---------- Drawing Basics 09: site plan vs floor plan ----------
def mini_floor(d, ox, oy, s, lab=True):
    for r in ((0, 0, 6, 4.5), (6, 0, 10, 4.5), (0, 4.5, 4, 8), (4, 4.5, 10, 8)):
        d.rectangle([ox + r[0] * s, oy + r[1] * s, ox + r[2] * s, oy + r[3] * s], outline=INKC, width=6)
    d.arc([ox + 4 * s - 1.2 * s, oy + 4.5 * s - 1.2 * s, ox + 4 * s + 1.2 * s, oy + 4.5 * s + 1.2 * s], 0, 90, fill=INKC, width=2)
    if lab:
        for n, x, y in (("LIVING", 3, 2.2), ("BED", 8, 2.2), ("KITCHEN", 2, 6.2), ("BED 2", 7, 6.2)): plab(d, (ox + x * s, oy + y * s), n, 18, INKC, "mm")
def site(d, stage, x0=380, y0=862, w=360, h=196):
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=RED2, width=4)                       # plot boundary
    for x in range(int(x0), int(x0 + w), 22): d.line([(x, y0), (x + 10, y0)], fill=PAPER, width=5)   # dashed boundary look
    bx0, by0, bx1, by1 = x0 + 60, y0 + 40, x0 + 250, y0 + 160
    d.rectangle([bx0, by0, bx1, by1], fill=(200, 196, 184), outline=INKC, width=5)
    for k in range(-120, int(bx1 - bx0), 18):           # hatch clipped to the building
        xa, xb = bx0 + k, bx0 + k + 120; ya, yb = by1, by0
        if xa < bx0: ya = by1 - (bx0 - xa); xa = bx0
        if xb > bx1: yb = by0 + (xb - bx1); xb = bx1
        if xa < xb: d.line([(xa, ya), (xb, yb)], fill=(160, 156, 146), width=1)
    d.rectangle([bx0, by0, bx1, by1], outline=INKC, width=5)
    if stage >= 2:   # setbacks
        for (a, b) in (((x0, (by0 + by1) / 2), (bx0, (by0 + by1) / 2)), (((bx0 + bx1) / 2, y0), ((bx0 + bx1) / 2, by0)), ((bx1, (by0 + by1) / 2 + 30), (x0 + w, (by0 + by1) / 2 + 30))):
            d.line([a, b], fill=RED2, width=3)
            for p in (a, b): d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=RED2)
    if stage >= 3:   # road + north arrow
        d.rectangle([x0 - 70, y0 - 10, x0 - 18, y0 + h + 10], fill=(90, 90, 96))
        for yy in range(int(y0), int(y0 + h), 30): d.line([(x0 - 44, yy), (x0 - 44, yy + 14)], fill=PAPER, width=3)
        nx, ny = x0 + w + 90, y0 + 110
        d.polygon([(nx, ny - 80), (nx - 26, ny), (nx, ny - 20), (nx + 26, ny)], fill=INKC); plab(d, (nx, ny - 104), "N", 34, INKC, "mm", ANTON)
def ig_db_site_vs():
    im, d = paper(); mini_floor(d, 250, 880, 18, lab=False); site(d, 1, x0=540, w=300, h=180, y0=872)
    plab(d, (340, 1420), "FLOOR PLAN", 40, INKC, "mm", ANTON); plab(d, (690, 1420), "SITE PLAN", 40, RED2, "mm", ANTON)
    plab(d, (340, 1470), "andar", 28, INKC, "mm"); plab(d, (690, 1470), "bahar", 28, RED2, "mm")
    save(im, "ig_db_site_vs")
def ig_db_site_floor():
    im, d = paper(); mini_floor(d, 420, 866, 24, lab=False)
    for n, x, y in (("LIVING", 3, 2.2), ("BED", 8, 2.2), ("KITCHEN", 2, 6.2), ("BED 2", 7, 6.2)): plab(d, (420 + x * 24, 866 + y * 24), n, 17, INKC, "mm")
    for k, t in enumerate(("kamre", "deewarein", "darwaze")): plab(d, (260 + k * 280, 1420), t, 36, INKC, "mm", ANTON)
    save(im, "ig_db_site_floor")
def ig_db_site_outline():
    im, d = paper(); site(d, 1)
    plab(d, (540, 1400), "building = sirf outline", 34, INKC, "mm"); plab(d, (540, 1460), "poora plot, upar se", 30, RED2, "mm")
    save(im, "ig_db_site_outline")
def ig_db_site_setback():
    im, d = paper(); site(d, 2)
    y = 1420; d.line([(260, y), (820, y)], fill=RED2, width=4); d.rectangle([540, y - 50, 820, y + 50], fill=(200, 196, 184), outline=INKC, width=4)
    d.line([(260, y - 60), (260, y + 60)], fill=RED2, width=6); plab(d, (400, y - 40), "setback", 32, RED2, "mm")
    save(im, "ig_db_site_setback")
def ig_db_site_north():
    im, d = paper(); site(d, 3)
    plab(d, (330, 1420), "N  north arrow", 34, INKC, "mm"); plab(d, (760, 1420), "sadak ka naam", 34, INKC, "mm")
    save(im, "ig_db_site_north")
def ig_db_site_scale():
    im, d = paper(); site(d, 3)
    for k, (t, L) in enumerate((("1 : 200", 500), ("1 : 500", 200))):
        y = 1385 + k * 75; x0 = 330
        d.rectangle([x0, y, x0 + L, y + 22], outline=INKC, width=3)
        for j in range(5): d.rectangle([x0 + j * L / 5, y, x0 + (j + 0.5) * L / 5, y + 22], fill=INKC)
        plab(d, (x0 - 20, y + 11), t, 30, RED2, "rm", ANTON)
    save(im, "ig_db_site_scale")
ALL += [ig_db_site_vs, ig_db_site_floor, ig_db_site_outline, ig_db_site_setback, ig_db_site_north, ig_db_site_scale]
if __name__ == "__main__":
    names = sys.argv[1:]
    for fn in ALL:
        if not names or fn.__name__ in names: fn()
