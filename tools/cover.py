"""Designed cover (thumbnail) for every reel, in the brand-kit look.
Writes v/<id>_cover.jpg (1080x1920). All text sits inside the 3:4 profile-grid crop (y 240..1680),
so the cover reads the same on the reel, in the profile grid and as a YouTube Short.

  python3 tools/cover.py            # every video in v/ that has a tracker row
  python3 tools/cover.py cd01 q09   # only these
  python3 tools/cover.py --sheet    # also write /tmp/cover_sheet.jpg (contact sheet)
"""
import csv, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = f"{ROOT}/pipeline/fonts"
W, H = 1080, 1920
GOLD, INK, CYAN, WHITE, SOFT = (255, 196, 54), (10, 12, 18), (90, 210, 255), (255, 255, 255), (205, 215, 230)
SERIES = {"cd": ("CHANDIGARH DECODED", CYAN), "q": ("ARCHI QUIZ", GOLD), "ae": ("ARCHITECTURE EXPLAINED", (60, 230, 140)),
          "db": ("DRAWING BASICS", (255, 140, 90))}
F = lambda name, s: ImageFont.truetype(f"{FD}/{name}", s)
rows = {r["id"]: r for r in csv.DictReader(open(f"{ROOT}/content/tracker.csv", encoding="utf-8"))}

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip() or 10)

def frame(p, t):
    out = "/tmp/_cov_frame.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-q:v", "2", out], check=True)
    return Image.open(out).convert("RGB").resize((W, H))

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def mark(d, x, y, s, col=GOLD, bar=WHITE):
    k = s / 200; P = lambda px, py: (x + px * k, y + py * k)
    pts = [P(52, 176), P(52, 112)]
    for i in range(1, 21):
        t = i / 20; pts.append(P((1-t)**2*52 + 2*(1-t)*t*52 + t*t*100, (1-t)**2*112 + 2*(1-t)*t*62 + t*t*26))
    for i in range(1, 21):
        t = i / 20; pts.append(P((1-t)**2*100 + 2*(1-t)*t*148 + t*t*148, (1-t)**2*26 + 2*(1-t)*t*62 + t*t*112))
    pts.append(P(148, 176))
    d.line(pts, fill=col, width=max(3, int(17 * k)), joint="curve")
    d.line([P(66, 128), P(134, 128)], fill=bar, width=max(2, int(7 * k)))
    d.line([P(28, 184), P(172, 184)], fill=col, width=max(2, int(9 * k)))

def cover(vid):
    r = rows[vid]; pre = "q" if vid.startswith("q") else vid[:2]
    sname, accent = SERIES[pre]
    src = f"{ROOT}/v/{vid}.mp4"
    # background: a late frame (map / diagram fully drawn), blurred and darkened so the type leads
    D = dur(src)
    t_bg = {"q": 6.2, "cd": D * 0.55, "ae": D * 0.5, "db": D * 0.5}[pre]
    bg = frame(src, t_bg)
    sharp = bg.copy()
    bg = bg.filter(ImageFilter.GaussianBlur(18)); bg = ImageEnhance.Brightness(bg).enhance(0.42)
    im = bg.copy()
    # a sharp window of the real visual in the middle band, framed in the accent colour
    # 1:1 crop of the clean visual band of the frame (no subtitles, no headers): map, diagram or quiz figure
    y0 = {"q": 600, "cd": 690, "ae": 640, "db": 640}[pre]
    win = (90, 1010, W - 90, 1490)
    crop = sharp.crop((90, y0, W - 90, y0 + 480))
    if pre == "cd":   # clean satellite + glowing road grid from the map sources (no subtitles), a different area per episode
        sat = Image.open(f"{ROOT}/pipeline/ep01/src/chd_z15.jpg").convert("RGB")
        rd = Image.open(f"{ROOT}/pipeline/ep01/src/chd_roads_z15.png").convert("RGBA")
        n = int(r["ep"]); cx, cy = 2048 + ((n * 7) % 5 - 2) * 260, 2048 + ((n * 3) % 5 - 2) * 220
        box = (cx - 900, cy - 480, cx + 900, cy + 480)
        base = ImageEnhance.Brightness(sat.crop(box)).enhance(0.55).convert("RGBA")
        a = rd.crop(box).split()[3]
        glow = Image.new("RGBA", base.size, GOLD + (0,)); glow.putalpha(a.filter(ImageFilter.GaussianBlur(6)).point(lambda v: min(255, v * 2)))
        line = Image.new("RGBA", base.size, (255, 226, 140, 0)); line.putalpha(a)
        crop = Image.alpha_composite(Image.alpha_composite(base, glow), line).convert("RGB").resize((900, 480), Image.LANCZOS)
    crop = ImageEnhance.Brightness(crop).enhance(0.9)
    m = Image.new("L", crop.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, crop.size[0] - 1, crop.size[1] - 1], 36, fill=255)
    im.paste(crop, win[:2], m)
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle(win, 36, outline=accent + (255,), width=6)
    # top: brand + series chip (inside the 3:4 crop)
    mark(d, 90, 262, 84)
    d.text((196, 286), "THE ARCH STUDIO", font=F("Anton-Regular.ttf", 44), fill=WHITE)
    chip_font = F("InterDisplay-Black.otf", 34)
    tw = d.textlength(sname, font=chip_font)
    d.rounded_rectangle([90, 392, 90 + tw + 48, 452], 30, fill=accent + (255,))
    d.text((114, 400), sname, font=chip_font, fill=INK)
    ep = f"EP {int(r['ep']):02d}"
    ew = d.textlength(ep, font=chip_font)
    d.rounded_rectangle([90 + tw + 64, 392, 90 + tw + 64 + ew + 48, 452], 30, outline=WHITE + (255,), width=3)
    d.text((90 + tw + 88, 400), ep, font=chip_font, fill=WHITE)
    # title: big, max 3 lines, shrinks to fit 460 px of height
    title = r["title"].upper()
    for size in (150, 132, 116, 102, 90, 80):
        tf = F("Anton-Regular.ttf", size); lines = wrap(d, title, tf, W - 180)
        if len(lines) <= 3 and len(lines) * size * 1.05 <= 470: break
    y = 500
    for i, ln in enumerate(lines):
        col = accent if i == len(lines) - 1 and len(lines) > 1 else WHITE
        d.text((92, y + 4), ln, font=tf, fill=(0, 0, 0, 150)); d.text((90, y), ln, font=tf, fill=col)
        y += int(size * 1.05)
    # bottom of the grid crop: call to action
    cta = {"q": "6 sawaal · 5 sec each · score batao", "cd": "Chandigarh ki kahani, map pe", "ae": "Ek concept, 60 second mein",
           "db": "Drawing seekho, step by step"}[pre]
    d.text((90, 1590), cta, font=F("InterDisplay-SemiBold.otf", 40), fill=SOFT)
    out = f"{ROOT}/v/{vid}_cover.jpg"
    im.save(out, quality=92)
    return out

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ids = args or sorted(f[:-4] for f in os.listdir(f"{ROOT}/v") if f.endswith(".mp4") and f[:-4] in rows)
    outs = [cover(i) for i in ids]
    print(len(outs), "covers")
    if "--sheet" in sys.argv:
        th = [Image.open(o).resize((216, 384)) for o in outs[:24]]
        sh = Image.new("RGB", (216 * 8, 384 * ((len(th) + 7) // 8)), "white")
        for k, t in enumerate(th): sh.paste(t, ((k % 8) * 216, (k // 8) * 384))
        sh.save("/tmp/cover_sheet.jpg", quality=85)
