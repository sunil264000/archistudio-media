"""Ek Plot, 4 Chehre (es) reel: one engine house, 4 x 3D elevation style kits, 15 s loop.
python3 studio/engine/reel_es.py studio/reels/es01.json <workdir> <out.mp4>   (PREVIEW=t1,t2 -> stills only)
Plates come from reel_es_blender.py (full-height house + style kits), edge pass from reel_post."""
import sys, os, json, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import reel_post
from reel_pp import F, INTER, INTER_SB, SERIF, MONO, DJV, PAPER, NIGHT, INK, INK_N, MUTED, MUTED_N, ACC, ACC_N, clamp, ease, eio, \
    caption_words, draw_caption, music, W, H, FPS, ROOT

STY = ["modern-glass", "contemporary", "classical", "glass-box"]


def plates(spec, wd):
    pd = os.path.join(wd, "plates")
    keys = [st.get("key", STY[i]) for i, st in enumerate(spec["styles"])]; nk = spec.get("night", keys[0])
    if not os.path.exists(os.path.join(pd, nk + "_n.exr")):
        env = dict(os.environ); env.update({k: str(v) for k, v in spec.get("cam_env", {}).items()})
        order = [nk] + [k for k in keys if k != nk]
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "reel_es_blender.py"), spec["plan_json"], pd, ",".join(order)],
                       check=True, stdout=subprocess.DEVNULL, env=env)
    out = {}
    for s in keys + [nk + "_n"]:
        n = s.endswith("_n")
        out[s] = Image.fromarray(reel_post.frame(os.path.join(pd, s + ".exr"), ink=(0xC9, 0xCE, 0xD6) if n else (0x2B, 0x28, 0x24), ink_a=0.35 if n else 0.62))
    return out


def view(im, z):
    """crop fraction 1/z of the plate around its centre (z>=1) -> W x H."""
    PW, PH = im.size; cw, ch = PW / z, PH / z; x0, y0 = (PW - cw) / 2, (PH - ch) / 2 - PH * 0.01 * (z - 1) * 10
    return im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))


def hud(d, spec, night, k, frac):
    ink = INK_N if night else INK; mut = MUTED_N if night else MUTED; acc = ACC_N if night else ACC
    m26 = F(MONO, 26, b"Medium"); m20 = F(MONO, 20, b"Regular"); m30 = F(MONO, 30, b"Medium")
    d.text((72, 140), "THE ARCH STUDIO", font=m26, fill=ink + (255,), anchor="ls")
    d.text((72, 176), f"EK PLOT, 4 CHEHRE Nº{spec['no']:02d}", font=m26, fill=mut + (255,), anchor="ls")
    d.text((1008, 140), spec["plan_label"], font=m26, fill=mut + (255,), anchor="rs")
    d.text((1008, 192), spec["plot_label"], font=F(MONO, 44, b"Medium"), fill=ink + (255,), anchor="rs")
    d.text((1008, 228), spec["vastu_label"], font=F(MONO, 22, b"Medium"), fill=acc + (255,), anchor="rs")
    names = [s["name"] for s in spec["styles"]]
    if k is not None and k < 4:
        d.text((72, 1400), f"{k + 1:02d} — {names[k]}", font=m30, fill=acc + (255,), anchor="ls")
    x0, x1, y = 72, 1008, 1440; sw = (x1 - x0) / 4
    for i in range(4):
        a, b = x0 + i * sw, x0 + (i + 1) * sw
        d.rectangle([a, y, b, y + 12], outline=ink + (200,), width=2)
        if k is None or i < k or k >= 4: d.rectangle([a, y, b, y + 12], fill=ink + (230,))
        elif i == k: d.rectangle([a, y, a + (b - a) * frac, y + 12], fill=acc + (255,))
        d.text((a + sw / 2, y + 38), str(i + 1), font=m20, fill=mut + (255,), anchor="ms")
    d.text((540, 1560), "CONCEPT DESIGN · NOT A CLIENT PROJECT", font=m20, fill=mut + (170,), anchor="ms")


def compose(spec, wd, out):
    if spec.get("mode") == "vs": return compose_vs(spec, wd, out)
    P = plates(spec, wd)
    T = spec["timeline"]; per = T["per"]; t_grid = 4 * per; dur = T["dur"]; N = int(round(dur * FPS))
    CW = caption_words(spec["captions"])
    PREV = [float(x) for x in os.environ.get("PREVIEW", "").split(",") if x]
    ff = None
    if not PREV:
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", os.path.join(wd, "video.mp4")], stdin=subprocess.PIPE)
    sfx = [(0.0, "tink")]
    for k in range(1, 4): sfx += [(k * per, "scratch"), (k * per + 0.45, "thud")]
    sfx += [(t_grid, "sweep")] + [(t_grid + 0.25 + i * 0.12, "tink") for i in range(4)]
    # grid tiles (house region of each plate)
    PW, PH = P[STY[0]].size
    tiles = [P[s].crop((int(PW * 0.02), int(PH * 0.08), int(PW * 0.98), int(PH * 0.56))) for s in STY]
    tw = 430; th = int(tiles[0].size[1] * tw / tiles[0].size[0]); tiles = [t_.resize((tw, th), Image.LANCZOS) for t_ in tiles]
    for fi in ([int(x * FPS) for x in PREV] if PREV else range(N)):
        t = fi / FPS; night = False
        k = min(3, int(t // per)) if t < t_grid else 4
        if k < 4:
            lt = t - k * per; z = 1.0 + 0.045 * eio(lt / per)
            if k == 0 and t < T["night_hook"]:
                frame = view(P["modern-glass_n"], z); night = True
            else:
                frame = view(P[STY[k]], z)
                if k > 0 and lt < 0.5:   # wipe in from the left with a terracotta scan line
                    prev = view(P[STY[k - 1]], 1.045)
                    xw = int(W * ease(lt / 0.5) * 1.02)
                    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle([0, 0, xw, H], fill=255)
                    frame = Image.composite(frame, prev, m)
                    ImageDraw.Draw(frame).rectangle([xw - 3, 250, xw + 3, 1180], fill=ACC)
                if k == 0 and t < T["night_hook"] + 2 / FPS:
                    frame = Image.blend(frame, Image.new("RGB", (W, H), (255, 255, 255)), 0.45)
        else:
            frame = Image.new("RGB", (W, H), PAPER)
            for i, t_ in enumerate(tiles):
                a = ease((t - t_grid - i * 0.12) / 0.35)
                if a <= 0: continue
                x = 90 + (i % 2) * (tw + 40); y = 250 + (i // 2) * (th + 66) + int((1 - a) * 30)
                tt = t_.copy(); tt.putalpha(int(255 * a)); frame.paste(tt, (x, y), tt)
        ui = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ui)
        if k < 4:   # paper scrim under the label/caption band
            bgc = NIGHT if night else PAPER
            for yy in range(960, 1060, 4): d.rectangle([0, yy, W, yy + 4], fill=bgc + (int(225 * (yy - 960) / 100),))
            d.rectangle([0, 1060, W, H], fill=bgc + (225,))
        acc = ACC_N if night else ACC; ink = INK_N if night else INK
        if k < 4:
            st = spec["styles"][k]; lt = t - k * per; a = int(255 * ease((lt - 0.35) / 0.3)) if k > 0 else 255
            d.text((66, 1130), str(k + 1), font=F(SERIF, 230), fill=acc + (a,), anchor="ls")
            d.text((200, 1060), st["name"], font=F(MONO, 34, b"Bold"), fill=ink + (a,), anchor="ls")
            d.text((200, 1104), st["kit"], font=F(MONO, 22, b"Medium"), fill=(MUTED_N if night else MUTED) + (a,), anchor="ls")
            hud(d, spec, night, k, clamp(lt / per))
        else:
            for i in range(4):
                a = int(255 * ease((t - t_grid - i * 0.12) / 0.35))
                x = 90 + (i % 2) * (tw + 40); y = 250 + (i // 2) * (th + 66)
                d.text((x + 6, y + th + 8), str(i + 1), font=F(SERIF, 64), fill=ACC + (a,), anchor="lt")
                d.text((x + 52, y + th + 30), spec["styles"][i]["name"], font=F(MONO, 22, b"Medium"), fill=INK + (a,), anchor="lt")
            hud(d, spec, False, None, 1)
            d.text((1008, 1520), "@the.arch_studio_", font=F(MONO, 26, b"Bold"), fill=INK + (255,), anchor="rs")
        draw_caption(ui, d, t, CW, night, dur - 0.05)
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


def split(A, B, xf):
    """left of xf (0..1) from A, right from B."""
    xw = int(W * clamp(xf)); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle([0, 0, xw, H], fill=255)
    return Image.composite(A, B, m), xw


def hud_vs(d, spec, night, k, frac):
    ink = INK_N if night else INK; mut = MUTED_N if night else MUTED; acc = ACC_N if night else ACC
    m26 = F(MONO, 26, b"Medium"); m20 = F(MONO, 20, b"Regular")
    d.text((72, 140), "THE ARCH STUDIO", font=m26, fill=ink + (255,), anchor="ls")
    d.text((72, 176), f"EK PLOT, 4 CHEHRE Nº{spec['no']:02d}", font=m26, fill=mut + (255,), anchor="ls")
    d.text((1008, 140), spec["plan_label"], font=m26, fill=mut + (255,), anchor="rs")
    d.text((1008, 192), spec["plot_label"], font=F(MONO, 44, b"Medium"), fill=ink + (255,), anchor="rs")
    d.text((1008, 228), spec["vastu_label"], font=F(MONO, 22, b"Medium"), fill=acc + (255,), anchor="rs")
    n = len(spec["beats"]); x0, x1, y = 72, 1008, 1440; sw = (x1 - x0) / n
    for i in range(n):
        a, b = x0 + i * sw + 4, x0 + (i + 1) * sw - 4
        d.rectangle([a, y, b, y + 12], outline=ink + (200,), width=2)
        if i < k: d.rectangle([a, y, b, y + 12], fill=ink + (230,))
        elif i == k: d.rectangle([a, y, a + (b - a) * frac, y + 12], fill=acc + (255,))
    d.text((540, 1560), "CONCEPT DESIGN · NOT A CLIENT PROJECT", font=m20, fill=mut + (170,), anchor="ms")


def compose_vs(spec, wd, out):
    """2-style versus loop: split hook -> style 1 -> style 2 -> style 2 night -> slider sweep -> vote (loops to the hook)."""
    P = plates(spec, wd); ka, kb = [st["key"] for st in spec["styles"]]; nk = spec.get("night", kb) + "_n"
    B = spec["beats"]; starts = [b["t"] for b in B]; dur = spec["timeline"]["dur"]; ends = starts[1:] + [dur]; N = int(round(dur * FPS))
    CW = caption_words(spec["captions"]); names = [st["name"] for st in spec["styles"]]
    PREV = [float(x) for x in os.environ.get("PREVIEW", "").split(",") if x]
    ff = None
    if not PREV:
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", os.path.join(wd, "video.mp4")], stdin=subprocess.PIPE)
    sfx = [(0.0, "tink")]
    for b in B[1:]:
        sfx += [(b["t"], "scratch"), (b["t"] + 0.45, "thud")] if b["kind"] != "slider" else [(b["t"], "sweep")]
    cache = {}
    def V(key, z):
        zk = round(z, 3)
        if (key, zk) not in cache:
            if len(cache) > 6: cache.clear()
            cache[(key, zk)] = view(P[key], z)
        return cache[(key, zk)]
    for fi in ([int(x * FPS) for x in PREV] if PREV else range(N)):
        t = fi / FPS; k = max(i for i, s0 in enumerate(starts) if t >= s0 - 1e-6); b = B[k]; lt = t - b["t"]; L = ends[k] - b["t"]; u = clamp(lt / L)
        night = b["kind"] == "night"; xw = None; lab = None
        if b["kind"] in ("split", "vote"):
            frame, xw = split(V(ka, 1.0), V(kb, 1.0), 0.5)
        elif b["kind"] == "slider":
            xs = 0.5 + 0.36 * math.sin(2 * math.pi * eio(u) * 1.0 + math.pi) if u < 1 else 0.5
            frame, xw = split(V(ka, 1.0), V(kb, 1.0), xs)
        else:
            key = {"a": ka, "b": kb, "night": nk}[b["kind"]]; z = 1.0 + 0.045 * eio(u)
            frame = view(P[key], z)
            if lt < 0.5 and k > 0:   # wipe in with a terracotta scan line
                pk = B[k - 1]["kind"]; prevk = {"a": ka, "b": kb, "night": nk}.get(pk, ka)
                prev = view(P[prevk], 1.045 if pk in ("a", "b", "night") else 1.0)
                xx = int(W * ease(lt / 0.5) * 1.02); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle([0, 0, xx, H], fill=255)
                frame = Image.composite(frame, prev, m); ImageDraw.Draw(frame).rectangle([xx - 3, 250, xx + 3, 1180], fill=ACC)
            lab = {"a": 0, "b": 1, "night": 1}[b["kind"]]
        ui = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ui)
        bgc = NIGHT if night else PAPER
        for yy in range(960, 1060, 4): d.rectangle([0, yy, W, yy + 4], fill=bgc + (int(225 * (yy - 960) / 100),))
        d.rectangle([0, 1060, W, H], fill=bgc + (225,))
        acc = ACC_N if night else ACC; ink = INK_N if night else INK; mut = MUTED_N if night else MUTED
        if xw is not None:   # divider + handle + side labels
            d.rectangle([xw - 3, 250, xw + 3, 975], fill=ACC + (255,))
            d.ellipse([xw - 26, 600, xw + 26, 652], fill=ACC + (255,)); d.text((xw, 626), "‹ ›", font=F(MONO, 26, b"Bold"), fill=PAPER + (255,), anchor="mm")
            for i, (xa, anc) in enumerate([(max(30, xw - 24), "rs"), (min(W - 30, xw + 24), "ls")]):
                d.text((xa, 1010), str(i + 1), font=F(SERIF, 110), fill=ACC + (255,), anchor=anc)
                fn = F(MONO, 24, b"Bold"); tl = d.textlength(names[i], font=fn)
                nx = xa - 70 if i == 0 else xa + 70
                nx = max(nx, 30 + tl) if i == 0 else min(nx, W - 30 - tl)
                d.text((nx, 990), names[i], font=fn, fill=INK + (255,), anchor=anc)
            if b["kind"] == "vote":
                a = int(255 * ease(lt / 0.35))
                d.text((540, 1128), "1 ya 2?", font=F(SERIF, 112), fill=ACC + (a,), anchor="ms")
                d.text((1008, 1520), "@the.arch_studio_", font=F(MONO, 26, b"Bold"), fill=INK + (255,), anchor="rs")
            else:
                d.text((540, 1065), b.get("line", ""), font=F(MONO, 30, b"Bold"), fill=INK + (255,), anchor="ms")
                d.text((540, 1102), b.get("sub", ""), font=F(MONO, 22, b"Medium"), fill=MUTED + (255,), anchor="ms")
        else:
            st = spec["styles"][lab]; a = int(255 * ease((lt - 0.35) / 0.3)) if k > 0 else 255
            d.text((66, 1130), str(lab + 1), font=F(SERIF, 230), fill=acc + (a,), anchor="ls")
            d.text((200, 1060), st["name"] + (" · NIGHT" if night else ""), font=F(MONO, 34, b"Bold"), fill=ink + (a,), anchor="ls")
            d.text((200, 1104), b.get("sub", st["kit"]), font=F(MONO, 22, b"Medium"), fill=mut + (a,), anchor="ls")
        hud_vs(d, spec, night, k, u)
        draw_caption(ui, d, t, CW, night, dur - 0.05)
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
