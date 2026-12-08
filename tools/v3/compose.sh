set -euo pipefail
# ArchiStudio v3 composer (runs inside the ElevenLabs sandbox node "v3 compose").
# Inputs (env): $EDL (json text), $OV (overlay webm with alpha + bed audio, cover frames at the end), $VOICE (mp3),
#               photo inputs named in EDL plates[].img -> env var of the upper-cased key (e.g. P1_STATUES).
cat > "$TMP/compose.py" <<'PY'
import os, json, subprocess, math
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
W, H, FPS = 1080, 1920, 30
E = json.loads(open(os.environ["EDL_FILE"]).read())
DUR = E["dur"]
def lut(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.10 + 0.5, 0, 1)                      # contrast
    g = a.mean(2, keepdims=True); a = np.clip(g + (a - g) * 1.12, 0, 1)  # saturation
    a[..., 0] = np.clip(a[..., 0] * 1.03, 0, 1); a[..., 2] = np.clip(a[..., 2] * 0.96, 0, 1)  # warm
    return Image.fromarray((a * 255).astype(np.uint8))
CACHE = {}
def prep(key):
    if key in CACHE: return CACHE[key]
    src = lut(Image.open(os.environ[key.upper()]))
    w, h = src.size
    if h >= 1500 and w >= 1000:   # full-bleed source
        s = max(W * 1.3 / w, H * 1.3 / h); big = src.resize((int(w * s), int(h * s)), Image.LANCZOS)
        CACHE[key] = ("full", big)
    else:                          # card on blurred bed
        s = max(W * 1.15 / w, H * 1.15 / h); bed = src.resize((int(w * s), int(h * s)), Image.BILINEAR)
        bed = bed.crop(((bed.width - int(W * 1.15)) // 2, (bed.height - int(H * 1.15)) // 2, (bed.width + int(W * 1.15)) // 2, (bed.height + int(H * 1.15)) // 2))
        bed = bed.filter(ImageFilter.GaussianBlur(38)); bed = Image.eval(bed, lambda v: int(v * 0.55))
        cw = 960; card = src.resize((int(cw * 1.12), int(cw * 1.12 * h / w)), Image.LANCZOS)
        chh = int(cw * card.height / card.width)
        sh = Image.new("RGBA", (cw + 80, chh + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([40, 50, cw + 40, chh + 50], 36, fill=(0, 0, 0, 170))
        sh = sh.filter(ImageFilter.GaussianBlur(24))
        m = Image.new("L", (cw, chh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, chh - 1], 32, fill=255)
        bedc = bed.copy().convert("RGBA")
        CACHE[key] = ("card", (bedc, card, sh, m))
    return CACHE[key]
def ease(x): x = min(1, max(0, x)); return 0.5 - 0.5 * math.cos(math.pi * x)
def motion(move, u):
    # returns zoom, dx, dy in [-1,1] travel units
    u2 = ease(u)
    return {"in": (1.0 + 0.16 * u2, 0, 0), "in_fast": (1.22 - 0.2 * (1 - (1 - u) ** 3), 0, 0), "in_slow": (1.0 + 0.08 * u2, 0, 0),
            "out": (1.18 - 0.16 * u2, 0, 0), "left": (1.08, 0.6 - 1.2 * u2, 0), "right": (1.08, -0.6 + 1.2 * u2, 0),
            "up": (1.08, 0, 0.6 - 1.2 * u2)}.get(move, (1.05, 0, 0))
MASK = None
def plate_frame(pl, t):
    kind, data = prep(pl["img"]); u = (t - pl["t0"]) / max(0.01, pl["t1"] - pl["t0"])
    z, dx, dy = motion(pl.get("move", "in"), u)
    if kind == "full":
        big = data; cw, ch = W / z * 1.0, H / z * 1.0
        # visible window inside big (which is 1.3x cover)
        mx = (big.width - cw) / 2; my = (big.height - ch) / 2
        cx = big.width / 2 + dx * mx * 0.9; cy = big.height / 2 + dy * my * 0.9
        box = (int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))
        return big.crop(box).resize((W, H), Image.BILINEAR)
    bed, card, sh, m = data
    off = int(20 * math.sin(t * 0.5))
    fr = bed.crop((int(W * 0.075) + off, int(H * 0.075), int(W * 0.075) + off + W, int(H * 0.075) + H))
    cw = 960; chh = int(cw * card.height / card.width)
    zz = 1.0 + (z - 1.0) * 0.6
    vw, vh = card.width / zz, card.height / zz
    cx = card.width / 2 + dx * (card.width - vw) / 2; cy = card.height / 2 + dy * (card.height - vh) / 2
    view = card.crop((int(cx - vw / 2), int(cy - vh / 2), int(cx + vw / 2), int(cy + vh / 2))).resize((cw, chh), Image.BILINEAR)
    y0 = 990 - chh // 2
    fr.alpha_composite(sh, ((W - cw) // 2 - 40, y0 - 40))
    fr.paste(view, ((W - cw) // 2, y0), m)
    return fr.convert("RGB")
def frame(t):
    pls = E["plates"]
    cur = [p for p in pls if p["t0"] <= t < p["t1"]] or [pls[-1]]
    im = plate_frame(cur[0], t)
    i = pls.index(cur[0])
    if i > 0 and t - cur[0]["t0"] < 0.2:   # 0.2 s cross-dissolve from previous plate
        a = (t - cur[0]["t0"]) / 0.2
        im = Image.blend(plate_frame(pls[i - 1], t), im, a)
    return im
N = round(DUR * FPS); NCOV = E.get("ncov", 6); CT = E.get("cover_t", 2.2)
vf = ("[0:v]format=yuv420p[base];[1:v]format=yuva420p[ov];[base][ov]overlay=format=auto,noise=alls=5:allf=t,"
      "vignette=angle=PI/5[v]")
af = ("[2:a]aresample=44100,highpass=f=85,equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3800:t=q:w=1:g=3.5,"
      "acompressor=threshold=-20dB:ratio=3.5:attack=4:release=90:makeup=3,alimiter=limit=0.9,apad=pad_dur=6,asplit=2[v1][v2];"
      "[1:a]aresample=44100,volume=0.6[bed];[bed][v1]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=350[duck];"
      "[duck][v2]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]")
cmd = ["ffmpeg", "-y", "-v", "warning", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-c:v", "libvpx-vp9", "-i", os.environ["OV"], "-i", os.environ["VOICE"],
       "-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-threads", "0",
       "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{(N + NCOV) / FPS:.3f}", "-movflags", "+faststart",
       os.path.join(os.environ["OUT"], "reel.mp4")]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(frame(i / FPS).tobytes())
cv = frame(CT).tobytes()
for i in range(NCOV): p.stdin.write(cv)
p.stdin.close(); assert p.wait() == 0
PY
EDL_FILE="$EDL_FILE" python3 "$TMP/compose.py"
