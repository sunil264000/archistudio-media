"""Viral swing vs09: Statue of Unity - 182 m, Statue of Liberty (zameen se mashaal tak 93 m) se ~2 guna. Music-only, ~17.4 s, loops.
Usage: python3 tools/vs/vs09.py <out.mp4> [stills]
Facts: pipeline/research/vs09.md. One vertical scale (4.2 px/m) for both statues; figures are simplified silhouettes, not portraits.
"""
import sys, os, math, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, GOLD, WHITE, CYAN, ease, clamp, tw
from PIL import ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 11.0, 14.4, 16.8
BG = fx.Backdrop(c0=(12, 14, 26), c1=(40, 70, 110), c2=(90, 70, 50), seed=99)
SC = 4.2
BED = 1330
BRONZE = (168, 120, 72); BRONZE_D = (96, 64, 36); LIB = (112, 176, 156); LIB_D = (60, 110, 96); STONE = (170, 160, 146)
XU = 640          # Unity centre x

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    if a <= 0.02: return
    w = tw(d, s, f)
    if w > 940: f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def ground(d):
    d.rectangle([0, BED, W, H], fill=(70, 62, 52, 255))
    d.rectangle([0, BED, W, BED + 10], fill=(110, 98, 80, 255))

def unity(d, a=1.0, hl=False):
    h = 182 * SC; cx = XU; A = int(255 * a)
    yb = BED
    # dhoti / legs
    d.polygon([(cx - 0.085 * h, yb), (cx + 0.085 * h, yb), (cx + 0.07 * h, yb - 0.45 * h), (cx - 0.07 * h, yb - 0.45 * h)], fill=BRONZE + (A,))
    d.line([(cx, yb), (cx, yb - 0.30 * h)], fill=BRONZE_D + (A,), width=5)
    # shawl / torso with arms
    d.polygon([(cx - 0.075 * h, yb - 0.44 * h), (cx + 0.075 * h, yb - 0.44 * h), (cx + 0.10 * h, yb - 0.80 * h),
               (cx + 0.06 * h, yb - 0.85 * h), (cx - 0.06 * h, yb - 0.85 * h), (cx - 0.10 * h, yb - 0.80 * h)], fill=BRONZE + (A,))
    for s in (-1, 1):   # shawl folds
        d.line([(cx + s * 0.09 * h, yb - 0.79 * h), (cx + s * 0.06 * h, yb - 0.46 * h)], fill=BRONZE_D + (A,), width=5)
    # neck + head
    d.rectangle([cx - 0.022 * h, yb - 0.88 * h, cx + 0.022 * h, yb - 0.84 * h], fill=BRONZE + (A,))
    d.ellipse([cx - 0.042 * h, yb - 0.985 * h, cx + 0.042 * h, yb - 0.87 * h], fill=BRONZE + (A,))
    if hl:
        d.line([(cx - 0.085 * h, yb), (cx - 0.07 * h, yb - 0.45 * h), (cx - 0.10 * h, yb - 0.80 * h), (cx - 0.06 * h, yb - 0.85 * h)], fill=GOLD + (A,), width=6)

def liberty(d, cx, g=1.0, a=1.0):
    """Pedestal + foundation 46.9 m, statue (heel to torch) ~46 m; total ground to torch 93 m. Grows up with g."""
    A = int(255 * a)
    top = BED - 93 * SC * ease(g)
    ph = 46.9 * SC
    yp = max(top, BED - ph)
    d.polygon([(cx - 70, BED), (cx + 70, BED), (cx + 46, yp), (cx - 46, yp)], fill=STONE + (A,))
    if top < BED - ph:
        ys = BED - ph
        hs = 46 * SC
        frac = (ys - top) / hs
        # robe
        rt = ys - min(frac, 0.78) * hs
        d.polygon([(cx - 30, ys), (cx + 30, ys), (cx + 16, rt), (cx - 16, rt)], fill=LIB + (A,))
        if frac > 0.78:
            yh = ys - 0.78 * hs
            d.ellipse([cx - 13, yh - 28, cx + 13, yh + 2], fill=LIB + (A,))
            for k in range(5): d.line([(cx, yh - 18), (cx - 22 + k * 11, yh - 40)], fill=LIB + (A,), width=4)   # crown rays
            # raised arm + torch
            ya = max(top, ys - hs)
            d.line([(cx + 12, yh + 10), (cx + 26, ya + 12)], fill=LIB + (A,), width=12)
            d.ellipse([cx + 18, ya - 4, cx + 36, ya + 14], fill=(255, 190, 80, A))

def person(d, x):
    h = 22
    d.ellipse([x - 4, BED - h, x + 4, BED - h + 8], fill=WHITE + (255,))
    d.line([(x, BED - h + 8), (x, BED)], fill=WHITE + (255,), width=3)

def dim(d, x, y0, y1, label, col=WHITE, side=1, size=64):
    d.line([(x, y0), (x, y1)], fill=col + (230,), width=4)
    for y in (y0, y1): d.line([(x - 18, y), (x + 18, y)], fill=col + (230,), width=4)
    f = F(ANTON, size)
    tx = x + 24 if side > 0 else x - 24 - tw(d, label, f)
    d.text((tx, (y0 + y1) / 2 - size * 0.6), label, font=f, fill=col + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))

def hook(d, t):
    ctext(d, "182 METRE", 150, F(ANTON, 150), GOLD)
    ctext(d, "KA EK INSAAN", 330, F(ANTON, 110), WHITE)
    ground(d); unity(d); person(d, 790)
    dim(d, 900, BED - 182 * SC, BED, "182 m", WHITE, 1, 60)
    d.text((752, BED - 110), "TUM", font=F(ANTON, 44), fill=GOLD + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
    d.line([(790, BED - 58), (790, BED - 30)], fill=GOLD + (255,), width=4)
    d.polygon([(780, BED - 36), (800, BED - 36), (790, BED - 26)], fill=GOLD + (255,))
    ctext(d, "Statue of Unity, Kevadia (Gujarat)", 1400, F(IK, 52), WHITE, 1.0, 4)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        hook(d, t)
    elif t < T3:
        lt = t - T2
        ctext(d, "STATUE OF LIBERTY", 150, F(ANTON, 116), WHITE)
        ctext(d, "SE ~2 GUNA", 300, F(ANTON, 140), GOLD, ease((lt - 1.8) / 0.3))
        ground(d); unity(d); liberty(d, 260, clamp((lt - 0.2) / 1.6, 0, 1))
        if lt > 1.8:
            dim(d, 140, BED - 93 * SC, BED, "93 m", WHITE, -1, 54)
            dim(d, 860, BED - 182 * SC, BED, "182 m", WHITE, 1, 60)
        ctext(d, "Liberty: zameen se mashaal tak 93 m (base samet)", 1400, F(IK, 42), WHITE, ease((lt - 2.0) / 0.3), 4)
    elif t < T4:
        lt = t - T3
        ctext(d, "153 m PE GALLERY", 150, F(ANTON, 130), WHITE)
        ctext(d, "LIFT SE ~30 SEC", 310, F(ANTON, 120), CYAN, ease((lt - 1.6) / 0.3))
        ground(d); unity(d)
        yg = BED - 153 * SC
        g = ease(lt / 1.8)
        d.line([(XU, BED), (XU, BED - 153 * SC * g)], fill=CYAN + (220,), width=6)
        yy = BED - 153 * SC * g
        d.rounded_rectangle([XU - 16, yy - 22, XU + 16, yy + 6], 6, fill=CYAN + (255,))
        if g > 0.98:
            d.line([(XU + 70, yg), (880, yg)], fill=CYAN + (230,), width=4)
            d.text((890, yg - 34), "153 m", font=F(ANTON, 60), fill=CYAN + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
            d.ellipse([XU - 50, yg - 12, XU + 50, yg + 12], outline=CYAN + (255,), width=5)
        ctext(d, "Chest ke paas viewing gallery, 200 log ek saath", 1400, F(IK, 44), WHITE, ease((lt - 2.0) / 0.3), 4)
    elif t < T5:
        lt = t - T4
        ctext(d, "182 HI KYUN?", 150, F(ANTON, 140), WHITE)
        ctext(d, "GUJARAT VIDHAN SABHA", 320, F(ANTON, 100), GOLD, ease((lt - 0.6) / 0.3))
        ctext(d, "KI 182 SEATS", 430, F(ANTON, 100), GOLD, ease((lt - 0.9) / 0.3))
        ground(d); unity(d, hl=True)
        # 182 seat dots in an arc (assembly)
        n = int(182 * ease((lt - 0.4) / 1.6))
        k = 0
        for row in range(6):
            r = 170 + row * 34; m = 22 + row * 4
            for j in range(m):
                if k >= n or k >= 182: break
                ang = math.pi * (0.08 + 0.84 * j / (m - 1))
                x = 240 + r * math.cos(ang) * 0.9 - 0; y = 1250 - r * math.sin(ang) * 0.55
                if x < 520:
                    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=GOLD + (230,)); k += 1
        ctext(d, "Height = seats ki ginti (Incredible India)", 1400, F(IK, 44), WHITE, ease((lt - 1.6) / 0.3), 4)
    else:
        lt = t - T5
        ctext(d, "FAMILY TRIP PLAN HAI?", 520, F(ANTON, 104), WHITE)
        ctext(d, "UNHE YE SEND KARO", 700, F(ANTON, 136), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Kabhi gaye ho? Comment karo", 960, F(IK, 54), WHITE, ease((lt - 0.8) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=909); m.groove(bpm=110, key=2)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    m.add(m.S, T2 + 0.2, m.riser(1.6), 0.45); m.add(m.S, T2 + 1.8, m.ding(), 0.6)
    m.add(m.S, T3 + 0.1, m.riser(1.7), 0.45); m.add(m.S, T3 + 1.8, m.ding(), 0.6)
    for i in range(4): m.add(m.S, T4 + 0.5 + i * 0.4, m.pop(), 0.5)
    m.add(m.S, T4 + 0.9, m.ding(), 0.6)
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
