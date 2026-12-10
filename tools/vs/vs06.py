"""Viral swing vs06: Kailasa temple, Ellora - banaya nahi, KAATA gaya (ek hi chattan, upar se neeche). Music-only, ~17.4 s, loops.
Usage: python3 tools/vs/vs06.py <out.mp4> [stills]
Facts: pipeline/research/vs06.md. Elevation is a simplified silhouette to one scale (16 px/m): 50 m long, 30 m high.
"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, CYAN, RED, GREEN, ease, clamp, tw
from PIL import Image, ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 11.0, 14.4, 16.8
BG = fx.Backdrop(c0=(14, 12, 20), c1=(70, 50, 40), c2=(30, 60, 90), seed=61)
SC = 16                      # px per metre
TOP = 760                    # original rock surface
FLOOR = TOP + 30 * SC        # 1240: pit floor, 30 m down
PX0, PX1 = 50, 1030          # pit walls
TX0 = 140                    # temple starts; 50 m long -> 940
ROCK = (92, 72, 62); ROCK_D = (60, 46, 40); STONE = (196, 150, 112); STONE_D = (140, 100, 74); PIT = (28, 24, 30)

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    if a <= 0.02: return
    w = tw(d, s, f)
    if w > 980: f = F(f.path, int(f.size * 980 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def temple_layer():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1 = TX0, TX0 + 50 * SC                      # 140..940
    # high plinth (~8 m) with elephant frieze
    pt = FLOOR - 8 * SC
    d.rectangle([x0 + 120, pt, x1, FLOOR], fill=STONE + (255,), outline=STONE_D + (255,), width=3)
    for k in range(9):
        ex = x0 + 150 + k * 82
        d.ellipse([ex, FLOOR - 70, ex + 56, FLOOR - 26], fill=STONE_D + (255,))
        d.rectangle([ex + 6, FLOOR - 34, ex + 14, FLOOR - 4], fill=STONE_D + (255,)); d.rectangle([ex + 40, FLOOR - 34, ex + 48, FLOOR - 4], fill=STONE_D + (255,))
    # gateway + Nandi mandapa (left)
    d.rectangle([x0, FLOOR - 9 * SC, x0 + 90, FLOOR], fill=STONE + (255,), outline=STONE_D + (255,), width=3)
    d.rectangle([x0 + 22, FLOOR - 70, x0 + 68, FLOOR], fill=PIT + (255,))
    d.rectangle([x0 + 150, pt - 6 * SC, x0 + 250, pt], fill=STONE + (255,), outline=STONE_D + (255,), width=3)
    d.polygon([(x0 + 140, pt - 6 * SC), (x0 + 200, pt - 9 * SC), (x0 + 260, pt - 6 * SC)], fill=STONE + (255,), outline=STONE_D + (255,))
    # main hall
    hx0, hx1 = x0 + 300, x1 - 30
    ht = pt - 8 * SC
    d.rectangle([hx0, ht, hx1, pt], fill=STONE + (255,), outline=STONE_D + (255,), width=3)
    for k in range(7):
        px = hx0 + 30 + k * ((hx1 - hx0 - 60) / 6)
        d.rectangle([px - 8, ht + 16, px + 8, pt - 6], fill=STONE_D + (255,))
    # shikhara (tower) to the full 30 m
    cx = (hx0 + hx1) / 2 + 60
    top = FLOOR - 30 * SC
    tiers = 6
    for i in range(tiers):
        yb = ht - i * (ht - top - 30) / tiers; yt = ht - (i + 1) * (ht - top - 30) / tiers
        wb = 150 - i * 20; wt = 150 - (i + 1) * 20
        d.polygon([(cx - wb, yb), (cx + wb, yb), (cx + wt, yt), (cx - wt, yt)], fill=STONE + (255,), outline=STONE_D + (255,))
        d.line([(cx - wb + 6, yb - 6), (cx + wb - 6, yb - 6)], fill=STONE_D + (255,), width=3)
    d.ellipse([cx - 34, top + 2, cx + 34, top + 40], fill=STONE + (255,), outline=STONE_D + (255,), width=3)
    d.rectangle([cx - 4, top - 14, cx + 4, top + 4], fill=STONE + (255,))
    # pillar (dhvajastambha) beside the Nandi
    d.rectangle([x0 + 108, FLOOR - 14 * SC, x0 + 124, FLOOR], fill=STONE + (255,), outline=STONE_D + (255,))
    return L

TEMPLE = None

def scene(fr, g, t, chunks=0.0):
    """g = carving progress 0 (solid rock) .. 1 (temple free)."""
    global TEMPLE
    if TEMPLE is None: TEMPLE = temple_layer()
    d = ImageDraw.Draw(fr, "RGBA")
    yc = TOP + (FLOOR - TOP) * g                     # carved down to here
    # rock mass
    d.rectangle([0, TOP - 30, W, H], fill=ROCK + (255,))
    d.line([(0, TOP - 30), (W, TOP - 30)], fill=(150, 120, 100, 255), width=4)
    for k in range(10):
        y = TOP + 10 + k * 70
        d.line([(0, y), (W, y - 30)], fill=ROCK_D + (150,), width=3)
    if g > 0.001:
        d.rectangle([PX0, TOP - 30, PX1, max(yc, TOP - 28)], fill=PIT + (255,))
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle([0, 0, W, int(yc)], fill=255)
        fr.alpha_composite(Image.composite(TEMPLE, Image.new("RGBA", (W, H), (0, 0, 0, 0)), m))
        d = ImageDraw.Draw(fr, "RGBA")
        if g < 0.999:                                  # working edge
            d.line([(PX0, yc), (PX1, yc)], fill=GOLD + (220,), width=5)
    if g > 0.98:                                       # human for scale
        hx = 1000; d.ellipse([hx - 5, FLOOR - 28, hx + 5, FLOOR - 18], fill=WHITE + (255,)); d.line([(hx, FLOOR - 18), (hx, FLOOR - 6)], fill=WHITE + (255,), width=4)
        d.line([(hx, FLOOR - 6), (hx - 5, FLOOR)], fill=WHITE + (255,), width=3); d.line([(hx, FLOOR - 6), (hx + 5, FLOOR)], fill=WHITE + (255,), width=3)
    if chunks > 0:
        r = random.Random(9)
        for i in range(40):
            ph = r.uniform(0, 1); sp = r.uniform(0.6, 1.2)
            u = (t * sp + ph) % 1.0
            x = r.uniform(PX0 + 40, PX1 - 40) + (u * 500 if x_side(i) else -u * 500)
            y = yc - 20 - 900 * u + 1100 * u * u
            s = r.randint(10, 26)
            d.rectangle([x, y, x + s, y + s * 0.8], fill=ROCK_D + (int(230 * chunks * (1 - u)),))
    return fr

def x_side(i): return i % 2 == 0

def arrows_down(d, t, a):
    for k, x in enumerate((240, 540, 840)):
        y = TOP - 160 + ((t * 120 + k * 40) % 80)
        d.line([(x, y), (x, y + 90)], fill=GOLD + (int(255 * a),), width=10)
        d.polygon([(x - 26, y + 80), (x + 26, y + 80), (x, y + 120)], fill=GOLD + (int(255 * a),))

def dim(d, x0, y0, x1, y1, label, col=WHITE, a=1.0):
    A = int(230 * a)
    d.line([(x0, y0), (x1, y1)], fill=col + (A,), width=4)
    f = F(ANTON, 64)
    if x0 == x1:
        for y in (y0, y1): d.line([(x0 - 16, y), (x0 + 16, y)], fill=col + (A,), width=4)
        d.text((x0 + 20 - tw(d, label, f) - 44, (y0 + y1) / 2 - 40), label, font=f, fill=col + (int(255 * a),), stroke_width=5, stroke_fill=(0, 0, 0, int(255 * a)))
    else:
        for x in (x0, x1): d.line([(x, y0 - 16), (x, y0 + 16)], fill=col + (A,), width=4)
        d.text(((x0 + x1) / 2 - tw(d, label, f) / 2, y0 - 84), label, font=f, fill=col + (int(255 * a),), stroke_width=5, stroke_fill=(0, 0, 0, int(255 * a)))

def hook(fr, t):
    scene(fr, 1.0, t); d = ImageDraw.Draw(fr, "RGBA")
    ctext(d, "YE MANDIR BANAYA NAHI", 170, F(ANTON, 116), WHITE)
    ctext(d, "1 CHATTAN SE KAATA GAYA", 320, F(ANTON, 104), GOLD)
    ctext(d, "Kailasa mandir, Ellora · 1200+ saal purana", 500, F(IK, 48), WHITE, 1.0, 4)
    return d

def frame(t):
    fr = BG.frame(t).convert("RGBA")
    if t < T2 or t >= TLOOP:
        d = hook(fr, t)
    elif t < T3:
        lt = t - T2; g = clamp((lt - 0.3) / 3.4, 0, 1)
        scene(fr, ease(g) if g < 1 else 1.0, t); d = ImageDraw.Draw(fr, "RGBA")
        ctext(d, "UPAR SE NEECHE", 170, F(ANTON, 140), WHITE)
        ctext(d, "Pehle shikhar, phir neeche ki manzil", 365, F(IK, 54), GOLD, ease((lt - 0.4) / 0.3), 4)
        arrows_down(d, t, clamp(1 - g * 1.2, 0, 1))
        ctext(d, "Galti ki? Undo nahi. Patthar wapas nahi judta.", 1360, F(IK, 46), WHITE, ease((lt - 1.6) / 0.3), 4)
    elif t < T4:
        lt = t - T3
        scene(fr, 1.0, t, chunks=clamp(1 - (lt - 2.6) / 1.0, 0, 1)); d = ImageDraw.Draw(fr, "RGBA")
        ctext(d, "1.5-2 LAKH TON", 170, F(ANTON, 150), WHITE)
        ctext(d, "PATTHAR KAAT KE HATAYA", 340, F(ANTON, 104), GOLD, ease((lt - 0.5) / 0.25))
        n = int(20000 * ease(clamp((lt - 0.9) / 1.8, 0, 1)))
        ctext(d, f"~{n:,} truck bhar ke (10 ton wale)", 1360, F(IK, 52), WHITE, ease((lt - 0.9) / 0.3), 4)
    elif t < T5:
        lt = t - T4
        scene(fr, 1.0, t); d = ImageDraw.Draw(fr, "RGBA")
        ctext(d, "50 m LAMBA · 30 m OONCHA", 170, F(ANTON, 112), WHITE)
        ctext(d, "8VI SADI · BINA MACHINE", 330, F(ANTON, 104), GREEN, ease((lt - 0.8) / 0.25))
        a1 = ease(lt / 0.4); a2 = ease((lt - 0.4) / 0.4)
        dim(d, TX0, TOP - 60, TX0 + 50 * SC, TOP - 60, "50 m", WHITE, a1)
        dim(d, 60, FLOOR - 30 * SC, 60, FLOOR, "", WHITE, a2)
        f = F(ANTON, 64); s = "30 m"
        d.text((70, (FLOOR + FLOOR - 30 * SC) / 2 - 40), s, font=f, fill=WHITE + (int(255 * a2),), stroke_width=5, stroke_fill=(0, 0, 0, int(255 * a2)))
        ctext(d, "~10 manzil jitna ooncha · aadmi = chhota safed nishaan", 1360, F(IK, 42), WHITE, ease((lt - 1.4) / 0.3), 4)
    else:
        lt = t - T5
        scene(fr, 1.0, t); d = ImageDraw.Draw(fr, "RGBA")
        d.rectangle([0, 420, W, 1080], fill=(0, 0, 0, 170))
        ctext(d, "'PURANE LOG KYA JAANTE THE'?", 500, F(ANTON, 92), WHITE)
        ctext(d, "USSE YE SEND KARO", 660, F(ANTON, 140), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Ellora gaye ho? Comment karo", 900, F(IK, 56), WHITE, ease((lt - 0.8) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr.convert("RGB"), 0.3).convert("RGBA")
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=707); m.groove(bpm=108, key=5)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    for i in range(8): m.add(m.S, T2 + 0.4 + i * 0.42, m.tick(), 0.5)          # chisel ticks while carving
    m.add(m.S, T3 + 0.5, m.ding(), 0.6)
    m.add(m.S, T4 - 1.2, m.riser(1.0), 0.5); m.add(m.S, T4 + 0.4, m.pop(), 0.6); m.add(m.S, T4 + 0.8, m.ding(), 0.6)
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
