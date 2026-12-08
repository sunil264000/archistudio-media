"""v2 renderer for voiced reels: wraps story.py with energetic motion, kinetic text, grade, HUD and new sound."""
import math, os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/claude/fx"); sys.path.insert(0, "/home/claude/story")
_argv = sys.argv; sys.argv = ["x", "lib"]
import story as ST
sys.argv = _argv
import fx
from fx import W, H, FPS, GOLD, WHITE, INK, CYAN, F, IK, IB, IS, ANTON, MONO, ease, eio, back, layer, slam, kinetic_sub
R, E, S = ST.R, ST.E, ST.S

HOOKS = {"cd01": "CHANDIGARH KYUN BANA?", "cd02": "PEHLA PLAN KISKA?", "cd03": "SHEHER = SHAREER?", "cd04": "1 SECTOR = 1 SHEHER", "cd05": "SECTOR 13 GAYAB?",
         "cd06": "SADKON KI RANK?", "cd07": "JHEEL NAKLI HAI?", "cd08": "KACHRE KA GARDEN", "cd09": "DUNIYA KI HERITAGE", "cd10": "YAHAN GAADI BANNED",
         "ae01": "BUILDING KAISE KHADI?", "ae02": "BEAM GEHRA KYUN?", "ae03": "BALCONY MEIN CRACK?", "ae04": "SEEDHI THAKATI KYUN?", "ae05": "EENT KA PATTERN",
         "ae06": "CHHUPA HUA BEAM", "ae07": "CHHAJJA = MATHS", "ae08": "SEELAN KAHAN SE?", "ae09": "JAAN BOOJH KE GAP?"}
STATE = {"t": 0.0, "li": 0, "lt": 0.0, "ld": 1.0, "ep": None}

# ---------- grade: teal-gold split tone + readability overlay baked under text ----------
_OV = None
def _ov_mult():
    global _OV
    if _OV is None:
        a = np.asarray(fx.overlay())[..., 3].astype(np.float32) / 255
        _OV = (1 - a)[..., None]
    return _OV
_LUT = np.stack([np.array(fx.LUT_MAP[i * 256:(i + 1) * 256], np.float32) for i in range(3)])
_orig_grade = R.grade
def grade2(im, dark=0.78):
    a = _orig_grade(im, min(1.0, dark * 1.12))
    a = np.clip(a, 0, 255)
    a = (a - 128) * 1.08 + 128
    a = np.clip(a, 0, 255).astype(np.uint8)
    out = np.empty(a.shape, np.float32)
    for c in range(3): out[..., c] = _LUT[c][a[..., c]]
    return out * _ov_mult()
R.grade = grade2

class _BD:
    bd = None
def bg_frame2(BG, t):
    im = _BD.bd.frame(t)
    im.alpha_composite(fx.overlay()); return im
E.bg_frame = bg_frame2

# ---------- text replacements ----------
def subtitle2(fr, key, li, lt, ldur):
    roman, _, hl = S[key]["lines"][li]
    kinetic_sub(fr, roman.split(), hl, lt, ldur)
ST.subtitle = subtitle2

def big2(fr, s, y, a, size=200, color=GOLD, sub=None, subcolor=WHITE):
    lt, ld = STATE["lt"], STATE["ld"]
    if a <= 0.001: return
    board = STATE["ep"].spec["mode"] == "board"
    slam(fr, s, 300 if board else 420, lt, size=150 if board else min(size, 200), color=color, sub=sub, out_t=ld - 0.2)
ST.big = big2

def header2(fr, key):
    sc = S[key]; t = STATE["t"]; a = ease((t - 0.25) / 0.35)
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); f = F(IK, 30); f2 = F(ANTON, 34)
    x = 60 - (1 - a) * 300; y = 222
    w = fx.chip(d, x, y, sc["series"], f, GOLD + (255,), INK)
    fx.chip(d, x + w + 10, y, f"EP {sc['ep']:02d}", f2, (255, 255, 255, 235), INK, pad=16)
    fr.alpha_composite(lay)
ST.header = header2

def tcard2(fr, title, sub, a, y=420):
    if a <= 0.01: return
    lay = layer(); d = ImageDraw.Draw(lay); f1 = F(ANTON, 92); f2 = F(IB, 42)
    w = max(d.textlength(title, font=f1), d.textlength(sub, font=f2)) + 110; x0 = W / 2 - w / 2 + (1 - a) * 120; yy = y
    d.rounded_rectangle([x0, yy, x0 + w, yy + 214], 30, fill=(8, 10, 16, int(232 * a)))
    d.rounded_rectangle([x0, yy, x0 + 14, yy + 214], 7, fill=GOLD + (int(255 * a),))
    d.text((x0 + 50, yy + 18), title, font=f1, fill=WHITE + (int(255 * a),)); d.text((x0 + 50, yy + 140), sub, font=f2, fill=GOLD + (int(255 * a),))
    fr.alpha_composite(lay)
ST.tcard = tcard2

def endcard2(fr, key, a, nxt, ask):
    if a <= 0: return
    ep = STATE["ep"]; te = STATE["t"] - (ep.vdur - 0.2)
    dim = Image.new("RGBA", (W, H), (6, 8, 14, int(170 * a))); fr.alpha_composite(dim)
    lay = layer(); d = ImageDraw.Draw(lay)
    # NEXT label
    p = ease((te - 0.1) / 0.3)
    fx.chip(d, W / 2 - 130 + (1 - p) * -200, 330, "AGLA EPISODE", F(IK, 34), GOLD + (int(255 * p),), INK)
    fr.alpha_composite(lay)
    slam(fr, nxt[0], 420, te - 0.15, size=150, color=WHITE, bar=False)
    lay = layer(); d = ImageDraw.Draw(lay)
    q = ease((te - 0.45) / 0.3); f = F(IK, 58); s = nxt[1]
    if d.textlength(s, font=f) > 880: f = F(IK, 46)
    fx.ST_tc = None
    w = d.textlength(s, font=f); d.text((W / 2 - w / 2, 640 + (1 - q) * 30), s, font=f, fill=GOLD + (int(255 * q),), stroke_width=4, stroke_fill=(0, 0, 0, int(255 * q)))
    # follow button with pulse
    b = back((te - 0.75) / 0.4); ba = ease((te - 0.75) / 0.25)
    if ba > 0:
        pulse = 1 + 0.04 * math.sin(max(0, te - 1.2) * 7)
        s2 = "FOLLOW  @strugglingarchistudent"; f2 = F(IK, 46); w2 = d.textlength(s2, font=f2)
        bw, bh = (w2 + 90) * pulse * min(1.05, b), 104 * pulse * min(1.05, b); cy = 820
        d.rounded_rectangle([W / 2 - bw / 2, cy - bh / 2, W / 2 + bw / 2, cy + bh / 2], int(bh / 2), fill=GOLD + (int(255 * ba),))
        if b > 0.8: d.text((W / 2 - w2 / 2, cy - 28), s2, font=f2, fill=INK + (int(255 * ba),))
    # comment bubble
    c = back((te - 1.15) / 0.4); ca = ease((te - 1.15) / 0.25)
    if ca > 0:
        f3 = F(IK, 50); lines = [ask]
        if d.textlength(ask, font=f3) > 820:
            ws = ask.split(); h = len(ws) // 2; lines = [" ".join(ws[:h]), " ".join(ws[h:])]
        bw = max(d.textlength(l, font=f3) for l in lines) + 90; bh = 80 + len(lines) * 64
        x0, y0 = W / 2 - bw / 2, 940 + (1 - min(1, c)) * 60
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 30, fill=(255, 255, 255, int(245 * ca)))
        d.polygon([(x0 + 70, y0 + bh - 2), (x0 + 120, y0 + bh - 2), (x0 + 60, y0 + bh + 40)], fill=(255, 255, 255, int(245 * ca)))
        d.text((x0 + 45, y0 + 18), "COMMENT KARO", font=F(IK, 28), fill=(120, 120, 130, int(255 * ca)))
        for i, l in enumerate(lines):
            lw = d.textlength(l, font=f3); d.text((W / 2 - lw / 2, y0 + 58 + i * 64), l, font=f3, fill=INK + (int(255 * ca),))
    g = ease((te - 1.6) / 0.35) if S[key]['ep'] > 1 else 0
    if g > 0:
        s4 = f"Shuru se samjho: {S[key]['series'].title()} Ep 01"; f4 = F(IB, 34); w4 = d.textlength(s4, font=f4)
        d.rounded_rectangle([W / 2 - w4 / 2 - 26, 1200, W / 2 + w4 / 2 + 26, 1262], 31, fill=(8, 10, 16, int(220 * g)), outline=(255, 255, 255, int(90 * g)), width=2)
        d.text((W / 2 - w4 / 2, 1210), s4, font=f4, fill=WHITE + (int(255 * g),))
    fr.alpha_composite(lay)
ST.endcard = endcard2

# keep pin labels out of the subtitle band and inside safe x
_orig_pin = R.pin
def pin2(ov, x, y, label, t0, t, color=GOLD, side=1, sub=None, dy=0):
    ly = y + dy
    if fx.SUB_BAND[0] - 40 < ly < fx.SUB_BAND[1] + 40: dy = (fx.SUB_BAND[0] - 70) - y
    if y + dy > fx.SAFE_Y1 - 40: dy = fx.SAFE_Y1 - 80 - y
    if label:
        tw_ = ImageDraw.Draw(ov).textlength(label, font=F(IK, 40))
        if side > 0 and x + 34 + tw_ + 20 > fx.SAFE_X1: side = -1
        if side < 0 and x - 34 - tw_ - 36 < fx.SAFE_X0 - 30: side = 1
    _orig_pin(ov, x, y, label, t0, t, color, side, sub, dy)
R.pin = pin2

# board diagrams: smaller and higher so they never reach subtitles
_orig_draw = E.draw_diagram
def draw_diagram2(fr, prims, prog, ox=90, oy=470, a=1.0, sc=1.0):
    if STATE["ep"] is not None and oy == 600 and sc == 1.0:
        sc = 0.95; ox = (W - 900 * sc) / 2; oy = 560
    _orig_draw(fr, prims, prog, ox, oy, a, sc)
E.draw_diagram = draw_diagram2

# ---------- HUD for map mode ----------
def hud(fr, cam, t):
    lat, lon, wkm, ang = cam
    lay = layer(); d = ImageDraw.Draw(lay); f = F(MONO, 22); a = ease((t - 0.4) / 0.4) * 0.92
    if a <= 0: return
    s1 = f"{lat:.4f}°N  {lon:.4f}°E"; w1 = d.textlength(s1, font=f); x = fx.SAFE_X1 + 60 - w1 - 24
    d.rounded_rectangle([x - 14, 300, x + w1 + 14, 336], 8, fill=(6, 8, 14, int(170 * a)))
    d.text((x, 305), s1, font=f, fill=(170, 230, 255, int(255 * a)))
    m_per_px = wkm * 1000 / W
    for nice in (50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000):
        if nice / m_per_px > 110: break
    px = nice / m_per_px; lab = f"{nice} m" if nice < 1000 else f"{nice // 1000} km"
    xe = fx.SAFE_X1 + 46; xs = xe - px; y = 360
    d.line([(xs, y), (xe, y)], fill=(255, 255, 255, int(230 * a)), width=4)
    for xx in (xs, xe): d.line([(xx, y - 10), (xx, y + 10)], fill=(255, 255, 255, int(230 * a)), width=4)
    lw = d.textlength(lab, font=f); d.text((xs + px / 2 - lw / 2, y + 12), lab, font=f, fill=(255, 255, 255, int(230 * a)))
    # compass
    cx, cy, r = xe - 24, 450, 26; dg = ang
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255, int(150 * a)), width=2)
    nx, ny = cx + math.sin(-dg) * r * 0.9, cy - math.cos(-dg) * r * 0.9
    d.line([(cx, cy), (nx, ny)], fill=GOLD + (int(255 * a),), width=4)
    d.text((nx - 7, ny - 30), "N", font=F(IK, 20), fill=WHITE + (int(255 * a),))
    # scan line sweep
    sy = (t * 260) % (H + 400) - 200
    d.rectangle([0, sy, W, sy + 2], fill=(120, 220, 255, 26))
    fr.alpha_composite(lay)

# ---------- episode wrapper ----------
class Ep2(ST.Ep):
    def __init__(self, key, audio):
        super().__init__(key, audio)
        self.dur = self.vdur + 3.4
        sp = self.spec; n = S[key]["ep"]
        pals = [((8, 10, 24), (60, 40, 140), (10, 110, 130)), ((10, 8, 20), (130, 50, 90), (30, 80, 160)), ((6, 12, 18), (20, 110, 90), (90, 60, 150)),
                ((12, 9, 6), (150, 90, 20), (30, 60, 120)), ((8, 8, 22), (30, 70, 160), (120, 40, 110))]
        if sp["mode"] == "board": _BD.bd = fx.Backdrop(*pals[n % 5], seed=n)
        # event times
        st = [a for a, b in self.times]
        keyset = set(sp.get("cams", {})) | set(sp.get("diag", {}))
        self.cuts = [st[k] for k in sorted(keyset) if 0 < k < len(st)]
        self.bigs = [st[k] for k in sp.get("big", {}) if k < len(st)]
        self.lines = st
    def frame(self, t):
        li, lt, ld = self.line_at(t)
        STATE.update(t=t, li=li, lt=lt, ld=ld, ep=self)
        fr = super().frame(t)  # RGB with all overlays
        fr = fr.convert("RGBA")
        if self.spec["mode"] == "map":
            hud(fr, self.cam_at(t), t)
        d = ImageDraw.Draw(fr); fx.progress_bar(d, t / self.dur)
        # hook (first 1.5 s) only if line 0 has no big title
        if 0 not in self.spec.get("big", {}) and t < 1.6:
            fx.slam(fr, HOOKS.get(self.key, ""), 760, t - 0.05, size=150, color=GOLD, out_t=1.35)
        im = fr.convert("RGB")
        # camera: intro dolly + punch on each line + harder punch on big titles
        z = 1 + 0.22 * (1 - ease(t / 0.7))
        z += fx.punch(t, self.lines[1:], 0.03, 0.25) + fx.punch(t, self.bigs, 0.05, 0.3)
        z += 0.012 * math.sin(t * 0.9)
        sx, sy = fx.shake(t, 0.0, 16, 0.4)
        for b in self.bigs:
            x2, y2 = fx.shake(t, b + 0.05, 10, 0.3, seed=int(b * 10)); sx += x2; sy += y2
        rot = 0.004 * math.sin(t * 0.7)
        im = fx.cam_transform(im, z, sx, sy, rot)
        kb = 0.0
        for c in self.cuts: kb = max(kb, 1 - abs(t - c) / 0.11)
        if t < 0.5: kb = max(kb, 1 - t / 0.5)
        im = fx.zoom_blur(im, kb)
        im = fx.flash(im, 0.9 * (1 - ease(t / 0.18)))
        for b in self.bigs: im = fx.flash(im, 0.22 * (1 - ease((t - b) / 0.12)) if t >= b else 0)
        return im

def sound(ep, key, audio, path):
    m = fx.Mix(ep.dur, seed=S[key]["ep"]); m.load_voice(audio, 0.0)
    m.groove(bpm=[100, 104, 108, 96, 112][S[key]["ep"] % 5], key=S[key]["ep"], energy=1.0)
    m.add(m.S, 0.0, m.impact(), 0.9); m.add(m.S, 0.0, m.whoosh(0.5, False), 0.6)
    for c in ep.cuts: m.add(m.S, c - 0.25, m.whoosh(0.45), 0.45)
    for b in ep.bigs: m.add(m.S, b, m.impact(0.6), 0.7); m.add(m.S, b, m.pop(), 0.35)
    for s in ep.lines[1:]: m.add(m.S, s, m.tick(2400), 0.08)
    m.add(m.S, ep.vdur - 1.3, m.riser(1.2), 0.5); m.add(m.S, ep.vdur - 0.1, m.impact(), 0.8)
    m.add(m.S, ep.vdur + 0.6, m.pop(1200, 500), 0.5); m.add(m.S, ep.vdur + 1.0, m.pop(1100, 450), 0.5)
    m.write(path, duck=0.24, music_gain=0.62)

def render(key, outdir="/home/claude/story/out2", stills=None):
    audio = f"/home/claude/story/audio/{key}.mp3"
    ep = Ep2(key, audio); os.makedirs(outdir, exist_ok=True)
    if stills:
        for T in stills: ep.frame(T).save(f"{outdir}/st_{key}_{T:05.2f}.jpg", quality=88)
        return
    vt = f"{outdir}/{key}_v.mp4"; nfr = round(ep.dur * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", vt], stdin=subprocess.PIPE)
    for i in range(nfr): p.stdin.write(ep.frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    sound(ep, key, audio, f"{outdir}/{key}_a.wav")
    sc = S[key]; name = f"{sc['series'].title()} Ep{sc['ep']:02d} {sc['title']}"
    name = "".join(ch for ch in name if ch.isalnum() or ch in " .-_").replace("  ", " ").strip()
    out = f"{outdir}/{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vt, "-i", f"{outdir}/{key}_a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out); os.remove(vt); os.remove(f"{outdir}/{key}_a.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.9", "-i", out, "-frames:v", "1", "-q:v", "2", f"{outdir}/{name} cover.jpg"], check=True)
    return out

if __name__ == "__main__":
    key = sys.argv[1]
    if len(sys.argv) > 2: render(key, stills=[float(x) for x in sys.argv[2:]])
    else: print(render(key), flush=True)
