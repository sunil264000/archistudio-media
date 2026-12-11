"""Viral swing vs11: Seelan (rising damp) + DPC. Music-only, ~17.4 s, loops.
Usage: python3 tools/vs/vs11.py <out.mp4> [stills]
Facts: pipeline/research/vs11.md. Wall and damp are a simplified illustration.
"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, GOLD, WHITE, CYAN, RED, GREEN, ease, clamp, tw
from PIL import ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 10.6, 14.4, 16.8
BG = fx.Backdrop(c0=(12, 14, 22), c1=(40, 50, 70), c2=(20, 60, 80), seed=1111)
GROUND = 1330          # outside ground / soil top
PT = 1220              # plinth top (DPC level)
WTOP = 470             # wall top
X0, X1 = 150, 870      # wall face
M1 = 400               # px per metre
PAINT = (226, 214, 190); PAINT_D = (200, 188, 164); BRICK = (170, 86, 60); BRICK_D = (120, 58, 40)
DAMP = (92, 104, 112); TIDE = (120, 92, 60); SOIL = (70, 54, 40); DPC_C = (40, 40, 44)

def ctext(d, s, y, f, col, a=1.0, stroke=6, x=None, chip=False):
    if a <= 0.02: return
    w = tw(d, s, f)
    if w > 960: f = F(f.path, int(f.size * 960 / w)); w = tw(d, s, f)
    xx = W / 2 - w / 2 if x is None else x
    if chip: d.rounded_rectangle([xx - 24, y - 10, xx + w + 24, y + f.size * 1.25], 16, fill=(0, 0, 0, int(190 * a)))
    d.text((xx, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def tide_y(x, h, t):
    """y of damp front at x for damp height h (px above PT)."""
    return PT - h - 18 * math.sin(x / 47.0 + 1.3) - 10 * math.sin(x / 19.0 + t * 0.8)

def wall(d, h=0.0, t=0.0, dpc=0.0, salts=True, flakes=True, arrows=0.0):
    # soil + water in soil
    d.rectangle([0, GROUND, W, H], fill=SOIL + (255,))
    rnd = random.Random(3)
    for k in range(60):
        x = rnd.uniform(0, W); y = rnd.uniform(GROUND + 20, H - 20); r = rnd.uniform(5, 10)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(80, 150, 220, 190))
    # plinth (below wall face, x range)
    d.rectangle([X0 - 30, PT, X1 + 30, GROUND], fill=(150, 146, 140, 255))
    for k in range(6):
        y = PT + 18 + k * 18
        d.line([(X0 - 30, y), (X1 + 30, y)], fill=(130, 126, 120, 255), width=2)
    # damp tint on plinth too (it's below DPC, always wet when water present)
    if h > 0 or dpc > 0:
        d.rectangle([X0 - 30, PT, X1 + 30, GROUND], fill=DAMP + (110,))
    # wall face (painted)
    d.rectangle([X0, WTOP, X1, PT], fill=PAINT + (255,))
    # skirting
    d.rectangle([X0, PT - 40, X1, PT], fill=PAINT_D + (255,))
    # damp zone
    if h > 4:
        pts = [(X0, PT)]
        for x in range(X0, X1 + 1, 10): pts.append((x, tide_y(x, h, t)))
        pts.append((X1, PT))
        d.polygon(pts, fill=DAMP + (150,))
        # darker band near bottom
        pts2 = [(X0, PT)] + [(x, PT - (PT - tide_y(x, h, t)) * 0.45) for x in range(X0, X1 + 1, 10)] + [(X1, PT)]
        d.polygon(pts2, fill=DAMP + (90,))
        # tide mark
        line = [(x, tide_y(x, h, t)) for x in range(X0, X1 + 1, 10)]
        d.line(line, fill=TIDE + (255,), width=9)
        if salts:
            rs = random.Random(11)
            for k in range(70):
                x = rs.uniform(X0 + 10, X1 - 10); y = tide_y(x, h, t) + rs.uniform(-6, 30)
                r = rs.uniform(3, 8)
                d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 250, 250, 230))
        if flakes:
            rf = random.Random(5)
            for k in range(7):
                x = rf.uniform(X0 + 60, X1 - 140); fy = rf.uniform(0.25, 0.8)
                y = PT - h * fy; w = rf.uniform(70, 130); hh = rf.uniform(40, 70)
                if y < tide_y(x, h, t) + 20: continue
                d.rectangle([x, y, x + w, y + hh], fill=BRICK + (255,))
                for j in range(int(hh // 22) + 1):
                    d.line([(x, y + j * 22), (x + w, y + j * 22)], fill=BRICK_D + (255,), width=3)
                d.polygon([(x - 8, y - 6), (x + w + 10, y - 2), (x + w + 4, y + 8), (x - 4, y + 6)], fill=(240, 232, 210, 255))
    # capillary arrows
    if arrows > 0.02:
        for k in range(5):
            x = X0 + 90 + k * 140
            ph = ((t * 0.9 + k * 0.23) % 1.0)
            top = PT - h * 0.9 if dpc < 0.5 else PT + 20
            y = GROUND + 120 - (GROUND + 120 - top) * ph
            if dpc >= 0.5 and y < PT + 40: continue
            a = int(255 * arrows)
            d.line([(x, y + 60), (x, y)], fill=(90, 190, 255, a), width=10)
            d.polygon([(x - 20, y + 8), (x + 20, y + 8), (x, y - 24)], fill=(90, 190, 255, a))
    # DPC band
    if dpc > 0.02:
        wdt = (X1 + 30 - (X0 - 30)) * ease(dpc)
        d.rectangle([X0 - 30, PT - 2, X0 - 30 + wdt, PT + 20], fill=DPC_C + (255,))
        d.line([(X0 - 30, PT - 2), (X0 - 30 + wdt, PT - 2)], fill=(10, 10, 10, 255), width=3)

def scale_bar(d, a=1.0):
    if a <= 0.02: return
    x = X1 + 70
    col = (255, 255, 255, int(255 * a))
    d.line([(x, PT), (x, PT - M1)], fill=col, width=6)
    for y in (PT, PT - M1): d.line([(x - 20, y), (x + 20, y)], fill=col, width=6)
    f = F(ANTON, 60)
    d.text((x - 30, PT - M1 - 80), "1 M", font=f, fill=GOLD + (int(255 * a),), stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))

def foot(d):
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1540), s, font=fh, fill=(255, 255, 255, 170))

def hook(d, t):
    ctext(d, "DEEWAR NEECHE SE GEELI?", 150, F(ANTON, 104), WHITE)
    ctext(d, "PAANI ZAMEEN SE ~1 M CHADHTA HAI", 290, F(ANTON, 92), GOLD)
    wall(d, h=M1 * 0.95, t=t); scale_bar(d)
    ctext(d, "Seelan, safed namak, ukhda paint", 1450, F(IK, 52), WHITE, 1.0, 4, chip=True)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        hook(d, t)
    elif t < T3:
        lt = t - T2
        h = M1 * (0.15 + 0.8 * ease(lt / 3.2))
        ctext(d, "EENT = SPONGE", 150, F(ANTON, 140), WHITE)
        ctext(d, "ZAMEEN KA PAANI UPAR KHEENCHTI HAI", 320, F(ANTON, 80), CYAN, ease((lt - 0.7) / 0.3))
        wall(d, h=h, t=t, arrows=ease(lt / 0.4), salts=lt > 2.0, flakes=lt > 2.6)
        scale_bar(d, ease((lt - 1.5) / 0.4))
        ctext(d, "Capillary action: paani patle chhedon mein chadhta hai", 1450, F(IK, 40), WHITE, ease((lt - 1.2) / 0.3), 4, chip=True)
    elif t < T4:
        lt = t - T3
        ctext(d, "WAJAH: PLINTH PE", 150, F(ANTON, 110), WHITE)
        ctext(d, "4 CM KI 1 LAYER NAHI DAALI", 290, F(ANTON, 104), RED, ease((lt - 0.5) / 0.3))
        wall(d, h=M1 * 0.95, t=t, arrows=1.0)
        # dashed outline where DPC should be + pulse
        if lt > 0.9:
            a = 0.5 + 0.5 * math.sin(lt * 9)
            for x in range(X0 - 30, X1 + 30, 50):
                d.line([(x, PT + 8), (x + 28, PT + 8)], fill=(255, 84, 84, int(255 * a)), width=8)
            ctext(d, "DPC = DAMP PROOF COURSE", PT - 110, F(ANTON, 60), RED, ease((lt - 1.1) / 0.3), 5)
        ctext(d, "DPC nahi = seelan baar baar wapas", 1450, F(IK, 46), WHITE, ease((lt - 1.8) / 0.3), 4, chip=True)
    elif t < T5:
        lt = t - T4
        dpc = ease(lt / 0.8)
        dry = ease((lt - 0.8) / 1.6)
        ctext(d, "FIX: 40 MM DPC", 150, F(ANTON, 140), CYAN)
        ctext(d, "PLINTH LEVEL PE, POORI DEEWAR KE NEECHE", 320, F(ANTON, 74), WHITE, ease((lt - 0.5) / 0.3))
        wall(d, h=M1 * 0.95 * (1 - dry), t=t, dpc=dpc, arrows=1.0, salts=dry < 0.5, flakes=dry < 0.7)
        if lt > 1.0:
            ctext(d, "PAANI YAHIN RUK GAYA", PT - 120, F(ANTON, 62), GREEN, ease((lt - 1.0) / 0.3), 5)
        ctext(d, "Concrete 1:2:4 + bitumen coat (BMTPC guide)", 1450, F(IK, 44), WHITE, ease((lt - 1.4) / 0.3), 4, chip=True)
    else:
        lt = t - T5
        ctext(d, "GHAR BANWA RAHE HO?", 480, F(ANTON, 110), WHITE)
        ctext(d, "FAMILY KO SEND KARO", 660, F(ANTON, 132), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Seelan ho to pehle leak/plumbing check karwao", 920, F(IK, 50), WHITE, ease((lt - 0.8) / 0.3), 4)
        ctext(d, "Comment: Ghar mein seelan hai? Haan / Nahi", 1010, F(IK, 50), WHITE, ease((lt - 1.0) / 0.3), 4)
    foot(d)
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=1111); m.groove(bpm=100, key=3)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    for i in range(6): m.add(m.S, T2 + 0.4 + i * 0.5, m.tick(1400 + i * 120), 0.35)
    m.add(m.S, T3 + 0.5, m.buzz(), 0.4); m.add(m.S, T3 + 0.9, m.buzz(), 0.3)
    m.add(m.S, T4 + 0.1, m.riser(0.7), 0.4); m.add(m.S, T4 + 0.8, m.impact(1.0), 0.8); m.add(m.S, T4 + 1.0, m.ding(), 0.6)
    m.add(m.S, T5 + 0.3, m.pop(), 0.5)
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
