"""ArchiStudio v2 FX: camera motion, grade, HUD, kinetic text, beat music, SFX."""
import math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 44100
GOLD = (255, 196, 54); WHITE = (255, 255, 255); INK = (10, 12, 18); CYAN = (90, 210, 255); RED = (255, 84, 84); GREEN = (60, 230, 140)
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
IK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
IB = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
IS = "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
_FC = {}
def F(p, s):
    k = (p, int(s))
    if k not in _FC: _FC[k] = ImageFont.truetype(p, int(s))
    return _FC[k]

# Instagram/YouTube Shorts safe area: keep text in x 70..W-150, y 200..1560
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 70, W - 150, 200, 1560
SUB_Y = 1235          # subtitle band centre
SUB_BAND = (1110, 1440)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3
def eio(t): t = clamp(t); return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def back(t, s=2.2): t = clamp(t); return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2
def elastic(t):
    t = clamp(t)
    if t in (0, 1): return t
    return 2 ** (-10 * t) * math.sin((t * 10 - 0.75) * (2 * math.pi) / 3) + 1
def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def tw(d, s, f): return d.textlength(s, font=f)

# ---------------- grade / overlays ----------------
def _curve(pts):
    xs, ys = zip(*pts); return np.clip(np.interp(np.arange(256), xs, ys), 0, 255).astype(np.uint8)
LUT_MAP = list(_curve([(0, 4), (40, 30), (128, 132), (200, 222), (255, 255)])) + \
          list(_curve([(0, 10), (40, 40), (128, 128), (200, 205), (255, 248)])) + \
          list(_curve([(0, 22), (40, 56), (128, 126), (200, 176), (255, 226)]))
LUT_BOARD = list(_curve([(0, 0), (64, 58), (190, 200), (255, 255)])) * 3

def _mk_overlay():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    vig = np.clip((r - 0.55) * 1.25, 0, 1) ** 1.6 * 0.75
    top = np.clip(1 - yy / 420, 0, 1) ** 1.8 * 0.55
    sub = np.exp(-((yy - SUB_Y) / 190) ** 2) * 0.42
    bot = np.clip((yy - 1500) / 420, 0, 1) ** 1.5 * 0.55
    a = np.clip(vig + top + sub + bot, 0, 0.88)
    o = np.zeros((H, W, 4), np.uint8); o[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(o, "RGBA")
OVERLAY = None
def overlay():
    global OVERLAY
    if OVERLAY is None: OVERLAY = _mk_overlay()
    return OVERLAY

# ---------------- camera post ----------------
def cam_transform(im, z=1.0, dx=0.0, dy=0.0, rot=0.0):
    if abs(z - 1) < 1e-4 and abs(dx) < .3 and abs(dy) < .3 and abs(rot) < 1e-5: return im
    c, s = math.cos(rot), math.sin(rot); cx, cy = W / 2, H / 2
    a, b = c / z, s / z; d_, e = -s / z, c / z
    ox = cx - (a * (cx + dx) + b * (cy + dy)); oy = cy - (d_ * (cx + dx) + e * (cy + dy))
    return im.transform((W, H), Image.AFFINE, (a, b, ox, d_, e, oy), resample=Image.BILINEAR)

def zoom_blur(im, k):
    """k 0..1 strength: radial zoom blur via stacked scaled copies."""
    if k <= 0.02: return im
    acc = np.asarray(im, np.float32); n = 1
    for i in (1, 2, 3):
        acc += np.asarray(cam_transform(im, 1 + 0.018 * i * k), np.float32); n += 1
    return Image.fromarray((acc / n).astype(np.uint8))

def shake(t, t0, amp=18, dur=0.35, seed=0):
    u = t - t0
    if u < 0 or u > dur: return 0.0, 0.0
    f = (1 - u / dur) ** 2 * amp
    return f * math.sin(u * 83 + seed), f * math.cos(u * 71 + seed * 2)

def punch(t, starts, amp=0.045, tau=0.22):
    """zoom punch that kicks at each start time and decays."""
    v = 0.0
    for s in starts:
        u = t - s
        if 0 <= u < 1.2: v = max(v, amp * math.exp(-u / tau) * ease(u / 0.06))
    return v

def flash(fr, a, col=(255, 255, 255)):
    if a <= 0.01: return fr
    return Image.blend(fr, Image.new(fr.mode, fr.size, col + ((255,) if fr.mode == "RGBA" else ())), clamp(a))

def progress_bar(d, frac, col=GOLD):
    d.rectangle([0, 0, W, 10], fill=(255, 255, 255, 40)); d.rectangle([0, 0, int(W * clamp(frac)), 10], fill=col + (255,))

# ---------------- kinetic text ----------------
def slam(fr, s, y, t, size=190, color=GOLD, sub=None, out_t=None, bar=True):
    """Title that slams in (overshoot scale), shakes, gold underline wipes."""
    if t < 0: return
    a = ease(t / 0.12)
    if out_t is not None: a *= 1 - ease((t - out_t) / 0.2)
    if a <= 0.01: return
    sc = 1 + 0.55 * (1 - back(t / 0.32, 2.6)) if t < 0.32 else 1.0
    f = F(ANTON, size)
    L = Image.new("RGBA", (W * 2, size * 2 + 200), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    w = tw(d, s, f)
    if w > 900: f = F(ANTON, int(size * 900 / w)); w = tw(d, s, f)
    cx = W
    d.text((cx - w / 2 + 8, 108), s, font=f, fill=(0, 0, 0, int(150 * a)))
    d.text((cx - w / 2, 100), s, font=f, fill=color + (int(255 * a),), stroke_width=5, stroke_fill=(0, 0, 0, int(255 * a)))
    hh = f.size * 1.18 + 100
    if bar:
        bw = w * ease((t - 0.18) / 0.3); d.rounded_rectangle([cx - w / 2, hh + 8, cx - w / 2 + bw, hh + 22], 7, fill=WHITE + (int(235 * a),))
    if sub:
        fs = F(IK, 54); sw = tw(d, sub, fs); sa = ease((t - 0.22) / 0.25) * a; sy = hh + 44 + (1 - sa) * 24
        d.rounded_rectangle([cx - sw / 2 - 22, sy - 6, cx + sw / 2 + 22, sy + 70], 16, fill=(8, 10, 16, int(210 * sa)))
        d.text((cx - sw / 2, sy), sub, font=fs, fill=WHITE + (int(255 * sa),))
    if abs(sc - 1) > 0.01: L = L.resize((int(L.width * sc), int(L.height * sc)), Image.BILINEAR)
    sx, sy_ = shake(t, 0.05, 14, 0.3)
    fr.alpha_composite(L, (int(W / 2 - L.width / 2 + sx), int(y - 100 * sc + sy_)))

def kinetic_sub(fr, words, hl, lt, ldur, nspoken=None, y=SUB_Y, size=64):
    """Word-by-word pop subtitle; highlight words get a gold box."""
    a_out = 1 - ease((lt - ldur + 0.04) / 0.1)
    if a_out <= 0: return
    f = F(IK, size); d0 = ImageDraw.Draw(fr)
    lines, cur = [], []
    maxw = SAFE_X1 - SAFE_X0 - 40
    for w in words:
        if tw(d0, " ".join(cur + [w]), f) > maxw and cur: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur)
    if len(lines) > 3: return kinetic_sub(fr, words, hl, lt, ldur, nspoken, y, size - 8)
    nw = len(words)
    span = max(0.5, ldur - 0.25)
    lay = layer(); d = ImageDraw.Draw(lay); lh = size * 1.32
    y0 = y - (len(lines) * lh) / 2; k = 0; cxm = (SAFE_X0 + SAFE_X1) / 2 + 20
    clean = lambda w: w.strip(".,!?:;…\"'")
    hls = {clean(h) for h in hl}
    for li, ln in enumerate(lines):
        lw = tw(d, " ".join(ln), f); x = cxm - lw / 2; yy = y0 + li * lh
        for w in ln:
            t0 = (k / nw) * span * 0.92 - 0.05
            p = (lt - t0) / 0.16
            a = ease(p) * a_out
            if a > 0:
                sc = back(p, 3.0) if p < 1 else 1
                ww = tw(d, w, f); oy = (1 - min(1, sc)) * 26
                is_hl = clean(w) in hls
                if is_hl:
                    pad = 10
                    d.rounded_rectangle([x - pad, yy + oy - 2, x + ww + pad, yy + oy + size * 1.12], 12, fill=GOLD + (int(255 * a),))
                    d.text((x, yy + oy), w, font=f, fill=INK + (int(255 * a),))
                else:
                    d.text((x, yy + oy), w, font=f, fill=WHITE + (int(255 * a),), stroke_width=6, stroke_fill=(0, 0, 0, int(235 * a)))
            x += tw(d, w + " ", f); k += 1
    fr.alpha_composite(lay)

def chip(d, x, y, s, f, bg, fg, pad=18, r=14):
    w = tw(d, s, f); d.rounded_rectangle([x, y, x + w + pad * 2, y + f.size * 1.5], r, fill=bg); d.text((x + pad, y + f.size * 0.2), s, font=f, fill=fg); return w + pad * 2

# ---------------- animated background (board / quiz) ----------------
class Backdrop:
    def __init__(self, c0=(8, 10, 22), c1=(40, 34, 110), c2=(10, 90, 110), seed=0):
        yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
        self.base = np.zeros((H // 4, W // 4, 3), np.float32) + np.array(c0, np.float32)
        self.c1, self.c2 = np.array(c1, np.float32), np.array(c2, np.float32); self.xx, self.yy = xx * 4, yy * 4
        rng = np.random.default_rng(seed); self.pts = rng.uniform(0, 1, (70, 3))
        self.seed = seed
    def frame(self, t):
        b = self.base.copy()
        for c, (fx, fy, ph) in ((self.c1, (0.13, 0.09, 0.0)), (self.c2, (0.07, 0.11, 2.0))):
            cx = W * (0.5 + 0.35 * math.sin(t * fx * 2 * math.pi * 0.35 + ph + self.seed))
            cy = H * (0.42 + 0.28 * math.cos(t * fy * 2 * math.pi * 0.35 + ph))
            g = np.exp(-(((self.xx - cx) / 620) ** 2 + ((self.yy - cy) / 760) ** 2))
            b += (c - self.base) * g[..., None] * 0.8
        im = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR).convert("RGBA")
        lay = layer(); d = ImageDraw.Draw(lay)
        off = (t * 22) % 72
        for i, x in enumerate(range(-72, W + 72, 72)):
            d.line([(x + off, 0), (x + off, H)], fill=(255, 255, 255, 22 if i % 4 == 0 else 9), width=1)
        for i, y in enumerate(range(-72, H + 72, 72)):
            d.line([(0, y + off * 0.6), (W, y + off * 0.6)], fill=(255, 255, 255, 22 if i % 4 == 0 else 9), width=1)
        for (px, py, ps) in self.pts:
            x = (px * W + t * 18 * (ps - 0.5)) % W; y = (py * H - t * (20 + 40 * ps)) % H; r = 1.5 + 2.5 * ps
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 220, 140, int(40 + 80 * ps)))
        im.alpha_composite(lay); return im

# ---------------- confetti ----------------
def confetti(fr, t, x, y, seed=0, n=70):
    if t < 0 or t > 1.6: return
    rng = np.random.default_rng(seed); lay = layer(); d = ImageDraw.Draw(lay)
    cols = [GOLD, GREEN, CYAN, (255, 120, 190), WHITE]
    for i in range(n):
        ang = rng.uniform(-math.pi, 0); sp = rng.uniform(500, 1300); c = cols[i % len(cols)]
        vx, vy = math.cos(ang) * sp, math.sin(ang) * sp
        px = x + vx * t; py = y + vy * t + 1400 * t * t; s = rng.uniform(7, 14); r = t * rng.uniform(4, 12)
        a = int(255 * (1 - t / 1.6))
        pts = [(px + s * math.cos(r + k * math.pi / 2), py + s * 0.5 * math.sin(r + k * math.pi / 2)) for k in range(4)]
        d.polygon(pts, fill=c + (a,))
    fr.alpha_composite(lay)

# ---------------- audio ----------------
class Mix:
    def __init__(self, dur, seed=0):
        self.n = int(dur * SR); self.dur = dur; self.rng = np.random.default_rng(seed)
        self.M = np.zeros(self.n); self.S = np.zeros(self.n); self.V = np.zeros(self.n); self.K = np.zeros(self.n)
    def add(self, B, at, sig, g=1.0):
        i = int(at * SR)
        if i >= self.n: return
        if i < 0: sig = sig[-i:]; i = 0
        j = min(self.n, i + len(sig)); B[i:j] += sig[:j - i] * g

    # --- sfx ---
    def _lp(self, x, a):
        out = np.empty_like(x); acc = 0.0
        for i in range(len(x)): acc += a[i] * (x[i] - acc); out[i] = acc
        return out
    def whoosh(self, L=0.5, up=True):
        n = int(L * SR); k = np.arange(n) / SR; x = self.rng.normal(0, 1, n)
        sweep = (k / L) if up else (1 - k / L)
        a = 0.02 + 0.35 * sweep ** 2
        y = self._lp(x, a) - self._lp(x, a * 0.12)
        env = np.sin(np.pi * k / L) ** 1.5
        return y * env * 1.6
    def impact(self, g=1.0):
        k = np.arange(int(1.6 * SR)) / SR
        sub = np.sin(2 * np.pi * (34 + 70 * np.exp(-k / 0.05)) * k) * np.exp(-k / 0.42)
        cr = self.rng.normal(0, 1, len(k)) * np.exp(-k / 0.03) * 0.5
        tail = self.rng.normal(0, 1, len(k)); tail = np.convolve(tail, np.ones(60) / 60, "same") * np.exp(-k / 0.5) * 0.35
        return (sub + cr + tail) * g
    def pop(self, f0=900, f1=320):
        k = np.arange(int(0.09 * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-k / 0.018)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-k / 0.03) * 0.8
    def tick(self, fr=1800):
        k = np.arange(int(0.05 * SR)) / SR; return np.sin(2 * np.pi * fr * k) * np.exp(-k / 0.01)
    def riser(self, L=1.2):
        n = int(L * SR); k = np.arange(n) / SR; x = self.rng.normal(0, 1, n); u = k / L
        y = self._lp(x, 0.02 + 0.4 * u ** 2) * u ** 2 * 1.2
        y += np.sin(2 * np.pi * np.cumsum(200 + 900 * u ** 2) / SR) * u ** 3 * 0.25
        return y
    def ding(self):
        k = np.arange(int(1.2 * SR)) / SR
        return sum(np.sin(2 * np.pi * f * k) * np.exp(-k / d) * g for f, d, g in ((880, .5, .5), (1318.5, .4, .35), (1760, .3, .25), (2637, .2, .15)))
    def buzz(self):
        k = np.arange(int(0.35 * SR)) / SR; return np.sign(np.sin(2 * np.pi * 110 * k)) * np.exp(-k / 0.15) * 0.25
    def type_click(self):
        k = np.arange(int(0.025 * SR)) / SR; return self.rng.normal(0, 1, len(k)) * np.exp(-k / 0.004) * 0.5

    # --- music ---
    def groove(self, bpm=104, key=0, start=0.0, end=None, energy=1.0):
        end = self.dur if end is None else end
        beat = 60 / bpm; bar = 4 * beat
        roots = [[55.0, 43.65, 49.0, 41.2], [49.0, 41.2, 43.65, 36.71], [58.27, 46.25, 51.91, 43.65]][key % 3]
        chords = {55.0: (0, 3, 7), 43.65: (0, 4, 7), 49.0: (0, 4, 7), 41.2: (0, 4, 7), 36.71: (0, 3, 7), 58.27: (0, 3, 7), 46.25: (0, 4, 7), 51.91: (0, 4, 7)}
        nb = int((end - start) / bar) + 1
        for b in range(nb):
            t0 = start + b * bar; r = roots[b % 4]
            # 808 bass
            k = np.arange(int(bar * SR)) / SR
            bass = np.sin(2 * np.pi * r * k + 0.6 * np.sin(2 * np.pi * r * k)) * np.minimum(1, k / 0.01) * np.exp(-k / 1.4) * 0.30
            self.add(self.M, t0, bass, energy)
            # pad
            pad = sum(np.sin(2 * np.pi * r * 4 * 2 ** (s / 12) * k + 0.4 * np.sin(2 * np.pi * 0.3 * k)) for s in chords[r]) * 0.022
            pad *= np.minimum(1, k / 0.4) * np.minimum(1, (bar - k) / 0.3)
            self.add(self.M, t0, pad, energy)
            # pluck arp 16ths
            for s in range(16):
                if s % 3 == 2: continue
                kk = np.arange(int(beat / 2 * SR)) / SR; semi = chords[r][s % 3] + (12 if s % 4 == 3 else 0)
                f = r * 8 * 2 ** (semi / 12)
                pl = (np.sin(2 * np.pi * f * kk) + 0.4 * np.sin(4 * np.pi * f * kk)) * np.exp(-kk / 0.07) * 0.045
                self.add(self.M, t0 + s * beat / 4, pl, energy)
            for i in range(4):
                bt = t0 + i * beat
                kk = np.arange(int(0.35 * SR)) / SR
                kick = np.sin(2 * np.pi * (44 + 110 * np.exp(-kk / 0.025)) * kk) * np.exp(-kk / 0.16) * 0.55
                if i in (0, 2): self.add(self.K, bt, kick, energy)
                if i == 2 and b % 2: self.add(self.K, bt + beat * 0.75, kick, 0.6 * energy)
                if i in (1, 3):
                    cl = self.rng.normal(0, 1, int(0.18 * SR)); kc = np.arange(len(cl)) / SR
                    cl = (cl - np.convolve(cl, np.ones(8) / 8, "same")) * np.exp(-kc / 0.05) * 0.22
                    self.add(self.M, bt, cl, energy)
                for h in range(2 if (b % 4 != 3 or i < 3) else 4):
                    step = beat / (2 if (b % 4 != 3 or i < 3) else 4)
                    hh = self.rng.normal(0, 1, int(0.03 * SR)); hh = (hh - np.convolve(hh, np.ones(4) / 4, "same")) * np.exp(-np.arange(len(hh)) / SR / 0.007) * 0.10
                    self.add(self.M, bt + h * step, hh, energy * (1 if h % 2 == 0 else 0.6))
        return beat

    def load_voice(self, path, at=0.0):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-af",
                              "highpass=f=85,equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3800:t=q:w=1:g=3.5,acompressor=threshold=-20dB:ratio=3.5:attack=4:release=90:makeup=3,alimiter=limit=0.9",
                              "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
        v = np.frombuffer(raw, np.float32).astype(np.float64); self.add(self.V, at, v)

    def write(self, path, duck=0.28, music_gain=0.75, fade_out=1.2):
        n = self.n
        # sidechain pump from kick
        kenv = np.convolve(np.abs(self.K), np.ones(1200) / 1200, "same"); pump = 1 - 0.45 * np.clip(kenv / (kenv.max() + 1e-9) * 2.2, 0, 1)
        M = self.M * pump + self.K
        if np.abs(self.V).max() > 0:
            env = np.convolve(np.abs(self.V), np.ones(2205) / 2205, "same"); d = np.where(env > 0.012, duck, 1.0)
            d = np.convolve(d, np.ones(6615) / 6615, "same"); M = M * d
        t = np.arange(n) / SR; fd = t > self.dur - fade_out; M[fd] *= (self.dur - t[fd]) / fade_out
        mix = self.V * 1.0 + M * music_gain + self.S * 0.7
        mix /= max(1e-9, np.abs(mix).max() / 0.95)
        st = np.stack([mix, mix], 1)
        with wave.open(path, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
