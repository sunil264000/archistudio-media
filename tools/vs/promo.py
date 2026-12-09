"""Bundle promo reel (GROWTH.md 13): music-only Ken-Burns over watermarked store previews + big text, end card.
Usage: python3 tools/vs/promo.py tools/vs/specs/promoNN.json <out.mp4> [stills comma list]
Spec: {"seed":1, "hook":[l1,l2], "shots":[{"img":"store/img/x.jpg","dur":3,"top":"..","sub":"..","crop":[x0,y0,x1,y1] (0-1), "zoom":[1.0,1.15]}], "end":[l1,l2]}
"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline", "fx"))
import fx
from fx import W, H, FPS, F, ANTON, IK, IB, GOLD, WHITE, ease, back, clamp, tw
from PIL import Image, ImageDraw

S = json.load(open(sys.argv[1])); END = 3.0
T0 = []; t = 0
for sh in S["shots"]: T0.append(t); t += sh["dur"]
DUR = t + END
BG = fx.Backdrop(c0=(14, 12, 18), c1=(120, 20, 40), c2=(30, 50, 90), seed=S.get("seed", 1))
IMGS = {}
def img(p):
    if p not in IMGS: IMGS[p] = Image.open(p).convert("RGB")
    return IMGS[p]

def ctext(d, s, y, f, col, a=1.0, stroke=6):
    w = tw(d, s, f)
    if w > 940: f = F(f.path, int(f.size * 940 / w)); w = tw(d, s, f)
    d.text((W / 2 - w / 2, y), s, font=f, fill=col + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(255 * a)))

CARD = (60, 560, W - 60, 1380)
def card(fr, sh, lt):
    im = img(sh["img"]); iw, ih = im.size
    x0, y0, x1, y1 = sh.get("crop", [0, 0, 1, 1]); z0, z1 = sh.get("zoom", [1.0, 1.12])
    z = z0 + (z1 - z0) * (lt / sh["dur"])
    cw, ch = CARD[2] - CARD[0], CARD[3] - CARD[1]
    rw, rh = (x1 - x0) * iw / z, (y1 - y0) * ih / z
    ar = cw / ch
    if rw / rh > ar: rw = rh * ar
    else: rh = rw / ar
    cx, cy = (x0 + x1) / 2 * iw, (y0 + y1) / 2 * ih
    box = (int(cx - rw / 2), int(cy - rh / 2), int(cx + rw / 2), int(cy + rh / 2))
    pane = Image.new("RGB", (cw, ch), "white"); crop = im.crop(box).resize((cw, ch), Image.LANCZOS); pane.paste(crop)
    m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], 28, fill=255)
    a = ease(lt / 0.25); off = int((1 - a) * 80)
    fr.paste(pane, (CARD[0], CARD[1] + off), m)

def frame(t):
    fr = BG.frame(t); d = ImageDraw.Draw(fr)
    if t < DUR - END:
        i = max(k for k in range(len(T0)) if T0[k] <= t); sh = S["shots"][i]; lt = t - T0[i]
        card(fr, sh, lt if i else max(lt, 0.25)); d = ImageDraw.Draw(fr)
        if i == 0:
            ctext(d, S["hook"][0], 220, F(ANTON, 112), WHITE); ctext(d, S["hook"][1], 370, F(ANTON, 130), GOLD)
        else:
            a = ease(lt / 0.2)
            ctext(d, sh["top"], 260, F(ANTON, 120), WHITE, a)
            if sh.get("sub"): ctext(d, sh["sub"], 420, F(IK, 64), GOLD, a, 5)
        if sh.get("cap"): ctext(d, sh["cap"], 1410, F(IB, 48), WHITE, 1.0, 4)
    else:
        lt = t - (DUR - END)
        ctext(d, S["end"][0], 520, F(ANTON, 120), WHITE, ease(lt / 0.2))
        ctext(d, S["end"][1], 690, F(ANTON, 120), GOLD, ease((lt - 0.25) / 0.2))
        f = F(IK, 60); s = "@the.arch_studio_"
        a = ease((lt - 0.6) / 0.25); w = tw(d, s, f)
        d.rounded_rectangle([W / 2 - w / 2 - 30, 920, W / 2 + w / 2 + 30, 1020], 50, fill=(200, 16, 46, int(255 * a)))
        d.text((W / 2 - w / 2, 935), s, font=f, fill=WHITE + (int(255 * a),))
        ctext(d, "Free sample + bundle: link in bio", 1100, F(IB, 54), WHITE, ease((lt - 0.9) / 0.25), 4)
    for k in T0[1:] + [DUR - END]:
        if k <= t < k + 0.1: fr = fx.flash(fr, 0.3)
    return fr.convert("RGB")

def sound(path):
    m = fx.Mix(DUR, seed=S.get("seed", 1)); m.groove(bpm=112, key=2)
    m.add(m.S, 0, m.impact(), 1.0)
    for k in T0[1:] + [DUR - END]: m.add(m.S, k - 0.25, m.whoosh(0.4), 0.7); m.add(m.S, k, m.impact(0.5), 0.4)
    m.add(m.S, DUR - END + 0.6, m.ding(), 0.6)
    m.write(path, music_gain=0.8, fade_out=1.0)

if __name__ == "__main__":
    out = sys.argv[2]
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(","): frame(float(s)).save(f"{out}_{s}.png")
        sys.exit()
    wav = out + ".wav"; sound(wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(wav); print("ok", out, DUR)
