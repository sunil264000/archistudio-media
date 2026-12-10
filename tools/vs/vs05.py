"""Viral swing vs05: Chenab Bridge (J&K) - Eiffel Tower se ooncha, upar se train. Music-only, ~17.4 s, loops.
Usage: python3 tools/vs/vs05.py <out.mp4> [stills]
Facts: pipeline/research/vs05.md. Drawing simplified, heights to one scale (1.6 px/m); arch form schematic.
"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, CYAN, RED, GREEN, ease, clamp, tw
from PIL import ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 11.0, 14.4, 16.8
BG = fx.Backdrop(c0=(10, 14, 22), c1=(40, 70, 110), c2=(90, 60, 40), seed=77)
SC = 1.6                       # px per metre
BED = 1290                     # river bed y
X0 = 70                        # left abutment x of the 467 m arch
SPAN = 467 * SC                # ~747 px
DECK = BED - 359 * SC          # deck level y (~716)
STEEL = (200, 80, 60); ROCK = (104, 86, 70); SKY = (190, 200, 220); RIVER = (60, 130, 170)

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    if a <= 0.02: return
    w = tw(d, s, f)
    if w > 940: f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def arch_y(x):
    """Schematic arch: springs from the gorge sides ~60% of the way down, crown just under the deck."""
    u = (x - X0) / SPAN
    spring = BED - 140 * SC; crown = DECK + 34
    return spring - (spring - crown) * (1 - (2 * u - 1) ** 2)

def gorge(d):
    mid = X0 + SPAN / 2
    d.polygon([(0, DECK + 10), (X0 + 20, DECK + 10), (X0 + 4, BED - 140 * SC), (mid - 70, BED), (0, BED)], fill=ROCK + (255,))
    xr = X0 + SPAN
    d.polygon([(W, DECK + 10), (xr - 20, DECK + 10), (xr - 4, BED - 140 * SC), (mid + 70, BED), (W, BED)], fill=ROCK + (255,))
    for k in range(6):
        y = DECK + 60 + k * 90
        d.line([(0, y), (X0 - 10 + k * 30, y + 30)], fill=(140, 120, 100, 160), width=3)
        d.line([(W, y), (xr + 10 - k * 30, y + 30)], fill=(140, 120, 100, 160), width=3)
    d.rectangle([0, BED, W, BED + 40], fill=RIVER + (255,))

def bridge(d, t, hl_arch=0.0, draw=1.0):
    xs = [X0 + i * SPAN / 60 for i in range(61)]
    n = int(60 * draw)
    pts = [(x, arch_y(x)) for x in xs[:n + 1]]
    if len(pts) > 1:
        col = GOLD if hl_arch > 0 else STEEL
        d.line(pts, fill=col + (255,), width=16 if hl_arch > 0 else 12, joint="curve")
        d.line([(x, y + 26) for x, y in pts], fill=col + (200,), width=6)
    for x in xs[2:-2:4]:                                  # spandrel posts
        if x <= xs[n]: d.line([(x, DECK + 8), (x, arch_y(x))], fill=STEEL + (230,), width=5)
    d.rectangle([0, DECK - 6, W, DECK + 10], fill=(150, 150, 160, 255))   # deck
    # train moving left -> right, wraps
    tx = -320 + ((t * 170) % (W + 400))
    for k in range(5):
        x = tx + k * 64
        d.rounded_rectangle([x, DECK - 40, x + 58, DECK - 8], 6, fill=(225, 225, 230, 255) if k else (30, 90, 180, 255))
        d.rectangle([x + 8, DECK - 34, x + 50, DECK - 24], fill=(60, 120, 200, 255))

def eiffel(d, cx, a=1.0, h=324):
    top = BED - h * SC; base = 125 * SC / 2
    col = (235, 235, 240, int(220 * a))
    L = [(cx - base, BED), (cx - base * 0.55, BED - 57 * SC), (cx - base * 0.3, BED - 115 * SC), (cx - 6, top + 20)]
    R = [(cx + x0 - 2 * (x0 - cx) - cx + cx, y) for (x0, y) in L]
    R = [(2 * cx - x, y) for (x, y) in L]
    d.line(L, fill=col, width=6); d.line(R, fill=col, width=6)
    for y in (BED - 57 * SC, BED - 115 * SC):
        wv = base * (0.55 if y > BED - 100 * SC else 0.3)
        d.line([(cx - wv, y), (cx + wv, y)], fill=col, width=6)
    d.line([(cx, top), (cx, top + 26)], fill=col, width=4)

def qutub(d, cx, k, g):
    """Stack of Qutub Minars (72.5 m each), k-th drawn with progress g."""
    hq = 72.5 * SC
    for i in range(k + 1):
        gi = clamp(g * (k + 1) - i, 0, 1)
        if gi <= 0: continue
        y1 = BED - i * hq; y0 = y1 - hq * ease(gi)
        d.polygon([(cx - 22, y1), (cx + 22, y1), (cx + 12, y0), (cx - 12, y0)], fill=(196, 130, 90, 240), outline=(60, 30, 20, 255))
        for b in (0.3, 0.55, 0.78):
            yb = y1 - (y1 - y0) * b; wb = 22 - 10 * b + 6
            d.line([(cx - wb, yb), (cx + wb, yb)], fill=(90, 50, 30, 255), width=3)

def dim(d, x, y0, y1, label, col=WHITE, side=1):
    d.line([(x, y0), (x, y1)], fill=col + (230,), width=3)
    for y in (y0, y1): d.line([(x - 16, y), (x + 16, y)], fill=col + (230,), width=3)
    f = F(ANTON, 60); s = label
    tx = x + 22 if side > 0 else x - 22 - tw(d, s, f)
    d.text((tx, (y0 + y1) / 2 - 36), s, font=f, fill=col + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))

def hook(d, t):
    ctext(d, "EIFFEL TOWER SE OONCHA", 200, F(ANTON, 120), WHITE)
    ctext(d, "AUR UPAR SE TRAIN", 350, F(ANTON, 120), GOLD)
    gorge(d); bridge(d, t); eiffel(d, 960, 0.9)
    d.text((880, BED - 324 * SC - 56), "Eiffel", font=F(IB, 36), fill=(235, 235, 240, 230))
    ctext(d, "Chenab Bridge, Jammu & Kashmir", 1360, F(IK, 54), WHITE, 1.0, 4)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        hook(d, t)
    elif t < T3:
        lt = t - T2
        ctext(d, "NADI SE 359 METRE UPAR", 200, F(ANTON, 110), WHITE)
        ctext(d, "~5 QUTUB MINAR KE BARABAR", 340, F(ANTON, 96), GOLD, ease((lt - 1.2) / 0.3))
        gorge(d); bridge(d, t)
        qutub(d, 930, 4, clamp((lt - 0.4) / 2.0, 0, 1))
        dim(d, 830, DECK, BED, "359 m", WHITE, -1)
        ctext(d, "Qutub Minar = 72.5 m", 1360, F(IK, 50), WHITE, ease((lt - 1.6) / 0.3), 4)
    elif t < T4:
        lt = t - T3
        ctext(d, "467 m KA STEEL ARCH", 200, F(ANTON, 124), WHITE)
        ctext(d, "DUNIYA KA SABSE LAMBA RAILWAY ARCH", 350, F(ANTON, 76), GOLD, ease((lt - 1.0) / 0.3))
        gorge(d); bridge(d, t, hl_arch=1.0, draw=clamp(lt / 1.4, 0, 1))
        if lt > 1.4:
            yd = BED - 90 * SC
            d.line([(X0, yd), (X0 + SPAN, yd)], fill=WHITE + (230,), width=3)
            for x in (X0, X0 + SPAN): d.line([(x, yd - 16), (x, yd + 16)], fill=WHITE + (230,), width=3)
            s = "467 m"; f = F(ANTON, 64); d.text((X0 + SPAN / 2 - tw(d, s, f) / 2, yd + 14), s, font=f, fill=WHITE + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        ctext(d, "Ek hi chhalang mein poori nadi paar", 1360, F(IK, 52), WHITE, ease((lt - 2.0) / 0.3), 4)
    elif t < T5:
        lt = t - T4
        ctext(d, "260 km/h KI HAWA", 200, F(ANTON, 130), WHITE)
        ctext(d, "PHIR BHI KHADA · 120 SAAL", 350, F(ANTON, 104), GREEN, ease((lt - 0.8) / 0.25))
        gorge(d); bridge(d, t)
        r = random.Random(5)
        for i in range(16):
            y = r.uniform(DECK - 200, BED - 100); ph = r.uniform(0, 1); x = -200 + ((t * 900 + ph * 1400) % 1500)
            d.line([(x, y), (x + 120, y)], fill=(200, 230, 255, 170), width=4)
            d.polygon([(x + 120, y - 10), (x + 144, y), (x + 120, y + 10)], fill=(200, 230, 255, 170))
        ctext(d, "Design: 260 km/h hawa, 120 saal ki life (PIB)", 1360, F(IK, 44), WHITE, ease((lt - 1.4) / 0.3), 4)
    else:
        lt = t - T5
        ctext(d, "'INDIA MEIN KUCH NAHI BANTA'?", 520, F(ANTON, 96), WHITE)
        ctext(d, "USSE YE SEND KARO", 700, F(ANTON, 140), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Is train mein baithoge? Comment karo", 960, F(IK, 54), WHITE, ease((lt - 0.8) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=606); m.groove(bpm=112, key=2)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    for i in range(5): m.add(m.S, T2 + 0.4 + i * 0.4, m.pop(), 0.55)
    m.add(m.S, T2 + 2.6, m.ding(), 0.6)
    m.add(m.S, T3 + 1.4, m.ding(), 0.6)
    m.add(m.S, T4 - 1.2, m.riser(1.0), 0.5); m.add(m.S, T4 + 0.8, m.ding(), 0.6)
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
