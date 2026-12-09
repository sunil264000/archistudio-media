"""Viral swing vs02: band kamre mein angithi / koyla = carbon monoxide. Music-only, ~17 s, loops into the hook.
Sources in pipeline/research/vs02.md (Punjab Govt cold-wave advisory 2023-24, US EPA, US CDC).
Usage: python3 tools/vs/vs02.py <out.mp4> [stills]
"""
import sys, os, math, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, CYAN, RED, GREEN, ease, back, clamp, tw
from PIL import Image, ImageDraw
import random

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 10.6, 14.2, 16.8
BG = fx.Backdrop(c0=(10, 10, 20), c1=(90, 40, 30), c2=(30, 40, 90), seed=33)
BLUE = (120, 200, 255); ORANGE = (255, 140, 40)
rng = random.Random(4); PTS = [(rng.uniform(210, 870), rng.uniform(720, 1200), rng.uniform(0, 1)) for _ in range(140)]

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    w = tw(d, s, f)
    if w > 940: f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def room(d, t, co=0.0, vent=0.0, warn=True, fire=True):
    c = BLUE + (230,)
    L, R, T, B = 170, 910, 680, 1250
    d.rectangle([L - 30, T - 30, R + 30, T], outline=c, width=5)          # roof slab
    d.rectangle([L - 30, T, L, B], outline=c, width=5); d.rectangle([R, T, R + 30, B], outline=c, width=5)
    d.line([(L - 80, B), (R + 80, B)], fill=c, width=6)
    # window on left wall (y 820-1000); opens with vent
    wy0, wy1 = 820, 1000; gap = 70 * vent
    d.rectangle([L - 30, wy0, L, wy0 + (wy1 - wy0) / 2 - gap], fill=(140, 200, 255, 120), outline=WHITE, width=3)
    d.rectangle([L - 30, wy0 + (wy1 - wy0) / 2 + gap, L, wy1], fill=(140, 200, 255, 120), outline=WHITE, width=3)
    # high vent on right wall
    if vent > 0:
        d.rectangle([R, T + 40, R + 30, T + 40 + 90 * vent], fill=(10, 10, 20), outline=GREEN, width=3)
    # bed
    d.rectangle([560, 1110, 860, 1170], outline=WHITE + (200,), width=4); d.rectangle([560, 1170, 580, 1250], fill=WHITE + (160,)); d.rectangle([840, 1170, 860, 1250], fill=WHITE + (160,))
    d.rounded_rectangle([580, 1080, 660, 1112], 12, outline=WHITE + (200,), width=3)
    # angithi
    ax = 380
    if not fire: return
    d.polygon([(ax - 80, 1160), (ax + 80, 1160), (ax + 55, 1240), (ax - 55, 1240)], outline=WHITE, fill=(60, 50, 50))
    for k in range(5):
        fl = 30 + 18 * math.sin(t * 9 + k * 1.7)
        x = ax - 60 + k * 30
        d.polygon([(x - 14, 1160), (x + 14, 1160), (x + 2 * math.sin(t * 7 + k), 1160 - fl)], fill=ORANGE)
    d.text((ax - 70, 1258), "ANGITHI / KOYLA", font=F(IB, 30), fill=ORANGE)
    # CO cloud
    if co > 0:
        n = int(len(PTS) * co)
        for (x, y, p) in PTS[:n]:
            yy = y - 30 * math.sin(t * 0.8 + p * 6); r = 10 + 14 * p
            d.ellipse([x - r, yy - r, x + r, yy + r], fill=(150, 150, 160, int(90 * co)))
        if warn:
            f = F(ANTON, 86); s = "CO"; d.text((700 - tw(d, s, f) / 2, 760), s, font=f, fill=RED, stroke_width=5, stroke_fill=(0, 0, 0))

def arrow(d, pts, col, k):
    """Polyline arrow drawn up to fraction k."""
    if k <= 0: return
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; Ls = [math.dist(a, b) for a, b in seg]; tot = sum(Ls) * k
    drawn = [pts[0]]
    for (a, b), l in zip(seg, Ls):
        if tot <= 0: break
        f = min(1, tot / l); p = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); drawn.append(p); tot -= l
    d.line(drawn, fill=col, width=12)
    (x0, y0), (x1, y1) = drawn[-2], drawn[-1]; ang = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1 + 30 * math.cos(ang), y1 + 30 * math.sin(ang)), (x1 + 22 * math.cos(ang + 2.3), y1 + 22 * math.sin(ang + 2.3)), (x1 + 22 * math.cos(ang - 2.3), y1 + 22 * math.sin(ang - 2.3))], fill=col)

def hook(d, t):
    ctext(d, "SARDI KI YE 1 GALTI", 220, F(ANTON, 124), WHITE)
    ctext(d, "JAAN LE SAKTI HAI", 375, F(ANTON, 140), RED)
    room(d, t, co=0.55)
    ctext(d, "Band kamra + angithi", 1340, F(IK, 58), WHITE, 1.0, 4)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        hook(d, t)
    elif t < T3:
        lt = t - T2
        ctext(d, "KOYLA JALE = CARBON", 220, F(ANTON, 116), WHITE)
        ctext(d, "MONOXIDE (CO) GAS", 370, F(ANTON, 130), GOLD)
        room(d, t, co=clamp(0.2 + lt / 3.2))
        ctext(d, "Band kamre mein bahar nahi jaati", 1340, F(IK, 54), WHITE, ease((lt - 0.8) / 0.3), 4)
        ctext(d, "Source: Punjab Govt cold-wave advisory 2023-24", 1430, F(IS, 34), (190, 200, 220), 1.0, 0)
    elif t < T4:
        lt = t - T3
        ctext(d, "SARKARI ADVISORY:", 220, F(ANTON, 116), WHITE)
        ctext(d, "\"YE JAAN LE SAKTI HAI\"", 370, F(ANTON, 120), RED, ease(lt / 0.25))
        room(d, t, co=1.0)
        ctext(d, "Isliye sote waqt angithi BAHAR", 1340, F(IK, 56), WHITE, ease((lt - 1.2) / 0.3), 4)
        ctext(d, "Punjab Govt advisory · US EPA", 1430, F(IS, 34), (190, 200, 220), 1.0, 0)
    elif t < T5:
        lt = t - T4
        ctext(d, "AUR KAMRE MEIN", 220, F(ANTON, 124), WHITE)
        ctext(d, "HAWA KA RAASTA RAKHO", 370, F(ANTON, 124), GREEN)
        v = ease(lt / 0.6)
        room(d, t, co=0.0, vent=v, warn=False, fire=False)
        arrow(d, [(40, 950), (300, 1000), (620, 950)], (90, 200, 255, 255), clamp((lt - 0.4) / 0.9))
        arrow(d, [(620, 900), (850, 760), (1040, 730)], GREEN + (255,), clamp((lt - 1.1) / 0.9))
        ctext(d, "Neeche se taazi hawa, upar se bahar", 1340, F(IK, 52), WHITE, ease((lt - 1.4) / 0.3), 4)
    else:
        lt = t - T5
        ctext(d, "MUMMY PAPA KO", 380, F(ANTON, 140), WHITE)
        ctext(d, "ABHI SEND KARO", 560, F(ANTON, 150), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Is sardi sab safe rahein", 800, F(IK, 62), WHITE, ease((lt - 0.8) / 0.3), 4)
        ctext(d, "Tumhare ghar mein kya jalta hai?", 1000, F(IK, 54), (200, 215, 235), ease((lt - 1.2) / 0.3), 4)
        ctext(d, "Heater / angithi / blower", 1080, F(IK, 54), (200, 215, 235), ease((lt - 1.2) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=303); m.groove(bpm=100, key=1, energy=0.9)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    m.add(m.S, T3, m.buzz(), 0.5); m.add(m.S, T4 + 1.2, m.ding(), 0.7)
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
