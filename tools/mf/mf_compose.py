"""Myth vs Fact (mf): 3 myths, each busted with a self-drawing blueprint diagram + a sourced fact. Music + SFX, no voice.
Usage: python3 tools/mf/mf_compose.py tools/mf/specs/mfNN.json v/mfNN.mp4      (MF_STILLS=0,3,6.5 writes stills only)
Spec: ep, hook [line1, line2], title, myths [{myth, fact, src, myth_d, fact_d}], end [2 lines], next, ask, sources
  myth_d / fact_d: list of engine primitives in a 900x600 box (see pipeline/q3/engine.py) or {"diag": name, "dp": {...}}.
Timeline: hook 0-HOOK s (frame 1 = full hook), each myth BLOCK s (myth 0-2.8, GALAT stamp 2.8, fact from 3.2, source 4.2), end card."""
import sys, os, json, subprocess, math
import numpy as np
from PIL import Image, ImageDraw
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(R, "pipeline", "q3")); sys.path.insert(0, os.path.join(R, "pipeline", "fx"))
import engine as E
import fx
W, H, FPS = 1080, 1920, 30
F, ease, back, tc, wrap = E.F, E.ease, E.back, E.tc, E.wrap
GOLD, WHITE, INK, GREEN, RED = E.GOLD, E.WHITE, E.INK, E.GREEN, E.RED
ANTON, IK, IB = E.ANTON, E.IK, E.IB
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
HOOK, BLOCK, ENDL = float(spec.get("hook_t", 2.4)), float(spec.get("block", 7.2)), float(spec.get("end_t", 3.6))
MY = spec["myths"]; N = len(MY); DUR = HOOK + N * BLOCK + ENDL
SER = spec.get("series", "MYTH vs FACT")  # Drawing Basics silent eps reuse this engine (series/lab_myth/lab_fact/stamp keys)
LAB_M, LAB_F, STAMP = spec.get("lab_myth", "MYTH"), spec.get("lab_fact", "FACT"), spec.get("stamp", "GALAT!")

def prims(x):
    if isinstance(x, dict): return E.DIAG[x["diag"]](x.get("dp", {}))
    return E._fit([tuple(tuple(q) if isinstance(q, list) and q and not isinstance(q[0], list) else ([tuple(z) for z in q] if isinstance(q, list) else q) for q in p) for p in x])
PR = [(prims(m["myth_d"]), prims(m["fact_d"])) for m in MY]
BG = E.make_bg(spec.get("hue", (60, 30, 40)))

def chip(d, x, y, s, f, bg, fg, pad=18):
    w = d.textlength(s, font=f); d.rounded_rectangle([x, y, x + w + 2 * pad, y + f.size + 22], 12, fill=bg); d.text((x + pad, y + 9), s, font=f, fill=fg); return x + w + 2 * pad
def header(d, sub=None):
    x = chip(d, 60, 200, SER, F(IK, 30), GOLD + (255,), INK)
    if sub: chip(d, x + 14, 200, sub, F(IB, 28), (255, 255, 255, 40), WHITE + (255,))

def hook_frame(fr, t):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); header(d, f"EP {spec['ep']:02d}")
    f1 = F(ANTON, 118); y = 470
    for k, ln in enumerate(spec["hook"]):
        col = (RED if k == len(spec["hook"]) - 1 else WHITE)
        for j, s in enumerate(wrap(d, ln.upper(), f1, 960)):
            sc = 1.0 if t < 0.05 else 1.0  # frame 1 fully readable (GROWTH.md 2): no fade on the hook
            tc(d, W / 2, y, s, f1, col + (255,)); y += 132
        y += 30
    # three myth chips preview
    for i, m in enumerate(MY):
        a = 1.0; yy = y + 40 + i * 96; s = f"{i + 1}. {m['short']}"; fb = F(IB, 40); w = d.textlength(s, font=fb)
        d.rounded_rectangle([W / 2 - w / 2 - 28, yy, W / 2 + w / 2 + 28, yy + 74], 18, fill=(10, 12, 18, 200), outline=(255, 95, 95, 160), width=3)
        d.text((W / 2 - w / 2, yy + 13), s, font=fb, fill=WHITE + (int(255 * a),))
    if t > HOOK - 0.35:  # wipe out
        u = ease((t - (HOOK - 0.35)) / 0.35); d.rectangle([0, 0, W * u, H], fill=(8, 10, 16, 255))
    fr.alpha_composite(lay)

def myth_frame(fr, i, u):
    m = MY[i]; lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); header(d, f"{i + 1}/{N}")
    # progress dots
    for k in range(N): d.ellipse([W - 60 - (N - k) * 34, 214, W - 60 - (N - k) * 34 + 20, 234], fill=(GOLD if k <= i else (90, 95, 110)) + (255,))
    # MYTH label + statement
    a = ease(u / 0.25); fm = F(ANTON, 84)
    chip(d, 60, 300, LAB_M, F(IK, 34), (RED + (int(255 * a),)), WHITE + (int(255 * a),))
    ls = wrap(d, m["myth"], fm, 940); y0 = 380
    strike = ease((u - 2.8) / 0.25)
    dimm = 1 - 0.45 * strike
    for j, s in enumerate(ls):
        tc(d, W / 2, y0 + j * 96 + (1 - a) * 30, s, fm, tuple(int(c * dimm) for c in WHITE) + (int(255 * a),))
        if strike > 0:
            w = d.textlength(s, font=fm); yy = y0 + j * 96 + 58
            d.line([(W / 2 - w / 2 - 10, yy), (W / 2 - w / 2 - 10 + (w + 20) * strike, yy)], fill=RED + (255,), width=9)
    # diagram: myth version then fact version
    oy = 400 + len(ls) * 96 + 60
    if u < 3.0:
        E.draw_diagram(fr, PR[i][0], ease((u - 0.25) / 2.0), ox=90, oy=oy, a=1.0 if u < 2.8 else 1 - ease((u - 2.8) / 0.2))
    else:
        E.draw_diagram(fr, PR[i][1], ease((u - 3.1) / 1.6), ox=90, oy=oy)
    # GALAT stamp
    if 2.8 <= u < 3.6:
        s = back((u - 2.8) / 0.22); al = 1 - ease((u - 3.3) / 0.3); fs = F(ANTON, int(150 * (0.6 + 0.4 * s)))
        stl = Image.new("RGBA", (700, 260), (0, 0, 0, 0)); dl = ImageDraw.Draw(stl)
        dl.rounded_rectangle([20, 20, 680, 240], 24, outline=RED + (int(255 * al),), width=12)
        tc(dl, 350, 130 - fs.size * 0.62, STAMP, fs, RED + (int(255 * al),))
        stl = stl.rotate(-8, expand=True, resample=Image.BICUBIC); fr.alpha_composite(stl, (int(W / 2 - stl.width / 2), int(oy + 120)))
    # FACT block
    if u >= 3.2:
        b = ease((u - 3.2) / 0.3); ff = F(IK, 54)
        fl = wrap(d, m["fact"], ff, 900); fy = 1290 - max(0, len(fl) - 2) * 30
        hh = len(fl) * 66 + 96
        d.rounded_rectangle([50, fy - 20 + (1 - b) * 40, W - 50, fy + hh + (1 - b) * 40], 26, fill=(8, 30, 20, int(235 * b)), outline=GREEN + (int(255 * b),), width=4)
        chip(d, 80, fy - 6 + (1 - b) * 40, LAB_F, F(IK, 32), GREEN + (int(255 * b),), INK + (int(255 * b),))
        for j, s in enumerate(fl): tc(d, W / 2, fy + 66 + j * 66 + (1 - b) * 40, s, ff, WHITE + (int(255 * b),))
        if u >= 4.2:
            c = ease((u - 4.2) / 0.3); fsrc = F(IB, 32); s = "Source: " + m["src"]; w = d.textlength(s, font=fsrc)
            yy = fy + hh + 24
            d.rounded_rectangle([W / 2 - w / 2 - 22, yy, W / 2 + w / 2 + 22, yy + 58], 16, fill=(255, 255, 255, int(40 * c)))
            d.text((W / 2 - w / 2, yy + 10), s, font=fsrc, fill=GOLD + (int(255 * c),))
    if u > BLOCK - 0.3 and i < N - 1:
        v = ease((u - (BLOCK - 0.3)) / 0.3); d.rectangle([W * (1 - v), 0, W, H], fill=(8, 10, 16, 255))
    fr.alpha_composite(lay)

def end_frame(fr, u):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); header(d)
    a = ease(u / 0.4); fe = F(ANTON, 96)
    for k, ln in enumerate(spec["end"]): tc(d, W / 2, 520 + k * 120 + (1 - a) * 30, ln.upper(), fe, (GOLD if k else WHITE) + (int(255 * a),))
    b = ease((u - 0.5) / 0.4); fa = F(IB, 46)
    for k, ln in enumerate(wrap(d, spec["ask"], fa, 900)): tc(d, W / 2, 860 + k * 60, ln, fa, WHITE + (int(255 * b),))
    c = ease((u - 1.0) / 0.4); fn = F(IK, 44); s = spec["next"]; w = d.textlength(s, font=fn)
    d.rounded_rectangle([W / 2 - w / 2 - 30, 1120, W / 2 + w / 2 + 30, 1200], 22, fill=GOLD + (int(255 * c),)); tc(d, W / 2, 1134, s, fn, INK + (int(255 * c),))
    tc(d, W / 2, 1240, "@the.arch_studio_", F(IB, 40), WHITE + (int(230 * c),))
    fr.alpha_composite(lay)

def frame(T):
    fr = E.bg_frame(BG, T)
    if T < HOOK: hook_frame(fr, T)
    elif T < HOOK + N * BLOCK:
        i = int((T - HOOK) // BLOCK); myth_frame(fr, i, T - HOOK - i * BLOCK)
    else: end_frame(fr, T - HOOK - N * BLOCK)
    return fr.convert("RGB")

if os.environ.get("MF_STILLS"):
    for s in os.environ["MF_STILLS"].split(","):
        frame(float(s)).save(f"{out}_st_{float(s):05.2f}.jpg", quality=88)
    sys.exit()
tmpv = out + ".v.mp4"; nfr = round(DUR * FPS)
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmpv], stdin=subprocess.PIPE)
for k in range(nfr): p.stdin.write(frame(k / FPS).tobytes())
p.stdin.close(); assert p.wait() == 0
mx = fx.Mix(DUR, seed=spec["ep"] + 50)
mx.groove(bpm=100, key=spec["ep"] % 3, start=0.0, energy=0.8)
mx.add(mx.S, 0.0, mx.impact(0.9), 0.8); mx.add(mx.S, HOOK - 0.45, mx.whoosh(0.5), 0.9)
for i in range(N):
    t0 = HOOK + i * BLOCK
    mx.add(mx.S, t0 + 0.05, mx.pop(), 0.7); mx.add(mx.S, t0 + 1.7, mx.riser(1.1), 0.45)
    mx.add(mx.S, t0 + 2.8, mx.buzz(), 1.0); mx.add(mx.S, t0 + 2.8, mx.impact(0.8), 0.7)
    mx.add(mx.S, t0 + 3.2, mx.ding(), 0.55); mx.add(mx.S, t0 + 4.2, mx.pop(1200, 500), 0.5)
    if i < N - 1: mx.add(mx.S, t0 + BLOCK - 0.4, mx.whoosh(0.45), 0.9)
mx.add(mx.S, HOOK + N * BLOCK, mx.impact(0.8), 0.7); mx.add(mx.S, HOOK + N * BLOCK + 1.0, mx.ding(), 0.5)
wav = out + ".wav"; mx.write(wav, music_gain=0.7)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpv, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
os.remove(tmpv); os.remove(wav)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0", "-i", out, "-frames:v", "1", "-q:v", "2", out.replace(".mp4", "_cover.jpg")], check=True)
print("OK", out, round(DUR, 1))
