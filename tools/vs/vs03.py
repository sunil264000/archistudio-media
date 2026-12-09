"""Viral swing vs03: stirrup ka 90 degree mod vs 135 degree hook (IS 13920). Music-only, ~17 s, loops into the hook.
Usage: python3 tools/vs/vs03.py <out.mp4> [stills]
"""
import sys, os, math, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, CYAN, RED, GREEN, ease, back, clamp, tw
from PIL import Image, ImageDraw

DUR = 17.4
T2, T3, T4, T5, TLOOP = 3.0, 7.0, 11.0, 14.4, 16.8
BG = fx.Backdrop(c0=(12, 12, 16), c1=(70, 70, 80), c2=(30, 50, 80), seed=44)
STEEL = (200, 205, 215); CONC = (120, 124, 132)

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    w = tw(d, s, f)
    if w > 940: f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

def section(d, t, mode="90", open_=0.0, shake=0.0, label=True):
    """Column cross-section: concrete square, 4 bars, stirrup ring with hooks at top-left corner."""
    sx = 14 * shake * math.sin(t * 47); sy = 10 * shake * math.cos(t * 39)
    X0, Y0, X1, Y1 = 260 + sx, 640 + sy, 820 + sx, 1200 + sy
    d.rectangle([X0, Y0, X1, Y1], fill=CONC + (255,), outline=(90, 94, 100), width=4)
    c = 40; x0, y0, x1, y1 = X0 + c, Y0 + c, X1 - c, Y1 - c            # stirrup centre-line
    g = 90 * open_                                                       # corner opens
    col = STEEL if mode == "135" else (STEEL if open_ < 0.05 else (255, 160, 160))
    wdt = 16
    d.line([(x0 + 40 + g * 0.2, y0 - g), (x1, y0)], fill=col, width=wdt)          # top
    d.line([(x1, y0), (x1, y1)], fill=col, width=wdt)
    d.line([(x1, y1), (x0, y1)], fill=col, width=wdt)
    d.line([(x0, y1), (x0 - g, y0 + 40 + g * 0.2)], fill=col, width=wdt)          # left
    L = 120
    if mode == "90":
        a1 = math.radians(90 + 60 * open_); a2 = math.radians(0 - 60 * open_)
        p1 = (x0 + 40 + g * 0.2, y0 - g); p2 = (x0 - g, y0 + 40 + g * 0.2)
        # tail from top edge turns down (along left side), tail from left edge turns right (along top)
        hc = GOLD if open_ < 0.05 else col
        d.line([p1, (p1[0] - open_ * L * math.cos(a1), p1[1] + L * math.sin(a1))], fill=hc, width=wdt)
        d.line([p2, (p2[0] + L * math.cos(a2), p2[1] - open_ * L * math.sin(a2))], fill=hc, width=wdt)
    else:
        p1 = (x0 + 40, y0); p2 = (x0, y0 + 40)
        for p in (p1, p2):
            d.line([p, (p[0] + L * 0.72, p[1] + L * 0.72)], fill=GREEN, width=wdt)
    for (bx, by) in ((x0 + 28 - g * 0.6, y0 + 28 - g * 0.6), (x1 - 28, y0 + 28), (x1 - 28, y1 - 28), (x0 + 28, y1 - 28)):
        d.ellipse([bx - 30, by - 30, bx + 30, by + 30], fill=(70, 74, 82), outline=STEEL, width=5)
    if label:
        d.text((X1 - 300, Y1 + 18), "COLUMN SECTION", font=F(IB, 34), fill=(200, 210, 225))
        d.text((X0, Y1 + 18), "Ring = stirrup", font=F(IB, 34), fill=(200, 210, 225))
    return (x0, y0)

def hook(d, t):
    ctext(d, "MISTRI KA 90° MOD", 220, F(ANTON, 130), WHITE)
    ctext(d, "BHOOKAMP MEIN KHUL JAATA", 380, F(ANTON, 110), RED)
    x0, y0 = section(d, t, "90")
    d.ellipse([x0 - 90, y0 - 90, x0 + 170, y0 + 170], outline=RED + (255,), width=8)
    ctext(d, "Tumhare column mein kaunsa hai?", 1330, F(IK, 54), WHITE, 1.0, 4)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr, "RGBA")
    if t < T2 or t >= TLOOP:
        hook(d, t)
    elif t < T3:
        lt = t - T2
        ctext(d, "ZOR SE HILAO...", 220, F(ANTON, 130), WHITE)
        op = ease((lt - 1.0) / 1.6)
        ctext(d, "90° HOOK SEEDHA HO KE KHULA", 380, F(ANTON, 100), RED, ease((lt - 1.0) / 0.3))
        section(d, t, "90", open_=op, shake=1.0 if lt < 3.2 else 0.3)
        ctext(d, "Ring khuli = column ka steel bahar ko", 1330, F(IK, 50), WHITE, ease((lt - 2.2) / 0.3), 4)
        ctext(d, "(simplified illustration)", 1410, F(IS, 34), (190, 200, 220), 1.0, 0)
    elif t < T4:
        lt = t - T3
        ctext(d, "EARTHQUAKE CODE KEHTA HAI:", 220, F(ANTON, 100), WHITE)
        ctext(d, "135° HOOK, ANDAR KI TARAF", 370, F(ANTON, 112), GREEN, ease(lt / 0.25))
        section(d, t, "135", shake=0.8 if 1.2 < lt < 3.0 else 0.0)
        if lt > 3.0: ctext(d, "Hila ke bhi band. ✓".replace(" ✓", ""), 1330, F(IK, 56), GREEN, ease((lt - 3.0) / 0.3), 4)
        ctext(d, "Source: IS 13920 (ductile detailing, Cl 3.4: hoop = 135° hook)", 1410, F(IS, 32), (190, 200, 220), 1.0, 0)
    elif t < T5:
        lt = t - T4
        ctext(d, "RING BAND RAHE", 460, F(ANTON, 130), WHITE)
        ctext(d, "= CONCRETE BANDHA RAHE", 630, F(ANTON, 110), CYAN, ease((lt - 0.5) / 0.25))
        ctext(d, "= COLUMN KHADA RAHE", 780, F(ANTON, 120), GREEN, ease((lt - 1.2) / 0.25))
        ctext(d, "Dhalai se pehle steel check karwao.", 1020, F(IK, 58), WHITE, ease((lt - 1.8) / 0.3), 4)
        ctext(d, "Engineer se poochho: hooks 135° hain?", 1110, F(IK, 58), WHITE, ease((lt - 2.2) / 0.3), 4)
    else:
        lt = t - T5
        ctext(d, "GHAR BAN RAHA HAI?", 560, F(ANTON, 130), WHITE)
        ctext(d, "USSE ABHI SEND KARO", 740, F(ANTON, 140), GOLD, ease((lt - 0.3) / 0.2))
        ctext(d, "Ek photo kheencho, ring check karo", 980, F(IK, 58), WHITE, ease((lt - 0.8) / 0.3), 4)
    fh = F(IB, 34); s = "@the.arch_studio_"
    d.text((W / 2 - tw(d, s, fh) / 2, 1520), s, font=fh, fill=(255, 255, 255, 170))
    for k in (T2, T3, T4, T5, TLOOP):
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=404); m.groove(bpm=116, key=2)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in (T2, T3, T4, T5, TLOOP): m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.6), 0.5)
    for k in range(6): m.add(m.S, T2 + 0.2 + k * 0.45, m.impact(0.4), 0.35)
    m.add(m.S, T2 + 1.0, m.buzz(), 0.6); m.add(m.S, T3 + 3.0, m.ding(), 0.7)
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
