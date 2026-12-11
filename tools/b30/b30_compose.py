"""Building in 30 (b30): compose stage. Orbit frames (transparent sky) -> reel with hook, 5 sourced facts, end card,
music + SFX, -14 LUFS, cover.  Usage: python3 tools/b30/b30_compose.py <spec.json> <framedir> <out.mp4>
Timeline: hook 0-2.6 s (frame 1 = building + hook, no title card) -> 5 facts x 4 s -> end card (SAVE / next / follow)."""
import sys, os, json, subprocess, re
from PIL import Image, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, F, ANTON, IK, IB, IS, GOLD, WHITE, INK, ease, back

spec = json.load(open(sys.argv[1])); fd = sys.argv[2]; out = sys.argv[3]
meta = json.load(open(f"{fd}/meta.json")); FPS = meta["fps"]; NF = meta["nf"]
SER = spec.get("series", "BUILDING IN 30")
HOOK_END = float(spec.get("hook_dur", 2.6)); FD = float(spec.get("fact_dur", 4.0))
facts = spec["facts"]; END_T = HOOK_END + len(facts) * FD; DUR = NF / FPS

def sky():
    top, mid, bot = (14, 32, 48), (58, 104, 128), (214, 178, 128)
    g = Image.new("RGB", (1, H))
    for y in range(H):
        u = y / H
        if u < 0.55: a = u / 0.55; c = [int(top[i] + (mid[i] - top[i]) * a) for i in range(3)]
        else: a = min(1, (u - 0.55) / 0.3); c = [int(mid[i] + (bot[i] - mid[i]) * a) for i in range(3)]
        g.putpixel((0, y), tuple(c))
    return g.resize((W, H))
SKY = sky().convert("RGBA")
def grad(h, a0, top=True):
    g = Image.new("L", (1, h)); g.putdata([int(a0 * ((1 - y / h) if top else (y / h)) ** 1.4) for y in range(h)])
    return Image.merge("RGBA", [Image.new("L", (W, h), 0)] * 3 + [g.resize((W, h))])
GT, GB = grad(720, 215), grad(700, 170, top=False)

BRI, CON = float(spec.get("bright", 1.45)), float(spec.get("contrast", 1.12))
def lift(im):  # workbench renders come out dim: brighten the model, keep the alpha (sky stays ours)
    a = im.getchannel("A"); rgb = ImageEnhance.Contrast(ImageEnhance.Brightness(im.convert("RGB")).enhance(BRI)).enhance(CON)
    rgb.putalpha(a); return rgb
def tc(d, x, y, s, f, col, sw=0): w = d.textlength(s, font=f); d.text((x - w / 2, y), s, font=f, fill=col, stroke_width=sw, stroke_fill=(10, 14, 22, col[3] if len(col) > 3 else 255))
def wrap(d, s, f, mw):
    o, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) > mw and cur: o.append(cur); cur = wd
        else: cur = t
    return o + [cur]
def fit(d, s, path, size, mw):
    while size > 30 and d.textlength(s, font=F(path, size)) > mw: size -= 4
    return F(path, size)
def countup(s, u):
    m = re.fullmatch(r"(\d{3,4})", s.strip())
    if not m or u >= 1: return s
    n = int(m.group(1)); lo = n - 60 if n > 1000 else 0
    return str(int(lo + (n - lo) * ease(u)))

def chips(d):
    f = F(IK, 30); w = d.textlength(SER, font=f)
    d.rounded_rectangle([60, 210, 60 + w + 36, 262], 12, fill=GOLD + (255,)); d.text((78, 217), SER, font=f, fill=INK)
    s2 = f"EP {spec['ep']:02d}"; f2 = F(IB, 28); w2 = d.textlength(s2, font=f2)
    d.rounded_rectangle([60 + w + 48, 210, 60 + w + 78 + w2, 262], 12, outline=(255, 255, 255, 210), width=2); d.text((60 + w + 63, 220), s2, font=f2, fill=WHITE)

def frame(fi):
    t = fi / FPS
    im = Image.open(f"{fd}/f_{min(fi + 1, NF):04d}.png").convert("RGBA")
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    im = lift(im)
    fr = SKY.copy(); fr.alpha_composite(im); fr.alpha_composite(GT, (0, 0)); fr.alpha_composite(GB, (0, H - GB.size[1]))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); chips(d)
    if t < HOOK_END:                                  # frame 1: hook fully visible (GROWTH 2), fades at the end
        a = 1 - ease((t - HOOK_END + 0.35) / 0.35)
        for k, ln in enumerate(spec["hook"]):
            f = fit(d, ln.upper(), ANTON, 130, 940); tc(d, W / 2, 300 + k * 150, ln.upper(), f, (WHITE if k == 0 else GOLD) + (int(255 * a),), 6)
        f2 = F(IB, 40); s = spec["name"] + "  ·  " + spec["place"]; f2 = fit(d, s, IB, 40, 940)
        tc(d, W / 2, 620, s, f2, (230, 236, 245, int(235 * a)), 4)
    else:                                             # building name stays on top
        a = ease((t - HOOK_END) / 0.4)
        f = fit(d, spec["name"].upper(), ANTON, 84, 940); tc(d, W / 2, 292, spec["name"].upper(), f, WHITE + (int(255 * a),), 5)
        tc(d, W / 2, 400, spec["place"], F(IB, 36), GOLD + (int(240 * a),), 4)
    tc(d, W / 2, 1530, spec.get("credit", "3D illustration (simplified): The Arch Studio"), F(IS, 24), (220, 225, 235, 170))
    k = int((t - HOOK_END) // FD)
    if 0 <= k < len(facts) and t < END_T:            # fact card
        fc = facts[k]; tl = t - HOOK_END - k * FD; a = ease(tl / 0.3) * (1 - ease((tl - FD + 0.3) / 0.3))
        y0 = 1080 + 50 * (1 - back(tl / 0.4)); fb = fit(d, fc["big"], ANTON, 110, 900); fl = F(IB, 44)
        lines = wrap(d, fc["line"], fl, 900); hh = 150 + len(lines) * 56 + 60
        d.rounded_rectangle([60, y0, W - 60, y0 + hh], 28, fill=(10, 12, 18, int(222 * a)), outline=GOLD + (int(150 * a),), width=3)
        s = f"{k + 1}/{len(facts)}"; d.text((92, y0 + 26), s, font=F(IK, 34), fill=GOLD + (int(255 * a),))
        tc(d, W / 2, y0 + 18, countup(fc["big"], tl / 0.9), fb, GOLD + (int(255 * a),))
        for j, ln in enumerate(lines): tc(d, W / 2, y0 + 150 + j * 56, ln, fl, WHITE + (int(255 * a),))
        tc(d, W / 2, y0 + 150 + len(lines) * 56 + 12, "Source: " + fc["src"], F(IS, 26), (170, 180, 195, int(230 * a)))
        for j in range(len(facts)):                   # progress dots
            x = W / 2 - (len(facts) - 1) * 22 + j * 44
            d.ellipse([x - 8, 1040 - 8, x + 8, 1040 + 8], fill=(GOLD if j <= k else (255, 255, 255)) + (int((255 if j <= k else 90) * a),))
    if t >= END_T:                                    # end card
        a = ease((t - END_T) / 0.4); y0 = 1060
        d.rounded_rectangle([60, y0, W - 60, y0 + 440], 28, fill=(10, 12, 18, int(228 * a)))
        tc(d, W / 2, y0 + 30, spec.get("end1", "SAVE karo:"), F(ANTON, 70), WHITE + (int(255 * a),))
        tc(d, W / 2, y0 + 118, spec.get("end2", "Chandigarh trip pe kaam aayega"), fit(d, spec.get("end2", "Chandigarh trip pe kaam aayega"), ANTON, 70, 920), GOLD + (int(255 * a),))
        tc(d, W / 2, y0 + 240, spec["next"], fit(d, spec["next"], IB, 42, 920), WHITE + (int(240 * a),))
        tc(d, W / 2, y0 + 320, "Follow @the.arch_studio_", F(IK, 44), GOLD + (int(255 * a),))
    fr.alpha_composite(lay); return fr.convert("RGB")

tmpv = out + ".v.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmpv], stdin=subprocess.PIPE)
only = os.environ.get("B30_PREVIEW")
if only:
    for tt in only.split(","): frame(int(float(tt) * FPS)).save(f"{out}.{tt}.jpg", quality=88)
    sys.exit(0)
for fi in range(NF): p.stdin.write(frame(fi).tobytes())
p.stdin.close(); p.wait()
mx = fx.Mix(DUR, seed=spec["ep"] + 30)
mx.groove(bpm=92, key=spec["ep"] % 3, start=0.0, energy=0.75)
mx.add(mx.S, 0.0, mx.impact(0.9), 0.8)
for k in range(len(facts)):
    tk = HOOK_END + k * FD
    mx.add(mx.S, tk - 0.25, mx.whoosh(0.45), 0.7); mx.add(mx.S, tk + 0.05, mx.pop(), 0.6)
    if k == len(facts) - 1: mx.add(mx.S, tk - 1.3, mx.riser(1.1), 0.5)
mx.add(mx.S, END_T, mx.ding(), 0.55)
wav = out + ".wav"; mx.write(wav, music_gain=0.7)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpv, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
os.remove(tmpv); os.remove(wav)
frame(int(0.8 * FPS)).save(out.replace(".mp4", "_cover.jpg"), quality=90)
print("OK", out, round(DUR, 1))
