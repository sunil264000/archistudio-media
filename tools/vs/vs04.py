"""Viral swing vs04: Delhi ka lohe ka khamba (Iron Pillar, Qutb complex) - 1600 saal, jang nahi khaya. Music-only, ~17.4 s, loops.
Usage: python3 tools/vs/vs04.py <out.mp4> [stills]
"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, CYAN, RED, GREEN, ease, clamp, tw
from PIL import ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 11.0, 14.4, 16.8
BG = fx.Backdrop(c0=(14, 12, 10), c1=(80, 60, 40), c2=(30, 45, 70), seed=55)
IRON = (92, 84, 80); IRON_HI = (140, 128, 118); RUST = (170, 90, 50); SKY = (190, 200, 220)

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    w = tw(d, s, f)
    if w > 940: f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def rain(d, t, x0=120, x1=960, y0=560, y1=1300, n=60, a=0.55):
    r = random.Random(7)
    for i in range(n):
        x = r.uniform(x0, x1); sp = r.uniform(900, 1400); ph = r.uniform(0, 3)
        y = y0 + ((t + ph) * sp) % (y1 - y0)
        d.line([(x, y), (x - 6, y + 34)], fill=(170, 200, 255, int(255 * a)), width=3)

def pillar(d, t, cx=540, top=560, bot=1260, dims=True, glow=0.0):
    """Simplified elevation: shaft, bell capital, ground line; 1.12 m of 7.21 m below ground."""
    scale = (bot - top) / 7.21                      # px per metre
    gy = top + (7.21 - 1.12) * scale                # ground level
    wsh = 0.41 * scale * 1.6                        # shaft drawn 1.6x wider for legibility
    d.rectangle([cx - wsh / 2 - 4, top + 70, cx + wsh / 2 + 4, bot], fill=IRON + (255,), outline=(40, 36, 34), width=3)
    d.rectangle([cx - wsh / 2 + 6, top + 70, cx - wsh / 2 + 16, gy], fill=IRON_HI + (255,))
    # capital: stacked discs + bell
    for k, (w, h) in enumerate(((wsh * 1.9, 16), (wsh * 1.5, 14), (wsh * 2.1, 22), (wsh * 1.3, 18))):
        y = top + k * 17
        d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + h], 6, fill=IRON + (255,), outline=(40, 36, 34), width=2)
    # ground + below-ground part (hatched)
    d.rectangle([60, gy, W - 60, bot + 30], fill=(60, 48, 38, 230))
    for x in range(60, W - 60, 28): d.line([(x, gy), (x + 28, gy + 28)], fill=(90, 74, 58, 255), width=2)
    d.rectangle([cx - wsh / 2 - 4, gy, cx + wsh / 2 + 4, bot], fill=IRON + (200,))
    d.line([(60, gy), (W - 60, gy)], fill=(200, 180, 150, 255), width=4)
    if glow > 0:
        d.rectangle([cx - wsh / 2 - 12, top + 60, cx + wsh / 2 + 12, gy], outline=GREEN + (int(255 * glow),), width=6)
    if dims:
        x = cx + 170
        d.line([(x, top), (x, bot)], fill=(255, 255, 255, 220), width=3)
        for y in (top, bot): d.line([(x - 18, y), (x + 18, y)], fill=(255, 255, 255, 220), width=3)
        d.text((x + 22, (top + bot) / 2 - 30), "7.2 m", font=F(IB, 46), fill=(255, 255, 255, 235))
        d.text((90, gy + 40), "1.12 m zameen mein", font=F(IS, 30), fill=(230, 215, 190, 230))
        # figure for scale (1.7 m)
        fx0 = cx - 230; fh = 1.7 * scale; fy = gy
        d.ellipse([fx0 - 12, fy - fh, fx0 + 12, fy - fh + 24], fill=(230, 230, 235, 230))
        d.line([(fx0, fy - fh + 24), (fx0, fy - fh * 0.45)], fill=(230, 230, 235, 230), width=7)
        d.line([(fx0, fy - fh * 0.45), (fx0 - 14, fy)], fill=(230, 230, 235, 230), width=7)
        d.line([(fx0, fy - fh * 0.45), (fx0 + 14, fy)], fill=(230, 230, 235, 230), width=7)
        d.text((fx0 - 100, fy - fh * 0.6), "1.7 m", font=F(IS, 26), fill=(230, 215, 190, 220))

def hook(d, t):
    ctext(d, "1600 SAAL KHULE MEIN", 200, F(ANTON, 124), WHITE)
    ctext(d, "LOHA. JANG NAHI KHAYA.", 350, F(ANTON, 116), GOLD)
    rain(d, t)
    pillar(d, t)
    ctext(d, "Delhi, Qutub Minar ke paas", 1330, F(IK, 54), WHITE, 1.0, 4)

def bars(d, lt):
    """Phosphorus bar chart: pillar 0.25% vs modern blast-furnace iron < 0.05%."""
    base = 1080; sc = 1500            # px per 1% (0.25% -> 375 px)
    for i, (lab, v, col, txt) in enumerate((("KHAMBA", 0.25, GOLD, "0.25%"), ("AAJ KA LOHA", 0.05, (160, 170, 190), "< 0.05%"))):
        x = 300 + i * 300; g = ease((lt - 0.4 - i * 0.5) / 0.6); h = v * sc * g
        d.rectangle([x - 90, base - h, x + 90, base], fill=col + (255,))
        if g > 0.9: ctext_at(d, txt, x, base - h - 80, F(ANTON, 64), col)
        ctext_at(d, lab, x, base + 16, F(IB, 40), WHITE)

def ctext_at(d, s, x, y, f, col):
    w = tw(d, s, f); d.text((x - w / 2, y), s, font=f, fill=col + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))

def film(d, t, lt):
    """Zoomed surface: iron | thin protective film | rain bouncing off."""
    X0, X1, Y0, Y1 = 140, 940, 620, 1200
    d.rectangle([X0, Y0 + 230, X1, Y1], fill=IRON + (255,))
    for k in range(9): d.line([(X0, Y0 + 260 + k * 34), (X1, Y0 + 260 + k * 34)], fill=(80, 74, 70, 255), width=2)
    g = ease(lt / 1.2)
    d.rectangle([X0, Y0 + 230 - 26 * g, X1, Y0 + 230], fill=(120, 150, 110, 255))   # protective film
    d.text((X0 + 20, Y0 + 300), "LOHA", font=F(ANTON, 70), fill=(200, 195, 190, 255))
    if lt > 0.8:
        d.line([(X1 - 260, Y0 + 215), (X1 - 200, Y0 + 120)], fill=WHITE + (255,), width=4)
        d.text((X1 - 420, Y0 + 60), "Suraksha parat", font=F(IB, 44), fill=GREEN + (255,))
    r = random.Random(3)
    for i in range(14):
        x = r.uniform(X0 + 40, X1 - 40); ph = r.uniform(0, 1.0); c = ((t + ph) % 1.0)
        y = Y0 - 60 + c * 260 if c < 0.8 else Y0 + 200 - (c - 0.8) * 300
        d.ellipse([x - 9, y - 14, x + 9, y + 14], fill=(170, 200, 255, 220))

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        hook(d, t)
    elif t < T3:
        lt = t - T2
        ctext(d, "~400 CE · CHANDRAGUPTA II", 200, F(ANTON, 100), WHITE)
        ctext(d, "6 TON SE ZYADA, EK HI LOHA", 340, F(ANTON, 100), GOLD, ease((lt - 0.4) / 0.3))
        rain(d, t, a=0.35)
        pillar(d, t)
        ctext(d, "Baarish, dhoop, 1600 saal... aur seedha khada", 1330, F(IK, 48), WHITE, ease((lt - 1.4) / 0.3), 4)
    elif t < T4:
        lt = t - T3
        ctext(d, "RAAZ: PHOSPHORUS", 200, F(ANTON, 130), WHITE)
        ctext(d, "AAJ SE 5 GUNA ZYADA", 360, F(ANTON, 120), GOLD, ease((lt - 1.6) / 0.25))
        bars(d, lt)
        ctext(d, "Source: R. Balasubramaniam, IIT Kanpur (Current Science)", 1250, F(IS, 32), SKY, 1.0, 0)
    elif t < T5:
        lt = t - T4
        ctext(d, "JANG NE KHUD", 200, F(ANTON, 130), WHITE)
        ctext(d, "DHAAL BANA LI", 350, F(ANTON, 130), GREEN, ease((lt - 0.4) / 0.25))
        film(d, t, lt)
        ctext(d, "1600 saal mein parat sirf 1/20 mm", 1260, F(IK, 54), WHITE, ease((lt - 1.0) / 0.3), 4)
        ctext(d, "(Delhi ki sookhi hawa bhi madad karti hai)", 1350, F(IS, 34), SKY, ease((lt - 1.6) / 0.3), 0)
    else:
        lt = t - T5
        ctext(d, "'PURANE LOG KYA JAANTE THE?'", 520, F(ANTON, 96), WHITE)
        ctext(d, "USSE YE SEND KARO", 700, F(ANTON, 140), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Kabhi dekha hai ise? Comment karo", 960, F(IK, 56), WHITE, ease((lt - 0.8) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=505); m.groove(bpm=108, key=5)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    m.add(m.S, T3 + 0.4, m.pop(), 0.6); m.add(m.S, T3 + 0.9, m.pop(), 0.6); m.add(m.S, T3 + 1.6, m.ding(), 0.6)
    m.add(m.S, T4 - 1.2, m.riser(1.0), 0.5); m.add(m.S, T4 + 1.0, m.ding(), 0.6)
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
