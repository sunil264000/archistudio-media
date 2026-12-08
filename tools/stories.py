"""Daily Instagram story renderer, in the brand-kit look (see the Brand Kit design canvas).
Writes 1080x1920 files to s/ in the repo root, ready to push and schedule as IG stories.

  python3 tools/stories.py fact   <slug> "<BIG LINE>" "<second line>" "<one-sentence explanation>" "<reel pointer>"
  python3 tools/stories.py poll   <slug> "<question>" "<context line>" "<option A>" "<option B>" "<when the answer comes>"
  python3 tools/stories.py teaser <slug> <reel id e.g. cd08> "<series · EP NN>" "<hook line>"

Leave the poll sticker area empty in the art: the real Instagram poll sticker can't be added by API,
so the card points to the reel for the answer. The teaser is a 6 s mp4 from the reel with branded framing.
"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/s"; os.makedirs(OUT, exist_ok=True)
FD = f"{ROOT}/pipeline/fonts"
ANTON, INTER_B, INTER_S, MONO = (f"{FD}/Anton-Regular.ttf", f"{FD}/InterDisplay-Black.otf",
                                 f"{FD}/InterDisplay-SemiBold.otf", f"{FD}/DejaVuSansMono.ttf")
W, H = 1080, 1920
INK, BLUE, GOLD, CYAN, WHITE, SOFT, BROWN = (10, 12, 18), (14, 20, 32), (255, 196, 54), (90, 210, 255), (255, 255, 255), (201, 211, 226), (58, 42, 0)
X0, X1 = 88, W - 88          # IG story safe sides
TOP, BOT = 250, H - 320      # keep clear of IG header and reply bar

def F(p, s): return ImageFont.truetype(p, s)
def wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def block(d, y, text, font, fill, lh, width=X1 - X0):
    for ln in wrap(d, text, font, width):
        d.text((X0, y), ln, font=font, fill=fill); y += lh
    return y
def grid(im, step=60, a=18):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(ov)
    for x in range(0, W, step): g.line([(x, 0), (x, H)], fill=CYAN + (a,), width=2)
    for y in range(0, H, step): g.line([(0, y), (W, y)], fill=CYAN + (a,), width=2)
    return Image.alpha_composite(im.convert("RGBA"), ov)
def mark(d, x, y, s, col=GOLD, bar=WHITE):
    k = s / 200
    P = lambda px, py: (x + px * k, y + py * k)
    pts = [P(52, 176), P(52, 112)]
    for i in range(1, 21):
        t = i / 20; pts.append(P((1-t)**2*52 + 2*(1-t)*t*52 + t*t*100, (1-t)**2*112 + 2*(1-t)*t*62 + t*t*26))
    for i in range(1, 21):
        t = i / 20; pts.append(P((1-t)**2*100 + 2*(1-t)*t*148 + t*t*148, (1-t)**2*26 + 2*(1-t)*t*62 + t*t*112))
    pts.append(P(148, 176))
    d.line(pts, fill=col, width=max(3, int(17 * k)), joint="curve")
    d.line([P(66, 128), P(134, 128)], fill=bar, width=max(2, int(7 * k)))
    d.line([P(28, 184), P(172, 184)], fill=col, width=max(2, int(9 * k)))

def fact(slug, big, second, expl, pointer):
    im = grid(Image.new("RGB", (W, H), BLUE)); d = ImageDraw.Draw(im)
    mark(d, X0, TOP, 70); d.text((X0 + 90, TOP + 22), "AAJ KA ARCHI FACT", font=F(MONO, 30), fill=GOLD)
    y = 640
    y = block(d, y, big, F(ANTON, 190), GOLD, 200) + 60
    y = block(d, y, second, F(ANTON, 80), WHITE, 88) + 40
    block(d, y, expl, F(INTER_S, 42), SOFT, 60)
    d.rounded_rectangle([X0, BOT - 190, X1, BOT], 32, fill=(52, 46, 30), outline=(160, 126, 40), width=2)
    d.text((X0 + 40, BOT - 150), "Poori baat reel mein", font=F(INTER_B, 38), fill=WHITE)
    d.text((X0 + 40, BOT - 90), pointer, font=F(INTER_S, 30), fill=SOFT)
    p = f"{OUT}/{slug}.png"; im.convert("RGB").save(p); return p

def poll(slug, q, ctx, a, b, when):
    im = Image.new("RGB", (W, H), GOLD); d = ImageDraw.Draw(im)
    d.text((X0, TOP), "ARCHI QUIZ · STORY", font=F(MONO, 30), fill=BROWN)
    y = block(d, TOP + 110, q, F(ANTON, 104), INK, 112) + 30
    y = block(d, y, ctx, F(INTER_S, 38), BROWN, 54) + 50
    box_top, box_bot = y, BOT - 140
    d.rounded_rectangle([X0, box_top, X1, box_bot], 44, fill=INK)
    cy = (box_top + box_bot) // 2
    for i, (lab, txt) in enumerate((("A", a), ("B", b))):
        yy = cy - 130 + i * 150
        d.rounded_rectangle([X0 + 44, yy, X1 - 44, yy + 120], 24, fill=(26, 36, 54))
        d.text((X0 + 84, yy + 32), txt, font=F(INTER_B, 44), fill=WHITE)
        d.text((X1 - 120, yy + 22), lab, font=F(ANTON, 56), fill=CYAN)
    d.text((X0, BOT - 80), when, font=F(INTER_B, 38), fill=INK)
    p = f"{OUT}/{slug}.png"; im.save(p); return p

def teaser(slug, reel, label, hook):
    src = f"{ROOT}/v/{reel}.mp4"
    if not os.path.exists(src):
        subprocess.run(["curl", "-sfL", "-o", src, f"https://raw.githubusercontent.com/sunil264000/archistudio-media/main/v/{reel}.mp4"], check=True)
    frame = Image.new("RGBA", (W, H), INK + (255,)); d = ImageDraw.Draw(frame)
    d.rounded_rectangle([X0, TOP, X0 + 230, TOP + 64], 32, fill=(255, 84, 84))
    d.text((X0 + 30, TOP + 12), "NEW REEL", font=F(INTER_B, 34), fill=WHITE)
    d.text((X0 + 260, TOP + 18), label.upper(), font=F(MONO, 28), fill=(143, 163, 191))
    vx, vy, vw, vh = X0, TOP + 110, X1 - X0, 1040          # video window
    d.rounded_rectangle([vx - 4, vy - 4, vx + vw + 4, vy + vh + 4], 40, outline=GOLD, width=6)
    mask = Image.new("L", (W, H), 255); ImageDraw.Draw(mask).rounded_rectangle([vx, vy, vx + vw, vy + vh], 36, fill=0)
    frame.putalpha(mask)
    y = block(d, vy + vh + 50, hook, F(ANTON, 88), WHITE, 96)
    d.text((X0, y + 20), "Tap karke poori kahani dekho", font=F(INTER_B, 40), fill=GOLD)
    with tempfile.TemporaryDirectory() as td:
        fp = f"{td}/frame.png"; frame.save(fp)
        out = f"{OUT}/{slug}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.0", "-t", "6", "-i", src, "-i", fp, "-filter_complex",
                        f"color=c=0x0A0C12:s={W}x{H}:r=30[bg];[0:v]scale={vw}:{vh}:force_original_aspect_ratio=increase,crop={vw}:{vh}[v];"
                        f"[bg][v]overlay={vx}:{vy}:shortest=1[b];[b][1:v]overlay=0:0,format=yuv420p",
                        "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "128k",
                        "-af", "afade=t=out:st=5.2:d=0.8", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
        os.replace(out + ".tmp.mp4", out)
    return out

if __name__ == "__main__":
    kind, a = sys.argv[1], sys.argv[2:]
    print({"fact": fact, "poll": poll, "teaser": teaser}[kind](*a))
