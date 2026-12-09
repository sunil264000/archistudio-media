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
if __name__ == "__main__":
    names = sys.argv[1:]
    for fn in ALL:
        if not names or fn.__name__ in names: fn()
