import math, os, sys, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
Image.MAX_IMAGE_PIXELS = None
W, H, FPS = 1080, 1920, 30
SRC = "/home/claude/ep01/src/"; OUT = "/home/claude/ep01/out/"
os.makedirs(OUT, exist_ok=True)
GOLD = (255, 194, 61); WHITE = (255, 255, 255); RED = (255, 77, 77); INK = (12, 14, 20)
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
IB = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
IK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
IS = "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"
_fc = {}
def F(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]

# ---------------- geo layers ----------------
def tile(lat, lon, z):
    n = 2 ** z; r = math.radians(lat)
    return (lon + 180) / 360 * n, (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * n

class Layer:
    def __init__(self, f, z, x0, y0, mode="RGB"):
        self.img = Image.open(SRC + f).convert(mode); self.z, self.x0, self.y0 = z, x0, y0
    def px(self, lat, lon):
        x, y = tile(lat, lon, self.z); return (x - self.x0) * 256, (y - self.y0) * 256
    def mpp(self, lat): return 156543.03392 * math.cos(math.radians(lat)) / 2 ** self.z

PUN = Layer("punjab_z10.jpg", 10, 721, 414)
TRI = Layer("tricity_z13.jpg", 13, 5837, 3353)
CHD = Layer("chd_z15.jpg", 15, 23364, 13434)
REF = Layer("punjab_ref_z9.png", 9, 360, 207, "RGBA")

# road mask (major roads drawn orange in the Esri transportation layer)
_r = np.asarray(Image.open(SRC + "chd_roads_z15.png").convert("RGBA")).astype(np.int16)
road = ((_r[..., 3] > 60) & (_r[..., 0] > 170) & (_r[..., 1] > 90) & (_r[..., 1] < 200) & (_r[..., 2] < 170) & (_r[..., 0] - _r[..., 2] > 50)).astype(np.uint8) * 255
del _r
ROAD = Image.fromarray(road, "L")
ROADG = ROAD.filter(ImageFilter.GaussianBlur(10))
# distance from Capitol Complex for radial reveal (in z15 px)
cx, cy = CHD.px(30.7590, 76.8040)
yy, xx = np.mgrid[0:4096:4, 0:4096:4]
dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
DIST = Image.fromarray(np.clip(dist / 4096 * 255, 0, 255).astype(np.uint8), "L").resize((4096, 4096), Image.BILINEAR)

def affine(layer, lat, lon, width_km, ang):
    cx, cy = layer.px(lat, lon); s = width_km * 1000 / layer.mpp(lat) / W
    c, si = math.cos(ang), math.sin(ang)
    a, b, d, e = s * c, -s * si, s * si, s * c
    return (a, b, cx - W / 2 * a - H / 2 * b, d, e, cy - W / 2 * d - H / 2 * e), (cx, cy, s, c, si)

def sample(layer, cam, img=None, resample=Image.BILINEAR):
    data, _ = affine(layer, *cam)
    return (img or layer.img).transform((W, H), Image.AFFINE, data, resample=resample, fillcolor=0)

def to_screen(layer, cam, lat, lon):
    _, (cx, cy, s, c, si) = affine(layer, *cam)
    x, y = layer.px(lat, lon); dx, dy = x - cx, y - cy
    return W / 2 + (dx * c + dy * si) / s, H / 2 + (-dx * si + dy * c) / s

def smooth(a, b, x):
    t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)

def portrait_max_width(layer, lat):
    w, h = layer.img.size; return min(w, h * W / H) * layer.mpp(lat) / 1000 * 0.98

MASKS = {}
def layered(top, bottom_img, cam):
    if top not in MASKS:
        w, h = top.img.size; f = 260
        gx = np.clip(np.minimum(np.arange(w), w - 1 - np.arange(w)) / f, 0, 1)
        gy = np.clip(np.minimum(np.arange(h), h - 1 - np.arange(h)) / f, 0, 1)
        g = np.outer(gy, gx); g = g * g * (3 - 2 * g)
        MASKS[top] = Image.fromarray((g * 255).astype(np.uint8), "L")
    m = sample(top, cam, MASKS[top])
    return Image.composite(sample(top, cam), bottom_img, m)

def base_frame(cam):
    lat, lon, wkm, ang = cam
    a_tri = smooth(portrait_max_width(TRI, lat) * 1.05, portrait_max_width(TRI, lat) * 0.8, wkm)
    a_chd = smooth(portrait_max_width(CHD, lat) * 1.0, portrait_max_width(CHD, lat) * 0.85, wkm)
    if a_chd >= 1: im = layered(CHD, sample(TRI, cam), cam)
    elif a_tri >= 1:
        im = sample(TRI, cam)
        if a_chd > 0: im = Image.blend(im, layered(CHD, im, cam), a_chd)
    else:
        im = sample(PUN, cam)
        if a_tri > 0: im = Image.blend(im, sample(TRI, cam), a_tri)
    return im, a_chd

# ---------------- grade ----------------
yv, xv = np.mgrid[0:H, 0:W]
vig = 1 - 0.55 * np.clip(((xv - W / 2) / (W * 0.75)) ** 2 + ((yv - H / 2) / (H * 0.62)) ** 2, 0, 1)
VIG = vig[..., None].astype(np.float32)
rng = np.random.default_rng(3)
GRAIN = [rng.normal(0, 5, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
def grade(im, dark=0.78):
    a = np.asarray(im).astype(np.float32)
    g = a.mean(axis=2, keepdims=True); a = g + (a - g) * 0.78
    a = (a - 128) * 1.12 + 128
    a *= dark * VIG
    a[..., 2] += 6; a[..., 0] -= 2
    return a

# ---------------- drawing helpers ----------------
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def eio(t): t = max(0, min(1, t)); return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def env(t, a, b, fi=0.25, fo=0.25): return ease((t - a) / fi) * (1 - ease((t - b + fo) / fo)) if a <= t <= b + 0.001 else 0.0

def text_center(d, x, y, s, f, fill, stroke=0, sf=(0, 0, 0)):
    w = d.textlength(s, font=f); d.text((x - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf)

def pin(ov, x, y, label, t0, t, color=GOLD, side=1, sub=None, dy=0):
    if t < t0 or x < -200 or x > W + 200 or y < -200 or y > H + 200: return
    a = ease((t - t0) / 0.35); d = ImageDraw.Draw(ov)
    ph = ((t - t0) % 1.6) / 1.6
    rr = 14 + 46 * ph
    d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=color + (int(200 * (1 - ph) * a),), width=4)
    r = 13 * a + 1
    d.ellipse([x - r - 4, y - r - 4, x + r + 4, y + r + 4], fill=(0, 0, 0, int(160 * a)))
    d.ellipse([x - r, y - r, x + r, y + r], fill=color + (int(255 * a),))
    if label:
        f = F(IK, 40); tw = d.textlength(label, font=f)
        lx = x + 34 if side > 0 else x - 34 - tw - 36
        off = (1 - a) * 30 * side
        y = y + dy
        if dy: d.line([(x, y - dy), (x, y - 32 if dy > 0 else y + 30)], fill=(255, 255, 255, int(160 * a)), width=2)
        d.rounded_rectangle([lx - 18 + off, y - 32, lx + tw + 18 + off, y + 30], 14, fill=(10, 12, 18, int(205 * a)))
        d.text((lx + off, y - 26), label, font=f, fill=WHITE + (int(255 * a),))
        if sub:
            fs = F(IB, 30); sw = d.textlength(sub, font=fs)
            d.rounded_rectangle([lx - 18 + off, y + 38, lx + sw + 18 + off, y + 86], 12, fill=color + (int(235 * a),))
            d.text((lx + off, y + 44), sub, font=fs, fill=INK + (int(255 * a),))

def cross(ov, x, y, t0, t):
    if t < t0: return
    a = ease((t - t0) / 0.2); d = ImageDraw.Draw(ov); s = 30 * a
    for dx in (-1, 1):
        d.line([x - s, y - s * dx, x + s, y + s * dx], fill=RED + (255,), width=10)

_photo = {}
def photo(name, w, h):
    k = (name, w, h)
    if k not in _photo:
        im = Image.open(SRC + name).convert("RGB")
        im = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, 0.4))
        _photo[k] = im
    return _photo[k]

def card(fr, name, x, y, w, h, label, credit, t0, t1, t, rot=-3, gray=False):
    a = env(t, t0, t1, 0.35, 0.3)
    if a <= 0.01: return
    im = photo(name, w, h)
    if gray: im = ImageOps.grayscale(im).convert("RGB")
    pad = 14; lab_h = 70
    c = Image.new("RGBA", (w + pad * 2, h + pad * 2 + lab_h), (250, 248, 242, 255))
    c.paste(im, (pad, pad))
    d = ImageDraw.Draw(c); f = F(IK, 38)
    d.text((pad + 4, h + pad + 12), label, font=f, fill=INK)
    sc = 0.85 + 0.15 * a
    c = c.resize((int(c.width * sc), int(c.height * sc)), Image.BILINEAR).rotate(rot * a, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 140), mask=c.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    alpha = c.split()[3].point(lambda v: int(v * a)); c.putalpha(alpha)
    sa = sh.split()[3].point(lambda v: int(v * a)); sh.putalpha(sa)
    yy = int(y + (1 - a) * 60)
    fr.alpha_composite(sh, (int(x - c.width / 2) + 10, yy + 16))
    fr.alpha_composite(c, (int(x - c.width / 2), yy))
    if credit:
        d2 = ImageDraw.Draw(fr); fc = F(IS, 22)
        text_center(d2, x, yy + c.height + 8, credit, fc, (230, 230, 230, int(220 * a)))

def big(fr, s, y, t0, t1, t, size=230, color=GOLD, sub=None, subcolor=WHITE):
    a = env(t, t0, t1, 0.3, 0.25)
    if a <= 0.01: return
    lay = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = F(ANTON, size)
    text_center(d, W / 2, 10, s, f, color + (255,), stroke=6, sf=(0, 0, 0, 255))
    if sub: text_center(d, W / 2, 36 + size * 1.2, sub, F(IK, 56), subcolor + (255,), stroke=4, sf=(0, 0, 0, 255))
    sc = 1.15 - 0.15 * ease((t - t0) / 0.35)
    lay2 = lay.resize((int(W * sc), int(420 * sc)), Image.BILINEAR)
    lay2.putalpha(lay2.split()[3].point(lambda v: int(v * a)))
    fr.alpha_composite(lay2, (int(W / 2 - lay2.width / 2), int(y - (lay2.height - 420) / 2)))

# ---------------- subtitles ----------------
CUES = [(0.0, 1.52, "1947.", ["1947."]), (1.76, 4.32, "Punjab ne apni capital kho di.", ["capital"]),
 (4.36, 5.52, "Aur jawab mein...", []), (5.56, 8.16, "ek poora naya sheher bana diya gaya.", ["naya", "sheher"]),
 (8.2, 9.6, "Partition mein Lahore,", ["Lahore,"]), (9.64, 11.6, "Pakistan ke hisse mein chala gaya.", ["Pakistan"]),
 (11.64, 13.12, "Indian Punjab ke paas,", []), (13.2, 14.48, "na capital bachi,", ["capital"]),
 (14.56, 16.72, "na koi bada administrative centre.", []), (16.76, 18.8, "Kuch saal sarkar Shimla se chali,", ["Shimla"]),
 (18.83, 20.4, "temporary capital bankar.", ["temporary", "capital"]), (20.44, 24.08, "Amritsar, Jalandhar, Ludhiana, Ambala...", []),
 (24.12, 25.36, "kai sheher dekhe gaye,", []), (25.4, 27.12, "par koi fit nahi baitha.", ["fit", "nahi"]),
 (27.16, 28.96, "Phir 1948 mein,", ["1948"]), (29.04, 30.8, "Shivalik ki pahadiyon ke neeche,", ["Shivalik"]),
 (30.88, 32.32, "nayi zameen chuni gayi...", []), (32.36, 34.48, "lagbhag 50 gaon ki zameen.", ["50", "gaon"]),
 (34.56, 37.04, "Naam mila paas ke Chandi Mandir se.", ["Chandi", "Mandir"]), (37.08, 39.84, "Chandi + Garh... yaani kila.", ["Garh...", "kila."]),
 (39.88, 41.92, "Nehru chahte the ek aisa sheher,", ["Nehru"]), (41.96, 44.32, "jo purani rivayaton se azaad ho.", ["azaad"]),
 (44.48, 47.04, "Plan bana... 5 lakh logon ke liye.", ["5", "lakh"]), (47.12, 49.52, "Aur 7 October 1953 ko,", ["7", "October", "1953"]),
 (49.76, 53.12, "President Rajendra Prasad ne Chandigarh ka udghaatan kiya.", ["Rajendra", "Prasad"]),
 (53.16, 54.56, "Par twist ye hai...", ["twist"]), (54.6, 58.48, "Chandigarh ka pehla plan, Le Corbusier ne banaya hi nahi tha.", ["Le", "Corbusier"]),
 (58.52, 60.6, "Agle episode mein. Follow karo.", ["Follow"])]

def subtitle(fr, t):
    for s0, s1, txt, hl in CUES:
        if s0 - 0.05 <= t <= s1 + 0.12:
            a = ease((t - s0 + 0.05) / 0.15) * (1 - ease((t - s1) / 0.12))
            f = F(IK, 62); d = ImageDraw.Draw(fr)
            words = txt.split(); lines, cur = [], []
            for w in words:
                test = " ".join(cur + [w])
                if d.textlength(test, font=f) > 900 and cur: lines.append(cur); cur = [w]
                else: cur.append(w)
            lines.append(cur)
            base_y = 1390 if 20.3 < t < 27.2 else 1235
            y0 = base_y - (len(lines) - 1) * 40 + (1 - a) * 18
            for li, ln in enumerate(lines):
                tw = d.textlength(" ".join(ln), font=f); x = W / 2 - tw / 2; y = y0 + li * 80
                for w in ln:
                    col = GOLD if w in hl else WHITE
                    d.text((x, y), w, font=f, fill=col + (int(255 * a),), stroke_width=7, stroke_fill=(0, 0, 0, int(230 * a)))
                    x += d.textlength(w + " ", font=f)
            return

def header(fr, t):
    d = ImageDraw.Draw(fr); f = F(IK, 34); f2 = F(IB, 34)
    s1 = "CHANDIGARH DECODED"; w1 = d.textlength(s1, font=f)
    x = 60; y = 236
    d.rounded_rectangle([x, y, x + w1 + 40, y + 58], 12, fill=GOLD + (255,))
    d.text((x + 20, y + 9), s1, font=f, fill=INK)
    s2 = "EP 01"; w2 = d.textlength(s2, font=f2)
    d.rounded_rectangle([x + w1 + 52, y, x + w1 + 52 + w2 + 36, y + 58], 12, fill=(10, 12, 18, 200))
    d.text((x + w1 + 70, y + 9), s2, font=f2, fill=WHITE)

def credit_line(fr, s):
    d = ImageDraw.Draw(fr); d.text((62, 306), s, font=F(IS, 22), fill=(235, 235, 235, 190), stroke_width=2, stroke_fill=(0, 0, 0, 160))

# ---------------- camera path ----------------
P = dict(LAH=(31.5497, 74.3436), AMR=(31.6340, 74.8723), JAL=(31.3260, 75.5762), LDH=(30.9010, 75.8573),
         AMB=(30.3782, 76.7767), SHI=(31.1048, 77.1734), CHD=(30.7333, 76.7794), CAP=(30.7590, 76.8040),
         CMA=(30.7220, 76.8840), SHV=(30.835, 76.930), SUK=(30.7421, 76.8188))
ANG = math.radians(-37)
KEYS = [  # t, lat, lon, width_km, angle
 (0.0, 31.35, 74.55, 200, 0), (2.9, 31.30, 74.70, 200, 0), (4.3, 31.0, 75.60, 200, 0),
 (6.3, 30.80, 76.70, 28, 0), (8.15, 30.738, 76.790, 8.0, ANG),
 (8.16, 31.35, 74.85, 170, 0), (11.6, 31.30, 74.95, 160, 0),
 (13.0, 31.05, 75.40, 200, 0), (16.6, 31.02, 75.55, 200, 0),
 (17.6, 31.40, 76.80, 150, 0), (20.3, 31.42, 76.85, 140, 0),
 (21.4, 30.90, 75.83, 210, 0), (27.1, 30.90, 75.84, 210, 0),
 (27.12, 30.80, 76.82, 30, 0), (34.3, 30.765, 76.83, 22, 0),
 (35.6, 30.735, 76.865, 13, 0), (39.6, 30.730, 76.865, 11.5, 0),
 (41.2, 30.742, 76.786, 8.6, ANG * 0.6), (44.3, 30.741, 76.788, 8.2, ANG),
 (47.0, 30.742, 76.790, 7.6, ANG), (50.0, 30.752, 76.800, 5.0, ANG),
 (53.1, 30.757, 76.804, 3.2, ANG), (58.5, 30.7585, 76.8045, 2.2, ANG), (63.0, 30.7588, 76.8048, 1.9, ANG)]

def camera(t):
    for i in range(len(KEYS) - 1):
        t0, *a = KEYS[i]; t1, *b = KEYS[i + 1]
        if t0 <= t <= t1:
            u = (t - t0) / (t1 - t0) if t1 > t0 else 1
            if t1 - t0 < 0.05: return tuple(b)
            k = eio(u)
            lw = math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * k
            return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, math.exp(lw), a[3] + (b[3] - a[3]) * k)
    return tuple(KEYS[-1][1:])

def flash(t):
    v = 0
    for c in (8.16, 27.12):
        if c <= t < c + 0.35: v = max(v, 1 - (t - c) / 0.35)
    return v

# ---------------- frame ----------------
def clamp(cam):
    lat, lon, wkm, ang = cam
    if wkm > 40:
        mw = portrait_max_width(PUN, lat) * 0.97
        wkm = min(wkm, mw)
        cx, cy = PUN.px(lat, lon); s = wkm * 1000 / PUN.mpp(lat) / W
        hh = H / 2 * s; hw = W / 2 * s; iw, ih = PUN.img.size
        cy = min(max(cy, hh + 2), ih - hh - 2); cx = min(max(cx, hw + 2), iw - hw - 2)
        n = 2 ** PUN.z; x = cx / 256 + PUN.x0; y = cy / 256 + PUN.y0
        lon = x / n * 360 - 180; lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
    return (lat, lon, wkm, ang)

def frame(t):
    cam = clamp(camera(t)); lat, lon, wkm, ang = cam
    im, a_chd = base_frame(cam)
    dark = 0.78
    if t > 58.4: dark = 0.78 - 0.45 * ease((t - 58.4) / 0.6)
    a = grade(im, dark)
    # road glow on Chandigarh layer
    glow_amt = 0
    if 6.4 <= t < 8.16: glow_amt = ease((t - 6.4) / 1.4)
    if 27.12 <= t < 34.5: glow_amt = 0.35 * ease((t - 29) / 1.5)
    if t >= 39.9: glow_amt = 0.55 + 0.45 * ease((t - 44.4) / 1.2)
    if glow_amt > 0:
        rev = 9999
        if 6.4 <= t < 8.16: rev = 30 + 255 * ease((t - 6.4) / 1.6)
        if 44.4 <= t < 47: rev = 40 + 220 * ease((t - 44.4) / 2.2)
        lay = TRI if wkm > portrait_max_width(CHD, lat) else CHD
        cam_chd = cam
        m = np.asarray(sample(CHD, cam_chd, ROAD)).astype(np.float32) / 255
        g = np.asarray(sample(CHD, cam_chd, ROADG)).astype(np.float32) / 255
        if rev < 9999:
            dm = np.asarray(sample(CHD, cam_chd, DIST)).astype(np.float32)
            rm = np.clip((rev - dm) / 18, 0, 1); m *= rm; g *= rm
        k = glow_amt
        col = np.array(GOLD, np.float32)
        a = a * (1 - 0.55 * np.clip(m, 0, 1)[..., None] * k) + col * (m * 0.95 + g * 1.6)[..., None] * k
    # punjab boundary overlay
    if t < 27.12 and wkm > 120:
        ref = sample(REF, cam)
        ra = np.asarray(ref).astype(np.float32)
        al = ra[..., 3:4] / 255 * 0.55
        a = a * (1 - al) + ra[..., :3] * al
    gi = GRAIN[int(t * FPS) % 6]
    a += np.repeat(np.repeat(gi, 2, 0), 2, 1)[..., None]
    fl = flash(t)
    if fl: a = a + (255 - a) * fl * 0.85
    fr = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    def S(key): return to_screen(PUN, cam, *P[key])
    # --- scene overlays
    if t < 4.3:
        x, y = S("LAH"); pin(ov, x, y, "LAHORE", 1.9, t, sub="Punjab ki capital", side=1) if t > 1.5 else None
    if 8.16 <= t < 11.64:
        x, y = S("LAH"); pin(ov, x, y, "LAHORE", 8.9, t, color=RED if t > 9.64 else GOLD, sub="PAKISTAN" if t > 9.64 else None)
        x, y = S("AMR"); pin(ov, x, y, "Amritsar", 10.3, t, color=(200, 200, 200))
    if 11.64 <= t < 16.76:
        x, y = S("LAH"); pin(ov, x, y, "LAHORE", 11.0, t, color=RED, side=-1)
    if 16.7 <= t < 20.44:
        x, y = S("SHI"); pin(ov, x, y, "SHIMLA", 17.7, t, side=-1)
    if 20.44 <= t < 27.12:
        for i, (k, t0) in enumerate([("AMR", 20.44), ("JAL", 21.32), ("LDH", 22.2), ("AMB", 23.08)]):
            x, y = S(k); pin(ov, x, y, {"AMR": "Amritsar", "JAL": "Jalandhar", "LDH": "Ludhiana", "AMB": "Ambala"}[k], t0, t, side=-1 if k == "AMB" else 1)
            cross(ov, x, y, 25.4 + i * 0.25, t)
    if 27.12 <= t < 34.5:
        x, y = to_screen(TRI, cam, *P["SHV"]); pin(ov, x, y, "SHIVALIK", 29.0, t, color=(150, 230, 160), side=-1)
        x, y = to_screen(TRI, cam, *P["CHD"]); pin(ov, x, y, "Naya site", 30.9, t, sub="1948")
    if 34.5 <= t < 39.9:
        x, y = to_screen(TRI, cam, *P["CMA"]); pin(ov, x, y, "CHANDI MANDIR", 35.8, t, side=-1)
    fr.alpha_composite(ov)
    # cards and titles
    if t < 4.35: big(fr, "1947", 690, 0.0, 4.3, t, size=300, color=WHITE)
    if 5.6 <= t < 8.2: big(fr, "NAYA SHEHER", 430, 5.6, 8.15, t, size=190)
    if 13.1 <= t < 16.76: big(fr, "CAPITAL ?", 420, 13.2, 16.7, t, size=210, color=WHITE, sub="Indian Punjab ke paas koi nahi", subcolor=GOLD)
    card(fr, "ph_shimla.jpg", W / 2 + 30, 560, 620, 420, "SHIMLA  ·  temporary capital", "Photo: ShashankSharma2511, CC BY 3.0", 18.2, 20.4, t, rot=3)
    if 25.3 <= t < 27.12: big(fr, "KOI FIT NAHI", 430, 25.4, 27.1, t, size=180, color=RED)
    if 32.3 <= t < 34.5: big(fr, "~50 GAON", 420, 32.36, 34.45, t, size=220, sub="ki zameen par bana sheher")
    card(fr, "ph_chandimandir.jpg", W / 2 - 20, 350, 620, 430, "Chandi Mandir", "Photo: Pankajkukreti03, CC BY-SA 4.0", 36.0, 39.85, t, rot=-3)
    if 37.6 <= t < 39.9: big(fr, "CHANDI + GARH", 905, 37.6, 39.85, t, size=120, sub="garh = kila")
    card(fr, "ph_nehru.jpg", W / 2, 360, 440, 560, "Jawaharlal Nehru", "Photo: public domain", 40.0, 44.4, t, rot=2, gray=True)
    if 44.5 <= t < 47.1:
        a = env(t, 44.5, 47.05, 0.25, 0.25); n = int(500000 * ease((t - 45.3) / 1.0))
        s = f"{n:,}".replace(",", "X")
        s = ("{:,}".format(n))
        ind = str(n)[::-1]; parts = [ind[:3]] + [ind[i:i+2] for i in range(3, len(ind), 2)]
        s = ",".join(parts)[::-1]
        big(fr, s, 420, 44.5, 47.05, t, size=230, sub="logon ke liye plan")
    if 47.2 <= t < 53.2: big(fr, "7 OCT 1953", 360, 47.3, 49.7, t, size=200, color=WHITE, sub="Udghaatan", subcolor=GOLD)
    card(fr, "ph_prasad.jpg", W / 2, 330, 460, 560, "Dr. Rajendra Prasad", "Photo: public domain", 49.7, 53.15, t, rot=-2, gray=True)
    card(fr, "ph_assembly.jpg", W / 2, 350, 700, 440, "Palace of Assembly, Capitol Complex", "Photo: UnpetitproleX, CC BY-SA 4.0", 53.3, 58.5, t, rot=2)
    if t >= 58.4:
        a = ease((t - 58.4) / 0.5); d = ImageDraw.Draw(fr)
        big(fr, "EPISODE 02", 470, 58.5, 64, t, size=150, color=WHITE)
        text_center(d, W / 2, 680 + (1 - a) * 30, "Chandigarh ka pehla plan", F(IK, 64), GOLD + (int(255 * a),), 4, (0, 0, 0, 255))
        text_center(d, W / 2, 760 + (1 - a) * 30, "kisne banaya tha?", F(IK, 64), GOLD + (int(255 * a),), 4, (0, 0, 0, 255))
        b = ease((t - 59.3) / 0.4)
        if b > 0:
            fw = F(IK, 54); s = "FOLLOW  @strugglingarchistudent"; tw = d.textlength(s, font=fw)
            d.rounded_rectangle([W / 2 - tw / 2 - 40, 930, W / 2 + tw / 2 + 40, 1030], 50, fill=(255, 255, 255, int(255 * b)))
            text_center(d, W / 2, 950, s, fw, INK + (int(255 * b),))
        cq = ease((t - 60.0) / 0.4)
        if cq > 0:
            text_center(d, W / 2, 1085, "Comment karo:", F(IB, 46), (225, 225, 225, int(255 * cq)), 4, (0, 0, 0, 255))
            text_center(d, W / 2, 1145, "Tum kaunse sector mein rehte ho?", F(IK, 58), GOLD + (int(255 * cq),), 5, (0, 0, 0, 255))
    subtitle(fr, t)
    header(fr, t)
    credit_line(fr, "Imagery: Esri, Maxar, Earthstar Geographics" + ("" if t < 27 else ""))
    return fr.convert("RGB")

DUR = 63.0

def render(name, t0, t1):
    n0, n1 = round(t0 * FPS), round(t1 * FPS)
    tmp = OUT + name + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n0, n1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, OUT + name + ".mp4")

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for t in [float(x) for x in sys.argv[2:]]:
            frame(t).save(OUT + f"st_{t:05.2f}.jpg", quality=88)
    else:
        i, n = int(sys.argv[2]), int(sys.argv[3])
        edges = [round(DUR * k / n * FPS) / FPS for k in range(n + 1)]
        render(f"part{i:02d}", edges[i], edges[i + 1])
