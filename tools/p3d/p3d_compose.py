"""Plan to 3D (p3d): compose stage. Frames + anchors from p3d_blender.py -> reel: cold open (finished house + hook),
rewind, plan draws with room labels, walls rise, furniture, fly-through with sourced fact cards, end card, music + SFX.
Usage: python3 tools/p3d/p3d_compose.py <spec.json> <framedir> <out.mp4>    (P3D_PREVIEW=0.3,4,12 -> jpg stills only)"""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, F, ANTON, IK, IB, IS, GOLD, WHITE, INK, ease, back

spec = json.load(open(sys.argv[1])); fd = sys.argv[2]; out = sys.argv[3]
A = json.load(open(f"{fd}/anchors.json")); FPS = A["fps"]; NF = A["nf"]; T = spec["times"]
SER = "PLAN TO 3D"; COLD, REW = float(spec.get("cold", 1.5)), 0.5
F0 = int(T["draw0"] * FPS) + 1; SHIFT = COLD + REW - F0 / FPS          # out_t = src_t + SHIFT
MIN_DUR = float(spec.get("min_dur", 24.0)); FD = 3.6
facts = spec["facts"]; END_SRC = facts[-1]["t"] + FD
NOUT = max(int((COLD + REW) * FPS) + (NF - F0 + 1), int(MIN_DUR * FPS))

def sky():
    top, mid, bot = (14, 32, 48), (58, 104, 128), (214, 178, 128); g = Image.new("RGB", (1, H))
    for y in range(H):
        u = y / H
        if u < 0.55: a = u / 0.55; c = [int(top[i] + (mid[i] - top[i]) * a) for i in range(3)]
        else: a = min(1, (u - 0.55) / 0.3); c = [int(mid[i] + (bot[i] - mid[i]) * a) for i in range(3)]
        g.putpixel((0, y), tuple(c))
    return g.resize((W, H)).convert("RGBA")
SKY = sky()
def grad(h, a0, top=True):
    g = Image.new("L", (1, h)); g.putdata([int(a0 * ((1 - y / h) if top else (y / h)) ** 1.4) for y in range(h)])
    return Image.merge("RGBA", [Image.new("L", (W, h), 0)] * 3 + [g.resize((W, h))])
GT, GB = grad(640, 225), grad(760, 235, top=False)
def tc(d, x, y, s, f, col): w = d.textlength(s, font=f); d.text((x - w / 2, y), s, font=f, fill=col)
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
BRI = float(spec.get("bright", 1.22))
CSRC = int(float(spec.get("cold_src_t", 11.0)) * FPS)   # cold-open still: aerial with the house low in frame, clear of the hook
def base(src, z=1.0, dy=0):
    im = Image.open(f"{fd}/f_{max(1, min(src, NF)):04d}.png").convert("RGBA")
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    a = im.getchannel("A"); im = ImageEnhance.Contrast(ImageEnhance.Brightness(im.convert("RGB")).enhance(BRI)).enhance(1.08); im.putalpha(a)
    if z != 1.0:
        cw, ch = int(W / z), int(H / z); im = im.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.LANCZOS)
    fr = SKY.copy(); dy = int(dy)
    if dy > 0:   # shift down; fill the gap by stretching the top row (paper/ground) so no hard sky edge shows
        fr.alpha_composite(im.crop((0, 0, W, 2)).resize((W, dy + 2)), (0, 0)); fr.alpha_composite(im.crop((0, 0, W, H - dy)), (0, dy))
    else: fr.alpha_composite(im)
    fr.alpha_composite(GT, (0, 0)); fr.alpha_composite(GB, (0, H - 760)); return fr
def chips(d):
    f = F(IK, 30); w = d.textlength(SER, font=f)
    d.rounded_rectangle([60, 210, 60 + w + 36, 262], 12, fill=GOLD + (255,)); d.text((78, 217), SER, font=f, fill=INK)
    s2 = f"EP {spec['ep']:02d}"; f2 = F(IB, 28); w2 = d.textlength(s2, font=f2)
    d.rounded_rectangle([60 + w + 48, 210, 60 + w + 78 + w2, 262], 12, outline=(255, 255, 255, 210), width=2); d.text((60 + w + 63, 220), s2, font=f2, fill=WHITE)

def cold(k):
    nc = int(COLD * FPS); t = k / FPS
    CDY = float(spec.get("cold_dy", 0))   # push the cold-open house down, clear of the hook text
    if k < nc: fr = base(CSRC, 1.0 + 0.05 * k / nc, CDY)
    else: u = (k - nc) / max(1, int(REW * FPS)); fr = base(int(CSRC - (CSRC - F0) * u), 1.0, CDY * (1 - u))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); chips(d)
    a = 1.0 if k < nc else 1 - ease((k - nc) / (REW * FPS * 0.6))
    for j, ln in enumerate(spec["hook"]):
        f = fit(d, ln.upper(), ANTON, 118, 950); tc(d, W / 2, 300 + j * 136, ln.upper(), f, (WHITE if j == 0 else GOLD) + (int(255 * a),))
    s = spec["name"]; tc(d, W / 2, 600, s, fit(d, s, IB, 42, 940), (230, 236, 245, int(235 * a)))
    fr.alpha_composite(lay); return fr.convert("RGB")

STEPS = [(T["draw0"], "STEP 1 · PLAN DRAW HOTA HAI"), (T["ext0"], spec.get("step2", "STEP 2 · DEEWAREIN %.1f m UTHI" % float(spec.get("wall_h", 3.0)))), (T["furn"], "STEP 3 · FURNITURE + ANDAR CHALO")]
def frame(fi):
    src = min(fi, NF); t = fi / FPS
    z = 1.0 + (0.04 * (fi - NF) / max(1, NOUT)) if fi > NF else 1.0
    fr = base(src, z); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); chips(d)
    s = spec["name"]; tc(d, W / 2, 292, s, fit(d, s, ANTON, 80, 940), WHITE + (255,))
    if t < END_SRC:
        cur = [s for s in STEPS if t >= s[0]]
        if cur:
            ts, st = cur[-1]; a = ease((t - ts) / 0.35); f = F(IK, 34); w = d.textlength(st, font=f)
            d.rounded_rectangle([W / 2 - w / 2 - 22, 400, W / 2 + w / 2 + 22, 456], 28, fill=(10, 12, 18, int(215 * a))); d.text((W / 2 - w / 2, 408), st, font=f, fill=GOLD + (int(255 * a),))
    # room labels while the plan is flat / walls rising
    anc = A["anchors"].get(str(src), {})
    nr = len([r for r in spec["rooms"] if r.get("label")])
    for j, r in enumerate([r for r in spec["rooms"] if r.get("label")]):
        tl = T["draw0"] + 2.2 + 0.25 * j; a = ease((t - tl) / 0.3) * (1 - ease((t - T["ext0"] - float(spec.get("label_hold", 1.6))) / 0.5))
        if a <= 0 or r["name"] not in anc: continue
        x, y = anc[r["name"]][0] * W, anc[r["name"]][1] * H
        fn, fs = F(IK, 30 if len(r["name"]) < 9 else 26), F(IB, 26)
        w = max(d.textlength(r["name"], font=fn), d.textlength(r["label"], font=fs)) + 24
        d.rounded_rectangle([x - w / 2, y - 36, x + w / 2, y + 36], 10, fill=(10, 12, 18, int(205 * a)))
        tc(d, x, y - 32, r["name"], fn, WHITE + (int(255 * a),)); tc(d, x, y + 2, r["label"], fs, GOLD + (int(255 * a),))
    for k, fc in enumerate(facts):                         # fact cards during the fly-through
        tl = t - fc["t"]
        if not (0 <= tl < FD): continue
        a = ease(tl / 0.3) * (1 - ease((tl - FD + 0.3) / 0.3)); y0 = 1110 + 50 * (1 - back(tl / 0.4))
        fb = fit(d, fc["big"], ANTON, 92, 900); fl = F(IB, 42); lines = wrap(d, fc["line"], fl, 900); hh = 130 + len(lines) * 54 + 56
        d.rounded_rectangle([60, y0, W - 60, y0 + hh], 28, fill=(10, 12, 18, int(222 * a)), outline=GOLD + (int(150 * a),), width=3)
        d.text((92, y0 + 22), f"{k + 1}/{len(facts)}", font=F(IK, 30), fill=GOLD + (int(255 * a),))
        tc(d, W / 2, y0 + 16, fc["big"], fb, GOLD + (int(255 * a),))
        for j, ln in enumerate(lines): tc(d, W / 2, y0 + 130 + j * 54, ln, fl, WHITE + (int(255 * a),))
        tc(d, W / 2, y0 + 130 + len(lines) * 54 + 10, "Source: " + fc["src"], F(IS, 25), (170, 180, 195, int(230 * a)))
    if t >= END_SRC:
        a = ease((t - END_SRC) / 0.4); y0 = 1080
        d.rounded_rectangle([60, y0, W - 60, y0 + 430], 28, fill=(10, 12, 18, int(228 * a)))
        tc(d, W / 2, y0 + 30, spec.get("end1", "SAVE karo:"), F(ANTON, 70), WHITE + (int(255 * a),))
        e2 = spec.get("end2", "apna ghar plan karte waqt kaam aayega"); tc(d, W / 2, y0 + 118, e2, fit(d, e2, ANTON, 64, 920), GOLD + (int(255 * a),))
        tc(d, W / 2, y0 + 236, spec["next"], fit(d, spec["next"], IB, 42, 920), WHITE + (int(240 * a),))
        tc(d, W / 2, y0 + 316, "Follow @the.arch_studio_", F(IK, 44), GOLD + (int(255 * a),))
    tc(d, W / 2, 1535, spec.get("credit", "3D illustration: The Arch Studio · sizes centre-line"), F(IS, 24), (225, 230, 238, 170))
    fr.alpha_composite(lay); return fr.convert("RGB")

NC = int((COLD + REW) * FPS)
def outframe(k):
    if k < NC: return cold(k)
    return frame(F0 + (k - NC))
pv = os.environ.get("P3D_PREVIEW")
if pv:
    for tt in pv.split(","): outframe(int(float(tt) * FPS)).save(f"{out}.{tt}.jpg", quality=88)
    sys.exit(0)
tmpv = out + ".v.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmpv], stdin=subprocess.PIPE)
for k in range(NOUT): p.stdin.write(outframe(k).tobytes())
p.stdin.close(); p.wait()
DUR = NOUT / FPS
mx = fx.Mix(DUR, seed=spec["ep"] + 60)
mx.groove(bpm=100, key=(spec["ep"] + 1) % 3, start=0.0, energy=0.75)
mx.add(mx.S, 0.0, mx.impact(0.9), 0.8); mx.add(mx.S, COLD - 0.1, mx.whoosh(0.6), 0.9); mx.add(mx.S, COLD, mx.riser(REW), 0.5)
nw = len(spec["walls"]) + len(spec.get("parapets", []))
for i in range(nw):                                       # pen ticks while the plan draws
    td = T["draw0"] + (T["draw1"] - T["draw0"] - 0.45) * i / max(1, nw - 1); mx.add(mx.S, td + SHIFT, mx.tick(), 0.35)
mx.add(mx.S, T["ext0"] + SHIFT - 1.0, mx.riser(1.0), 0.6); mx.add(mx.S, T["ext0"] + SHIFT, mx.impact(0.8), 0.7)
for k in range(len(spec.get("furniture", []))): mx.add(mx.S, T["furn"] + 0.06 * k + SHIFT, mx.pop(), 0.35)
for fc in facts: mx.add(mx.S, fc["t"] + SHIFT - 0.25, mx.whoosh(0.45), 0.7); mx.add(mx.S, fc["t"] + SHIFT + 0.05, mx.pop(), 0.6)
mx.add(mx.S, END_SRC + SHIFT, mx.ding(), 0.55)
wav = out + ".wav"; mx.write(wav, music_gain=0.7)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpv, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
os.remove(tmpv); os.remove(wav)
cold(int(0.6 * FPS)).save(out.replace(".mp4", "_cover.jpg"), quality=90)
print("OK", out, round(DUR, 1))
