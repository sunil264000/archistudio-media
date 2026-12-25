"""Detail Decoded: compose stage. Frames + anchors from dd_blender.py -> labelled reel with music and SFX.
Usage: python3 tools/dd/dd_compose.py <spec.json> <framedir> <out.mp4>"""
import sys, os, json, subprocess, math
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, F, ANTON, IK, IB, IS, GOLD, WHITE, INK, ease, back, eio

spec = json.load(open(sys.argv[1])); fd = sys.argv[2]; out = sys.argv[3]
A = json.load(open(f"{fd}/anchors.json")); FPS = A["fps"]; NF = A["nf"]; T0, STEP, DROP = A["t0"], A["step"], A["drop"]
layers = spec["layers"]; n = len(layers)
# hold the finished model + end card so every reel is >= min_dur (QUALITY: 15-25 s); slow push-in keeps it moving
NF_SRC = NF; NF = max(NF, int(float(spec.get("min_dur", 16.5)) * FPS)); DUR = NF / FPS
labeled = [(i, l) for i, l in enumerate(layers) if l.get("label")]
order = sorted(labeled, key=lambda x: -x[1]["z"][1])                      # top layer first in the column
slot = {l["name"]: k for k, (i, l) in enumerate(order)}
COLX0, COLX1 = 600, 1020; Y0, Y1 = 440, float(spec.get("col_y1", 1215))  # v2.1: column ends above the end card (y 1230) so no label is covered
def sy(k): return Y0 + (Y1 - Y0) * (k + 0.5) / len(order)
land = {l["name"]: T0 + i * STEP + DROP for i, l in enumerate(layers)}
END_T = T0 + n * STEP + 0.3
SER = "DETAIL DECODED"

# ---- studio engine (2026-12-25): RGBA frames over a designed navy backdrop with a soft spotlight and a faint drawing grid
BORD = A.get("borders") or {}
def backdrop():
    b = BORD.get(str(NF_SRC)) or [0.05, 0.6, 0.3, 0.8]
    cx, cy = W * (b[0] + b[1] - 0.06) / 2, H * (1 - (b[2] + b[3]) / 2)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.clip(1 - np.sqrt(((xx - cx) / (W * 0.80)) ** 2 + ((yy - cy) / (H * 0.40)) ** 2), 0, 1) ** 1.35
    a = np.stack([13 + 30 * g, 18 + 45 * g, 31 + 68 * g], -1)
    line = ((xx.astype(int) % 90 == 0) | (yy.astype(int) % 90 == 0)).astype(np.float32)
    a += (line * (3 + 9 * g))[..., None]                                        # grid: just visible inside the spotlight
    a += np.random.default_rng(5).normal(0, 0.8, (H, W, 1))                     # fine grain so the gradient does not band
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
_bd = [None]
def feather(b, n=46):
    """alpha ramp at the edges of the rendered region, so the soft floor shadow never ends in a hard line"""
    m = np.ones((H, W), np.float32); x0, x1, y0, y1 = b[0] * W, b[1] * W, (1 - b[3]) * H, (1 - b[2]) * H
    xx = np.arange(W, dtype=np.float32); yy = np.arange(H, dtype=np.float32)
    if b[0] > 0.001: m *= np.clip((xx - x0 - 3) / n, 0, 1)[None, :]
    if b[1] < 0.999: m *= np.clip((x1 - 3 - xx) / n, 0, 1)[None, :]
    if b[2] > 0.001: m *= np.clip((y1 - 3 - yy) / n, 0, 1)[:, None]
    return Image.fromarray((m * 255).astype(np.uint8))
def load(src):
    im = Image.open(f"{fd}/f_{src:04d}.png")
    if im.mode != "RGBA":
        im = im.convert("RGB"); return im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS)
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    b = BORD.get(str(src))
    if b: im.putalpha(ImageChops.multiply(im.getchannel("A"), feather(b)))
    if _bd[0] is None: _bd[0] = backdrop()
    o = _bd[0].copy(); o.alpha_composite(im); return o.convert("RGB")

def tc(d, x, y, s, f, col): w = d.textlength(s, font=f); d.text((x - w / 2, y), s, font=f, fill=col)
def wrap(d, s, f, mw):
    out, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) > mw and cur: out.append(cur); cur = wd
        else: cur = t
    return out + [cur]

def balance(d, s, f, mw):
    """wrap, but split a two-line text near its middle (no single word left alone on line 2)"""
    ls = wrap(d, s, f, mw)
    if len(ls) != 2: return ls
    ws = s.split(); best = min(range(1, len(ws)), key=lambda k: max(d.textlength(" ".join(ws[:k]), font=f), d.textlength(" ".join(ws[k:]), font=f)))
    return [" ".join(ws[:best]), " ".join(ws[best:])]

# ---- reading time (2026-12-25): spec "slow" < 1 plays the orbit slower between two drops, so a viewer can read the label + "why" line.
F0 = max(1, int(T0 * FPS))                      # first source frame that is used (the old empty intro is skipped)
SLOW = float(spec.get("slow", 1.0)); SRCPOS = []; _p = float(F0)
while _p <= NF + 1e-6:
    SRCPOS.append(_p); _t = _p / FPS
    _p += 1.0 if (_t > END_T or any(v - DROP - 0.05 <= _t <= v + 0.08 for v in land.values())) else SLOW
def o2(ts):
    """source time -> output time (seconds after the cold open)"""
    for k, q in enumerate(SRCPOS):
        if q >= ts * FPS - 1e-6: return k / FPS
    return len(SRCPOS) / FPS
landO = {k: o2(v) for k, v in land.items()}; ENDO = o2(END_T)
WHY = [(landO[l["name"]] + 0.12, l["why"]) for l in layers if l.get("why")]
_lc = {}
def pick(pos):
    """frame at a fractional source position (blend of the two neighbours)"""
    a = int(math.floor(pos)); u = pos - a
    for q in list(_lc):
        if q < a - 1: _lc.pop(q)
    def g(i):
        i = min(max(i, F0), NF_SRC)
        if i not in _lc: _lc[i] = load(i)
        return _lc[i]
    return g(a) if u < 0.02 or a >= NF_SRC else Image.blend(g(a), g(a + 1), u)
def anchors_at(pos):
    a = int(math.floor(pos)); u = pos - a; r0 = A["anchors"].get(str(min(a, NF_SRC)), {}); r1 = A["anchors"].get(str(min(a + 1, NF_SRC)), r0)
    return {k: [v[0] + (r1.get(k, v)[0] - v[0]) * u, v[1] + (r1.get(k, v)[1] - v[1]) * u] for k, v in r0.items()}

def frame(k_):
    fi = SRCPOS[k_]; to = k_ / FPS; t = to + T0       # t only drives the title; every label uses output time
    fr = pick(min(fi, NF_SRC)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # top gradient + header chip
    g = Image.new("L", (1, 520)); g.putdata([int(200 * (1 - y / 520) ** 1.6) for y in range(520)])
    fr.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, 520), 0)] * 3 + [g.resize((W, 520))]), (0, 0))
    f = F(IK, 30); s = SER; w = d.textlength(s, font=f)
    d.rounded_rectangle([60, 210, 60 + w + 36, 262], 12, fill=GOLD + (255,)); d.text((78, 217), s, font=f, fill=INK)
    s2 = f"EP {spec['ep']:02d}"; w2 = d.textlength(s2, font=F(IB, 28))
    d.rounded_rectangle([60 + w + 48, 210, 60 + w + 48 + w2 + 30, 262], 12, outline=(255, 255, 255, 200), width=2); d.text((60 + w + 63, 220), s2, font=F(IB, 28), fill=WHITE)
    # title: big during hook, then smaller and fixed
    L1, L2 = spec["title"]
    big = 1 - ease((t - T0 + 0.2) / 0.5)
    s1 = 120 * big + 64 * (1 - big)
    a1 = min(1, back(t / 0.35)); a2 = min(1, back((t - 0.25) / 0.35))
    y = 300 + 200 * big
    tc(d, W / 2, y, L1, F(ANTON, s1), WHITE + (int(255 * max(0, min(1, a1))),))
    tc(d, W / 2, y + s1 * 1.08, L2, F(ANTON, s1 * (0.8 if len(L2) > 12 else 1)), GOLD + (int(255 * max(0, min(1, a2))),))
    if t < T0 + 0.3:
        a = ease((t - 0.5) / 0.3) * (1 - ease((t - T0) / 0.3)); fh = F(IB, 44)
        for k, ln in enumerate(wrap(d, spec["hook"], fh, 900)): tc(d, W / 2, 1180 + k * 58, ln, fh, WHITE + (int(255 * a),))
    # labels column
    anc = anchors_at(min(fi, NF_SRC))
    endfade = 1 - 0.55 * ease((to - ENDO) / 0.4)
    # pass 1 (2026-12-10): leader lines + dots first, so later lines never cross an earlier label's text
    for i, l in labeled:
        tl = landO[l["name"]]
        if to < tl or l["name"] not in anc: continue
        a = ease((to - tl) / 0.3) * endfade; yy = sy(slot[l["name"]]); key = l.get("key")
        x0 = COLX0 + (1 - ease((to - tl) / 0.35)) * 60; ax, ay = anc[l["name"]]; ax *= W; ay *= H
        d.line([(x0, yy), (ax, ay)], fill=(GOLD if key else (230, 235, 245)) + (int(220 * a),), width=3)
        d.ellipse([ax - 9, ay - 9, ax + 9, ay + 9], fill=(GOLD if key else WHITE) + (int(255 * a),), outline=(10, 12, 18, int(255 * a)), width=2)
    for i, l in labeled:
        tl = landO[l["name"]]
        if to < tl: continue
        a = ease((to - tl) / 0.3) * endfade; k = slot[l["name"]]; yy = sy(k)
        key = l.get("key"); fl = F(IB, 34 if not key else 36)
        lines = wrap(d, l["label"], fl, COLX1 - COLX0 - 40); hh = len(lines) * 42 + 22
        x0 = COLX0 + (1 - ease((to - tl) / 0.35)) * 60
        bg = (GOLD + (int(240 * a),)) if key else ((12, 14, 20, int(245 * a)))
        d.rounded_rectangle([x0, yy - hh / 2, COLX1, yy + hh / 2], 14, fill=bg, outline=(255, 255, 255, int(70 * a)), width=2)
        for j, ln in enumerate(lines): d.text((x0 + 20, yy - hh / 2 + 11 + j * 42), ln, font=fl, fill=(INK if key else WHITE) + (int(255 * a),))
    # "why" line for the layer that just landed (same place as the end card)
    if to <= ENDO + 0.25:
        cur = [w for w in WHY if to >= w[0]]
        if cur:
            t1, tx = cur[-1]; a = ease((to - t1) / 0.25) * (1 - ease((to - ENDO + 0.05) / 0.25)); fw = F(IB, 44); ls = balance(d, tx, fw, W - 220); hh = len(ls) * 56 + 40; y0 = 1270
            d.rounded_rectangle([70, y0, W - 70, y0 + hh], 24, fill=(10, 14, 24, int(205 * a)), outline=(255, 194, 61, int(120 * a)), width=2)
            for j, ln in enumerate(ls): tc(d, W / 2, y0 + 18 + j * 56, ln, fw, WHITE + (int(255 * a),))
    # end card
    if to > ENDO:
        a = ease((to - ENDO) / 0.4); fs = 76
        while fs > 52 and max(d.textlength(ln, font=F(ANTON, fs)) for ln in spec["end"]) > W - 180: fs -= 2  # quality 2026-12-11: end lines stay inside the card
        fe = F(ANTON, fs)
        d.rounded_rectangle([60, 1230, W - 60, 1560], 26, fill=(10, 12, 18, int(225 * a)))
        for k, ln in enumerate(spec["end"]): tc(d, W / 2, 1255 + k * 88, ln, fe, (GOLD if k else WHITE) + (int(255 * a),))
        tc(d, W / 2, 1450, spec["next"] + "  ·  @the.arch_studio_", F(IB, 34), WHITE + (int(230 * a),))
    fr.alpha_composite(lay)
    if fi > NF_SRC:  # gentle push-in during the extra hold
        z = 1 + 0.035 * (fi - NF_SRC) / max(1, NF - NF_SRC); cw, ch = int(W / z), int(H / z)
        fr = fr.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.LANCZOS)
    return fr.convert("RGB")

# ---- v2 cold open (2026-12-09): show the FINISHED detail + the hook question in frame 1, then rewind and build it.
COLD, REW = float(spec.get("cold", 1.4)), 0.5
def coldframe(k):
    nc = int(COLD * FPS); t = k / FPS
    if k < nc: src = NF_SRC
    else:                                          # fast rewind from finished model to the empty start
        u = (k - nc) / max(1, int(REW * FPS)); src = max(F0, int(NF_SRC - (NF_SRC - F0) * u))
    im = load(src)
    if k < nc:                                     # slow push-in on the finished model
        z = 1.0 + 0.05 * (k / nc); cw, ch = int(W / z), int(H / z)
        im = im.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.LANCZOS)
    fr = im.convert("RGBA"); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    g = Image.new("L", (1, 760)); g.putdata([int(225 * (1 - y / 760) ** 1.3) for y in range(760)])
    fr.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, 760), 0)] * 3 + [g.resize((W, 760))]), (0, 0))
    f = F(IK, 30); w = d.textlength(SER, font=f)
    d.rounded_rectangle([60, 210, 60 + w + 36, 262], 12, fill=GOLD + (255,)); d.text((78, 217), SER, font=f, fill=INK)
    fh = F(ANTON, 96); ls = wrap(d, spec["hook"].upper(), fh, 960)
    a = 1.0 if k < nc else 1 - ease((k - nc) / (REW * FPS * 0.6))
    for j, ln in enumerate(ls):
        tc(d, W / 2, 300 + j * 104, ln, fh, (GOLD if j == len(ls) - 1 else WHITE) + (int(255 * a),))
    if k < nc:
        s2 = "Dekho layer by layer kaise banta hai"; f2 = F(IB, 36); w2 = d.textlength(s2, font=f2); e2 = ease((t - 0.5) / 0.25)
        d.rounded_rectangle([W / 2 - w2 / 2 - 24, 1450, W / 2 + w2 / 2 + 24, 1510], 30, fill=(10, 12, 18, int(220 * e2)))
        d.text((W / 2 - w2 / 2, 1460), s2, font=f2, fill=WHITE + (int(255 * e2),))
    fr.alpha_composite(lay)
    return fr.convert("RGB")
NCOLD = int((COLD + REW) * FPS); SHIFT = NCOLD / FPS             # new_time = output time after the cold open + SHIFT

tmpv = out + ".v.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmpv], stdin=subprocess.PIPE)
for k in range(NCOLD): p.stdin.write(coldframe(k).tobytes())
for k in range(len(SRCPOS)): p.stdin.write(frame(k).tobytes())
p.stdin.close(); p.wait()
# audio
DUR2 = (NCOLD + len(SRCPOS)) / FPS
mx = fx.Mix(DUR2, seed=spec["ep"])
mx.groove(bpm=96, key=spec["ep"] % 3, start=0.0, energy=0.8)
mx.add(mx.S, 0.0, mx.impact(0.9), 0.8); mx.add(mx.S, COLD - 0.1, mx.whoosh(0.6), 0.9); mx.add(mx.S, COLD, mx.riser(REW), 0.5)
for i, l in enumerate(layers):
    tl = landO[l["name"]] + SHIFT
    if l.get("key"): mx.add(mx.S, tl - 1.2, mx.riser(1.1), 0.6)
    mx.add(mx.S, tl - 0.05, mx.impact(0.55 if not l.get("key") else 0.85), 0.7)
    if l.get("label"): mx.add(mx.S, tl + 0.05, mx.pop(), 0.6)
mx.add(mx.S, ENDO + SHIFT, mx.ding(), 0.5)
wav = out + ".wav"; mx.write(wav, music_gain=0.7)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpv, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
os.remove(tmpv); os.remove(wav)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.6", "-i", out, "-frames:v", "1", "-q:v", "2", out.replace(".mp4", "_cover.jpg")], check=True)
print("OK", out, round(DUR2, 1))
