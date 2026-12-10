"""Plot to Plan reel (pp) builder: Blender plates -> edge pass -> 2D overlays/HUD/captions -> own music+SFX -> mp4.
python3 studio/engine/reel_pp.py studio/reels/pp01.json <workdir> <out.mp4>
Spec (studio/reels/ppNN.json): plan_py, plan_json, no, keyword, captions [[t, text, keyword]], tags, readouts, end card."""
import sys, os, json, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import reel_post

W, H, FPS, SR = 1080, 1920, 30, 48000
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FD = os.path.join(ROOT, "pipeline", "fonts")
INTER = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
SERIF = os.path.join(FD, "InstrumentSerif-Italic.ttf")
MONO = os.path.join(FD, "JetBrainsMono.ttf")
DJV = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
_FC = {}


def F(p, s, var=None):
    k = (p, s, var)
    if k not in _FC:
        f = ImageFont.truetype(p, s)
        if var:
            try: f.set_variation_by_name(var)
            except Exception: pass
        _FC[k] = f
    return _FC[k]


def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
PAPER, NIGHT, INK, INK_N, MUTED, MUTED_N, ACC, ACC_N = map(rgb, ["#F1ECE3", "#10151B", "#2B2824", "#C9CED6", "#8C857A", "#6E7682", "#C8553D", "#E07A5F"])
clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
ease = lambda t: 1 - (1 - clamp(t)) ** 3
eio = lambda t: (lambda u: 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2)(clamp(t))


# ------------------------------------------------------------------ plates
def render_plates(spec, J, wd):
    D = J["plot"]["D"]
    FFX = dict(ff=1, ffoff=spec["ff"]["off"], ffwalls=1, fffurn=1) if spec.get("ff") else {}
    states = [dict(name="empty", walls=0, furn=0, floors=0, slab=0),
              dict(name="slab", walls=0, furn=0, floors=1, slab=1),
              dict(name="walls", walls=1, furn=0),
              dict(name="day", walls=1, furn=1, people=1, **FFX),
              dict(name="ndark", walls=1, furn=1, people=1, night=1, lit=0, **FFX),
              dict(name="nlit", walls=1, furn=1, people=1, night=1, lit=1, **FFX)]
    NL = 0
    if spec.get("ff"):   # first floor: walls rise on the GF (closed box), then the whole floor lifts to the exploded view
        states.append(dict(name="ffwalls", walls=1, furn=0, ff=1, ffoff=spec["ff"]["off"], ffwalls=1, fffurn=0))
        NL = 60
        for i in range(NL):
            t = i / (NL - 1); a = clamp(t / 0.45); b = ease((t - 0.45) / 0.55)
            states.append(dict(name="lift%03d" % i, walls=1, furn=0, ff=1, ffoff=spec["ff"]["off"] * b,
                               ffwalls=[ease((a - k * 0.08) / 0.6) for k in range(6)], fffurn=0))
    NR = 54  # wall rise frames (1.8 s)
    for i in range(NR):
        t = i / (NR - 1)
        states.append(dict(name="rise%03d" % i, walls=[ease((t * 1.0 - k * 0.09) / 0.55) for k in range(6)], furn=0))
    NF = 27
    for i in range(NF):
        states.append(dict(name="furn%03d" % i, walls=1, furn=ease(i / (NF - 1)), people=0, **dict(FFX, fffurn=ease(i / (NF - 1))) if FFX else {}))
    sp = os.path.join(wd, "states.json"); json.dump(states, open(sp, "w"))
    if not os.path.exists(os.path.join(wd, "plates", "furn%03d.exr" % (NF - 1))):
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "reel_blender.py"), spec["plan_json"], sp, os.path.join(wd, "plates")], check=True,
                       stdout=subprocess.DEVNULL, env=dict(os.environ, **{k: str(v) for k, v in spec.get("cam_env", {}).items()}))
    cache = {}
    def plate(name, night=False):
        if name not in cache:
            png = os.path.join(wd, "plates", name + ".png")
            if not os.path.exists(png):
                Image.fromarray(reel_post.frame(os.path.join(wd, "plates", name + ".exr"), ink=INK_N if night else INK, ink_a=0.5 if night else 0.62)).save(png)
            cache[name] = Image.open(png).convert("RGB")
            if len(cache) > 12: cache.pop(next(iter(cache)))
        return cache[name]
    cam = json.load(open(os.path.join(wd, "plates", "cam.json")))
    plate.NL = NL
    return plate, NR, NF, cam


# ------------------------------------------------------------------ helpers
class Cam:
    def __init__(self, c): self.c = c
    def __call__(self, x, y, z=0):
        c = self.c; return (c["o"][0] + x * c["ax"][0] + y * c["ay"][0] + z * c["az"][0], c["o"][1] + x * c["ax"][1] + y * c["ay"][1] + z * c["az"][1])


def dashed(d, a, b, col, w=3, on=18, off=12, frac=1.0):
    L = math.dist(a, b) * frac; ux, uy = (b[0] - a[0]) / max(1e-6, math.dist(a, b)), (b[1] - a[1]) / max(1e-6, math.dist(a, b))
    s = 0
    while s < L:
        e = min(L, s + on); d.line([(a[0] + ux * s, a[1] + uy * s), (a[0] + ux * e, a[1] + uy * e)], fill=col, width=w); s += on + off


def partial_poly(d, pts, frac, col, w):
    segs = list(zip(pts, pts[1:] + pts[:1])); tot = sum(math.dist(a, b) for a, b in segs); left = tot * frac
    for a, b in segs:
        l = math.dist(a, b)
        if left <= 0: break
        f = min(1, left / l); d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=col, width=w); left -= l


def chip(d, xy, text, f, bg, fg, pad=(14, 8), anchor="mm", alpha=255):
    x, y = xy; tw = d.textlength(text, font=f); th = f.size
    bx = {"mm": x - tw / 2 - pad[0], "lm": x - pad[0]}[anchor]
    d.rounded_rectangle([bx, y - th / 2 - pad[1], bx + tw + 2 * pad[0], y + th / 2 + pad[1]], radius=6, fill=bg + (alpha,))
    d.text((bx + pad[0], y), text, font=f, fill=fg + (alpha,), anchor="lm")


# ------------------------------------------------------------------ captions (word by word)
def caption_words(caps):
    out = []
    for t0, text, kw in caps:
        words = text.split(); t = t0; ws = []
        for w_ in words:
            ws.append((t, w_, kw is not None and w_.strip(".,!?:").lower() == kw.lower()))
            t += 0.26 + (0.35 if w_.endswith(",") else 0.6 if w_[-1] in ".!?" else 0)
        out.append((t0, ws, t + 0.9))
    return out


def draw_caption(img, d, t, CW, night, end_by):
    col = (245, 242, 236) if night else INK; acc = ACC_N if night else ACC
    for i, (t0, ws, t_end) in enumerate(CW):
        nxt = CW[i + 1][0] if i + 1 < len(CW) else 1e9
        t_end = min(max(t_end, ws[-1][0] + 1.0), nxt - 0.05, end_by)
        if not (t0 <= t < t_end + 0.2): continue
        fade = 1 - clamp((t - t_end) / 0.2)
        fi, fk = F(INTER, 60), F(SERIF, 72)
        x, y = 72, 1250; lines = [[]]; lw = 0
        for (tw, w_, k) in ws:
            f = fk if k else fi; wl = d.textlength(w_ + " ", font=f)
            if lw + wl > 900 and lines[-1]: lines.append([]); lw = 0
            lines[-1].append((tw, w_, k, wl)); lw += wl
        y0 = y - (len(lines) - 1) * 74
        for li, line in enumerate(lines):
            xx = x
            for (tw, w_, k, wl) in line:
                a = clamp((t - tw) / (4 / FPS)) * fade
                if a > 0:
                    rise = (1 - a) * 6
                    c = acc if k else col
                    d.text((xx, y0 + li * 74 + rise), w_, font=fk if k else fi, fill=c + (int(255 * a),), anchor="ls")
                xx += wl


# ------------------------------------------------------------------ HUD
def hud(d, t, spec, night, chap_idx, chap_frac, readout):
    ink = INK_N if night else INK; mut = MUTED_N if night else MUTED; acc = ACC_N if night else ACC
    m26 = F(MONO, 26, b"Medium"); m44 = F(MONO, 44, b"Medium"); m20 = F(MONO, 20, b"Regular"); m30 = F(MONO, 30, b"Medium")
    d.text((72, 140), "THE ARCH STUDIO", font=m26, fill=ink + (255,), anchor="ls")
    d.text((72, 176), f"PLOT TO PLAN Nº{spec['no']:02d}", font=m26, fill=mut + (255,), anchor="ls")
    if readout:
        lab, val = readout[0], readout[1]
        d.text((1008, 140), lab, font=m26, fill=mut + (255,), anchor="rs")
        d.text((1008, 192), val, font=m44, fill=ink + (255,), anchor="rs")
        if len(readout) > 2: d.text((1008, 228), readout[2], font=F(MONO, 22, b"Medium"), fill=acc + (255,), anchor="rs")
    # chapter label + scale-bar progress
    chaps = spec["chapters"]
    if chap_idx is not None and 0 <= chap_idx < len(chaps):
        d.text((72, 1400), f"{chap_idx + 1:02d} — {chaps[chap_idx]}", font=m30, fill=acc + (255,), anchor="ls")
    x0, x1, y = 72, 1008, 1440; n = len(chaps); sw = (x1 - x0) / n
    for i in range(n):
        a, b = x0 + i * sw, x0 + (i + 1) * sw
        d.rectangle([a, y, b, y + 12], outline=ink + (200,), width=2)
        if chap_idx is not None and (i < chap_idx or chap_idx >= n):
            d.rectangle([a, y, b, y + 12], fill=ink + (230,))
        elif chap_idx == i:
            d.rectangle([a, y, a + (b - a) * chap_frac, y + 12], fill=acc + (255,))
    for i in range(n + 1):
        d.text((x0 + i * sw, y + 38), str(i * 5), font=m20, fill=mut + (255,), anchor="ms")
    d.text((x1 + 0, y + 38), "", font=m20)
    d.text((540, 1560), "CONCEPT DESIGN · NOT A CLIENT PROJECT", font=m20, fill=mut + (170,), anchor="ms")


# ------------------------------------------------------------------ main compose
def compose(spec, wd, out):
    J = json.load(open(spec["plan_json"]))
    plate, NR, NF, camj = render_plates(spec, J, wd)
    cam = Cam(camj); PW, PH = camj["res"]
    Wp, Dp = J["plot"]["W"], J["plot"]["D"]; sb = J["plot"]["setbacks"]  # front, rear, left, right (mm)
    T = dict(spec["timeline"])
    if "first floor" in T: T["upper"] = T["first floor"]
    CW = caption_words(spec["captions"])
    from sheets import EXT  # noqa
    import reel_elev
    elev = reel_elev.cards(spec["plan_py"], os.path.join(wd, "elev"), px_w=980)
    elev_im = {k: Image.open(v).convert("RGBA") for k, v in elev.items()}
    for k, im in list(elev_im.items()):   # G+1 cards are taller: keep them above the style list (y < 930)
        bb = im.getbbox() or (0, 0, im.width, im.height); im = im.crop((0, bb[1], im.width, bb[3]))
        if im.height > 660: im = im.resize((int(im.width * 660 / im.height), 660), Image.LANCZOS)
        elev_im[k] = im
    dur = T["end"][1]; N = int(dur * FPS)
    # zone helper (east road: +x north, +y west) -> generic from json rooms
    FAC = {"E": ((0, 1), (-1, 0)), "N": ((-1, 0), (0, -1)), "W": ((0, -1), (1, 0)), "S": ((1, 0), (0, 1))}[J["plot"].get("facing", "E")]
    def zone_xy(z):
        e = 1 if "E" in z else -1 if "W" in z else 0; n_ = 1 if "N" in z else -1 if "S" in z else 0
        (ux, uy) = FAC; fx = e * ux[0] + n_ * ux[1]; fy = e * uy[0] + n_ * uy[1]
        return (Wp / 2 * (1 + fx * 2 / 3), Dp / 2 * (1 + fy * 2 / 3))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", os.path.join(wd, "video.mp4")], stdin=subprocess.PIPE)
    sfx = []  # (t, kind)
    PREV = [float(x) for x in os.environ.get("PREVIEW", "").split(",") if x]
    for fi in ([int(x * FPS) for x in PREV] if PREV else range(N)):
        t = fi / FPS
        chap = None; cf = 0; night = False; readout = None
        for k, name in enumerate(spec["chapters"]):
            a, b = T[name.lower()]
            if a <= t < b: chap, cf = k, (t - a) / (b - a)
        if t >= T["end"][0]: chap = len(spec["chapters"])
        # ---------------- base picture (plate space)
        if t < T["hook"][1]:
            base = plate("nlit", True).copy(); night = True; readout = ("BUILT-UP", f"{J['area']['builtup_enclosed_sqft']:,} SQ FT")
        elif t < T["plot"][1]:
            base = plate("empty").copy(); readout = ("PLOT", f"{int(J['area']['plot_sqft'] * ease((t - T['plot'][0]) / 1.6)):,} SQ FT")
        elif t < T["vastu"][1]:
            base = plate("slab").copy(); readout = ("VASTU (HONEST)", f"{J['vastu']['met']}/{J['vastu']['n']} MET", spec["vastu_why_short"])
        elif t < T["walls"][1]:
            a = T["walls"][0] + 0.3; k = int(clamp((t - a) / (NR / FPS)) * (NR - 1))
            base = plate("rise%03d" % k).copy() if t < a + NR / FPS else plate("walls").copy()
            readout = ("BUILT-UP", f"{int((J['area']['levels'][0]['builtup_sqft'] if spec.get('ff') else J['area']['builtup_enclosed_sqft']) * ease((t - a) / 2.0)):,} SQ FT", "GROUND FLOOR" if spec.get("ff") else "")
        elif "upper" in T and t < T["upper"][1]:
            a = T["upper"][0] + 0.2; NLf = plate.NL; k = int(clamp((t - a) / (NLf / FPS)) * (NLf - 1))
            base = plate("lift%03d" % k).copy() if t < a + NLf / FPS else plate("lift%03d" % (NLf - 1)).copy()
            lv = J["area"]["levels"]
            readout = ("BUILT-UP", f"{int(lv[0]['builtup_sqft'] + lv[1]['builtup_sqft'] * ease((t - a) / 1.6)):,} SQ FT", "G + 1")
        elif t < T["life"][1]:
            a = T["life"][0] + 0.2; k = int(clamp((t - a) / (NF / FPS)) * (NF - 1))
            base = plate("furn%03d" % k).copy() if t < a + NF / FPS else plate("day").copy()
            readout = ("COVERAGE", f"{J['area']['coverage_pct']:.0f}%")
        elif t < T["light"][1]:
            a = T["light"][0]
            if t < a + 1.2: base = plate("day").copy()
            elif t < a + 1.6: base = Image.blend(plate("day"), plate("ndark", True), (t - a - 1.2) / 0.4); night = (t - a) > 1.4
            else:
                night = True; base = plate("ndark", True).copy(); lit = plate("nlit", True)
                fr = clamp((t - a - 1.7) / 1.6)
                mask = Image.new("L", (PW, PH), 0); md = ImageDraw.Draw(mask)
                md.rectangle([0, 0, PW * fr * 1.1, PH], fill=255); mask = mask.filter(ImageFilter.GaussianBlur(60))
                base.paste(lit, (0, 0), mask)
                # warm glow
                if fr > 0:
                    g = np.asarray(base).astype(np.float32); m = (np.abs(g[..., 0] - 244) < 30) & (np.abs(g[..., 1] - 184) < 40) & (g[..., 2] < 140)
                    gl = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))
                    ga = np.asarray(gl).astype(np.float32)[..., None] / 255 * 0.55 * fr
                    g = g * (1 - ga) + np.array([244, 184, 96], np.float32) * ga; base = Image.fromarray(g.clip(0, 255).astype(np.uint8))
            readout = ("DAYLIGHT", "NBC 1/10 MET")
        else:
            base = Image.new("RGB", (PW, PH), PAPER)
        ov = Image.new("RGBA", (PW, PH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        # ---------------- overlays in plate space
        if T["plot"][0] <= t < T["plot"][1]:
            a = T["plot"][0]; fr = ease((t - a) / 0.8)
            pts = [cam(0, 0), cam(Wp, 0), cam(Wp, Dp), cam(0, Dp)]
            partial_poly(od, pts, fr, INK + (255,), 5)
            if t > a + 0.9:
                sbp = [cam(sb[2], sb[0]), cam(Wp - sb[3], sb[0]), cam(Wp - sb[3], Dp - sb[1]), cam(sb[2], Dp - sb[1]), cam(sb[2], sb[0])]
                for p, q in zip(sbp, sbp[1:]): dashed(od, p, q, ACC + (220,), 3, frac=ease((t - a - 0.9) / 0.6))
            m28 = F(MONO, 30, b"Medium")
            if t > a + 1.0:
                al = int(255 * ease((t - a - 1.0) / 0.3))
                p = cam(Wp / 2, -900); chip(od, p, spec["plot_w_label"], m28, PAPER, INK, alpha=al)
                p = cam(Wp + 1100, Dp / 2); chip(od, p, spec["plot_d_label"], m28, PAPER, INK, alpha=al)
            if t > a + 1.4:
                al = int(255 * ease((t - a - 1.4) / 0.3)); p = cam(Wp / 2, -2500); chip(od, p, spec["road_label"], F(MONO, 30, b"Bold"), INK, PAPER, alpha=al)
            if t > a + 1.8:  # north arrow
                al = int(255 * ease((t - a - 1.8) / 0.3)); c = cam(-1800, Dp + 1200); n_ = cam(-1800 + 1600, Dp + 1200)
                od.line([c, n_], fill=INK + (al,), width=5); vx, vy = n_[0] - c[0], n_[1] - c[1]; L = math.hypot(vx, vy); ux, uy = vx / L, vy / L
                od.polygon([n_, (n_[0] - ux * 26 - uy * 14, n_[1] - uy * 26 + ux * 14), (n_[0] - ux * 26 + uy * 14, n_[1] - uy * 26 - ux * 14)], fill=INK + (al,))
                od.text((n_[0] + ux * 30, n_[1] + uy * 30), "N", font=F(MONO, 34, b"Bold"), fill=INK + (al,), anchor="mm")
            if t > a + 0.9: sfx.append((t, "scratch")) if abs(t - (a + 0.9)) < 0.5 / FPS else None
            if fi == int(a * FPS): sfx.append((t, "scratch"))
        if T["vastu"][0] <= t < T["vastu"][1]:
            a = T["vastu"][0]; g = ease((t - a) / 0.9)
            cx, cy = Wp / 2, Dp / 2
            for i in range(4):
                xx = Wp * i / 3; yy = Dp * i / 3
                od.line([cam(xx, cy - Dp / 2 * g), cam(xx, cy + Dp / 2 * g)], fill=ACC + (230,), width=3)
                od.line([cam(cx - Wp / 2 * g, yy), cam(cx + Wp / 2 * g, yy)], fill=ACC + (230,), width=3)
            # centre (Brahmasthan) tint
            if g > 0.5:
                c4 = [cam(Wp / 3, Dp / 3, 160), cam(2 * Wp / 3, Dp / 3, 160), cam(2 * Wp / 3, 2 * Dp / 3, 160), cam(Wp / 3, 2 * Dp / 3, 160)]
                od.polygon(c4, fill=ACC + (int(40 * (g - 0.5) * 2),))
            m24 = F(DJV, 25)
            for k, (zone, lab, ok) in enumerate(spec["vastu_tags"]):
                tt = a + 1.0 + k * 0.45
                if t < tt: continue
                if abs(t - tt) < 0.5 / FPS: sfx.append((t, "tink"))
                al = int(255 * ease((t - tt) / (4 / FPS)))
                x, y = zone_xy(zone); p = cam(x, y, 160)
                chip(od, (p[0], p[1] - 6 * (1 - al / 255)), ("✓ " if ok else "✗ ") + lab, m24, ACC if ok else INK, PAPER, alpha=al)
        if T["walls"][0] <= t < T["walls"][1]:
            a = T["walls"][0] + 0.3
            for k in range(6):
                if abs(t - (a + k * 0.09 * NR / FPS * 1.0 + 0.15)) < 0.5 / FPS: sfx.append((t, "thud"))
            if t > a + NR / FPS + 0.2:
                for k, (x, y, lab) in enumerate(spec["wall_tags"]):
                    tt = a + NR / FPS + 0.2 + k * 0.5
                    if t < tt: continue
                    if abs(t - tt) < 0.5 / FPS: sfx.append((t, "tink"))
                    al = int(255 * ease((t - tt) / (4 / FPS))); p = cam(x, y, 3300)
                    chip(od, p, lab, F(MONO, 26, b"Bold"), INK, PAPER, alpha=al)
        if "upper" in T and T["upper"][0] <= t < T["upper"][1]:
            a = T["upper"][0] + 0.2; NLf = plate.NL
            if abs(t - (a + 0.45 * NLf / FPS)) < 0.5 / FPS: sfx.append((t, "sweep"))
            if abs(t - (a + 0.1)) < 0.5 / FPS: sfx.append((t, "thud"))
            if t > a + NLf / FPS + 0.2:
                for k, tg in enumerate(spec["ff_tags"]):
                    x, y, z, lab = tg; tt = a + NLf / FPS + 0.2 + k * 0.55
                    if t < tt: continue
                    if abs(t - tt) < 0.5 / FPS: sfx.append((t, "tink"))
                    al = int(255 * ease((t - tt) / (4 / FPS))); p = cam(x, y, z)
                    chip(od, p, lab, F(MONO, 26, b"Bold"), ACC if k == 0 else INK, PAPER, alpha=al)
        if T["life"][0] <= t < T["life"][1]:
            a = T["life"][0] + 0.2
            if abs(t - a) < 0.5 / FPS: sfx.append((t, "drop"))
            if t > a + NF / FPS + 0.3:
                for k, (x, y, lab) in enumerate(spec["life_tags"]):
                    tt = a + NF / FPS + 0.3 + k * 0.6
                    if t < tt: continue
                    if abs(t - tt) < 0.5 / FPS: sfx.append((t, "tink"))
                    al = int(255 * ease((t - tt) / (4 / FPS))); p = cam(x, y, LZ[k] if (LZ := spec.get("life_z")) else 3300)
                    chip(od, p, lab, F(MONO, 26, b"Bold"), ACC, PAPER, alpha=al)
        if T["light"][0] <= t < T["light"][1] and abs(t - (T["light"][0] + 1.2)) < 0.5 / FPS: sfx.append((t, "sweep"))
        base = Image.alpha_composite(base.convert("RGBA"), ov).convert("RGB")
        # ---------------- camera push (2D) + crop to 1080x1920
        z = 1.0 + 0.06 * ((t % 10) / 10) if t < T["face"][0] else 1.0
        if t < T["hook"][1]: z = 1.08 - 0.05 * (t / T["hook"][1])
        cw, ch = W * (PW / W) / (PW / W) / z, H / z
        cw = W / z; ch = H / z
        cx0 = (PW - cw) / 2; cy0 = (PH - ch) / 2 - 40
        frame = base.crop((int(cx0), int(cy0), int(cx0 + cw), int(cy0 + ch))).resize((W, H), Image.BICUBIC) if t < T["face"][0] else base.crop(((PW - W) // 2, (PH - H) // 2, (PW - W) // 2 + W, (PH - H) // 2 + H))
        # caption scrim: paper/night gradient so text never sits on model lines
        if t < T["face"][0]:
            if not hasattr(compose, "_scr"):
                g = np.clip((np.arange(H) - 1060) / 140, 0, 1) * 0.9
                compose._scr = {k: Image.fromarray(np.dstack([np.tile(np.array(c, np.uint8), (H, W, 1)), np.tile((g * 255).astype(np.uint8)[:, None], (1, W))[..., None]]).astype(np.uint8), "RGBA") for k, c in (("d", PAPER), ("n", NIGHT))}
            frame = Image.alpha_composite(frame.convert("RGBA"), compose._scr["n" if night else "d"]).convert("RGB")
        # ---------------- FACE chapter + end card (output space)
        ui = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ui)
        if T["face"][0] <= t < T["face"][1]:
            a = T["face"][0]; styles = list(elev_im.keys()); per = (T["face"][1] - a - 0.4) / 4
            k = min(3, int(max(0, t - a - 0.4) / per)); st = styles[k]
            if abs((t - a - 0.4) - k * per) < 0.5 / FPS: sfx.append((t, "tink"))
            im = elev_im[st]; s_ = 1.0 + 0.02 * ((t - a - 0.4 - k * per) / per)
            im2 = im.resize((int(im.width * s_), int(im.height * s_)), Image.BICUBIC)
            wipe = clamp((t - a - 0.4 - k * per) / 0.25) if t > a + 0.4 else ease((t - a) / 0.4)
            ex, ey = (W - im2.width) // 2, (585 if spec.get("ff") else 560) - im2.height // 2
            if wipe < 1:
                mask = Image.new("L", im2.size, 0); ImageDraw.Draw(mask).rectangle([0, 0, im2.width * wipe, im2.height], fill=255)
                if k > 0: ui.alpha_composite(elev_im[styles[k - 1]].resize(im2.size), (ex, ey))
                tmp = Image.new("RGBA", im2.size, (0, 0, 0, 0)); tmp.paste(im2, (0, 0), Image.composite(im2.getchannel("A"), Image.new("L", im2.size, 0), mask)); ui.alpha_composite(tmp, (ex, ey))
            else:
                ui.alpha_composite(im2, (ex, ey))
            m = F(MONO, 34, b"Bold")
            for i, s2 in enumerate(styles):
                lab = reel_elev.LABEL[s2]; yy = 950 + i * 58
                d.text((72, yy), ("■ " if i == k else "□ ") + lab, font=m, fill=(ACC if i == k else MUTED) + (255,), anchor="ls")
            d.text((1008, 950), "FRONT ELEVATION", font=F(MONO, 26, b"Medium"), fill=MUTED + (255,), anchor="rs")
            d.text((1008, 990), "SAME PLAN", font=F(MONO, 26, b"Medium"), fill=MUTED + (255,), anchor="rs")
        if t >= T["end"][0]:
            a = T["end"][0]; al = lambda dt: int(255 * ease((t - a - dt) / 0.35))
            e = spec["end"]
            d.text((72, 520), e["l1"], font=F(INTER_SB, 76), fill=INK + (al(0),), anchor="ls")
            d.text((72, 610), e["l2"], font=F(INTER, 52), fill=MUTED + (al(0.15),), anchor="ls")
            y = 720
            for i, it in enumerate(e["checks"]):
                d.text((72, y + i * 62), "✓ " + it, font=F(DJV, 32), fill=INK + (al(0.4 + i * 0.25),), anchor="ls")
                if abs(t - (a + 0.4 + i * 0.25)) < 0.5 / FPS: sfx.append((t, "tink"))
            y2 = y + len(e["checks"]) * 62 + 90
            d.text((72, y2), e["cta_pre"], font=F(INTER, 58), fill=INK + (al(1.6),), anchor="ls")
            d.text((72, y2 + 96), e["cta_kw"], font=F(SERIF, 112), fill=ACC + (al(1.8),), anchor="ls")
            d.text((72, y2 + 170), e["cta_post"], font=F(MONO, 34, b"Bold"), fill=INK + (al(2.0),), anchor="ls")
        hud(d, t, spec, night, chap, cf, readout if t < T["face"][0] else (("STYLES", "4") if t < T["end"][0] else None))
        draw_caption(ui, d, t, CW, night, T["end"][0] - 0.05 if t < T["end"][0] else 99)
        frame = Image.alpha_composite(frame.convert("RGBA"), ui).convert("RGB")
        if t < T["hook"][1] and t > T["hook"][1] - 2 / FPS: frame = Image.blend(frame, Image.new("RGB", (W, H), (255, 255, 255)), 0.5)
        if PREV: frame.save(os.path.join(wd, "prev_%05.2f.png" % t)); continue
        ff.stdin.write(frame.tobytes())
    ff.stdin.close(); ff.wait()
    if PREV: return None
    # caption ticks
    for (t0, ws, te) in CW:
        for (tw, w_, k) in ws: sfx.append((tw, "tick"))
    music(spec, wd, dur, sfx)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(wd, "video.mp4"), "-i", os.path.join(wd, "audio.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "loud.py"), out], check=True)
    return out


# ------------------------------------------------------------------ own music + SFX (synthesised, no samples)
def music(spec, wd, dur, sfx):
    n = int(dur * SR); tt = np.arange(n) / SR; mix = np.zeros(n)
    bpm = 84; beat = 60 / bpm
    # D major progression: D - Bm - G - A (pad), felt-piano plucks on the beat
    chords = [[62, 66, 69], [59, 62, 66], [55, 59, 62], [57, 61, 64]]
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    bar = 4 * beat
    for bi in range(int(dur / bar) + 1):
        ch = chords[bi % 4]; s0 = int(bi * bar * SR); s1 = min(n, int((bi + 1) * bar * SR) + int(0.4 * SR))
        if s0 >= n: break
        seg = tt[s0:s1] - bi * bar; env = np.minimum(1, seg / 0.6) * np.exp(-np.maximum(0, seg - bar) / 0.3)
        for m in ch:
            f = hz(m - 12)
            mix[s0:s1] += 0.05 * env * (np.sin(2 * np.pi * f * seg) + 0.3 * np.sin(2 * np.pi * 2 * f * seg + 0.3) + 0.15 * np.sin(2 * np.pi * 1.003 * f * seg))
        # plucks: arpeggio 8ths
        for k in range(8):
            ts = bi * bar + k * beat / 2
            if ts >= dur: break
            m = ch[[0, 1, 2, 1, 2, 0, 1, 2][k]] + (12 if k in (3, 6) else 0)
            a = int(ts * SR); L = min(n - a, int(1.2 * SR)); x = np.arange(L) / SR
            mix[a:a + L] += 0.06 * np.exp(-x / 0.35) * np.sin(2 * np.pi * hz(m) * x) * (1 - np.exp(-x / 0.004))
        # soft kick on 1 and 3 after the hook
        for k in (0, 2):
            ts = bi * bar + k * beat
            if ts < 2.5 or ts >= dur - 0.5: continue
            a = int(ts * SR); L = min(n - a, int(0.25 * SR)); x = np.arange(L) / SR
            mix[a:a + L] += 0.12 * np.exp(-x / 0.08) * np.sin(2 * np.pi * (50 + 60 * np.exp(-x / 0.02)) * x)
    rng = np.random.default_rng(7)
    for (ts, kind) in sfx:
        a = int(ts * SR)
        if a >= n: continue
        if kind == "tick":
            L = int(0.02 * SR); x = np.arange(L) / SR; s = 0.03 * np.exp(-x / 0.004) * np.sin(2 * np.pi * 3200 * x)
        elif kind == "tink":
            L = int(0.6 * SR); x = np.arange(L) / SR; s = 0.10 * np.exp(-x / 0.18) * (np.sin(2 * np.pi * 1760 * x) + 0.5 * np.sin(2 * np.pi * 2637 * x))
        elif kind == "thud":
            L = int(0.18 * SR); x = np.arange(L) / SR; s = 0.35 * np.exp(-x / 0.05) * np.sin(2 * np.pi * 55 * x)
        elif kind == "drop":
            L = int(0.9 * SR); x = np.arange(L) / SR; s = np.zeros(L)
            for k in range(6):
                o = int(k * 0.13 * SR); l2 = L - o; x2 = np.arange(l2) / SR; s[o:] += 0.12 * np.exp(-x2 / 0.04) * np.sin(2 * np.pi * (90 + 20 * k) * x2)
        elif kind == "scratch":
            L = int(0.8 * SR); w = rng.standard_normal(L); w = np.convolve(w, np.ones(6) / 6, "same") - np.convolve(w, np.ones(40) / 40, "same")
            s = 0.08 * w * np.sin(np.linspace(0, np.pi, L)) * (0.6 + 0.4 * np.sin(np.linspace(0, 40, L)))
        elif kind == "sweep":
            L = int(1.2 * SR); w = rng.standard_normal(L); out_ = np.zeros(L); y = 0
            al = np.linspace(0.5, 0.02, L)
            for i in range(L): y += al[i] * (w[i] - y); out_[i] = y
            s = 0.25 * out_ * np.sin(np.linspace(0, np.pi, L))
        else: continue
        L = min(len(s), n - a); mix[a:a + L] += s[:L]
    fade = np.minimum(1, (dur - tt) / 0.8); mix *= fade
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.8
    st = np.stack([mix, mix], 1)
    with wave.open(os.path.join(wd, "audio.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); wd = sys.argv[2]; os.makedirs(wd, exist_ok=True)
    compose(spec, wd, sys.argv[3])
