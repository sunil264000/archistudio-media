"""Chandigarh Decoded Ep01 in v2 style (uses story2 patches + fx)."""
import sys, os, math, inspect, subprocess
sys.path.insert(0, "/home/claude/story"); sys.path.insert(0, "/home/claude/fx")
_a = sys.argv; sys.argv = ["x", "lib"]
import story2 as S2
sys.argv = _a
import fx
from PIL import Image, ImageDraw
R = S2.R
W, H, FPS = fx.W, fx.H, fx.FPS
VO = "/mnt/user-data/uploads/Videos/ArchiReels/src/ep01_vo.mp3"
END = 58.4; DUR = 61.8
S2.S["cd01"] = dict(series="CHANDIGARH DECODED", ep=1, title="Chandigarh kyun bana", lines=[])

# rewrite frame(): drop the old end card and the two portrait photo cards (replaced by text cards)
src = inspect.getsource(R.frame)
a = src.index("    if t >= 58.4:"); b = src.index("    subtitle(fr, t)")
src = src[:a] + src[b:]
src = src.replace('card(fr, "ph_nehru.jpg", W / 2, 360, 440, 560, "Jawaharlal Nehru", "Photo: public domain", 40.0, 44.4, t, rot=2, gray=True)',
                  'S2.tcard2(fr, "JAWAHARLAL NEHRU", "Pradhan Mantri ka sapna", env(t, 40.0, 44.4, 0.35, 0.3), 420)')
src = src.replace('card(fr, "ph_prasad.jpg", W / 2, 330, 460, 560, "Dr. Rajendra Prasad", "Photo: public domain", 49.7, 53.15, t, rot=-2, gray=True)',
                  'S2.tcard2(fr, "DR. RAJENDRA PRASAD", "Rashtrapati ne kiya udghaatan", env(t, 49.7, 53.15, 0.35, 0.3), 420)')
src = src.replace("    credit_line(fr,", "    if t < END: credit_line(fr,")
R.S2 = S2; R.END = END
exec(src, R.__dict__)

def subtitle_v2(fr, t):
    if t > END + 0.3: return
    for s0, s1, txt, hl in R.CUES:
        if s0 - 0.05 <= t <= s1 + 0.12:
            fx.kinetic_sub(fr, txt.split(), hl, t - s0, s1 - s0 + 0.1); return
R.subtitle = subtitle_v2

BIG_T = []
def big_v2(fr, s, y, t0, t1, t, size=230, color=fx.GOLD, sub=None, subcolor=fx.WHITE):
    if t < t0 - 0.01 or t > t1 + 0.3: return
    fx.slam(fr, s, min(max(y, 420), 900), t - t0, size=min(size, 220), color=color, sub=sub, out_t=t1 - t0 - 0.2)
R.big = big_v2

def header_v2(fr, t):
    S2.STATE["t"] = t; S2.header2(fr, "cd01")
R.header = header_v2

class FakeEp:
    vdur = END + 0.2; spec = {"mode": "map"}

CUTS = [8.16, 27.12, 41.2]
BIGS = [0.0, 5.6, 13.2, 25.4, 32.36, 37.6, 44.5, 47.3]
def frame(t):
    S2.STATE.update(t=t, ep=FakeEp())
    fr = R.frame(min(t, R.DUR - 0.01)).convert("RGBA")
    if t >= END:
        S2.endcard2(fr, "cd01", fx.ease((t - END) / 0.5), ("EPISODE 02", "Pehla plan kiska tha?"), "Tum kaunse sector mein rehte ho?")
    S2.hud(fr, R.camera(min(t, R.DUR - 0.01)), t)
    d = ImageDraw.Draw(fr); fx.progress_bar(d, t / DUR)
    im = fr.convert("RGB")
    z = 1 + 0.2 * (1 - fx.ease(t / 0.7)) + fx.punch(t, [c[0] for c in R.CUES[1:]], 0.03, 0.25) + fx.punch(t, BIGS[1:], 0.05, 0.3) + 0.012 * math.sin(t * 0.9)
    sx, sy = fx.shake(t, 0.0, 16, 0.4)
    for bb in BIGS[1:]: x2, y2 = fx.shake(t, bb + 0.05, 10, 0.3, seed=int(bb * 10)); sx += x2; sy += y2
    im = fx.cam_transform(im, z, sx, sy, 0.004 * math.sin(t * 0.7))
    kb = max([0.0] + [1 - abs(t - c) / 0.11 for c in CUTS] + ([1 - t / 0.5] if t < 0.5 else []))
    im = fx.zoom_blur(im, kb)
    im = fx.flash(im, 0.9 * (1 - fx.ease(t / 0.18)))
    return im

def sound(path):
    m = fx.Mix(DUR, seed=1); m.load_voice(VO, 0.0); m.groove(bpm=100, key=1)
    m.add(m.S, 0, m.impact(), 0.9)
    for c in CUTS: m.add(m.S, c - 0.25, m.whoosh(0.45), 0.5)
    for bb in BIGS[1:]: m.add(m.S, bb, m.impact(0.6), 0.65); m.add(m.S, bb, m.pop(), 0.3)
    m.add(m.S, END - 1.3, m.riser(1.2), 0.5); m.add(m.S, END, m.impact(), 0.8)
    m.write(path, duck=0.24, music_gain=0.62)

if __name__ == "__main__":
    out = "/home/claude/story/out2"; os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:
        for t in map(float, sys.argv[1:]): frame(t).save(f"{out}/st_cd01_{t:05.2f}.jpg", quality=88)
        sys.exit()
    vt = f"{out}/cd01_v.mp4"; nfr = round(DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", vt], stdin=subprocess.PIPE)
    for i in range(nfr): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    sound(f"{out}/cd01_a.wav")
    name = "Chandigarh Decoded Ep01 Chandigarh kyun bana"; o = f"{out}/{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vt, "-i", f"{out}/cd01_a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", o + ".tmp.mp4"], check=True)
    os.replace(o + ".tmp.mp4", o); os.remove(vt); os.remove(f"{out}/cd01_a.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.9", "-i", o, "-frames:v", "1", "-q:v", "2", f"{out}/{name} cover.jpg"], check=True)
    print(o)
