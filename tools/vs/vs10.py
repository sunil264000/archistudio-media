"""Viral swing vs10: Stilt parking (open ground storey) - Bhuj 2001. Music-only, ~17.4 s, loops.
Usage: python3 tools/vs/vs10.py <out.mp4> [stills]
Facts: pipeline/research/vs10.md. Building and motion are a simplified illustration, not a simulation.
"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, GOLD, WHITE, CYAN, RED, ease, clamp, tw
from PIL import ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 10.6, 14.4, 16.8
BG = fx.Backdrop(c0=(14, 12, 22), c1=(60, 40, 50), c2=(30, 50, 80), seed=1010)
BED = 1330
CX = 540; BW = 560; GH = 180; FH = 140; NF = 4
BRICK = (178, 92, 64); BRICK_D = (120, 58, 40); CONC = (190, 190, 186); WIN = (120, 170, 210)
COLX = [-BW / 2 + 14, -BW / 6, BW / 6, BW / 2 - 14]

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    if a <= 0.02: return
    w = tw(d, s, f)
    if w > 960: f = F(f.path, int(f.size * 960 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def ground(d, g=0):
    d.rectangle([0, BED, W, H], fill=(64, 56, 48, 255))
    d.rectangle([0, BED, W, BED + 10], fill=(110, 98, 80, 255))
    for k in range(-1, 12):
        x = k * 110 + g
        d.line([(x, BED + 30), (x + 40, BED + 70)], fill=(90, 80, 68, 255), width=4)

def car(d, x, y, col, squash=0.0):
    h = 46 * (1 - squash); w = 120
    d.rounded_rectangle([x - w / 2, y - h, x + w / 2, y], 10, fill=col + (255,))
    if squash < 0.5:
        d.rounded_rectangle([x - 34, y - h - 26, x + 30, y - h + 4], 8, fill=col + (255,))
    for s in (-1, 1): d.ellipse([x + s * 36 - 13, y - 13, x + s * 36 + 13, y + 13], fill=(20, 20, 20, 255))

def building(d, g=0.0, drift=0.0, drop=0.0, fixed=False, label=True):
    """g: ground shift; drift: upper block lag relative to ground; drop: upper block fall (px)."""
    top_g = BED - GH + drop          # underside of first floor slab
    ox = g + drift
    # cars under the slab
    squash = clamp(drop / (GH - 40), 0, 1)
    car(d, CX - 110 + g, BED, (200, 60, 60), squash * 0.7)
    car(d, CX + 120 + g, BED, (70, 120, 200), squash * 0.7)
    # stilt columns
    cw = 34 if fixed else 18
    for cxo in COLX:
        xb = CX + cxo + g; xt = CX + cxo + ox
        if drop > 8:   # buckled column: kinked
            xm = (xb + xt) / 2 + (40 if cxo > 0 else -40) * squash
            ym = (BED + top_g) / 2
            d.line([(xb, BED), (xm, ym), (xt, top_g)], fill=CONC + (255,), width=cw)
        else:
            d.polygon([(xb - cw / 2, BED), (xb + cw / 2, BED), (xt + cw / 2, top_g), (xt - cw / 2, top_g)], fill=CONC + (255,))
    if fixed:   # RC shear wall panel between middle columns
        x0b = CX + COLX[1] + g; x1b = CX + COLX[2] + g; x0t = CX + COLX[1] + ox; x1t = CX + COLX[2] + ox
        d.polygon([(x0b, BED), (x1b, BED), (x1t, top_g), (x0t, top_g)], fill=(150, 150, 150, 255))
        for k in range(1, 8):
            f = k / 8
            d.line([(x0b + (x1b - x0b) * f, BED), (x0t + (x1t - x0t) * f, top_g)], fill=(110, 110, 110, 255), width=3)
    # upper block (infilled brick floors)
    yt = top_g - NF * FH
    d.rectangle([CX - BW / 2 + ox, yt, CX + BW / 2 + ox, top_g], fill=BRICK + (255,))
    for i in range(NF + 1):
        y = top_g - i * FH
        d.rectangle([CX - BW / 2 - 8 + ox, y - 12, CX + BW / 2 + 8 + ox, y + 4], fill=CONC + (255,))
    for i in range(NF):
        y0 = top_g - (i + 1) * FH + 34
        for j in range(4):
            x0 = CX - BW / 2 + 40 + j * 130 + ox
            d.rectangle([x0, y0, x0 + 84, y0 + 66], fill=WIN + (255,), outline=BRICK_D + (255,), width=4)
    d.rectangle([CX - BW / 2 - 14 + ox, yt - 30, CX + BW / 2 + 14 + ox, yt - 10], fill=CONC + (255,))   # parapet
    if label and drop < 5:
        f = F(ANTON, 64)
        d.text((CX - BW / 2 - 150 + g, BED - GH / 2 - 40), "P", font=f, fill=CYAN + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))

def dust(d, t0, lt, n=40):
    if lt < t0: return
    a = clamp(1 - (lt - t0) / 2.2, 0, 1)
    rnd = random.Random(7)
    for k in range(n):
        ang = rnd.uniform(math.pi * 0.95, math.pi * 2.05); sp = rnd.uniform(120, 420)
        r = (lt - t0) * sp; x = CX + math.cos(ang) * r * 1.6; y = BED - 40 + math.sin(ang) * r * 0.35
        s = 18 + (lt - t0) * 40 * rnd.uniform(0.5, 1.2)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(170, 150, 120, int(150 * a)))

def hook(d, t):
    ctext(d, "NEECHE PARKING, UPAR 4 FLOOR", 150, F(ANTON, 96), WHITE)
    ctext(d, "BHUKAMP MEIN PEHLE YAHI GIRI", 290, F(ANTON, 104), GOLD)
    ground(d); building(d)
    ctext(d, "Bhuj bhukamp, 26 Jan 2001 (Mw 7.7)", 1450, F(IK, 52), WHITE, 1.0, 4)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        hook(d, t)
    elif t < T3:
        lt = t - T2
        amp = 14 + 26 * ease(lt / 2.5)
        g = amp * math.sin(2 * math.pi * 2.2 * lt)
        drift = -1.6 * amp * math.sin(2 * math.pi * 2.2 * lt - 0.6)
        ctext(d, "SAARA JHATKA", 150, F(ANTON, 130), WHITE)
        ctext(d, "NEECHE KE COLUMNS PE", 300, F(ANTON, 110), RED, ease((lt - 0.8) / 0.3))
        ground(d, g); building(d, g, drift)
        if lt > 1.4:
            a = ease((lt - 1.4) / 0.3)
            ctext(d, "^ SOFT STOREY ^", BED + 14, F(ANTON, 56), RED, a, 4)
        ctext(d, "Upar eent ki deewarein = stiff. Neeche khula = kamzor", 1450, F(IK, 42), WHITE, ease((lt - 1.8) / 0.3), 4)
    elif t < T4:
        lt = t - T3
        g = 30 * math.sin(2 * math.pi * 2.2 * lt) * clamp(1 - lt / 1.2, 0, 1)
        drop = (GH - 40) * ease(clamp((lt - 0.5) / 0.5, 0, 1))
        sh = 12 * math.sin(lt * 60) * clamp(1 - abs(lt - 1.1) / 0.5, 0, 1)
        ctext(d, "AHMEDABAD: ~250 KM DOOR", 150, F(ANTON, 104), WHITE)
        ctext(d, "PHIR BHI 70+ BUILDINGS GIRI", 290, F(ANTON, 104), GOLD, ease((lt - 1.3) / 0.3))
        ground(d, g + sh); building(d, g + sh, 0, drop, label=False)
        dust(d, 1.0, lt)
        ctext(d, "Zyaadatar neeche se khuli (IIT Kanpur NICEE, PCI 2001)", 1450, F(IK, 40), WHITE, ease((lt - 1.8) / 0.3), 4)
    elif t < T5:
        lt = t - T4
        amp = 26
        g = amp * math.sin(2 * math.pi * 2.2 * lt)
        drift = -0.25 * amp * math.sin(2 * math.pi * 2.2 * lt - 0.6)
        ctext(d, "FIX: IS 1893", 150, F(ANTON, 140), CYAN)
        ctext(d, "STILT COLUMNS = 2.5 GUNA FORCE", 320, F(ANTON, 92), WHITE, ease((lt - 0.6) / 0.3))
        ground(d, g); building(d, g, drift, fixed=True)
        if lt > 1.2:
            ctext(d, "MOTE COLUMN + RC WALL", BED + 14, F(ANTON, 56), CYAN, ease((lt - 1.2) / 0.3), 4)
        ctext(d, "Design hamesha structural engineer se karwao", 1450, F(IK, 44), WHITE, ease((lt - 1.6) / 0.3), 4)
    else:
        lt = t - T5
        ctext(d, "GHAR NEECHE SE KHULA HAI?", 520, F(ANTON, 104), WHITE)
        ctext(d, "FAMILY KO SEND KARO", 700, F(ANTON, 132), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Engineer se check karwao. Comment: Haan / Nahi", 960, F(IK, 48), WHITE, ease((lt - 0.8) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1540), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=1010); m.groove(bpm=104, key=5)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    for i in range(8): m.add(m.S, T2 + 0.3 + i * 0.45, m.buzz(), 0.25)
    m.add(m.S, T3 + 0.5, m.riser(0.5), 0.4); m.add(m.S, T3 + 1.0, m.impact(1.2), 1.0); m.add(m.S, T3 + 1.6, m.ding(), 0.5)
    m.add(m.S, T4 + 0.6, m.ding(), 0.6); m.add(m.S, T4 + 1.2, m.pop(), 0.5)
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
