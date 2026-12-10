"""Viral swing vs07: Bhakra Dam - 1963 mein 226 m ki deewar, Qutub Minar se 3 guna oonchi. Music-only, ~17.4 s, loops.
Usage: python3 tools/vs/vs07.py <out.mp4> [stills]
Facts: pipeline/research/vs07.md. Cross-section schematic (one scale, 3.3 px/m), not a measured drawing.
"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, CYAN, RED, GREEN, ease, clamp, tw
from PIL import ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 11.0, 14.4, 16.8
BG = fx.Backdrop(c0=(10, 14, 22), c1=(30, 60, 100), c2=(60, 50, 40), seed=91)
SC = 3.3                       # px per metre
BED = 1300                     # foundation y
HD = 226 * SC                  # dam height px (~746)
CREST = BED - HD               # ~554
XU = 430                       # upstream face x (vertical-ish)
CONC = (178, 176, 168); CONC_D = (120, 118, 112); WATER = (40, 120, 190); ROCK = (96, 80, 66)

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    if a <= 0.02: return
    w = tw(d, s, f)
    if w > 940: f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def ground(d):
    d.rectangle([0, BED, W, H], fill=ROCK + (255,))
    for k in range(9):
        x = 40 + k * 120
        d.line([(x, BED + 30), (x + 60, BED + 70)], fill=(140, 120, 100, 140), width=3)

def water(d, lvl=1.0, a=1.0):
    """Reservoir on the upstream (left) side, lvl 0..1 of full height (full = crest - 12 m)."""
    if lvl <= 0.01: return
    top = BED - (HD - 12 * SC) * lvl
    d.rectangle([0, top, XU, BED], fill=WATER + (int(220 * a),))
    for k in range(4):
        y = top + 18 + k * 26
        if y < BED: d.line([(20 + k * 30, y), (XU - 30, y)], fill=(140, 200, 255, int(110 * a)), width=3)

def dam(d, hl=False):
    base = 600                                        # schematic gravity base width (px)
    xd = XU + base
    poly = [(XU - 10, BED), (XU, CREST), (XU + 34, CREST), (XU + 34, CREST + 60), (xd, BED)]
    d.polygon(poly, fill=CONC + (255,), outline=(GOLD if hl else CONC_D) + (255,))
    if hl: d.line(poly + [poly[0]], fill=GOLD + (255,), width=8)
    for k in range(1, 6):                              # lift lines
        y = BED - HD * k / 6
        xr = XU + 34 + (xd - XU - 34) * (BED - y - 60) / (HD - 60) * -1 + (xd - XU - 34)
        xr = min(xd, XU + 34 + (xd - XU - 34) * (y - CREST - 60) / (HD - 60)) if y > CREST + 60 else XU + 34
        d.line([(XU + 2, y), (xr - 4, y)], fill=CONC_D + (200,), width=2)
    d.rectangle([XU - 6, CREST - 14, XU + 40, CREST], fill=(90, 90, 96, 255))   # crest road

def qutub(d, cx, k, g):
    hq = 72.5 * SC
    for i in range(k):
        gi = clamp(g * k - i, 0, 1)
        if gi <= 0: continue
        y1 = BED - i * hq; y0 = y1 - hq * ease(gi)
        d.polygon([(cx - 40, y1), (cx + 40, y1), (cx + 22, y0), (cx - 22, y0)], fill=(196, 130, 90, 240), outline=(60, 30, 20, 255))
        for b in (0.3, 0.55, 0.78):
            yb = y1 - (y1 - y0) * b; wb = 40 - 18 * b + 4
            d.line([(cx - wb, yb), (cx + wb, yb)], fill=(90, 50, 30, 255), width=4)

def dim(d, x, y0, y1, label, col=WHITE, side=1, size=64):
    d.line([(x, y0), (x, y1)], fill=col + (230,), width=4)
    for y in (y0, y1): d.line([(x - 18, y), (x + 18, y)], fill=col + (230,), width=4)
    f = F(ANTON, size)
    tx = x + 24 if side > 0 else x - 24 - tw(d, label, f)
    d.text((tx, (y0 + y1) / 2 - size * 0.6), label, font=f, fill=col + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))

def person(d, x):
    """Tiny 1.7 m person for scale on the crest (exaggerated x4 so it is visible)."""
    h = 1.7 * SC * 4
    d.ellipse([x - 4, CREST - 14 - h, x + 4, CREST - 14 - h + 8], fill=WHITE + (255,))
    d.line([(x, CREST - 14 - h + 8), (x, CREST - 14)], fill=WHITE + (255,), width=3)

def hook(d, t):
    ctext(d, "1963 MEIN 226 METRE", 170, F(ANTON, 124), WHITE)
    ctext(d, "KI DEEWAR KHADI KI", 320, F(ANTON, 110), GOLD)
    ground(d); water(d); dam(d); qutub(d, 210, 1, 1.0)
    d.text((160, BED - 72.5 * SC - 52), "Qutub", font=F(IB, 34), fill=(235, 235, 240, 230))
    ctext(d, "Bhakra Dam, Himachal Pradesh", 1370, F(IK, 54), WHITE, 1.0, 4)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        hook(d, t)
    elif t < T3:
        lt = t - T2
        ctext(d, "QUTUB MINAR SE", 170, F(ANTON, 124), WHITE)
        ctext(d, "3 GUNA OONCHI", 320, F(ANTON, 130), GOLD, ease((lt - 1.4) / 0.3))
        ground(d); water(d); dam(d)
        qutub(d, 210, 3, clamp((lt - 0.3) / 1.8, 0, 1))
        dim(d, XU + 90, CREST + 70, BED, "226 m", WHITE, 1)
        ctext(d, "Qutub Minar = 72.5 m  ·  3 x 72.5 = 217 m", 1370, F(IK, 46), WHITE, ease((lt - 1.8) / 0.3), 4)
    elif t < T4:
        lt = t - T3
        ctext(d, "PEECHHE: GOBIND SAGAR", 170, F(ANTON, 116), WHITE)
        ctext(d, "9.34 ARAB m³ PAANI", 320, F(ANTON, 130), CYAN, ease((lt - 1.2) / 0.3))
        ground(d); water(d, 0.15 + 0.85 * ease(lt / 2.2)); dam(d)
        ctext(d, "Punjab, Haryana, Rajasthan ke khet + bijli", 1370, F(IK, 46), WHITE, ease((lt - 2.0) / 0.3), 4)
    elif t < T5:
        lt = t - T4
        ctext(d, "NEHRU NE KAHA:", 170, F(ANTON, 110), WHITE)
        ctext(d, "'NAYE BHARAT KA MANDIR'", 310, F(ANTON, 116), GOLD, ease((lt - 0.4) / 0.3))
        ground(d); water(d); dam(d, hl=True)
        g = ease((lt - 0.6) / 0.6)
        if g > 0:
            for k in range(7):
                a = -0.6 + k * 0.2
                x0, y0 = XU + 17, CREST - 20
                d.line([(x0, y0), (x0 + math.cos(a - math.pi / 2) * 80 * g, y0 + math.sin(a - math.pi / 2) * 80 * g)], fill=GOLD + (150,), width=5)
        ctext(d, "\"New Temple of Resurgent India\" (Incredible India)", 1370, F(IK, 40), WHITE, ease((lt - 1.2) / 0.3), 4)
    else:
        lt = t - T5
        ctext(d, "'INDIA MEIN KUCH NAHI BANTA'?", 520, F(ANTON, 96), WHITE)
        ctext(d, "USSE YE SEND KARO", 700, F(ANTON, 140), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Kabhi Bhakra gaye ho? Comment karo", 960, F(IK, 54), WHITE, ease((lt - 0.8) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=707); m.groove(bpm=108, key=5)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    for i in range(3): m.add(m.S, T2 + 0.5 + i * 0.6, m.pop(), 0.55)
    m.add(m.S, T2 + 1.4, m.ding(), 0.6)
    m.add(m.S, T3 + 0.1, m.riser(2.0), 0.45); m.add(m.S, T3 + 1.2, m.ding(), 0.6)
    m.add(m.S, T4 + 0.4, m.ding(), 0.6)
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
