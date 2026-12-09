"""Viral swing vs01: 1000 L tanki = 1 ton. Music-only, 2D blueprint diagrams, ~18.6 s, loops into the hook.
Usage: python3 tools/vs/vs01.py <out.mp4> [still_times comma list -> writes PNGs instead]
"""
import sys, os, math, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, CYAN, RED, GREEN, ease, back, clamp, layer, tw
from PIL import Image, ImageDraw

DUR = 18.6
T2, T3, T4, T5, TLOOP = 3.0, 6.6, 11.6, 15.4, 18.0
BG = fx.Backdrop(c0=(6, 12, 28), c1=(20, 60, 120), c2=(10, 80, 100), seed=11)
BLUE = (120, 200, 255)

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    w = tw(d, s, f)
    if w > 940:
        f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))
    return f.size

def house(d, a=1.0, tank=True, cols=False, tank_x=540, pulse=0.0, dy=0):
    """Blueprint section: ground, 2 walls/columns, roof slab, tank on roof."""
    c = BLUE + (int(230 * a),)
    gy = 1300 + dy; ry = 930 + dy
    d.line([(110, gy), (970, gy)], fill=c, width=6)
    for i in range(0, 860, 26): d.line([(110 + i, gy + 4), (150 + i - 18, gy + 22)], fill=BLUE + (int(120 * a),), width=2)
    for x in (190, 890):
        d.rectangle([x - 22, ry + 40, x + 22, gy], outline=c, width=5)
    d.rectangle([150, ry, 930, ry + 40], outline=c, width=6)  # slab
    d.text((182, ry + 50), "CHHAT (SLAB)", font=F(IB, 36), fill=BLUE + (int(200 * a),))
    if cols:
        x = tank_x
        d.rectangle([x - 24, ry + 40, x + 24, gy], outline=GREEN + (int(255 * a),), width=6)
        d.text((x + 40, ry + 200), "COLUMN", font=F(IB, 40), fill=GREEN + (int(230 * a),))
    if tank:
        x = tank_x; tw_ = 230; th = 260; top = ry - th
        d.rounded_rectangle([x - tw_ / 2, top, x + tw_ / 2, ry - 2], 26, fill=(250, 250, 250, int(40 * a)), outline=WHITE + (int(255 * a),), width=5)
        for k in range(1, 4): d.line([(x - tw_ / 2 + 6, top + k * th / 4), (x + tw_ / 2 - 6, top + k * th / 4)], fill=WHITE + (int(110 * a),), width=3)
        d.ellipse([x - 50, top - 26, x + 50, top + 6], outline=WHITE + (int(255 * a),), width=4)
        # water level
        d.rectangle([x - tw_ / 2 + 8, top + 40, x + tw_ / 2 - 8, ry - 10], fill=(80, 170, 255, int(110 * a)))
        f = F(ANTON, 72); s = "1000 L"; d.text((x - tw_ / 2 - tw(d, s, f) - 24, top + 60), s, font=f, fill=WHITE + (int(255 * a),), stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
        # load arrows
        for k, dx in (enumerate((-70, 0, 70)) if not cols else []):
            yy = ry + 60 + 18 * (0.5 + 0.5 * math.sin(pulse * 6 + k))
            col = RED + (int(255 * a),)
            d.line([(x + dx, yy), (x + dx, yy + 70)], fill=col, width=8)
            d.polygon([(x + dx - 18, yy + 66), (x + dx + 18, yy + 66), (x + dx, yy + 96)], fill=col)

def hook(fr, d, t, a=1.0):
    ctext(d, "CHHAT PE 1000 LITRE", 250, F(ANTON, 118), WHITE, a)
    ctext(d, "KI TANKI = 1 TON", 400, F(ANTON, 150), GOLD, a)
    house(d, a, pulse=t)
    f = F(IK, 50); s = "Tumhari chhat kitna uthati hai?"
    ctext(d, s, 1380, f, WHITE, a, stroke=4)

def people(d, n, x0, y0, a):
    for i in range(n):
        r, c = divmod(i, 5); x = x0 + c * 120; y = y0 + r * 150
        col = GOLD + (int(255 * a),)
        d.ellipse([x - 18, y, x + 18, y + 36], fill=col)
        d.rounded_rectangle([x - 24, y + 42, x + 24, y + 120], 14, fill=col)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr)
    if t < T2 or t >= TLOOP:
        hook(fr, d, t)
    elif t < T3:
        lt = t - T2
        ctext(d, "1 LITRE PAANI = 1 KG", 250, F(ANTON, 120), WHITE)
        kg = int(1000 * ease((lt - 0.4) / 1.4))
        a2 = ease((lt - 0.3) / 0.2)
        ctext(d, f"1000 L = {kg} KG", 420, F(ANTON, 140), GOLD, a2)
        n = int(clamp((lt - 1.6) / 1.2) * 15 + 0.001)
        people(d, n, 300, 720, 1.0)
        if lt > 2.4:
            ctext(d, "~15 log ek jagah khade", 1230, F(IK, 66), WHITE, ease((lt - 2.4) / 0.25), 4)
            ctext(d, "(65 kg each)", 1320, F(IB, 44), (200, 210, 230), ease((lt - 2.4) / 0.25), 3)
    elif t < T4:
        lt = t - T3
        ctext(d, "CHHAT KA DESIGN LOAD", 250, F(ANTON, 110), WHITE)
        ctext(d, "~150 KG HAR m²", 390, F(ANTON, 130), CYAN)
        base = 1250; x1, x2 = 300, 700
        h1 = 150 * 0.6 * ease((lt - 0.3) / 0.6); h2 = 1000 * 0.6 * ease((lt - 1.4) / 1.4)
        d.rectangle([x1 - 90, base - h1, x1 + 90, base], fill=CYAN + (230,))
        d.rectangle([x2 - 90, base - h2, x2 + 90, base], fill=RED + (235,))
        d.line([(150, base), (930, base)], fill=WHITE + (200,), width=4)
        fl = F(IB, 40)
        for x, s in ((x1, "Chhat: 150 kg/m²"), (x2, "Tanki: 1000 kg")):
            d.text((x - tw(d, s, fl) / 2, base + 16), s, font=fl, fill=WHITE)
        d.text((x2 - tw(d, "sirf ~1 m² pe", fl) / 2, base + 64), "sirf ~1 m² pe", font=fl, fill=(255, 190, 190))
        if lt > 2.9:
            k = lt - 2.9; sc = 1 + 0.6 * (1 - back(k / 0.3, 2.4)) if k < 0.3 else 1
            f = F(ANTON, int(170 * sc)); s = "6x+"
            d.text((300 - tw(d, s, f) / 2, 770), s, font=f, fill=GOLD, stroke_width=6, stroke_fill=(0, 0, 0))
            fz = F(IK, 44); z = "zyada load"; d.text((300 - tw(d, z, fz) / 2, 1045), z, font=fz, fill=WHITE)
        fs = F(IS, 32); s = "Source: IS 875 (Part 2):1987, Table 2 (1.5 kN/m², roof with access)"
        d.text((W / 2 - tw(d, s, fs) / 2, 1395), s, font=fs, fill=(190, 200, 220))
    elif t < T5:
        lt = t - T4
        ctext(d, "ISLIYE TANKI RAKHO", 250, F(ANTON, 112), WHITE)
        ctext(d, "BEAM / COLUMN KE UPAR", 390, F(ANTON, 120), GREEN)
        house(d, 1.0, cols=lt > 0.5, pulse=t)
        if lt > 1.0:
            # load path arrows down the column
            k = clamp((lt - 1.0) / 1.0); y0 = 980; y1 = 980 + 300 * k
            d.line([(540, y0), (540, y1)], fill=GREEN + (255,), width=8)
            d.polygon([(518, y1 - 4), (562, y1 - 4), (540, y1 + 32)], fill=GREEN + (255,))
        if lt > 1.8:
            a = ease((lt - 1.8) / 0.3)
            ctext(d, "aur ye structural design mein", 1350, F(IK, 54), WHITE, a, 4)
            ctext(d, "pehle se shaamil ho", 1425, F(IK, 54), WHITE, a, 4)
    else:
        lt = t - T5
        ctext(d, "GHAR BANWA RAHE HO?", 330, F(ANTON, 120), WHITE)
        a = ease((lt - 0.4) / 0.3)
        ctext(d, "FAMILY KO SEND KARO", 520, F(ANTON, 130), GOLD, a)
        house(d, 0.5, pulse=t, dy=60)
        a2 = ease((lt - 1.2) / 0.3)
        ctext(d, "Tumhari tanki kahan rakhi hai?", 1410, F(IK, 58), WHITE, a2, 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    if T2 <= t < T2 + 0.12 or T3 <= t < T3 + 0.12 or T4 <= t < T4 + 0.12 or T5 <= t < T5 + 0.12:
        fr = fx.flash(fr, 0.35)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=101)
    m.groove(bpm=118, key=1, energy=1.0)
    m.add(m.S, 0.0, m.impact(), 1.0)
    for tt in (T2, T3, T4, T5):
        m.add(m.S, tt - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, tt, m.impact(0.6), 0.5)
    for k in range(15): m.add(m.S, T2 + 1.6 + k * 0.08, m.pop(), 0.25)
    m.add(m.S, T3 + 1.2, m.riser(1.6), 0.5); m.add(m.S, T3 + 2.9, m.impact(), 0.9)
    m.add(m.S, T4 + 1.0, m.ding(), 0.6)
    m.add(m.S, TLOOP - 0.3, m.whoosh(0.4), 0.7); m.add(m.S, TLOOP, m.impact(), 0.8)
    m.write(path, music_gain=0.8, fade_out=0.3)

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for s in sys.argv[2].split(","):
            frame(float(s)).save(f"{out}_{s}.png")
        sys.exit()
    wav = out + ".wav"; sound(wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(wav)
    print("ok", out)
