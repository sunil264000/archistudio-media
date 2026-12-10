"""ArchiStudio v3 overlay renderer.

A v3 reel = real photos (Ken Burns, graded) in the ElevenLabs sandbox
          + this overlay (transparent VP9 webm with the music/SFX bed)
          + the ElevenLabs voice, mixed in the sandbox.

Usage: python3 tools/v3/overlay.py <id>            -> v/<id>_ov.webm + v/<id>_edl.json
       python3 tools/v3/overlay.py <id> --stills 1 8 15   (preview frames, opaque on grey)
Episode spec: tools/v3/eps/<id>.json  (beats, plates, words)
"""
import sys, os, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{ROOT}/pipeline/fx")
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, IS, GOLD, WHITE, INK, clamp, ease, back

key = sys.argv[1]
EP = json.load(open(f"{ROOT}/tools/v3/eps/{key}.json"))
VDUR = EP["voice_dur"]; END = 3.4; DUR = VDUR + END
SERIES = EP["series"]; EPN = EP["ep"]
ACC = tuple(EP.get("accent", GOLD))

# ---------- caption chunks from word timings ----------
def chunks():
    out = []
    for ln in EP["lines"]:
        words = ln["roman"].split(); t0, t1 = ln["t0"], ln["t1"]
        L = [len(w) + 2 for w in words]; tot = sum(L); acc = 0; wt = []
        for w, l in zip(words, L):
            a = t0 + (t1 - t0) * acc / tot; acc += l; b = t0 + (t1 - t0) * acc / tot; wt.append((w, a, b))
        i = 0
        while i < len(wt):
            n = 3 if len(wt) - i != 4 else 4
            grp = wt[i:i + n]; out.append(grp); i += n
    return out
CH = chunks()

# ---------- static layers ----------
def scrims():
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    top = np.clip(1 - yy / 640, 0, 1) ** 1.6 * 0.62
    mid = np.exp(-((yy - 1235) / 230) ** 2) * 0.38
    bot = np.clip((yy - 1420) / 500, 0, 1) ** 1.4 * 0.7
    a = np.clip(top + mid + bot, 0, 0.85)
    o = np.zeros((H, W, 4), np.uint8); o[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(o, "RGBA")
SCRIM = scrims()

def sat_layer():
    sat = Image.open(f"{ROOT}/pipeline/ep01/src/chd_z15.jpg").convert("RGB")
    rd = Image.open(f"{ROOT}/pipeline/ep01/src/chd_roads_z15.png").convert("RGBA")
    return sat, rd
def ll2px(lat, lon, z=15, ox=23364, oy=13434):
    n = 256 * 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x - ox * 256, y - oy * 256
SAT = None

# ---------- drawing helpers ----------
def text_c(d, s, y, f, fill, stroke=0, sc=None):
    w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc or (0, 0, 0))

def headline(fr, b, t):
    """Big kinetic headline for a beat: pop-in, float, quick exit."""
    a0, a1 = b["t0"], b["t1"]
    if not (a0 - 0.02 <= t <= a1): return
    p = (t - a0) / 0.28; out = clamp((a1 - t) / 0.16)
    if a0 <= 0.1: p = max(p, 1.0)   # hook beat: fully visible from frame 0 (GROWTH: hook in frame 1)
    s = back(clamp(p)); al = clamp(p * 2.5) * out
    txt = b["head"]
    if "count" in b:
        c0, c1 = b["count"]; k = ease((t - a0) / 0.9)
        txt = b["head"].replace("#", str(int(round(c0 + (c1 - c0) * k))))
    size = b.get("size", 168)
    f = F(ANTON, size)
    lay = fx.layer(); d = ImageDraw.Draw(lay)
    lines = txt.split("|")
    y = b.get("y", 360)
    for i, ln in enumerate(lines):
        col = ACC if i == len(lines) - 1 else ((22, 26, 36) if b.get("ink") else WHITE)   # ink: dark first line on paper plates
        w = d.textlength(ln, font=f)
        d.text(((W - w) / 2 + 6, y + 8), ln, font=f, fill=(0, 0, 0, 150))
        d.text(((W - w) / 2, y), ln, font=f, fill=col)
        y += int(size * 1.02)
    if b.get("sub"):
        fs = F(IB, 44); w = d.textlength(b["sub"], font=fs) + 48
        x0 = (W - w) / 2; y0 = y + int(size * 0.24) + 6
        d.rounded_rectangle([x0, y0, x0 + w, y0 + 70], 16, fill=(8, 10, 16, 225))
        d.text((x0 + 24, y0 + 10), b["sub"], font=fs, fill=WHITE)
    # scale about headline centre
    cy = b.get("y", 360) + size * len(lines) / 2
    sc = 1.35 - 0.35 * s + 0.012 * math.sin((t - a0) * 2.2)
    if abs(sc - 1) > 0.002:
        nw, nh = int(W * sc), int(H * sc)
        big = lay.resize((nw, nh), Image.BICUBIC)
        lay = fx.layer(); lay.alpha_composite(big, (int(W / 2 - nw / 2), int(cy - cy * sc)))
    if al < 1:
        a = np.asarray(lay).copy(); a[..., 3] = (a[..., 3] * al).astype(np.uint8); lay = Image.fromarray(a, "RGBA")
    fr.alpha_composite(lay)

def captions(fr, t):
    for grp in CH:
        if grp[0][1] - 0.05 <= t < grp[-1][2] + 0.05:
            d = ImageDraw.Draw(fr); f = F(IK, 66)
            words = [w for w, _, _ in grp]
            total = sum(d.textlength(w, font=f) for w in words) + 22 * (len(words) - 1)
            x = (W - total) / 2; y = 1190
            pop = back(clamp((t - grp[0][1]) / 0.12)); dy = int((1 - pop) * 26)
            for w, a, b in grp:
                ww = d.textlength(w, font=f)
                on = a <= t < b + 0.02
                if on:
                    d.rounded_rectangle([x - 12, y + dy - 6, x + ww + 12, y + dy + 82], 14, fill=ACC + (255,))
                    d.text((x, y + dy), w, font=f, fill=INK)
                else:
                    d.text((x, y + dy), w, font=f, fill=WHITE, stroke_width=6, stroke_fill=(0, 0, 0))
                x += ww + 22
            return

def badge(fr, t):
    d = ImageDraw.Draw(fr); p = ease(t / 0.45); x = int(-420 + (70 + 420) * p)
    f = F(IB, 34); s = SERIES.upper(); w = d.textlength(s, font=f)
    d.rounded_rectangle([x, 120, x + w + 40, 176], 14, fill=ACC + (255,)); d.text((x + 20, 128), s, font=f, fill=INK)
    e = f"EP {EPN:02d}"; we = d.textlength(e, font=f)
    d.rounded_rectangle([x + w + 54, 120, x + w + 54 + we + 36, 176], 14, outline=WHITE, width=3); d.text((x + w + 72, 128), e, font=f, fill=WHITE)
    fx.progress_bar(d, t / DUR, ACC)

def credit(fr, t):
    for pl in EP["plates"]:
        if pl["t0"] <= t < pl["t1"] and pl.get("credit"):
            d = ImageDraw.Draw(fr); f = F(IS, 24)
            d.text((72, 1535), (pl["credit"] if pl["credit"].startswith("3D") else "Photo: " + pl["credit"]), font=f, fill=(255, 255, 255, 190), stroke_width=2, stroke_fill=(0, 0, 0, 160))

def cut_fx(fr, t):
    for pl in EP["plates"][1:]:
        dt = t - pl["t0"]
        if -0.04 <= dt < 0.22:
            a = clamp(1 - dt / 0.22) * 0.55
            lay = Image.new("RGBA", (W, H), (255, 236, 200, int(255 * a))); fr.alpha_composite(lay)
            # light-leak sweep
            g = np.zeros((H, W, 4), np.uint8); xx = np.arange(W)
            cx = W * (dt / 0.22) * 1.4 - 200
            band = np.clip(1 - np.abs(xx - cx) / 260, 0, 1) * 0.5 * clamp(1 - dt / 0.22)
            g[..., 0], g[..., 1], g[..., 2] = 255, 150, 60; g[..., 3] = (band * 255).astype(np.uint8)[None, :]
            fr.alpha_composite(Image.fromarray(g, "RGBA"))

def map_beat(fr, t, mb):
    global SAT
    if not (mb["t0"] <= t < mb["t1"]): return False
    if SAT is None: SAT = sat_layer()
    sat, rd = SAT
    u = (t - mb["t0"]) / (mb["t1"] - mb["t0"])
    cx, cy = ll2px(*mb["center"]); z = mb.get("z0", 1.0) + (mb.get("z1", 1.6) - mb.get("z0", 1.0)) * ease(u)
    cw, chh = W / z, H / z
    box = (int(cx - cw / 2), int(cy - chh / 2), int(cx + cw / 2), int(cy + chh / 2))
    base = sat.crop(box).resize((W, H), Image.BICUBIC)
    base = Image.eval(base, lambda v: int(v * 0.72)).convert("RGBA")
    r = rd.crop(box).resize((W, H), Image.BICUBIC); r = Image.merge("RGBA", (*Image.new("RGB", (W, H), ACC).split(), r.split()[3].point(lambda v: int(v * 0.8))))
    base.alpha_composite(r.filter(ImageFilter.GaussianBlur(6))); base.alpha_composite(r)
    d = ImageDraw.Draw(base)
    def P(lat, lon):
        x, y = ll2px(lat, lon); return (x - box[0]) * z, (y - box[1]) * z
    for z_ in mb.get("zones", []):
        x, y = P(*z_["at"]); R = z_["r"] * z * clamp(u * 3)
        ov = fx.layer(); od = ImageDraw.Draw(ov)
        od.ellipse([x - R, y - R, x + R, y + R], fill=(255, 70, 70, 70), outline=(255, 90, 90, 255), width=5)
        for k in range(-int(R), int(R), 26): od.line([x + k - R, y + R, x + k + R, y - R], fill=(255, 90, 90, 60), width=3)
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([x - R, y - R, x + R, y + R], fill=255)
        hat = fx.layer(); hat.paste(ov, (0, 0), m); base.alpha_composite(hat)
        fl = F(IK, 40); w = d.textlength(z_["label"], font=fl)
        ly = y - R - 90
        d.rounded_rectangle([x - w / 2 - 20, ly, x + w / 2 + 20, ly + 66], 14, fill=(255, 80, 80, 255))
        d.text((x - w / 2, ly + 8), z_["label"], font=fl, fill=WHITE)
    for p in mb.get("pins", []):
        x, y = P(*p["at"]); pulse = (t * 1.6) % 1
        d.ellipse([x - 16 - 40 * pulse, y - 16 - 40 * pulse, x + 16 + 40 * pulse, y + 16 + 40 * pulse], outline=ACC + (int(255 * (1 - pulse)),), width=4)
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=ACC + (255,), outline=INK, width=4)
        fl = F(IB, 36); lw = d.textlength(p["label"], font=fl); lx = x + 26 if x + 26 + lw < W - 160 else x - 26 - lw
        d.text((lx, y - 22), p["label"], font=fl, fill=WHITE, stroke_width=5, stroke_fill=(0, 0, 0))
    a = clamp((t - mb["t0"]) / 0.2) * clamp((mb["t1"] - t) / 0.2)
    if a < 1:
        arr = np.asarray(base).copy(); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8); base = Image.fromarray(arr, "RGBA")
    fr.alpha_composite(base)
    return True

def end_card(fr, t):
    if t < VDUR: return
    u = t - VDUR; a = clamp(u / 0.3)
    bg = Image.new("RGBA", (W, H), (9, 11, 20, int(235 * a)))
    g = np.zeros((H, W, 4), np.uint8); yy = np.mgrid[0:H, 0:W][0]
    g[..., :3] = ACC; g[..., 3] = (np.exp(-((yy - 700) / 420) ** 2) * 60 * a).astype(np.uint8)
    fr.alpha_composite(bg); fr.alpha_composite(Image.fromarray(g, "RGBA"))
    d = ImageDraw.Draw(fr); e = EP["end"]
    p1 = back(clamp(u / 0.35)); p2 = back(clamp((u - 0.25) / 0.35)); p3 = back(clamp((u - 0.5) / 0.35))
    fs = F(IB, 40); text_c(d, "AGLA EPISODE", 520 + (1 - p1) * 60, fs, ACC + (int(255 * clamp(u / 0.3)),))
    fb = F(ANTON, 150); text_c(d, e["next_head"], 590 + (1 - p1) * 80, fb, WHITE + (int(255 * clamp(u / 0.3)),))
    fm = F(IB, 52); text_c(d, e["next_sub"], 770 + (1 - p2) * 60, fm, ACC + (int(255 * clamp((u - 0.25) / 0.3)),))
    if u > 0.5:
        fF = F(IK, 50); s = "FOLLOW @the.arch_studio_"; w = d.textlength(s, font=fF) + 70
        x0 = (W - w) / 2; y0 = 930 + (1 - p3) * 50
        d.rounded_rectangle([x0, y0, x0 + w, y0 + 100], 50, fill=ACC + (255,)); d.text((x0 + 35, y0 + 20), s, font=fF, fill=INK)
    if u > 0.8:
        fq = F(IB, 44); q = e["ask"]; w = d.textlength(q, font=fq) + 60
        x0 = (W - w) / 2; y0 = 1110
        d.rounded_rectangle([x0, y0, x0 + w, y0 + 96], 24, fill=(255, 255, 255, 235)); d.polygon([(x0 + 60, y0 + 96), (x0 + 100, y0 + 96), (x0 + 58, y0 + 136)], fill=(255, 255, 255, 235))
        d.text((x0 + 30, y0 + 22), q, font=fq, fill=INK)

COVER_T = EP.get("cover_t", 2.2)
def frame(t, cover=False):
    fr = fx.layer()
    mb = EP.get("map")
    on_map = map_beat(fr, t, mb) if mb else False
    if t < VDUR:
        fr.alpha_composite(SCRIM)
        cut_fx(fr, t)
        for b in EP["beats"]: headline(fr, b, t)
        if not cover: captions(fr, t)
        if not on_map and not cover: credit(fr, t)
    end_card(fr, t)
    badge(fr, t if not cover else 1.0)
    return fr

def sound(path):
    m = fx.Mix(DUR, seed=EPN)
    m.groove(bpm=EP.get("bpm", 100), key=EPN, energy=1.0)
    m.add(m.S, 0.0, m.impact(), 0.9); m.add(m.S, 0.0, m.whoosh(0.5, False), 0.6)
    for pl in EP["plates"][1:]: m.add(m.S, pl["t0"] - 0.22, m.whoosh(0.4), 0.5)
    for b in EP["beats"]: m.add(m.S, b["t0"], m.impact(0.5), 0.45); m.add(m.S, b["t0"], m.pop(), 0.3)
    m.add(m.S, VDUR - 1.3, m.riser(1.2), 0.5); m.add(m.S, VDUR - 0.05, m.impact(), 0.8)
    m.write(path, duck=1.0, music_gain=0.62)

if __name__ == "__main__":
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1:]]
        for T in ts:
            bg = Image.new("RGBA", (W, H), (120, 110, 100, 255)); bg.alpha_composite(frame(T))
            bg.convert("RGB").resize((540, 960)).save(f"/tmp/v3_{key}_{T:05.2f}.jpg", quality=85)
        sys.exit()
    tmp = f"/tmp/v3_{key}"; os.makedirs(tmp, exist_ok=True)
    sound(f"{tmp}/bed.wav")
    out = f"{ROOT}/v/{key}_ov.webm"; n = round(DUR * FPS); ncov = 6
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", f"{tmp}/bed.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "3M",
                          "-deadline", "realtime", "-cpu-used", "8", "-row-mt", "1", "-auto-alt-ref", "0", "-c:a", "libopus", "-b:a", "160k", "-af", "apad=pad_dur=0.3", "-t", f"{DUR + ncov / FPS:.3f}", out + ".tmp.webm"],
                         stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
    cv = frame(COVER_T, cover=True).tobytes()
    for i in range(ncov): p.stdin.write(cv)
    p.stdin.close(); assert p.wait() == 0
    os.replace(out + ".tmp.webm", out)
    edl = {"dur": DUR, "cover_t": COVER_T, "ncov": ncov, "voice_dur": VDUR, "plates": EP["plates"], "map": EP.get("map")}
    json.dump(edl, open(f"{ROOT}/v/{key}_edl.json", "w"), indent=1)
    print("OVERLAY", out, os.path.getsize(out) // 1024, "KB", DUR)
