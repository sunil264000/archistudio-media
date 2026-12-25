"""Archi Quiz v3 engine: blueprint diagrams that draw themselves, 5-second thinking questions."""
import math, os, sys, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
GOLD = (255, 194, 61); WHITE = (240, 244, 250); INK = (12, 14, 20); GREEN = (64, 222, 140); RED = (255, 95, 95)
LINE = (205, 220, 240); DIM = (120, 140, 170)
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
IK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
IB = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
IS = "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
_fc = {}
def F(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def eio(t): t = max(0, min(1, t)); return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def back(t): t = max(0, min(1, t)); c1 = 1.70158; return 1 + (c1 + 1) * (t - 1) ** 3 + c1 * (t - 1) ** 2

# ---------------- background ----------------
def make_bg(hue):
    base = np.zeros((H, W, 3), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.exp(-(((xx - W * 0.5) / (W * 0.9)) ** 2 + ((yy - H * 0.38) / (H * 0.55)) ** 2))
    c0 = np.array([9, 12, 18], np.float32); c1 = np.array(hue, np.float32)
    base = c0 + (c1 - c0) * g[..., None]
    return base
GRIDCOL = (255, 255, 255)
def bg_frame(BG, t):
    im = Image.fromarray(np.clip(BG, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    off = (t * 12) % 60
    for x in range(-60, W + 60, 60):
        d.line([(x + off, 0), (x + off, H)], fill=GRIDCOL + (10 if (x // 60) % 5 else 22,), width=1)
    for y in range(-60, H + 60, 60):
        d.line([(0, y + off * 0.5), (W, y + off * 0.5)], fill=GRIDCOL + (10 if (y // 60) % 5 else 22,), width=1)
    im.alpha_composite(lay); return im

def tc(d, x, y, s, f, fill, stroke=0, sf=(0, 0, 0, 255)):
    w = d.textlength(s, font=f); d.text((x - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf)

def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], []
    for w in words:
        if d.textlength(" ".join(cur + [w]), font=f) > maxw and cur: lines.append(" ".join(cur)); cur = [w]
        else: cur.append(w)
    lines.append(" ".join(cur)); return lines

# ---------------- diagrams: list of primitives in a 900x600 box ----------------
# primitive: ("line", pts, color, width) | ("rect", box, color, width, fill) | ("text", xy, str, size, color) | ("arc", box, a0, a1, color, width) | ("arrow", p0, p1, color, width) | ("hatch", box, color)
def dim(x0, x1, y, label, col=GOLD):
    return [("line", [(x0, y), (x1, y)], col, 3), ("line", [(x0, y - 14), (x0, y + 14)], col, 3), ("line", [(x1, y - 14), (x1, y + 14)], col, 3),
            ("text", ((x0 + x1) / 2, y - 46), label, 34, col)]
def arrow(p0, p1, col=GOLD, w=4): return [("arrow", p0, p1, col, w)]
def support_pin(x, y): return [("line", [(x, y), (x - 28, y + 40), (x + 28, y + 40), (x, y)], LINE, 4), ("line", [(x - 40, y + 46), (x + 40, y + 46)], LINE, 4)]
def support_roller(x, y): return [("line", [(x, y), (x - 28, y + 34), (x + 28, y + 34), (x, y)], LINE, 4), ("circle", (x - 14, y + 44, 8), LINE, 3), ("circle", (x + 14, y + 44, 8), LINE, 3)]

def D_beam_udl(p):
    P = [("rect", (100, 300, 800, 340), LINE, 4, None)] + support_pin(100, 340) + support_roller(800, 340)
    for x in range(110, 800, 50): P += arrow((x, 200), (x, 292), GOLD, 3)
    P += [("line", [(110, 200), (790, 200)], GOLD, 3), ("text", (450, 150), p.get("label", "w kN/m"), 34, GOLD)]
    P += dim(100, 800, 470, p.get("span", "L"), DIM)
    if p.get("mark"):
        for x, s in p["mark"]: P += [("text", (x, 380), s, 40, WHITE)]
    return P
def D_cantilever(p):
    P = [("rect", (60, 140, 140, 520), LINE, 4, None), ("hatch", (60, 140, 140, 520), DIM), ("rect", (140, 300, 780, 340), LINE, 4, None)]
    P += arrow((760, 180), (760, 292), GOLD, 5) + [("text", (760, 130), p.get("label", "P"), 36, GOLD)]
    P += [("text", (460, 230), "TOP ?", 34, WHITE), ("text", (460, 380), "BOTTOM ?", 34, WHITE)] if p.get("ask") else []
    P += dim(140, 780, 470, p.get("span", "L"), DIM); return P
def D_stair(p):
    n = p.get("n", 6); R = p.get("rpx", 55); T = p.get("tpx", 95); x0, y0 = 120, 540
    pts = [(x0, y0)]
    for i in range(n): pts += [(x0 + i * T, y0 - (i + 1) * R), (x0 + (i + 1) * T, y0 - (i + 1) * R)]
    P = [("line", pts, LINE, 5), ("line", [(x0, y0), (x0 + n * T, y0)], DIM, 2)]
    P += [("line", [(x0 + 2 * T + 6, y0 - 2 * R), (x0 + 2 * T + 6, y0 - 3 * R)], GOLD, 4), ("text", (x0 + 2 * T + 60, y0 - 2.5 * R - 18), p.get("r", "R"), 34, GOLD)]
    P += [("line", [(x0 + 3 * T, y0 - 4 * R - 14), (x0 + 4 * T, y0 - 4 * R - 14)], GOLD, 4), ("text", (x0 + 3.5 * T, y0 - 4 * R - 64), p.get("tr", "T"), 34, GOLD)]
    if p.get("height"): P += [("line", [(x0 + n * T + 60, y0), (x0 + n * T + 60, y0 - n * R)], DIM, 3), ("text", (x0 + n * T + 150, y0 - n * R / 2 - 20), p["height"], 34, DIM)]
    return P
def D_bond(p):
    kind = p.get("kind", "english"); P = []; L, Hh, Hd = 160, 60, 76; y = 520
    for row in range(5):
        x = 60; i = 0
        if kind == "english": seq = ["S"] * 6 if row % 2 == 0 else ["H"] * 12
        elif kind == "flemish": seq = (["S", "H"] * 6) if row % 2 == 0 else (["H", "S"] * 6)
        else: seq = ["S"] * 6
        if kind == "stretcher" and row % 2: x -= L / 2
        if kind == "english" and row % 2: x = 60
        for s in seq:
            w = L if s == "S" else Hd
            if x + w > 860: w = 860 - x
            if w > 8 and x < 860: P.append(("rect", (max(60, x), y - Hh, x + w - 6, y - 6), LINE, 3, (60, 70, 90) if s == "H" else None))
            x += w
            if x >= 860: break
        y -= Hh
    return P
def D_sun(p):
    P = [("line", [(80, 520), (840, 520)], DIM, 3), ("rect", (300, 260, 320, 520), LINE, 4, None), ("line", [(300, 260), (300 - p.get("oh", 140), 260)], GOLD, 8)]
    P += [("rect", (304, 320, 316, 470), (120, 190, 255), 3, None)]
    ang = math.radians(p.get("alt", 60)); sx, sy = 300 + 520 * math.cos(ang) * -1, 260 - 520 * math.sin(ang)
    P += [("circle", (sx if sx > 60 else 80, max(70, sy), 34), GOLD, 5)]
    P += arrow((max(110, sx + 30), max(100, sy + 30)), (300 - 60, 250), GOLD, 3)
    P += [("text", (560, 130), p.get("label", "Summer sun"), 34, GOLD)]; return P
def D_compass(p):
    P = [("rect", (250, 170, 650, 470), LINE, 5, None)]
    for side, (x, y) in {"N": (450, 110), "S": (450, 490), "E": (700, 300), "W": (200, 300)}.items():
        P += [("text", (x, y - 20), side, 44, GOLD if side in p.get("hl", "") else DIM)]
    P += arrow((450, 330), (450, 220), WHITE, 4)
    P += [("circle", (820, 120, 40), GOLD, 5)] + arrow((780, 150), (660, 260), GOLD, 3); return P
def D_plot(p):
    P = [("rect", (150, 120, 750, 520), LINE, 4, None), ("rect", (250, 220, 650, 440), GOLD, 4, (80, 66, 30))]
    P += [("text", (450, 60), p.get("plot", "Plot 200 m²"), 36, WHITE), ("text", (450, 300), p.get("bldg", "?"), 40, GOLD)]
    P += [("text", (200, 330), "setback", 24, DIM)]; return P
def D_scale(p):
    P = [("rect", (100, 260, 800, 340), LINE, 4, None)]
    for i in range(11): P += [("line", [(100 + i * 70, 260), (100 + i * 70, 300 if i % 5 else 320)], LINE, 3)]
    P += [("text", (450, 180), p.get("label", "1:100"), 44, GOLD)] + dim(100, 100 + p.get("cm", 6) * 70 / 1, 430, p.get("dl", "? m"), GOLD); return P
def D_arch(p):
    kind = p.get("kind", "semi"); P = [("line", [(180, 540), (180, 330)], LINE, 8), ("line", [(720, 540), (720, 330)], LINE, 8)]
    if kind == "semi": P += [("arc", (180, 60, 720, 600), 180, 360, LINE, 8)]
    else: P += [("arc", (180, -30, 900, 690), 180, 270 - 22, LINE, 8), ("arc", (0, -30, 720, 690), 270 + 22, 360, LINE, 8)]
    P += arrow((180, 520), (90, 520), RED, 5) + arrow((720, 520), (810, 520), RED, 5) + [("text", (450, 470), "thrust?", 34, RED)]; return P
def D_truss(p):
    xs = [100 + i * 175 for i in range(5)]; top = 200; bot = 470
    P = [("line", [(xs[0], bot), (xs[-1], bot)], LINE, 5), ("line", [(xs[0], bot), (450, top), (xs[-1], bot)], LINE, 5)]
    for x in xs[1:-1]:
        yt = top + abs(x - 450) / 350 * (bot - top); P += [("line", [(x, bot), (x, yt)], DIM, 3)]
    P += support_pin(xs[0], bot) + support_roller(xs[-1], bot) + arrow((450, 90), (450, 190), GOLD, 5)
    if p.get("hl") == "top": P += [("line", [(xs[0], bot), (450, top)], GOLD, 7)]
    if p.get("hl") == "bottom": P += [("line", [(xs[0], bot), (xs[-1], bot)], GOLD, 7)]
    return P
def D_dome(p):
    P = [("arc", (200, 120, 700, 620), 180, 360, LINE, 7), ("line", [(200, 370), (700, 370)], DIM, 3)]
    P += [("line", [(200, 370), (200, 540)], LINE, 7), ("line", [(700, 370), (700, 540)], LINE, 7)]
    P += arrow((200, 380), (110, 380), RED, 5) + arrow((700, 380), (790, 380), RED, 5) + [("rect", (190, 360, 710, 382), GOLD, 3, None)]; return P
def D_roofs(p):
    k = p.get("kind", "gable"); P = [("rect", (220, 330, 680, 540), LINE, 4, None)]
    if k == "gable": P += [("line", [(180, 340), (450, 140), (720, 340)], GOLD, 6)]
    elif k == "hip": P += [("line", [(180, 340), (330, 180), (570, 180), (720, 340)], GOLD, 6)]
    elif k == "mansard": P += [("line", [(180, 340), (230, 200), (330, 150), (570, 150), (670, 200), (720, 340)], GOLD, 6)]
    elif k == "shed": P += [("line", [(180, 340), (720, 200)], GOLD, 6)]
    return P
def D_footing(p):
    P = [("rect", (410, 80, 490, 380), LINE, 5, None), ("rect", (250, 380, 650, 450), GOLD, 5, (60, 50, 20)), ("line", [(80, 300), (820, 300)], DIM, 2)]
    P += arrow((450, 10), (450, 70), GOLD, 5) + [("text", (450, -40), p.get("load", "P"), 34, GOLD), ("text", (450, 480), p.get("soil", "SBC"), 32, DIM)]
    for x in range(260, 650, 40): P += arrow((x, 560), (x, 460), DIM, 2)
    return P
def D_rain(p):
    P = [("rect", (200, 300, 700, 330), LINE, 5, None), ("rect", (230, 330, 670, 540), LINE, 3, None), ("rect", (720, 400, 840, 540), GOLD, 4, (40, 70, 110))]
    for i in range(14): x = 220 + i * 34; P += [("line", [(x, 120 + (i % 3) * 25), (x - 12, 170 + (i % 3) * 25)], (120, 190, 255), 3)]
    P += arrow((700, 315), (760, 400), (120, 190, 255), 4) + [("text", (450, 60), p.get("label", "Roof 100 m²"), 34, WHITE)]; return P
def D_section_wall(p):
    P = [("rect", (300, 120, 420, 540), LINE, 4, (70, 60, 50)), ("hatch", (300, 120, 420, 540), DIM)]
    P += [("text", (180, 300), "Bahar", 34, GOLD), ("text", (650, 300), "Andar", 34, (120, 190, 255))]
    P += [("circle", (120, 140, 40), GOLD, 5)] + arrow((170, 200), (290, 300), GOLD, 4); return P

def _fit(P, ymax=520):
    ys = []
    for pr in P:
        k = pr[0]
        if k in ("line", "poly"): ys += [q[1] for q in pr[1]]
        elif k in ("rect", "hatch", "arc"): ys += [pr[1][1], pr[1][3]]
        elif k == "text": ys += [pr[1][1], pr[1][1] + pr[3]]
        elif k == "circle": ys += [pr[1][1] - pr[1][2], pr[1][1] + pr[1][2]]
        elif k == "arrow": ys += [pr[1][1], pr[2][1]]
    if not ys: return P
    y0, y1 = min(ys), max(ys)
    if y1 <= ymax: return P
    top = max(0, y0); kf = (ymax - top) / (y1 - top)
    Y = lambda y: top + (y - top) * kf
    out = []
    for pr in P:
        k = pr[0]
        if k in ("line", "poly"): out.append((k, [(x, Y(y)) for x, y in pr[1]]) + tuple(pr[2:]))
        elif k in ("rect", "hatch", "arc"): b = pr[1]; out.append((k, (b[0], Y(b[1]), b[2], Y(b[3]))) + tuple(pr[2:]))
        elif k == "text": out.append((k, (pr[1][0], Y(pr[1][1]))) + tuple(pr[2:]))
        elif k == "circle": out.append((k, (pr[1][0], Y(pr[1][1]), pr[1][2])) + tuple(pr[2:]))
        elif k == "arrow": out.append((k, (pr[1][0], Y(pr[1][1])), (pr[2][0], Y(pr[2][1]))) + tuple(pr[3:]))
        else: out.append(pr)
    return out

BLUE = (120, 190, 255)
def D_plan(p):
    P = [("rect", (120, 120, 780, 520), LINE, 7, None), ("line", [(450, 120), (450, 520)], LINE, 5), ("line", [(120, 330), (450, 330)], LINE, 5)]
    P += [("line", [(450, 380), (450, 450)], INK, 9), ("arc", (380, 380, 520, 520), 270, 360, GOLD, 3)]
    P += [("line", [(250, 520), (350, 520)], BLUE, 9), ("line", [(600, 120), (700, 120)], BLUE, 9)]
    for t, xy in zip(p.get("rooms", ["BED", "TOILET", "LIVING"]), [(285, 210), (285, 410), (615, 300)]): P += [("text", xy, t, 32, WHITE)]
    if p.get("dim"): P += [("text", (450, 50), p["dim"], 34, GOLD)]
    if p.get("hl") == "window": P += [("circle", (300, 520, 46), GOLD, 4)]
    if p.get("hl") == "door": P += [("circle", (450, 420, 60), GOLD, 4)]
    return P
def D_floor_section(p):
    P = [("line", [(80, 540), (820, 540)], DIM, 3), ("rect", (120, 470, 780, 520), LINE, 4, (60, 60, 70)), ("rect", (120, 250, 780, 285), LINE, 4, (60, 60, 70))]
    P += [("rect", (120, 285, 160, 470), LINE, 3, None), ("rect", (740, 285, 780, 470), LINE, 3, None), ("rect", (120, 60, 160, 250), LINE, 3, None), ("rect", (740, 60, 780, 250), LINE, 3, None)]
    P += [("line", [(860, 470), (860, 250)], GOLD, 4), ("text", (860, 190), p.get("ftf", "F-to-F ?"), 30, GOLD)]
    P += [("text", (450, 360), p.get("label", "clear height"), 30, WHITE), ("text", (450, 555), p.get("plinth", "plinth"), 26, DIM)]
    return P
def D_grid(p):
    P = []
    xs = [150, 450, 750]; ys = [150, 350, 550]
    for x in xs: P += [("line", [(x, 100), (x, 600)], DIM, 2)]
    for y in ys: P += [("line", [(100, y), (800, y)], DIM, 2)]
    for x in xs:
        for y in ys: P += [("rect", (x - 18, y - 18, x + 18, y + 18), LINE, 3, (90, 100, 120))]
    P += dim(150, 450, 60, p.get("span", "6 m"), GOLD)
    if p.get("hl"): P += [("rect", (150, 150, 450, 350), GOLD, 5, (80, 66, 30))]
    return P
def D_ramp(p):
    P = [("line", [(100, 520), (800, 520)], DIM, 3), ("line", [(100, 520), (800, 360)], GOLD, 7), ("line", [(800, 360), (800, 520)], LINE, 4)]
    P += [("text", (860, 420), p.get("rise", "rise"), 32, WHITE), ("text", (450, 580), p.get("run", "length ?"), 32, WHITE), ("text", (400, 330), p.get("label", "1:12"), 40, GOLD)]
    P += [("circle", (190, 470, 30), BLUE, 4), ("circle", (250, 470, 30), BLUE, 4)]
    return P
def D_window(p):
    P = [("line", [(100, 560), (800, 560)], DIM, 3), ("rect", (250, 120, 650, 560), LINE, 4, None), ("rect", (330, 250, 570, 450), BLUE, 4, (30, 50, 80))]
    P += [("rect", (300, 220, 600, 250), GOLD, 4, (80, 66, 30)), ("line", [(300, 210), (200, 210)], GOLD, 7)]
    P += [("line", [(700, 450), (700, 560)], WHITE, 3), ("text", (770, 490), p.get("sill", "sill ?"), 30, WHITE)]
    P += [("text", (450, 160), p.get("top", "lintel"), 30, GOLD), ("text", (150, 150), p.get("chajja", "chajja"), 28, GOLD)]
    return P
def D_tank(p):
    P = [("line", [(300, 180), (700, 180), (820, 100), (420, 100), (300, 180)], LINE, 4), ("rect", (300, 180, 700, 480), LINE, 4, None)]
    P += [("line", [(700, 480), (820, 400), (820, 100)], LINE, 4), ("rect", (304, 260, 696, 476), BLUE, 2, (30, 60, 100))]
    P += dim(300, 700, 540, p.get("l", "L"), GOLD) + [("text", (900, 300), p.get("h", "H"), 34, GOLD), ("text", (800, 40), p.get("b", "B"), 34, GOLD)]
    return P
def D_parking(p):
    P = [("line", [(100, 140), (800, 140)], LINE, 3), ("line", [(100, 400), (800, 400)], LINE, 3)]
    for x in range(100, 801, 140): P += [("line", [(x, 140), (x, 400)], LINE, 3)]
    P += [("rect", (130, 170, 210, 370), BLUE, 3, None), ("rect", (410, 170, 490, 370), BLUE, 3, None)]
    P += dim(100, 240, 90, p.get("w", "2.5 m"), GOLD) + [("text", (870, 250), p.get("d", "5 m"), 32, GOLD), ("text", (450, 470), p.get("aisle", "aisle ?"), 32, WHITE)]
    return P
def D_lintel(p):
    P = [("rect", (100, 100, 800, 560), LINE, 3, (70, 60, 50)), ("rect", (320, 280, 580, 560), INK, 3, (12, 14, 20)), ("rect", (260, 230, 640, 280), GOLD, 5, (80, 66, 30))]
    P += arrow((450, 120), (450, 220), RED, 5) + dim(260, 320, 200, p.get("bear", "?"), WHITE) + dim(320, 580, 620, p.get("open", "1.2 m"), GOLD)
    return P
def D_wind(p):
    P = [("rect", (220, 160, 680, 500), LINE, 6, None), ("line", [(220, 280), (220, 380)], BLUE, 10), ("line", [(680, 260 - 60 * p.get("big", 0)), (680, 360 + 60 * p.get("big", 0))], BLUE, 10)]
    for y in (300, 330, 360):
        P += arrow((80, y), (210, y), BLUE, 3)
        if p.get("cross", 1): P += arrow((240, y), (660, y - 30), (180, 220, 255), 2) + arrow((700, y - 30), (840, y - 30), BLUE, 3)
    P += [("text", (450, 110), p.get("label", "Cross ventilation"), 32, WHITE)]
    return P
def D_shadow(p):
    P = [("line", [(60, 520), (860, 520)], DIM, 3), ("rect", (200, 220, 240, 520), LINE, 4, (90, 100, 120))]
    P += [("line", [(240, 520), (240 + p.get("lpx", 300), 520)], (60, 60, 80), 14), ("line", [(220, 220), (240 + p.get("lpx", 300), 520)], GOLD, 3)]
    P += [("circle", (90, 100, 36), GOLD, 5), ("text", (130, 360), p.get("h", "H"), 34, WHITE), ("text", (240 + p.get("lpx", 300) / 2, 560), p.get("l", "shadow ?"), 32, GOLD), ("text", (620, 440), p.get("ang", "45°"), 34, GOLD)]
    return P
def D_lamp(p):
    P = [("circle", (150, 300, 30), GOLD, 6), ("line", [(180, 300), (420, 180)], GOLD, 2), ("line", [(180, 300), (420, 420)], GOLD, 2), ("line", [(180, 300), (760, 60)], DIM, 2), ("line", [(180, 300), (760, 540)], DIM, 2)]
    P += [("rect", (410, 180, 430, 420), LINE, 4, (80, 66, 30)), ("rect", (750, 60, 770, 540), LINE, 4, None)]
    P += [("text", (420, 470), p.get("d1", "d"), 32, WHITE), ("text", (760, 590), p.get("d2", "2d"), 32, WHITE)]
    return P
def D_slab(p):
    k = p.get("kind", "one")
    P = [("rect", (150, 150, 750, 450 if k == "one" else 550), LINE, 5, (50, 55, 70))]
    if k == "one": P += arrow((450, 300), (450, 170), GOLD, 4) + arrow((450, 300), (450, 430), GOLD, 4) + dim(150, 750, 520, p.get("ly", "Ly"), DIM)
    else: P += arrow((450, 350), (450, 170), GOLD, 4) + arrow((450, 350), (450, 530), GOLD, 4) + arrow((450, 350), (170, 350), GOLD, 4) + arrow((450, 350), (730, 350), GOLD, 4)
    P += [("text", (450, 90), p.get("label", "Ly/Lx ?"), 34, WHITE)]
    return P
def D_pitch(p):
    P = [("line", [(150, 500), (750, 500)], LINE, 5), ("line", [(150, 500), (450, 500 - p.get("rpx", 200))], GOLD, 6), ("line", [(450, 500), (450, 500 - p.get("rpx", 200))], DIM, 3)]
    P += [("text", (300, 540), p.get("run", "run"), 30, WHITE), ("text", (520, 500 - p.get("rpx", 200) / 2), p.get("rise", "rise"), 30, WHITE), ("text", (250, 360), p.get("slope", "slope ?"), 32, GOLD)]
    return P
def D_drain(p):
    P = [("line", [(100, 300), (800, 380)], BLUE, 10), ("line", [(100, 380), (800, 380)], DIM, 2), ("line", [(800, 300), (800, 380)], WHITE, 3)]
    P += arrow((300, 250), (600, 285), BLUE, 3) + [("text", (450, 450), p.get("label", "1:40 slope"), 34, GOLD), ("text", (860, 330), p.get("drop", "drop ?"), 30, WHITE)]
    return P
def D_none(p): return []
def D_bsec(p):
    """Beam / slab cross-section: concrete outline, stirrup, bottom + top bars, cover dimension, b x D labels."""
    x0, x1, y0, y1 = 300, 600, 80, 500; c = 36
    P = [("rect", (x0, y0, x1, y1), LINE, 5, (55, 58, 70)), ("rect", (x0 + c, y0 + c, x1 - c, y1 - c), DIM, 3, None)]
    nb, nt = int(p.get("nb", 3)), int(p.get("nt", 2))
    for i in range(nb): x = x0 + c + 22 + i * (x1 - x0 - 2 * c - 44) / max(1, nb - 1); P += [("circle", (x, y1 - c - 22, 12), GOLD, 12)]
    for i in range(nt): x = x0 + c + 22 + i * (x1 - x0 - 2 * c - 44) / max(1, nt - 1); P += [("circle", (x, y0 + c + 22, 9), WHITE, 9)]
    P += dim(x0, x1, y1 + 60, p.get("b", "b"), DIM) + [("text", (x1 + 110, (y0 + y1) / 2 - 20), p.get("d", "D"), 34, DIM)]
    if p.get("cover"): P += [("line", [(x0 - 40, y1), (x0 - 40, y1 - c)], GOLD, 4), ("text", (x0 - 130, y1 - 60), p["cover"], 32, GOLD)]
    if p.get("label"): P += [("text", ((x0 + x1) / 2, y0 - 60), p["label"], 34, WHITE)]
    return P
def D_cavity(p):
    """Cavity wall plan-section: outer + inner brick leaf, air gap, wall ties (sloping outwards), weep hole + DPC at the base."""
    BR = (150, 70, 45)
    P = [("rect", (150, 120, 330, 520), LINE, 4, BR), ("rect", (410, 120, 590, 520), LINE, 4, BR)]
    for y in (200, 330, 460): P += [("line", [(250, y + 8), (490, y)], GOLD, 6)]
    P += [("line", [(150, 520), (330, 520)], BLUE, 8), ("line", [(410, 520), (590, 520)], BLUE, 8)]
    P += arrow((60, 160), (140, 160), BLUE, 4) + arrow((60, 230), (140, 230), BLUE, 4)
    if p.get("weep", 1): P += [("rect", (150, 480, 175, 505), BLUE, 3, (20, 30, 50))] + arrow((150, 495), (70, 545), BLUE, 3)
    P += [("text", (240, 80), p.get("lo", "bahar"), 30, DIM), ("text", (500, 80), p.get("li", "andar"), 30, DIM)]
    P += dim(330, 410, 590, p.get("gap", "cavity"), GOLD)
    if p.get("label"): P += [("text", (760, 300), p["label"], 32, WHITE)]
    return P
def D_brick(p):
    """One brick in elevation + side, with mortar joint and size labels (modular brick questions)."""
    P = [("rect", (120, 200, 620, 420), LINE, 5, (150, 70, 45)), ("rect", (620, 200, 650, 420), DIM, 2, (200, 195, 185)),
         ("rect", (120, 420, 650, 450), DIM, 2, (200, 195, 185))]
    P += dim(120, 620, 500, p.get("l", "190"), GOLD) + [("text", (720, 300), p.get("h", "90"), 34, GOLD), ("text", (720, 380), p.get("j", "+10 joint"), 28, DIM)]
    if p.get("label"): P += [("text", (380, 130), p["label"], 34, WHITE)]
    return P
def D_dado(p):
    """Wall elevation: dado tiles on the left up to height h, plaster + skirting band on the right (dd13 / finishes questions).
    dp: h (dado label), sk (skirting label), w (width label), label (top), hl ('dado'|'skirting')."""
    P = [("line", [(80, 500), (820, 500)], LINE, 5), ("rect", (120, 90, 780, 500), DIM, 2, (38, 44, 56))]
    for i in range(4):
        for k in range(4):
            x0 = 120 + i * 82; y0 = 500 - (k + 1) * 82
            P.append(("rect", (x0 + 3, y0 + 3, x0 + 79, y0 + 79), BLUE, 2, (52, 82, 112)))
    P += [("rect", (450, 472, 780, 500), GOLD, 3, (150, 98, 60))]
    P += [("line", [(95, 500), (95, 172)], GOLD, 3), ("line", [(80, 172), (110, 172)], GOLD, 3), ("text", (285, 112), p.get("h", "dado ?"), 34, GOLD)]
    P += [("arrow", (640, 400), (640, 468), WHITE, 3), ("text", (640, 340), p.get("sk", "skirting ?"), 30, WHITE)]
    if p.get("w"): P += dim(120, 450, 560, p["w"], GOLD)
    if p.get("label"): P += [("text", (615, 150), p["label"], 32, WHITE)]
    if p.get("hl") == "dado": P += [("rect", (110, 160, 460, 510), GOLD, 4, None)]
    if p.get("hl") == "skirting": P += [("rect", (440, 462, 790, 510), GOLD, 4, None)]
    return P
def D_tilegrid(p):
    """Room plan with a tile grid (n x m), dims, optional door gap. dp: nx, ny, a (width label), b (depth label), door (0/1), label."""
    nx, ny = int(p.get("nx", 5)), int(p.get("ny", 7)); x0, y0, x1, y1 = 190, 90, 710, 480
    P = [("rect", (x0, y0, x1, y1), LINE, 6, (34, 40, 52))]
    for i in range(1, nx): x = x0 + (x1 - x0) * i / nx; P.append(("line", [(x, y0), (x, y1)], DIM, 2))
    for j in range(1, ny): y = y0 + (y1 - y0) * j / ny; P.append(("line", [(x0, y), (x1, y)], DIM, 2))
    P.append(("rect", (x0 + 3, y0 + 3, x0 + (x1 - x0) / nx - 3, y0 + (y1 - y0) / ny - 3), GOLD, 3, None))
    if p.get("door"): P += [("line", [(x0 + 60, y1), (x0 + 160, y1)], INK, 12), ("arc", (x0 - 40, y1 - 100, x0 + 160, y1 + 100), 270, 360, GOLD, 3)]
    P += dim(x0, x1, 540, p.get("a", "4 m"), GOLD) + [("line", [(770, y0), (770, y1)], GOLD, 3), ("text", (830, (y0 + y1) / 2 - 18), p.get("b", "3 m"), 34, GOLD)]
    if p.get("label"): P += [("text", (450, 30), p["label"], 32, WHITE)]
    return P
def D_layers(p):
    """Ground-floor layer stack (dd12): tile, mortar, base concrete, sand, earth with thickness labels. dp: t (list of 4 labels), label, hl (index)."""
    t = p.get("t", ["tile", "mortar", "base concrete", "ret (sand)"])
    bands = [(90, 140, (200, 205, 215)), (140, 190, (150, 150, 150)), (190, 320, (110, 112, 118)), (320, 450, (190, 160, 110))]
    P = []
    for i, (a, b, c) in enumerate(bands):
        P.append(("rect", (140, a, 560, b), LINE, 3, c)); P.append(("text", (740, (a + b) / 2 - 20), t[i], 36, GOLD if p.get("hl") == i else WHITE))
        P.append(("line", [(570, (a + b) / 2), (610, (a + b) / 2)], DIM, 2))
    P += [("hatch", (140, 450, 560, 520), DIM), ("text", (740, 465), p.get("earth", "kooti mitti"), 32, DIM)]
    if p.get("label"): P += [("text", (350, 30), p["label"], 34, GOLD)]
    return P
def D_trap(p):
    """P-trap section: pipe U-bend with trapped water seal, sewer gas arrows blocked. dp: seal (label), label, vent (0/1)."""
    BL = (120, 190, 255)
    P = [("line", [(200, 60), (200, 330)], LINE, 8), ("line", [(300, 60), (300, 300)], LINE, 8),
         ("line", [(200, 330), (200, 420), (560, 420), (560, 260), (820, 260)], LINE, 8),
         ("line", [(300, 300), (300, 330), (460, 330), (460, 180), (820, 180)], LINE, 8),
         ("rect", (206, 300, 554, 414), BL, 2, (30, 70, 120)), ("rect", (466, 300, 554, 414), BL, 2, (30, 70, 120))]
    P += arrow((900, 220), (600, 220), RED, 4) + [("line", [(575, 190), (575, 250)], RED, 6)]
    P += [("line", [(150, 300), (150, 330)], GOLD, 4), ("text", (110, 345), p.get("seal", "seal ?"), 32, GOLD)]
    P += [("text", (380, 470), "water seal", 30, BL), ("text", (760, 110), "sewer gas", 30, RED)]
    if p.get("vent"): P += [("line", [(700, 180), (700, 20)], GREEN, 6), ("text", (620, 0), "vent", 30, GREEN)]
    if p.get("label"): P += [("text", (250, 10), p["label"], 32, WHITE)]
    return P
def D_exits(p):
    """Floor plan with two exit stairs; mode 'near' (side by side, one fire blocks both) or 'far' (remote). dp: mode, label."""
    P = [("rect", (110, 110, 790, 500), LINE, 6, (34, 40, 52)), ("line", [(110, 305), (790, 305)], DIM, 2)]
    far = p.get("mode", "far") == "far"
    xs = [(130, 230), (670, 770)] if far else [(130, 230), (250, 350)]
    for a, b in xs:
        P.append(("rect", (a, 130, b, 280), GREEN, 4, (30, 70, 50)))
        for k in range(5): P.append(("line", [(a + 8, 150 + k * 25), (b - 8, 150 + k * 25)], GREEN, 2))
    P += [("circle", (290 if not far else 450, 400, 46), RED, 5), ("text", (290 if not far else 450, 455), "aag", 30, RED)]
    if not far: P += [("line", [(130, 130), (350, 280)], RED, 4), ("line", [(350, 130), (130, 280)], RED, 4)]
    P += [("text", (450, 30), p.get("label", "EXIT ?"), 34, GOLD)]
    return P
def D_lap(p):
    """Two rebars overlapping (lap splice) inside a concrete strip, lap length dimension. dp: lap (label), label."""
    P = [("rect", (60, 220, 840, 420), LINE, 3, (60, 62, 70)), ("line", [(80, 300), (560, 300)], GOLD, 12), ("line", [(340, 340), (820, 340)], GOLD, 12)]
    P += arrow((150, 300), (80, 300), RED, 4) + arrow((750, 340), (830, 340), RED, 4)
    P += dim(340, 560, 500, p.get("lap", "lap = ?"), WHITE)
    if p.get("label"): P += [("text", (450, 130), p["label"], 34, GOLD)]
    return P
def D_furn(p):
    """Side elevation: floor, one furniture item (table / counter / chair / wardrobe), height dimension with '?' (ergonomics questions)."""
    kind = p.get("kind", "table"); P = [("line", [(80, 560), (820, 560)], DIM, 4), ("hatch", (80, 560, 820, 600), DIM)]
    if kind == "counter":
        P += [("rect", (200, 300, 700, 560), LINE, 5, (60, 70, 90)), ("rect", (190, 280, 710, 300), GOLD, 4, (80, 66, 30)), ("rect", (230, 520, 670, 560), DIM, 3, None)]
        top = 280
    elif kind == "chair":
        P += [("rect", (300, 400, 600, 420), GOLD, 4, (80, 66, 30)), ("line", [(310, 420), (310, 560)], LINE, 6), ("line", [(590, 420), (590, 560)], LINE, 6), ("line", [(590, 400), (590, 160)], LINE, 6)]
        top = 400
    elif kind == "wardrobe":
        P += [("rect", (300, 80, 600, 560), LINE, 5, (60, 70, 90)), ("line", [(320, 150), (580, 150)], GOLD, 4)]
        P += dim(300, 600, 620, "depth ?", GOLD); return P
    else:
        P += [("rect", (180, 330, 720, 350), GOLD, 4, (80, 66, 30)), ("line", [(220, 350), (220, 560)], LINE, 6), ("line", [(680, 350), (680, 560)], LINE, 6)]
        top = 330
    P += [("arrow", (780, 560), (780, top), GOLD, 3), ("arrow", (780, top), (780, 560), GOLD, 3), ("text", (780, top - 50), p.get("label", "? mm"), 34, GOLD)]
    if p.get("title"): P += [("text", (450, 40), p["title"], 34, WHITE)]
    return P
DIAG = dict(beam_udl=D_beam_udl, cantilever=D_cantilever, stair=D_stair, bond=D_bond, sun=D_sun, compass=D_compass, plot=D_plot, scale=D_scale,
            arch=D_arch, truss=D_truss, dome=D_dome, roof=D_roofs, footing=D_footing, rain=D_rain, wall=D_section_wall, none=D_none,
            plan=D_plan, fsection=D_floor_section, grid=D_grid, ramp=D_ramp, window=D_window, tank=D_tank, parking=D_parking, lintel=D_lintel,
            wind=D_wind, shadow=D_shadow, lamp=D_lamp, slab=D_slab, pitch=D_pitch, drain=D_drain, bsec=D_bsec, cavity=D_cavity, brick=D_brick,
            dado=D_dado, tilegrid=D_tilegrid, layers=D_layers, trap=D_trap, exits=D_exits, lap=D_lap, furn=D_furn)
for _k in list(DIAG): DIAG[_k] = (lambda f: (lambda p: _fit(f(p))))(DIAG[_k])

LW = 1.5
def draw_diagram(fr, prims, prog, ox=90, oy=470, a=1.0, sc=1.0):
    """prog 0..1 reveals primitives in order (stroke-on)."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    n = len(prims)
    if n == 0: return
    for i, pr in enumerate(prims):
        k = max(0, min(1, prog * n - i))
        if k <= 0: break
        kind = pr[0]
        def T(pt): return (ox + pt[0] * sc, oy + pt[1] * sc)
        if kind == "line":
            pts = [T(q) for q in pr[1]]; col = pr[2] + (int(255 * a),)
            segs = list(zip(pts[:-1], pts[1:])); total = sum(math.dist(p0, p1) for p0, p1 in segs) or 1; left = total * k
            for p0, p1 in segs:
                L = math.dist(p0, p1)
                if left <= 0: break
                u = min(1, left / L) if L else 1
                d.line([p0, (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)], fill=col, width=max(2, int(pr[3] * sc * LW))); left -= L
        elif kind == "rect":
            x0, y0, x1, y1 = pr[1]; x0, y0 = T((x0, y0)); x1, y1 = T((x1, y1))
            if pr[4] and k > 0.5: d.rectangle([x0, y0, x1, y1], fill=pr[4] + (int(255 * a * (k - .5) * 2),))
            pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]; per = 2 * ((x1 - x0) + (y1 - y0)); left = per * k
            for p0, p1 in zip(pts[:-1], pts[1:]):
                L = math.dist(p0, p1)
                if left <= 0: break
                u = min(1, left / L); d.line([p0, (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)], fill=pr[2] + (int(255 * a),), width=max(2, int(pr[3] * sc * LW))); left -= L
        elif kind == "poly":                                  # closed polygon: ("poly", pts, line colour, width, fill or None)
            pts = [T(q) for q in pr[1]]
            if len(pr) > 4 and pr[4] and k > 0.5: d.polygon(pts, fill=tuple(pr[4]) + (int(255 * a * (k - .5) * 2),))
            pc = pts + [pts[0]]; left = sum(math.dist(p0, p1) for p0, p1 in zip(pc[:-1], pc[1:])) * k
            for p0, p1 in zip(pc[:-1], pc[1:]):
                L = math.dist(p0, p1)
                if left <= 0: break
                u = min(1, left / L) if L else 1; d.line([p0, (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)], fill=tuple(pr[2]) + (int(255 * a),), width=max(2, int(pr[3] * sc * LW))); left -= L
        elif kind == "hatch":
            x0, y0, x1, y1 = pr[1]
            for j in range(0, int((x1 - x0) + (y1 - y0)), 22):
                if j / ((x1 - x0) + (y1 - y0)) > k: break
                p0 = T((x0 + min(j, x1 - x0), y0 + max(0, j - (x1 - x0)))); p1 = T((x0 + max(0, j - (y1 - y0)), y0 + min(j, y1 - y0)))
                d.line([p0, p1], fill=pr[2] + (int(110 * a),), width=2)
        elif kind == "text":
            x, y = T(pr[1]); f = F(IB, max(12, int(pr[3] * sc))); w = d.textlength(pr[2], font=f)
            d.text((x - w / 2, y + (1 - k) * 10), pr[2], font=f, fill=pr[4] + (int(255 * a * k),))
        elif kind == "arc":
            x0, y0, x1, y1 = pr[1]; x0, y0 = T((x0, y0)); x1, y1 = T((x1, y1))
            d.arc([x0, y0, x1, y1], pr[2], pr[2] + (pr[3] - pr[2]) * k, fill=pr[4] + (int(255 * a),), width=max(2, int(pr[5] * sc * LW)))
        elif kind == "circle":
            x, y, r = pr[1]; x, y = T((x, y)); r *= k * sc
            if len(pr) > 4 and pr[4] and k > 0.5: d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(pr[4]) + (int(255 * a * (k - .5) * 2),))   # optional fill
            d.ellipse([x - r, y - r, x + r, y + r], outline=pr[2] + (int(255 * a),), width=pr[3])
        elif kind == "arrow":
            p0, p1 = T(pr[1]), T(pr[2]); p1 = (p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k)
            d.line([p0, p1], fill=pr[3] + (int(255 * a),), width=max(2, int(pr[4] * sc * LW)))
            ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); s = (10 + pr[4] * 2) * sc
            d.polygon([p1, (p1[0] - s * math.cos(ang - .45), p1[1] - s * math.sin(ang - .45)), (p1[0] - s * math.cos(ang + .45), p1[1] - s * math.sin(ang + .45))], fill=pr[3] + (int(255 * a),))
    glow = lay.resize((lay.width // 4, lay.height // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(2.5)).resize(lay.size, Image.BILINEAR)
    fr.alpha_composite(glow); fr.alpha_composite(glow); fr.alpha_composite(lay)

# ---------------- UI ----------------
def header(fr, quiz, qi, n):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F(IK, 32)
    s = "ARCHI QUIZ"; w = d.textlength(s, font=f)
    d.rounded_rectangle([60, 222, 60 + w + 40, 278], 12, fill=GOLD + (255,)); d.text((80, 230), s, font=f, fill=INK)
    s2 = f"EP {quiz['ep']:02d}  ·  {quiz['short']}"; w2 = d.textlength(s2, font=F(IB, 32))
    d.rounded_rectangle([60 + w + 52, 222, 60 + w + 52 + w2 + 36, 278], 12, fill=(255, 255, 255, 34)); d.text((60 + w + 70, 230), s2, font=F(IB, 32), fill=WHITE)
    if qi is not None:
        seg = (W - 120 - (n - 1) * 10) / n
        for i in range(n):
            x = 60 + i * (seg + 10); col = GOLD + (255,) if i < qi else (WHITE + (255,) if i == qi else (255, 255, 255, 60))
            d.rounded_rectangle([x, 300, x + seg, 310], 5, fill=col)
    fr.alpha_composite(lay)

def ring(fr, cx, cy, frac, num, a):
    lay = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([14, 14, 206, 206], fill=(10, 12, 18, int(210 * a))); d.arc([14, 14, 206, 206], 0, 360, fill=(255, 255, 255, int(40 * a)), width=10)
    if frac > 0: d.arc([14, 14, 206, 206], -90, -90 + 360 * frac, fill=(GOLD if num > 2 else RED) + (int(255 * a),), width=10)
    tc(d, 110, 40, str(num), F(ANTON, 104), WHITE + (int(255 * a),))
    fr.alpha_composite(lay, (int(cx - 110), int(cy - 110)))

TQ = 5.0  # thinking time
QD = 9.0
def question(fr, quiz, qi, t):
    q = quiz["qs"][qi]; n = len(quiz["qs"])
    header(fr, quiz, qi, n)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    qa = ease(t / 0.35); f = F(IK, 54)
    lines = wrap(d, q["q"], f, 900)
    if len(lines) > 3: f = F(IK, 46); lines = wrap(d, q["q"], f, 920)
    tc(d, 120, 336 + (1 - qa) * 20, f"Q{qi + 1}", F(ANTON, 40), GOLD + (int(255 * qa),))
    for i, ln in enumerate(lines): d.text((90, 380 + i * (f.size + 12) + (1 - qa) * 20), ln, font=f, fill=WHITE + (int(255 * qa),))
    fr.alpha_composite(lay)
    T_REV = 0.9 + TQ
    reveal = ease((t - T_REV) / 0.3)
    # diagram
    prims = DIAG[q.get("dg", "none")](q.get("dp", {}))
    if not prims:
        no_ = len(q["o"]); top_ = 1595 - no_ * 128; cy = (380 + len(lines) * (f.size + 12) + top_ - 60) / 2
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay)
        k = ease((t - 0.2) / 0.6) * (1 - 0.8 * reveal); pulse = 1 + 0.03 * math.sin(t * 3)
        r = 170 * pulse
        d2.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], outline=GOLD + (int(120 * k),), width=4)
        d2.arc([W / 2 - r - 30, cy - r - 30, W / 2 + r + 30, cy + r + 30], t * 60, t * 60 + 220, fill=(255, 255, 255, int(70 * k)), width=3)
        tc(d2, W / 2, cy - 130, "?", F(ANTON, 230), GOLD + (int(230 * k),))
        g = lay.filter(ImageFilter.GaussianBlur(10)); fr.alpha_composite(g); fr.alpha_composite(lay)
    if prims:
        no_ = len(q["o"]); top_ = 1595 - no_ * 128
        dy = 380 + len(lines) * (f.size + 12) + 70; avail = top_ - 110 - dy
        sc = min(1.0, avail / 560); dy += 30 * sc
        draw_diagram(fr, prims, eio((t - 0.3) / 1.6), ox=(W - 900 * sc) / 2, oy=dy, a=1 - 0.75 * reveal, sc=sc)
    # options
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    no = len(q["o"]); top = 1595 - no * 128
    for i, o in enumerate(q["o"]):
        a = back((t - 0.6 - i * 0.08) / 0.45); al = ease((t - 0.6 - i * 0.08) / 0.3)
        if al <= 0: continue
        y = top + i * 128 + (1 - a) * 80; x0, x1 = 64, W - 64; ok = i == q["a"]
        fade = 1 - 0.65 * reveal if not ok else 1
        fill = (18, 21, 30, int(225 * al * fade))
        if ok and reveal > 0: fill = GREEN + (int(235 * al),)
        d.rounded_rectangle([x0, y, x1, y + 110], 24, fill=fill, outline=(255, 255, 255, int(60 * al * fade)), width=2)
        d.ellipse([x0 + 16, y + 17, x0 + 92, y + 93], fill=(WHITE if (ok and reveal > .5) else GOLD) + (int(255 * al * fade),))
        tc(d, x0 + 54, y + 27, "ABCD"[i], F(IK, 44), INK + (int(255 * al * fade),))
        ff = F(IB, 46)
        if d.textlength(o, font=ff) > 780: ff = F(IB, 38)
        d.text((x0 + 116, y + 55 - ff.size * 0.62), o, font=ff, fill=(INK if (ok and reveal > .5) else WHITE) + (int(255 * al * fade),))
        if ok and reveal > .5:
            cx, cy = x1 - 58, y + 55; s = 20 * ease((reveal - .5) * 2)
            d.line([(cx - s, cy), (cx - s * .3, cy + s * .7), (cx + s, cy - s * .8)], fill=INK + (255,), width=8)
    fr.alpha_composite(lay)
    if t < T_REV + 0.3:
        tt = max(0, t - 0.9); frac = max(0, 1 - tt / TQ); num = max(1, int(math.ceil(TQ - tt - 1e-6)))
        a = ease((t - 0.5) / 0.3) * (1 - ease((t - T_REV) / 0.3))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); y = top - 62
        d.text((64, y - 30), str(num), font=F(ANTON, 64), fill=(GOLD if num > 2 else RED) + (int(255 * a),))
        d.rounded_rectangle([130, y, W - 64, y + 14], 7, fill=(255, 255, 255, int(45 * a)))
        if frac > 0: d.rounded_rectangle([130, y, 130 + (W - 194) * frac, y + 14], 7, fill=(GOLD if num > 2 else RED) + (int(255 * a),))
        fr.alpha_composite(lay)
    if reveal > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        ex = q["e"]; fe = F(IB, 40); el = wrap(d, ex, fe, 900)
        y0 = top - 40 - len(el) * 52 - 30
        d.rounded_rectangle([60, y0 - 20, W - 60, y0 + len(el) * 52 + 16], 22, fill=(10, 12, 18, int(225 * reveal)), outline=GREEN + (int(200 * reveal),), width=3)
        for i, l in enumerate(el): tc(d, W / 2, y0 + i * 52, l, fe, WHITE + (int(255 * reveal),))
        fr.alpha_composite(lay)

INTRO = 3.0; OUTRO = 7.5
def intro(fr, quiz, t):
    header(fr, quiz, None, 0)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = back(t / 0.4); b = back((t - 0.35) / 0.4); c = ease((t - 0.9) / 0.4); e = ease((t - 1.5) / 0.4)
    L1, L2 = quiz["title"]
    tc(d, W / 2, 520 - (1 - min(1, a)) * 80, L1, F(ANTON, 170 if len(L1) < 11 else 140), WHITE + (int(255 * min(1, max(0, a))),), 6)
    tc(d, W / 2, 720 - (1 - min(1, b)) * 80, L2, F(ANTON, 170 if len(L2) < 11 else 140), GOLD + (int(255 * min(1, max(0, b))),), 6)
    tc(d, W / 2, 960, quiz["hook"], F(IK, 56), WHITE + (int(255 * c),), 5)
    tc(d, W / 2, 1050, f"{len(quiz['qs'])} sawaal  ·  5 second each  ·  sochna padega", F(IB, 40), (215, 215, 215, int(255 * e)), 4)
    fr.alpha_composite(lay)
    prims = DIAG[quiz.get("intro_dg", "truss")](quiz.get("intro_dp", {}))
    draw_diagram(fr, prims, eio(t / 2.4), ox=90, oy=1180, a=0.35)

def outro(fr, quiz, t):
    header(fr, quiz, len(quiz["qs"]), len(quiz["qs"]))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); n = len(quiz["qs"])
    a = back(t / 0.4); tc(d, W / 2, 360 - (1 - min(1, a)) * 60, "SCORE BATAO", F(ANTON, 160), WHITE + (int(255 * min(1, max(a, 0))),), 6)
    tiers = [(f"0 - {n // 3}", "Abhi practice chahiye"), (f"{n // 3 + 1} - {n - 2}", "Solid archi student"), (f"{n - 1} - {n}", "Architect level")]
    for i, (sc, lb) in enumerate(tiers):
        b = back((t - 0.35 - i * 0.15) / 0.4); al = ease((t - 0.35 - i * 0.15) / 0.3)
        if al <= 0: continue
        y = 600 + i * 116; x = 130 + (1 - min(1, b)) * 200
        d.rounded_rectangle([x, y, x + 820, y + 94], 22, fill=(18, 21, 30, int(225 * al)), outline=(GOLD if i == 2 else (255, 255, 255)) + (int(150 * al),), width=3)
        d.text((x + 28, y + 14), sc, font=F(ANTON, 60), fill=GOLD + (int(255 * al),)); d.text((x + 250, y + 22), lb, font=F(IK, 46), fill=WHITE + (int(255 * al),))
    c = ease((t - 1.3) / 0.4)
    tc(d, W / 2, 985, "Comment karo:", F(IB, 44), (220, 220, 220, int(255 * c)), 4)
    for i, l in enumerate(wrap(d, quiz["ask"], F(IK, 54), 940)): tc(d, W / 2, 1042 + i * 66, l, F(IK, 54), GOLD + (int(255 * c),), 5)
    e = back((t - 2.2) / 0.4); ea = ease((t - 2.2) / 0.3)
    if ea > 0:
        s = "FOLLOW  ·  roz naya Archi Quiz"; f = F(IK, 48); tw = d.textlength(s, font=f); y = 1225 + (1 - min(1, e)) * 50
        d.rounded_rectangle([W / 2 - tw / 2 - 44, y, W / 2 + tw / 2 + 44, y + 96], 48, fill=(255, 255, 255, int(255 * ea))); tc(d, W / 2, y + 20, s, f, INK + (int(255 * ea),))
    g = ease((t - 3.0) / 0.4)
    tc(d, W / 2, 1360, quiz["next"], F(IS, 34), (230, 230, 230, int(240 * g)), 3)
    tc(d, W / 2, 1410, "Shuru se dekhna hai? Archi Quiz Ep 01 profile pe", F(IS, 30), (200, 200, 200, int(220 * g)), 3)
    fr.alpha_composite(lay)

def duration(quiz): return INTRO + len(quiz["qs"]) * QD + OUTRO
def frame(quiz, BG, T):
    fr = bg_frame(BG, T)
    if T < INTRO: intro(fr, quiz, T)
    elif T < INTRO + len(quiz["qs"]) * QD:
        u = T - INTRO; qi = int(u / QD); question(fr, quiz, qi, u - qi * QD)
        if u - qi * QD < 0.2 and qi > 0:
            fl = 1 - (u - qi * QD) / 0.2; fr = Image.blend(fr, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.25 * fl)
    else: outro(fr, quiz, T - INTRO - len(quiz["qs"]) * QD)
    return fr.convert("RGB")

def audio(quiz, path, seed):
    SR = 44100; T = duration(quiz); n = int(T * SR); rng = np.random.default_rng(seed); M = np.zeros(n); S = np.zeros(n)
    def add(B, at, sig, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if 0 <= i < n: B[i:j] += sig[:j - i] * g
    progs = [[[220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7], [164.8, 207.7, 246.9]],
             [[146.8, 174.6, 220], [116.5, 146.8, 174.6], [130.8, 164.8, 196], [110, 138.6, 164.8]],
             [[196, 233.1, 293.7], [155.6, 196, 233.1], [174.6, 220, 261.6], [130.8, 155.6, 196]]]
    ch = progs[seed % 3]; bpm = [104, 112, 96][seed % 3]; beat = 60 / bpm
    for b in range(int(T / (4 * beat)) + 1):
        c = ch[b % 4]; k = np.arange(int(4 * beat * SR)) / SR
        pad = sum(np.sin(2 * np.pi * f * k) + 0.25 * np.sin(2 * np.pi * 2 * f * k) for f in c) * 0.03 * np.minimum(1, k / 0.6) * np.minimum(1, (4 * beat - k) / 0.6)
        add(M, b * 4 * beat, pad)
        for s in range(8):
            kk = np.arange(int(beat / 2 * SR)) / SR; f = c[(s * 2) % 3] * 2
            add(M, b * 4 * beat + s * beat / 2, np.sin(2 * np.pi * f * kk) * np.exp(-kk / 0.09) * 0.05)
        add(M, b * 4 * beat, np.sin(2 * np.pi * c[0] / 2 * k) * 0.10 * np.exp(-k / 2.5))
    for i in range(int(T / beat)):
        at = i * beat; k = np.arange(int(0.3 * SR)) / SR
        add(M, at, np.sin(2 * np.pi * (46 + 70 * np.exp(-k / 0.03)) * k) * np.exp(-k / 0.12) * 0.30)
        hh = rng.normal(0, 1, int(0.03 * SR)) * np.exp(-np.arange(int(0.03 * SR)) / SR / 0.008) * 0.035; add(M, at + beat / 2, hh)
    def whoosh(L=0.45):
        s = rng.normal(0, 1, int(L * SR)); s = np.convolve(s, np.ones(30) / 30, 'same'); k = np.arange(len(s)) / SR; return s * np.sin(np.pi * k / L) ** 2
    def tick(fr=1700):
        k = np.arange(int(0.06 * SR)) / SR; return np.sin(2 * np.pi * fr * k) * np.exp(-k / 0.014)
    def sting():
        k = np.arange(int(1.1 * SR)) / SR; return sum(np.sin(2 * np.pi * f * k) * np.exp(-k / 0.45) for f in (523.3, 659.3, 784, 1046.5)) * 0.22
    def boom():
        k = np.arange(int(1.2 * SR)) / SR; return np.sin(2 * np.pi * (40 + 50 * np.exp(-k / 0.06)) * k) * np.exp(-k / 0.45)
    def scribble(L):
        s = rng.normal(0, 1, int(L * SR)); s = np.convolve(s, np.ones(6) / 6, 'same'); k = np.arange(len(s)) / SR
        return s * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * k)) * np.minimum(1, k / 0.05) * np.minimum(1, (L - k) / 0.1) * 0.12
    add(S, 0, boom(), 0.7)
    for qi in range(len(quiz["qs"])):
        s0 = INTRO + qi * QD; add(S, s0, whoosh(), 0.7)
        if quiz["qs"][qi].get("dg", "none") != "none": add(S, s0 + 0.3, scribble(1.6))
        for k in range(5): add(S, s0 + 0.9 + k, tick(1700 if k < 3 else 2100), 0.45)
        add(S, s0 + 0.9 + TQ, sting(), 0.9)
    o = INTRO + len(quiz["qs"]) * QD; add(S, o, whoosh(0.6), 0.8); add(S, o + 0.05, boom(), 0.6)
    t = np.arange(n) / SR; fd = t > T - 1.2; M[fd] *= (T - t[fd]) / 1.2
    mix = M * 0.8 + S * 0.9; mix /= np.abs(mix).max() / 0.95
    import wave
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())

def render_quiz(quiz, outdir, seed, stills=None):
    os.makedirs(outdir, exist_ok=True)
    hues = [(30, 40, 70), (22, 50, 58), (52, 34, 70), (60, 42, 26), (24, 46, 40)]
    BG = make_bg(hues[seed % len(hues)])
    if stills:
        for T in stills: frame(quiz, BG, T).save(f"{outdir}/st_{T:05.2f}.jpg", quality=86)
        return
    T = duration(quiz); nfr = round(T * FPS); vtmp = f"{outdir}/v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", vtmp], stdin=subprocess.PIPE)
    for i in range(nfr): p.stdin.write(frame(quiz, BG, i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    audio(quiz, f"{outdir}/a.wav", seed)
    name = f"Archi Quiz Ep{quiz['ep']:02d} {quiz['short'].title()}"
    out = f"{outdir}/{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vtmp, "-i", f"{outdir}/a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.6", "-i", out, "-frames:v", "1", f"{outdir}/{name} cover.jpg"], check=True)
    os.remove(vtmp); os.remove(f"{outdir}/a.wav")
    return out

if __name__ == "__main__":
    quizzes = json.load(open(sys.argv[1]))
    sel = [int(x) for x in sys.argv[2].split(",")]
    for qz in quizzes:
        if qz["ep"] in sel:
            if len(sys.argv) > 3: render_quiz(qz, f"/home/claude/q3/out/ep{qz['ep']:02d}", qz["ep"], stills=[float(x) for x in sys.argv[3:]])
            else: print(render_quiz(qz, f"/home/claude/q3/out/ep{qz['ep']:02d}", qz["ep"]), flush=True)
