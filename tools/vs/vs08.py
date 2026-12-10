"""Viral swing vs08: New Pamban Bridge - samundar mein railway pul jo 17 m upar uthta hai. Music-only, ~17.4 s, loops.
Usage: python3 tools/vs/vs08.py <out.mp4> [stills]
Facts: pipeline/research/vs08.md. Elevation schematic, one scale 8 px/m for lift span, lift and towers.
"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, CYAN, RED, GREEN, ease, eio, clamp, tw
from PIL import ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 11.0, 14.4, 16.8
BG = fx.Backdrop(c0=(8, 16, 28), c1=(30, 70, 110), c2=(20, 90, 100), seed=88)
SC = 8.0                        # px per metre
SEA = 1130                      # sea level y
DECK = 1040                     # deck (rail) level y
SPAN = 72.5 * SC                # 580 px lift span
XL = W / 2 - SPAN / 2; XR = W / 2 + SPAN / 2
LIFT = 17 * SC                  # 136 px
TOWER = DECK - 34 * SC          # tower top (schematic)
STEEL = (70, 110, 170); PIER = (150, 150, 155); SEA_C = (30, 100, 150)

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    if a <= 0.02: return
    w = tw(d, s, f)
    if w > 940: f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def lift_frac(t):
    if t < T3 + 2.4 or t >= TLOOP: return 1.0
    if t < T4: return 1 - eio((t - T3 - 2.4) / 1.6)
    return 0.0

def sea(d, t):
    d.rectangle([0, SEA, W, H], fill=SEA_C + (255,))
    for k in range(8):
        y = SEA + 20 + k * 40; ph = (t * 60 + k * 37) % 120
        for x in range(-120, W + 120, 120): d.arc([x + ph, y, x + ph + 60, y + 16], 200, 340, fill=(120, 190, 230, 150), width=3)

def bridge(d, t, f, hl=False):
    # approach girders + piers both sides
    for x0, x1 in ((0, XL), (XR, W)):
        d.rectangle([x0, DECK, x1, DECK + 26], fill=PIER + (255,))
        x = x0 + 40
        while x < x1 - 10:
            d.rectangle([x - 12, DECK + 26, x + 12, SEA + 10], fill=PIER + (255,)); x += 140
    # towers
    for x in (XL - 10, XR + 10):
        d.rectangle([x - 22, TOWER, x + 22, SEA + 10], fill=(110, 120, 135, 255), outline=(40, 40, 50, 255))
        d.rectangle([x - 30, TOWER - 14, x + 30, TOWER], fill=(90, 100, 115, 255))
    # lift span (truss)
    y = DECK - LIFT * f
    col = GOLD if hl else STEEL
    d.rectangle([XL + 14, y, XR - 14, y + 26], fill=col + (255,))
    top = y - 70
    d.line([(XL + 14, y), (XL + 60, top), (XR - 60, top), (XR - 14, y)], fill=col + (255,), width=8)
    n = 8
    for i in range(n + 1):
        x = XL + 60 + (XR - XL - 120) * i / n
        d.line([(x, top), (x, y)], fill=col + (220,), width=4)
        if i < n: d.line([(x, top), (x + (XR - XL - 120) / n, y)], fill=col + (200,), width=3)
    # cables
    for x in (XL + 14, XR - 14): d.line([(x, TOWER), (x, top)], fill=(200, 200, 210, 200), width=3)

def ship(d, t):
    if not (T3 - 0.2 <= t < T3 + 2.6) and not (t < T2 or t >= TLOOP): return
    if t < T2 or t >= TLOOP: x = W / 2 - 110
    else: x = -260 + (t - T3 + 0.2) / 2.8 * (W + 520)
    hull = [(x, SEA - 30), (x + 220, SEA - 30), (x + 190, SEA + 6), (x + 30, SEA + 6)]
    d.polygon(hull, fill=(200, 60, 50, 255))
    d.rectangle([x + 40, SEA - 70, x + 160, SEA - 30], fill=(235, 235, 240, 255))
    d.line([(x + 110, SEA - 70), (x + 110, DECK - 30)], fill=(235, 235, 240, 255), width=5)   # mast under raised span

def train(d, t):
    if not (T4 <= t < T5): return
    tx = -480 + (t - T4) / (T5 - T4) * (W + 600)
    for k in range(6):
        x = tx + k * 78
        d.rounded_rectangle([x, DECK - 44, x + 72, DECK - 4], 7, fill=(30, 90, 180, 255) if k == 5 else (225, 225, 230, 255))
        d.rectangle([x + 8, DECK - 36, x + 64, DECK - 24], fill=(60, 120, 200, 255))

def dim(d, x, y0, y1, label, col=WHITE, side=1, size=56):
    d.line([(x, y0), (x, y1)], fill=col + (230,), width=4)
    for y in (y0, y1): d.line([(x - 16, y), (x + 16, y)], fill=col + (230,), width=4)
    f = F(ANTON, size); tx = x + 22 if side > 0 else x - 22 - tw(d, label, f)
    d.text((tx, (y0 + y1) / 2 - size * 0.6), label, font=f, fill=col + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))

def scene(d, t, hl=False):
    sea(d, t); f = lift_frac(t); ship(d, t); bridge(d, t, f, hl); train(d, t)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        ctext(d, "SAMUNDAR MEIN RAILWAY PUL", 230, F(ANTON, 104), WHITE)
        ctext(d, "JO 17 METRE UPAR UTHTA HAI", 370, F(ANTON, 104), GOLD)
        scene(d, t)
        ctext(d, "Pamban, Rameswaram (Tamil Nadu)", 1380, F(IK, 50), WHITE, 1.0, 4)
    elif t < T3:
        lt = t - T2
        ctext(d, "INDIA KA PEHLA", 230, F(ANTON, 120), WHITE)
        ctext(d, "VERTICAL LIFT SEA BRIDGE", 380, F(ANTON, 104), GOLD, ease((lt - 0.5) / 0.3))
        scene(d, t, hl=True)
        if lt > 1.0:
            yd = DECK - LIFT - 110
            d.line([(XL + 14, yd), (XR - 14, yd)], fill=WHITE + (230,), width=4)
            for x in (XL + 14, XR - 14): d.line([(x, yd - 14), (x, yd + 14)], fill=WHITE + (230,), width=4)
            s = "72.5 m"; f = F(ANTON, 60); d.text((W / 2 - tw(d, s, f) / 2, yd - 80), s, font=f, fill=WHITE + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        if lt > 1.8: dim(d, XR + 60, DECK - LIFT, DECK, "17 m", GOLD, 1)
        ctext(d, "72.5 m ka hissa seedha upar uthta hai", 1380, F(IK, 48), WHITE, ease((lt - 1.2) / 0.3), 4)
    elif t < T4:
        lt = t - T3
        ctext(d, "JAHAZ NEECHE SE NIKLA", 230, F(ANTON, 116), WHITE)
        ctext(d, "PHIR PUL WAPAS NEECHE", 380, F(ANTON, 110), CYAN, ease((lt - 2.4) / 0.3))
        scene(d, t)
        ctext(d, "Jahaz ke liye raasta, train ke liye pul", 1380, F(IK, 48), WHITE, ease((lt - 0.6) / 0.3), 4)
    elif t < T5:
        lt = t - T4
        ctext(d, "2.07 km LAMBA", 230, F(ANTON, 124), WHITE)
        ctext(d, "1914 WALE PUL KI JAGAH", 380, F(ANTON, 110), GOLD, ease((lt - 0.6) / 0.3))
        scene(d, t)
        ctext(d, "Mainland se Rameswaram tak train · April 2025", 1380, F(IK, 44), WHITE, ease((lt - 1.2) / 0.3), 4)
    else:
        lt = t - T5
        ctext(d, "'INDIA MEIN KUCH NAHI BANTA'?", 520, F(ANTON, 96), WHITE)
        ctext(d, "USSE YE SEND KARO", 700, F(ANTON, 140), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Is pul pe train mein baithoge? Comment karo", 960, F(IK, 50), WHITE, ease((lt - 0.8) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=808); m.groove(bpm=114, key=7)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    m.add(m.S, T2 + 1.0, m.ding(), 0.6); m.add(m.S, T2 + 1.8, m.pop(), 0.6)
    m.add(m.S, T3 + 2.4, m.whoosh(1.4, up=False), 0.6); m.add(m.S, T4 - 0.05, m.impact(0.7), 0.6)
    m.add(m.S, T4 + 0.6, m.ding(), 0.6)
    m.write(path, music_gain=0.8, fade_out=0.3)

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for s in sys.argv[2].split(","): frame(float(s)).save(f"{out}_{s}.png")
        sys.exit()
    wav = out + ".wav"; sound(wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(wav); print("ok", out)
