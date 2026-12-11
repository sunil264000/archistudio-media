"""Ghar Ka Naksha (gn) money reel: "what a proper naksha must contain" -> proof-first (real sheet zooms from the
engine's DXF/PDF set) + X-ray isometric (columns/beams rising, electrical + plumbing lines) + checklist CTA.
python3 studio/engine/reel_gn.py studio/reels/gn01.json <workdir> <out.mp4>   (PREVIEW=t1,t2 -> stills)
Needs: plan json (build_plan.py), sheet PNGs at DPI 150 (spec sheets_dir), reel_blender plates walls/nwalls/nfull."""
import sys, os, json, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import reel_post
from reel_pp import F, INTER, INTER_SB, SERIF, MONO, DJV, PAPER, NIGHT, INK, INK_N, MUTED, MUTED_N, ACC, ACC_N, clamp, ease, eio, \
    caption_words, draw_caption, music, W, H, FPS, ROOT, rgb

ELEC, PLUMB, DRAIN, STRUCT = rgb("#F2B233"), rgb("#2F7DE1"), rgb("#8C6A4F"), rgb("#B5523B")
HVAC = rgb("#3FB7B0")


def plates(spec, wd):
    pd = os.path.join(wd, "plates")
    if not os.path.exists(os.path.join(pd, "nfull.exr")):
        sp = os.path.join(wd, "states.json")
        nf = {"name": "nfull", "walls": 1, "furn": 1, "people": 0, "night": 1, "lit": 1}; nf.update(spec.get("hook_state", {}))
        json.dump([{"name": "walls", "walls": 1, "furn": 0}, {"name": "nwalls", "walls": 1, "furn": 0, "night": 1, "lit": 0}, nf], open(sp, "w"))
        env = dict(os.environ); env.update({k: str(v) for k, v in spec.get("cam_env", {}).items()})
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "reel_blender.py"), spec["plan_json"], sp, pd], check=True, stdout=subprocess.DEVNULL, env=env)
    P = {}
    for n in ["walls", "nwalls", "nfull"]:
        night = n.startswith("n")
        P[n] = Image.fromarray(reel_post.frame(os.path.join(pd, n + ".exr"), ink=(0xC9, 0xCE, 0xD6) if night else (0x2B, 0x28, 0x24), ink_a=0.35 if night else 0.62))
    if spec.get("hook_exr") and os.path.exists(spec["hook_exr"]):
        P["hook"] = Image.fromarray(reel_post.frame(spec["hook_exr"], ink=(0xC9, 0xCE, 0xD6), ink_a=0.35))
    return P, json.load(open(os.path.join(pd, "cam.json")))


def card(sheet, c, w, size=(960, 820)):
    """crop sheet around centre c with width w (sheet px), aspect of size -> RGB card with thin frame."""
    cw, ch = size; h = w * ch / cw; x0, y0 = c[0] - w / 2, c[1] - h / 2
    x0 = max(0, min(sheet.size[0] - w, x0)); y0 = max(0, min(sheet.size[1] - h, y0))
    im = sheet.resize(size, Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))
    d = ImageDraw.Draw(im); d.rectangle([0, 0, cw - 1, ch - 1], outline=INK, width=2)
    return im


def compose(spec, wd, out):
    J = json.load(open(spec["plan_json"])); Pl = J["plinth"]
    P, cj = plates(spec, wd)
    o, ax, ay, az = cj["o"], cj["ax"], cj["ay"], cj["az"]; PW, PH = cj["res"]; sc = W / PW
    def cam0(x, y, z=0):  # world mm -> output px (plate is shown full-frame, scaled)
        return ((o[0] + x * ax[0] + y * ay[0] + z * az[0]) * sc, (o[1] + x * ax[1] + y * ay[1] + z * az[1]) * sc)
    cam = cam0
    SH = {k: Image.open(os.path.join(spec["sheets_dir"], k + ".png")).convert("RGB") for k in ["PP-01", "PP-02", "PP-05", "PP-06", "PP-07", "PP-08"]}
    PW_, PD_ = J["plot"]["W"], J["plot"]["D"]
    T = spec["timeline"]; dur = T["dur"]; N = int(round(dur * FPS)); hook = T["hook"]; per = T["per"]; ch = spec["chapters"]; t_cta = hook + per * len(ch)
    CW = caption_words(spec["captions"])
    PREV = [float(x) for x in os.environ.get("PREVIEW", "").split(",") if x]
    ff = None if PREV else subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", os.path.join(wd, "video.mp4")], stdin=subprocess.PIPE)
    sfx = [(0.0, "tink")] + [(hook + k * per, "scratch") for k in range(len(ch))] + [(t_cta, "sweep")]
    # geometry for X-ray
    cols = J["columns"]
    beams = []
    for i, a in enumerate(cols):
        for b in cols[i + 1:]:
            if (abs(a[0] - b[0]) < 5 and 0 < abs(a[1] - b[1]) <= 4600) or (abs(a[1] - b[1]) < 5 and 0 < abs(a[0] - b[0]) <= 4600): beams.append((a, b))
    rooms = {r["key"]: r for r in J["rooms"]}
    from shapely.geometry import Polygon
    cen = {k: Polygon(r["poly"][0]["ext"]).representative_point().coords[0] for k, r in rooms.items()}
    md = J["extras"]["main_door"]; db = (md[0] - 300, 3444 + 300)
    oht = J["extras"]["oht"]; ohc = ((oht[0] + oht[2]) / 2, (oht[1] + oht[3]) / 2); sep = J["extras"]["septic"]; sepc = ((sep[0] + sep[2]) / 2, (sep[1] + sep[3]) / 2)
    ELROOMS = [k for k in ["LIV", "ENT", "KIT", "LOBBY", "MBR", "BR2", "BED2", "BATH", "TLT", "POOJA"] if k in cen]
    WET = [k for k in ["KIT", "BATH", "TLT"] if k in cen]
    ACROOMS = [k for k in spec.get("ac_rooms", ["LIV", "MBR", "BR2", "BED2"]) if k in cen]
    ACWALL = {k: tuple(v) for k, v in spec.get("ac_wall", {}).items()}
    AREA = {k: Polygon(r["poly"][0]["ext"]).area / 1e6 for k, r in rooms.items()}
    from shapely.ops import unary_union
    FOOT = unary_union([Polygon(r["poly"][0]["ext"]) for r in rooms.values() if r.get("level", 0) == 0]).bounds
    thumbs = []
    for k in ["PP-01", "PP-02", "PP-06", "PP-07", "PP-08"]:
        th = SH[k].resize((228, 161), Image.LANCZOS); ImageDraw.Draw(th).rectangle([0, 0, 227, 160], outline=INK, width=2); thumbs.append(th)
    for fi in ([int(x * FPS) for x in PREV] if PREV else range(N)):
        t = fi / FPS; night = False; cam = cam0
        k = int((t - hook) // per) if hook <= t < t_cta else (-1 if t < hook else 99)
        lt = (t - hook - k * per) if 0 <= k < 99 else 0; u = clamp(lt / per)
        frame = Image.new("RGB", (W, H), PAPER); d0 = ImageDraw.Draw(frame)
        if k == -1:
            hp = P.get("hook")
            frame = (hp if hp is not None else P["nfull"]).resize((W, H), Image.LANCZOS); night = True
            if t < 2 / FPS: frame = Image.blend(frame, Image.new("RGB", (W, H), (255, 255, 255)), 0.3)
        elif 0 <= k < 99:
            kind = ch[k]["kind"]
            if kind == "sheet" or kind == "sheet2":
                kfs = ch[k]["kf"]
                if kind == "sheet2" and u >= 0.5: kf = kfs[1]; uu = (u - 0.5) * 2
                else: kf = kfs[0]; uu = u * (2 if kind == "sheet2" else 1)
                c = [kf["c0"][i] + (kf["c1"][i] - kf["c0"][i]) * eio(uu) for i in (0, 1)]; w = kf["w0"] + (kf["w1"] - kf["w0"]) * eio(uu)
                cd = card(SH[kf["sheet"]], c, w)
                sh_ = Image.new("RGBA", (980, 840), (0, 0, 0, 0)); ImageDraw.Draw(sh_).rectangle([10, 10, 970, 830], fill=(0, 0, 0, 40)); sh_ = sh_.filter(ImageFilter.GaussianBlur(10))
                frame.paste(sh_, (60 + 4, 260 + 8), sh_); frame.paste(cd, (60, 260))
                d0.text((72, 1300), f"SHEET {kf['sheet']} · REAL DRAWING, ZOOMED", font=F(MONO, 22, b"Medium"), fill=MUTED)
            elif kind in ("plotdims", "facing"):
                zs, zox, zoy = 0.9, W * 0.05, -330   # shrink + lift the plate so the road clears the caption band
                base = Image.new("RGB", (W, H), P["walls"].getpixel((5, 5))); base.paste(P["walls"].resize((int(W * zs), int(H * zs)), Image.LANCZOS), (int(zox), zoy))
                frame = Image.blend(base, Image.new("RGB", (W, H), PAPER), 0.45)
                cam = (lambda cf: (lambda x, y, z=0: (cf(x, y, z)[0] * zs + zox, cf(x, y, z)[1] * zs + zoy)))(cam0)
                d = ImageDraw.Draw(frame, "RGBA")
                def lab(p, s_, col=ACC, sz=34, al=255):
                    f_ = F(MONO, sz, b"Bold"); bb = d.textbbox(p, s_, font=f_, anchor="mm")
                    d.rectangle([bb[0] - 10, bb[1] - 6, bb[2] + 10, bb[3] + 6], fill=PAPER + (min(al, 235),)); d.text(p, s_, font=f_, fill=col + (al,), anchor="mm")
                def dash(p, q, col, w_=5, seg=18):
                    n_ = max(1, int(math.hypot(q[0] - p[0], q[1] - p[1]) / seg))
                    for j in range(0, n_, 2):
                        d.line([(p[0] + (q[0] - p[0]) * j / n_, p[1] + (q[1] - p[1]) * j / n_), (p[0] + (q[0] - p[0]) * (j + 1) / n_, p[1] + (q[1] - p[1]) * (j + 1) / n_)], fill=col, width=w_)
                C4 = [(0, 0), (PW_, 0), (PW_, PD_), (0, PD_)]
                if kind == "plotdims":
                    L_ = spec.get("side_labels", ["", "", "", ""]); f = ease((lt - 0.1) / 1.3) * 4
                    for i in range(4):
                        if f <= i: break
                        a_, b_ = C4[i], C4[(i + 1) % 4]; g = min(1, f - i)
                        q = (a_[0] + (b_[0] - a_[0]) * g, a_[1] + (b_[1] - a_[1]) * g)
                        d.line([cam(*a_), cam(*q)], fill=ACC + (255,), width=7)
                        if g >= 1:
                            m = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2); lab(cam(*m), L_[i], INK)
                    for c_ in C4: 
                        if f > 0: pc = cam(*c_); d.ellipse([pc[0] - 8, pc[1] - 8, pc[0] + 8, pc[1] + 8], fill=ACC + (255,))
                    g = ease((lt - 1.6) / 0.7)
                    if g > 0:
                        dash(cam(0, 0), cam(PW_ * g, PD_ * g), ACC + (255,), 6)
                        if g >= 1: lab(cam(PW_ * 0.5, PD_ * 0.5), spec.get("diag_label", "DIAGONAL"), ACC, 36)
                    if lt > 2.0: d.text((72, 1300), spec.get("plot_note", ""), font=F(MONO, 21, b"Medium"), fill=ACC + (255,))
                else:
                    f = ease((lt - 0.1) / 0.6)
                    if f > 0:   # road band in front of the plot (y < 0)
                        rd = [cam(-1500, -300), cam(PW_ + 1500, -300), cam(PW_ + 1500, -300 - 5500 * f), cam(-1500, -300 - 5500 * f)]
                        d.polygon(rd, fill=(0x6E, 0x6A, 0x63, 150))
                        for xx in range(0, int(PW_ + 1500), 1400): d.line([cam(xx, -3050), cam(xx + 700, -3050)], fill=(255, 255, 255, int(220 * f)), width=4)
                    g = ease((lt - 0.6) / 0.7)
                    if g > 0:
                        a_, b_ = cam(PW_ + 900, -300), cam(PW_ + 900, -300 - 5500 * g)
                        d.line([a_, b_], fill=INK + (255,), width=4)
                        for pp_ in (a_, b_): d.ellipse([pp_[0] - 7, pp_[1] - 7, pp_[0] + 7, pp_[1] + 7], fill=INK + (255,))
                        if g >= 1: lab(cam(PW_ + 900, -3050), spec.get("road_label", "ROAD WIDTH ?"), INK, 30)
                    h_ = ease((lt - 1.2) / 0.9)
                    if h_ > 0:   # north arrow on the ground, swings into place
                        nd = math.radians(J["plot"].get("north_deg", 90)); sw = (1 - h_) * 2.2
                        ang = nd + sw; c0_ = (PW_ / 2, PD_ * 0.42); Ln = 3200
                        tip = (c0_[0] + Ln * math.cos(ang), c0_[1] + Ln * math.sin(ang))
                        d.line([cam(*c0_), cam(*tip)], fill=ACC + (255,), width=8)
                        l1 = (tip[0] - 700 * math.cos(ang - 0.45), tip[1] - 700 * math.sin(ang - 0.45)); l2 = (tip[0] - 700 * math.cos(ang + 0.45), tip[1] - 700 * math.sin(ang + 0.45))
                        d.polygon([cam(*tip), cam(*l1), cam(*l2)], fill=ACC + (255,))
                        if h_ >= 1:
                            nt = (c0_[0] + (Ln + 900) * math.cos(ang), c0_[1] + (Ln + 900) * math.sin(ang)); lab(cam(*nt), "N", ACC, 44)
                    if lt > 2.0: d.text((72, 1300), spec.get("facing_note", ""), font=F(MONO, 21, b"Medium"), fill=ACC + (255,))
            elif kind == "struct":
                base = P["walls"].resize((W, H), Image.LANCZOS)
                frame = Image.blend(base, Image.new("RGB", (W, H), PAPER), 0.55)
                d = ImageDraw.Draw(frame, "RGBA")
                for i, (cx, cy, cw_, chh) in enumerate(cols):
                    hh = 3000 * ease((lt - 0.2 - i * 0.04) / 0.6)
                    if hh <= 1: continue
                    x0, x1, y0, y1 = cx - cw_ / 2, cx + cw_ / 2, cy - chh / 2, cy + chh / 2; z0, z1 = Pl, Pl + hh
                    d.polygon([cam(x0, y0, z0), cam(x1, y0, z0), cam(x1, y0, z1), cam(x0, y0, z1)], fill=STRUCT + (255,))           # front (y-)
                    d.polygon([cam(x1, y0, z0), cam(x1, y1, z0), cam(x1, y1, z1), cam(x1, y0, z1)], fill=tuple(int(c * 0.8) for c in STRUCT) + (255,))
                    d.polygon([cam(x0, y0, z1), cam(x1, y0, z1), cam(x1, y1, z1), cam(x0, y1, z1)], fill=tuple(min(255, int(c * 1.2)) for c in STRUCT) + (255,))
                    # footing below (dashed outline)
                    if lt > 0.5:
                        fx = [cam(cx - 600, cy - 600, -1200), cam(cx + 600, cy - 600, -1200), cam(cx + 600, cy + 600, -1200), cam(cx - 600, cy + 600, -1200)]
                        d.polygon(fx, outline=STRUCT + (int(160 * ease((lt - 0.5) / 0.4)),), width=2)
                bf = ease((lt - 1.0) / 0.8)
                for (a, b) in beams:
                    if bf <= 0: break
                    pa, pb = cam(a[0], a[1], Pl + 3000), cam(a[0] + (b[0] - a[0]) * bf, a[1] + (b[1] - a[1]) * bf, Pl + 3000)
                    d.line([pa, pb], fill=STRUCT + (230,), width=7)
                if lt > 0.6:
                    s = "COLUMN + BEAM LAYOUT · DESIGNED & STAMPED BY OUR LICENSED STRUCTURAL ENGINEERS"
                    d.text((72, 1300), s, font=F(MONO, 19, b"Medium"), fill=STRUCT + (255,))
            elif kind == "services":
                night = True
                frame = P["nwalls"].resize((W, H), Image.LANCZOS)
                d = ImageDraw.Draw(frame, "RGBA")
                z = Pl + 2900; fr = ease((lt - 0.1) / 1.4)
                lay = ch[k].get("layers", ["elec", "plumb", "drain"])
                for i, rk in enumerate(ELROOMS if "elec" in lay else []):
                    f = clamp(fr * len(ELROOMS) - i * 0.6)
                    if f <= 0: continue
                    cx, cy = cen[rk]; pts = [(db[0], db[1]), (cx, db[1]), (cx, cy)]
                    L = abs(cx - db[0]) + abs(cy - db[1]); s = f * L; seg = []
                    l1 = abs(cx - db[0])
                    seg = [cam(db[0], db[1], z), cam(db[0] + (cx - db[0]) * min(1, s / max(1, l1)), db[1], z)]
                    if s > l1: seg.append(cam(cx, db[1] + (cy - db[1]) * min(1, (s - l1) / max(1, abs(cy - db[1]))), z))
                    for p, q in zip(seg, seg[1:]):
                        n_ = max(1, int(math.hypot(q[0] - p[0], q[1] - p[1]) / 16))
                        for j in range(0, n_, 2):
                            d.line([(p[0] + (q[0] - p[0]) * j / n_, p[1] + (q[1] - p[1]) * j / n_), (p[0] + (q[0] - p[0]) * (j + 1) / n_, p[1] + (q[1] - p[1]) * (j + 1) / n_)], fill=ELEC + (255,), width=4)
                    if f >= 1:
                        cxy = cam(cx, cy, z); d.ellipse([cxy[0] - 9, cxy[1] - 9, cxy[0] + 9, cxy[1] + 9], fill=ELEC + (255,))
                        d.ellipse([cxy[0] - 22, cxy[1] - 22, cxy[0] + 22, cxy[1] + 22], outline=ELEC + (90,), width=3)
                if "elec" in lay:
                    dbp = cam(db[0], db[1], z); d.rectangle([dbp[0] - 14, dbp[1] - 18, dbp[0] + 14, dbp[1] + 18], fill=ELEC + (255,))
                pf = ease((lt - (1.0 if "elec" in lay else 0.1)) / 1.2)
                if pf > 0 and ("plumb" in lay or "drain" in lay):
                    for rk in WET:
                        cx, cy = cen[rk]
                        pts = [cam(ohc[0], ohc[1], Pl + 4200), cam(ohc[0], ohc[1], Pl + 2950), cam(cx, ohc[1], Pl + 2950), cam(cx, cy, Pl + 2950), cam(cx, cy, Pl + 900)]
                        n = len(pts) - 1; m = pf * n if "plumb" in lay else 0
                        for j in range(n):
                            if m <= j: break
                            q = pts[j + 1] if m >= j + 1 else (pts[j][0] + (pts[j + 1][0] - pts[j][0]) * (m - j), pts[j][1] + (pts[j + 1][1] - pts[j][1]) * (m - j))
                            d.line([pts[j], q], fill=PLUMB + (255,), width=6)
                        dr = [cam(cx, cy, Pl), cam(cx, sepc[1], Pl - 300), cam(sepc[0], sepc[1], -300)]
                        if "drain" in lay and (pf > 0.5 or "plumb" not in lay):
                            g = (pf - 0.5) * 2 * 2 if "plumb" in lay else pf * 2
                            for j in range(2):
                                if g <= j: break
                                q = dr[j + 1] if g >= j + 1 else (dr[j][0] + (dr[j + 1][0] - dr[j][0]) * (g - j), dr[j][1] + (dr[j + 1][1] - dr[j][1]) * (g - j))
                                d.line([dr[j], q], fill=DRAIN + (255,), width=6)
                if "hvac" in lay:
                    hf = ease((lt - (2.0 if len(lay) > 1 else 0.2)) / 1.2)
                    if hf > 0:
                        fx0, fy0, fx1, fy1 = FOOT
                        for i, rk in enumerate([r for r in ACROOMS if r in cen]):
                            f = clamp(hf * len(ACROOMS) - i * 0.5)
                            if f <= 0: continue
                            cx, cy = cen[rk]
                            dists = [(cx - fx0, (fx0, cy)), (fx1 - cx, (fx1, cy)), (cy - fy0, (cx, fy0)), (fy1 - cy, (cx, fy1))]
                            _, wp = min(dists, key=lambda e: e[0]) if rk not in ACWALL else (0, ACWALL[rk])
                            iu = cam(cx, cy, Pl + 2500); ow = cam(wp[0], wp[1], Pl + 2500); od = cam(wp[0], wp[1], Pl + 700)
                            for (p_, q_) in ((iu, ow), (ow, od)):
                                q2 = (p_[0] + (q_[0] - p_[0]) * f, p_[1] + (q_[1] - p_[1]) * f)
                                n_ = max(1, int(math.hypot(q2[0] - p_[0], q2[1] - p_[1]) / 14))
                                for j in range(0, n_, 2):
                                    d.line([(p_[0] + (q2[0] - p_[0]) * j / n_, p_[1] + (q2[1] - p_[1]) * j / n_), (p_[0] + (q2[0] - p_[0]) * (j + 1) / n_, p_[1] + (q2[1] - p_[1]) * (j + 1) / n_)], fill=HVAC + (255,), width=4)
                            d.rounded_rectangle([iu[0] - 30, iu[1] - 11, iu[0] + 30, iu[1] + 11], 5, fill=HVAC + (255,))
                            if f >= 1:
                                d.rectangle([od[0] - 20, od[1] - 16, od[0] + 20, od[1] + 16], fill=HVAC + (255,), outline=INK_N + (255,), width=2)
                                tr = max(1.0, round(AREA[rk] * 10.7639 / 130 * 2) / 2)
                                lab_ = f"{tr:g} TR"; tw = d.textlength(lab_, font=F(MONO, 22, b"Bold"))
                                d.rounded_rectangle([iu[0] - tw / 2 - 10, iu[1] - 52, iu[0] + tw / 2 + 10, iu[1] - 20], 6, fill=NIGHT + (230,))
                                d.text((iu[0], iu[1] - 36), lab_, font=F(MONO, 22, b"Bold"), fill=HVAC + (255,), anchor="mm")
                if True:
                    lg = [(n_, c_) for key_, n_, c_ in (("elec", "ELECTRICAL", ELEC), ("plumb", "WATER SUPPLY", PLUMB), ("drain", "DRAINAGE", DRAIN), ("hvac", "AC + DRAIN", HVAC)) if key_ in lay]
                    for i, (s, c) in enumerate(lg):
                        sp_ = 300 if len(lg) < 4 else 236; d.rectangle([72 + i * sp_, 1294, 96 + i * sp_, 1306], fill=c + (255,)); d.text((106 + i * sp_, 1300), s, font=F(MONO, 20, b"Medium"), fill=INK_N + (255,), anchor="lm")
            elif kind == "options":
                ops = ch[k]["options"]; cwid, chei, gap = 300, 420, 36; x00 = (W - 3 * cwid - 2 * gap) // 2; y00 = 300
                d = ImageDraw.Draw(frame, "RGBA"); scl = min((cwid - 40) / PW_, (chei - 60) / PD_)
                for i, op in enumerate(ops):
                    a_ = ease((lt - 0.15 - i * 0.35) / 0.45)
                    if a_ <= 0: continue
                    cx0 = x00 + i * (cwid + gap); cy0 = y00 + int((1 - a_) * 40)
                    ox, oy = cx0 + (cwid - PW_ * scl) / 2, cy0 + chei - 30
                    P_ = lambda x, y: (ox + x * scl, oy - y * scl)
                    d.rectangle([cx0, cy0, cx0 + cwid, cy0 + chei], fill=(255, 255, 255, int(200 * a_)), outline=INK + (int(255 * a_),), width=2)
                    d.rectangle([*P_(0, PD_), *P_(PW_, 0)], outline=MUTED + (int(255 * a_),), width=1)
                    for (nm, x0, y0, x1, y1) in op["zones"]:
                        hot = nm == op.get("hot")
                        fill = ACC + (int(150 * a_),) if hot else (0xE6, 0xDF, 0xD3, int(255 * a_))
                        d.rectangle([*P_(x0, y1), *P_(x1, y0)], fill=fill, outline=INK + (int(255 * a_),), width=3)
                        cxy = P_((x0 + x1) / 2, (y0 + y1) / 2); fz = F(MONO, 15 if (x1 - x0) < 1700 else 17, b"Bold")
                        d.text(cxy, nm, font=fz, fill=(INK if not hot else (255, 255, 255)) + (int(255 * a_),), anchor="mm")
                    d.line([P_(0, -250), P_(PW_, -250)], fill=MUTED + (int(255 * a_),), width=3)
                    d.text((cx0 + cwid / 2, cy0 + 22), op["title"], font=F(MONO, 24, b"Bold"), fill=INK + (int(255 * a_),), anchor="mm")
                    yv = cy0 + chei + 34
                    for li, ln_ in enumerate(op["verdict"]):
                        d.text((cx0 + cwid / 2, yv + li * 30), ln_, font=F(INTER, 22), fill=(ACC if op.get("chosen") else MUTED) + (int(255 * a_),), anchor="mm")
                st_ = ease((lt - 1.9) / 0.3)
                if st_ > 0:
                    i = [j for j, op in enumerate(ops) if op.get("chosen")][0]; cx0 = x00 + i * (cwid + gap)
                    d.rectangle([cx0 - 6, y00 - 6, cx0 + cwid + 6, y00 + chei + 6], outline=ACC + (int(255 * st_),), width=7)
                    d.text((cx0 + cwid / 2, y00 + chei - 40), "CHOSEN", font=F(MONO, 30, b"Bold"), fill=ACC + (int(255 * st_),), anchor="mm")
                d.text((72, 1000), ch[k].get("note", ""), font=F(MONO, 21, b"Medium"), fill=ACC + (255,))
            elif kind == "redline":
                kf = ch[k]["kf"][0]; c = [kf["c0"][i] + (kf["c1"][i] - kf["c0"][i]) * eio(u) for i in (0, 1)]; w = kf["w0"] + (kf["w1"] - kf["w0"]) * eio(u)
                cd = card(SH[kf["sheet"]], c, w); cs = 960 / w; hh = w * 820 / 960; cx0_, cy0_ = c[0] - w / 2, c[1] - hh / 2
                cx0_ = max(0, min(SH[kf["sheet"]].size[0] - w, cx0_)); cy0_ = max(0, min(SH[kf["sheet"]].size[1] - hh, cy0_))
                m = ch[k]["map"]   # sheet px = (m[0] + x * m[2], m[1] - y * m[2])
                S = lambda x, y: ((m[0] + x * m[2] - cx0_) * cs, (m[1] - y * m[2] - cy0_) * cs)
                dc = ImageDraw.Draw(cd, "RGBA"); RED = (0xD6, 0x2F, 0x2F)
                for i, mk in enumerate(ch[k]["marks"]):
                    g = ease((lt - 0.3 - i * 0.6) / 0.4)
                    if g <= 0: continue
                    x0, y0, x1, y1 = mk["box"]; p0, p1 = S(x0, y1), S(x1, y0)
                    bx = [min(p0[0], p1[0]) - 10, min(p0[1], p1[1]) - 10, max(p0[0], p1[0]) + 10, max(p0[1], p1[1]) + 10]
                    # revision cloud: scallops along the box
                    per_ = 2 * ((bx[2] - bx[0]) + (bx[3] - bx[1])); nsc = max(8, int(per_ / 34)); pts = []
                    for j in range(int(nsc * g) + 1):
                        s_ = j / nsc * per_; L1, L2 = bx[2] - bx[0], bx[3] - bx[1]
                        if s_ < L1: pts.append((bx[0] + s_, bx[1]))
                        elif s_ < L1 + L2: pts.append((bx[2], bx[1] + s_ - L1))
                        elif s_ < 2 * L1 + L2: pts.append((bx[2] - (s_ - L1 - L2), bx[3]))
                        else: pts.append((bx[0], bx[3] - (s_ - 2 * L1 - L2)))
                    for pa, pb in zip(pts, pts[1:]):
                        r_ = math.hypot(pb[0] - pa[0], pb[1] - pa[1]) / 2; mc = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
                        dc.ellipse([mc[0] - r_, mc[1] - r_, mc[0] + r_, mc[1] + r_], outline=RED + (255,), width=4)
                    if g >= 1:
                        tp = mk.get("tpos", "above"); tx = (bx[0] + bx[2]) / 2
                        ty = bx[1] - 26 if tp == "above" else bx[3] + 26
                        tf = F(SERIF, 34); bb = dc.textbbox((tx, ty), mk["note"], font=tf, anchor="mm")
                        if bb[0] < 8: tx += 8 - bb[0]
                        if bb[2] > 952: tx -= bb[2] - 952
                        bb = dc.textbbox((tx, ty), mk["note"], font=tf, anchor="mm")
                        dc.rectangle([bb[0] - 8, bb[1] - 4, bb[2] + 8, bb[3] + 6], fill=(255, 255, 255, 235)); dc.text((tx, ty), mk["note"], font=tf, fill=RED + (255,), anchor="mm")
                rv = ease((lt - 2.1) / 0.3)
                if rv > 0:
                    dc.rectangle([700, 28, 940, 86], fill=RED + (int(235 * rv),)); dc.text((820, 57), "REV 0 → REV 1", font=F(MONO, 26, b"Bold"), fill=(255, 255, 255, int(255 * rv)), anchor="mm")
                sh_ = Image.new("RGBA", (980, 840), (0, 0, 0, 0)); ImageDraw.Draw(sh_).rectangle([10, 10, 970, 830], fill=(0, 0, 0, 40)); sh_ = sh_.filter(ImageFilter.GaussianBlur(10))
                frame.paste(sh_, (60 + 4, 260 + 8), sh_); frame.paste(cd, (60, 260))
                d0.text((72, 1300), ch[k].get("note", "YOUR COMMENTS IN RED · REVISED DRAWING BACK"), font=F(MONO, 21, b"Medium"), fill=MUTED)
            elif kind == "finalset":
                d = ImageDraw.Draw(frame, "RGBA"); codes = ["PP-01", "PP-02", "PP-03", "PP-04", "PP-05", "PP-06", "PP-07", "PP-08"]
                tw, th_, gx, gy = 300, 212, 18, 22; x00 = (W - 3 * tw - 2 * gx) // 2; y00 = 250
                for i, cc in enumerate(codes):
                    a_ = ease((lt - 0.1 - i * 0.18) / 0.3)
                    if a_ <= 0: continue
                    x = x00 + (i % 3) * (tw + gx); y = y00 + (i // 3) * (th_ + gy) + int((1 - a_) * 24)
                    if cc not in SH: SH[cc] = Image.open(os.path.join(spec["sheets_dir"], cc + ".png")).convert("RGB")
                    im = SH[cc].resize((tw, th_), Image.LANCZOS); im.putalpha(int(255 * a_)); frame.paste(im, (x, y), im)
                    d.rectangle([x, y, x + tw - 1, y + th_ - 1], outline=INK + (int(255 * a_),), width=2)
                    d.rectangle([x, y, x + 96, y + 30], fill=INK + (int(235 * a_),)); d.text((x + 48, y + 15), cc, font=F(MONO, 18, b"Bold"), fill=(255, 255, 255, int(255 * a_)), anchor="mm")
                g = ease((lt - 1.8) / 0.4)
                if g > 0:
                    s_ = "   ·   ".join(ch[k]["chips"])
                    bb = d.textbbox((W / 2, 995), s_, font=F(MONO, 26, b"Bold"), anchor="mm")
                    d.rectangle([bb[0] - 16, bb[1] - 10, bb[2] + 16, bb[3] + 10], fill=ACC + (int(240 * g),)); d.text((W / 2, 995), s_, font=F(MONO, 26, b"Bold"), fill=(255, 255, 255, int(255 * g)), anchor="mm")
        else:  # CTA
            a = lambda dt: int(255 * ease((t - t_cta - dt) / 0.35))
            for i, th in enumerate(thumbs):
                al = a(i * 0.08)
                if al <= 0: continue
                x = 72 + (i % 3) * 318; y = 240 + (i // 3) * 190 + int((255 - al) / 255 * 20)
                tt = th.copy(); tt.putalpha(al); frame.paste(tt, (x, y), tt)
            d0 = ImageDraw.Draw(frame, "RGBA")
            d0.text((72 + 2 * 318, 240 + 190 + 60), spec.get("thumb_l1", "+3 MORE"), font=F(MONO, 30, b"Bold"), fill=INK + (a(0.4),))
            d0.text((72 + 2 * 318, 240 + 190 + 100), spec.get("thumb_l2", "8 SHEETS · DXF + PDF"), font=F(MONO, 22, b"Medium"), fill=MUTED + (a(0.5),))
            y = 700
            for i, it in enumerate(spec["checklist"]):
                al = a(0.5 + i * 0.18)
                d0.text((72, y + i * 58), "✓", font=F(DJV, 34), fill=ACC + (al,), anchor="ls")
                d0.text((120, y + i * 58), it, font=F(INTER, 36), fill=INK + (al,), anchor="ls")
                if abs(t - (t_cta + 0.5 + i * 0.18)) < 0.5 / FPS: sfx.append((t, "tink"))
            y2 = y + len(spec["checklist"]) * 58 + 40
            d0.text((72, y2 + 10), spec["cta_pre"], font=F(INTER, 46), fill=INK + (a(1.8),), anchor="ls")
            d0.text((72, y2 + 120), spec["cta_kw"], font=F(SERIF, 120), fill=ACC + (a(2.0),), anchor="ls")
            d0.text((72, y2 + 190), spec["cta_post"], font=F(MONO, 32, b"Bold"), fill=INK + (a(2.2),), anchor="ls")
        ui = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ui)
        ink = INK_N if night else INK; mut = MUTED_N if night else MUTED; acc = ACC_N if night else ACC
        if t < t_cta and (k == -1 or ch[k]["kind"] in ("struct", "services", "plotdims", "facing")):
            bgc = NIGHT if night else PAPER
            for yy in range(1040, 1120, 4): d.rectangle([0, yy, W, yy + 4], fill=bgc + (int(225 * (yy - 1040) / 80),))
            d.rectangle([0, 1120, W, 1285], fill=bgc + (225,))
        d.text((72, 140), "THE ARCH STUDIO", font=F(MONO, 26, b"Medium"), fill=ink + (255,), anchor="ls")
        d.text((72, 176), f"GHAR KA NAKSHA Nº{spec['no']:02d}", font=F(MONO, 26, b"Medium"), fill=mut + (255,), anchor="ls")
        d.text((1008, 140), spec.get("counter_top", "A PROPER SET HAS"), font=F(MONO, 26, b"Medium"), fill=mut + (255,), anchor="rs")
        nshow = 0 if k == -1 else (k + 1 if k < 99 else len(ch))
        d.text((1008, 192), f"{nshow}/{len(ch)} " + spec.get("counter_unit", "LAYERS"), font=F(MONO, 44, b"Medium"), fill=ink + (255,), anchor="rs")
        if t < t_cta:
            if k >= 0: d.text((72, 1400), f"{k + 1:02d} — {ch[k]['name']}", font=F(MONO, 30, b"Medium"), fill=acc + (255,), anchor="ls")
            x0, x1, y = 72, 1008, 1440; n = len(ch); sw = (x1 - x0) / n
            for i in range(n):
                a_, b_ = x0 + i * sw, x0 + (i + 1) * sw
                d.rectangle([a_, y, b_, y + 12], outline=ink + (200,), width=2)
                if i < k: d.rectangle([a_, y, b_, y + 12], fill=ink + (230,))
                elif i == k: d.rectangle([a_, y, a_ + (b_ - a_) * u, y + 12], fill=acc + (255,))
                d.text((a_ + sw / 2, y + 38), str(i + 1), font=F(MONO, 20, b"Regular"), fill=mut + (255,), anchor="ms")
            d.text((540, 1560), spec.get("sample_line", "SAMPLE: CONCEPT SET PP-30x40-E · NOT A CLIENT PROJECT"), font=F(MONO, 20, b"Regular"), fill=mut + (170,), anchor="ms")
            draw_caption(ui, d, t, CW, night, t_cta - 0.05)
        frame = Image.alpha_composite(frame.convert("RGBA"), ui).convert("RGB")
        if PREV: frame.save(os.path.join(wd, "prev_%05.2f.png" % t)); continue
        ff.stdin.write(frame.tobytes())
    if PREV: return None
    ff.stdin.close(); ff.wait()
    for (t0, ws, te) in CW:
        for (tw_, w_, kk) in ws: sfx.append((tw_, "tick"))
    music(spec, wd, dur, sfx)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(wd, "video.mp4"), "-i", os.path.join(wd, "audio.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "loud.py"), out], check=True)
    return out


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); wd = sys.argv[2]; os.makedirs(wd, exist_ok=True)
    compose(spec, wd, sys.argv[3])
