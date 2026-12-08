import math, os, sys, json, subprocess, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.argv_backup = sys.argv; sys.argv = ["x", "lib"]
sys.path.insert(0, "/home/claude/ep01"); sys.path.insert(0, "/home/claude/q3")
import render as R   # satellite layers + helpers
import engine as E   # blueprint board + diagrams
sys.argv = sys.argv_backup
W, H, FPS = 1080, 1920, 30
GOLD = R.GOLD; WHITE = (255, 255, 255); INK = R.INK; RED = (255, 90, 90); GREEN = (90, 230, 150); CYAN = (110, 200, 255)
F = R.F; IK, IB, IS, ANTON = R.IK, R.IB, R.IS, R.ANTON
ease, eio = R.ease, R.eio
S = json.load(open("/home/claude/story/scripts.json"))
P = dict(CAP=(30.7590, 76.8040), S17=(30.7398, 76.7827), LV=(30.7461, 76.7816), PU=(30.7605, 76.7684), IND=(30.7050, 76.8030),
         SUK=(30.7421, 76.8188), RG=(30.7520, 76.8070), ASM=(30.7611, 76.8031), MMJ=(30.7194, 76.8384), CHD=(30.7333, 76.7794), SHV=(30.835, 76.93), CHOE=(30.7700, 76.8350))
ANG = math.radians(-37)

# ---------------- timing ----------------
def line_times(key, audio):
    lines = S[key]["lines"]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio], capture_output=True, text=True).stdout)
    out = subprocess.run(["ffmpeg", "-i", audio, "-af", "silencedetect=noise=-38dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    sil = []; cur = None
    for l in out.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", l)
        if m: cur = float(m.group(1))
        m = re.search(r"silence_end: ([\d.]+)", l)
        if m and cur is not None: sil.append((cur, float(m.group(1)))); cur = None
    lens = [len(l[1]) + 6 for l in lines]; tot = sum(lens)
    speech_start = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    starts = [speech_start]; acc = 0
    mids = [(a + b) / 2 for a, b in sil if a > 0.3]
    for i in range(1, len(lines)):
        acc += lens[i - 1]; est = speech_start + (dur - speech_start) * acc / tot
        cand = [m for m in mids if abs(m - est) < 1.6 and m > starts[-1] + 0.6]
        starts.append(min(cand, key=lambda m: abs(m - est)) if cand else est)
    ends = starts[1:] + [dur]
    return list(zip(starts, ends)), dur

# ---------------- drawing helpers ----------------
def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def tc(d, x, y, s, f, fill, stroke=0, sf=(0, 0, 0, 255)):
    w = d.textlength(s, font=f); d.text((x - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf)

def header(fr, key):
    sc = S[key]; d = ImageDraw.Draw(fr); f = F(IK, 32); f2 = F(IB, 32)
    s1 = sc["series"]; w1 = d.textlength(s1, font=f); x, y = 60, 230
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x, y, x + w1 + 40, y + 56], 12, fill=GOLD + (255,)); d.text((x + 20, y + 9), s1, font=f, fill=INK)
    s2 = f"EP {sc['ep']:02d}"; w2 = d.textlength(s2, font=f2)
    d.rounded_rectangle([x + w1 + 52, y, x + w1 + 52 + w2 + 36, y + 56], 12, fill=(10, 12, 18, 200)); d.text((x + w1 + 70, y + 9), s2, font=f2, fill=WHITE)
    fr.alpha_composite(lay)

def subtitle(fr, key, li, lt, ldur):
    roman, _, hl = S[key]["lines"][li]
    a = ease(lt / 0.15) * (1 - ease((lt - ldur + 0.05) / 0.12))
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); f = F(IK, 60)
    words = roman.split(); lines, cur = [], []
    for w in words:
        if d.textlength(" ".join(cur + [w]), font=f) > 920 and cur: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur)
    # karaoke: words light up progressively
    nw = len(words); spoken = int(nw * min(1, (lt + 0.25) / max(0.5, ldur - 0.2))) + 1
    y0 = 1240 - (len(lines) - 1) * 38 + (1 - a) * 16; k = 0
    for li2, ln in enumerate(lines):
        tw = d.textlength(" ".join(ln), font=f); x = W / 2 - tw / 2; y = y0 + li2 * 78
        for w in ln:
            col = GOLD if w in hl else WHITE; al = 1.0 if k < spoken else 0.55
            d.text((x, y), w, font=f, fill=col + (int(255 * a * al),), stroke_width=7, stroke_fill=(0, 0, 0, int(230 * a)))
            x += d.textlength(w + " ", font=f); k += 1
    fr.alpha_composite(lay)

def big(fr, s, y, a, size=200, color=GOLD, sub=None, subcolor=WHITE):
    if a <= 0.01: return
    lay = layer(); d = ImageDraw.Draw(lay)
    sc = 1.12 - 0.12 * min(1, a)
    f = F(ANTON, int(size * sc))
    tc(d, W / 2, y, s, f, color + (int(255 * min(1, a)),), 6)
    if sub: tc(d, W / 2, y + size * 1.08, sub, F(IK, 54), subcolor + (int(255 * min(1, a)),), 4)
    fr.alpha_composite(lay)

def tcard(fr, title, sub, a, y=420):
    if a <= 0.01: return
    lay = layer(); d = ImageDraw.Draw(lay); f1 = F(ANTON, 96); f2 = F(IB, 44)
    w = max(d.textlength(title, font=f1), d.textlength(sub, font=f2)) + 100; x0 = W / 2 - w / 2; yy = y + (1 - a) * 40
    d.rounded_rectangle([x0, yy, x0 + w, yy + 210], 28, fill=(12, 14, 20, int(225 * a)), outline=GOLD + (int(220 * a),), width=4)
    tc(d, W / 2, yy + 20, title, f1, WHITE + (int(255 * a),)); tc(d, W / 2, yy + 140, sub, f2, GOLD + (int(255 * a),))
    fr.alpha_composite(lay)

def endcard(fr, key, a, nxt, ask):
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    tc(d, W / 2, 430 + (1 - a) * 30, nxt[0], F(ANTON, 140), WHITE + (int(255 * a),), 6)
    tc(d, W / 2, 610 + (1 - a) * 30, nxt[1], F(IK, 60), GOLD + (int(255 * a),), 5)
    s = "FOLLOW  @strugglingarchistudent"; fw = F(IK, 50); tw = d.textlength(s, font=fw)
    d.rounded_rectangle([W / 2 - tw / 2 - 40, 760, W / 2 + tw / 2 + 40, 856], 48, fill=(255, 255, 255, int(255 * a))); tc(d, W / 2, 780, s, fw, INK + (int(255 * a),))
    tc(d, W / 2, 900, "Comment karo:", F(IB, 44), (225, 225, 225, int(255 * a)), 4)
    tc(d, W / 2, 958, ask, F(IK, 54), GOLD + (int(255 * a),), 5)
    tc(d, W / 2, 1060, f"Shuru se samjhna hai? {S[key]['series'].title()} Ep 01 dekho", F(IS, 34), (220, 220, 220, int(235 * a)), 3)
    fr.alpha_composite(lay)

# ---------------- map extras ----------------
def fan(fr, cam, prog, a):
    if a <= 0: return
    ox, oy = R.to_screen(R.PUN, cam, *P["CAP"])
    lay = layer(); d = ImageDraw.Draw(lay)
    ang0 = math.radians(95); ang1 = math.radians(175)
    k = 0
    for i, r in enumerate([300, 520, 760, 1000, 1240]):
        if i / 5 > prog: break
        d.arc([ox - r, oy - r, ox + r, oy + r], math.degrees(ang0) - 10, math.degrees(ang1) + 10, fill=GOLD + (int(230 * a),), width=6)
    for j in range(7):
        if (j + 5) / 12 > prog: break
        t = ang0 + (ang1 - ang0) * j / 6
        d.line([(ox, oy), (ox + 1300 * math.cos(t), oy + 1300 * math.sin(t))], fill=CYAN + (int(200 * a),), width=4)
    g = lay.filter(ImageFilter.GaussianBlur(9)); fr.alpha_composite(g); fr.alpha_composite(lay)
    d2 = ImageDraw.Draw(fr); d2.text((60, 330), "Schematic: Mayer-Nowicki fan plan", font=F(IS, 28), fill=(230, 230, 230, int(220 * a)))

CORNERS = json.load(open("/home/claude/story/sector_corners.json"))
def sector_box(fr, cam, center, a, prog):
    if a <= 0: return
    pts = [R.to_screen(R.CHD, cam, *c) for c in CORNERS]; pts.append(pts[0])
    lay = layer(); d = ImageDraw.Draw(lay)
    per = sum(math.dist(p, q) for p, q in zip(pts[:-1], pts[1:])); left = per * prog
    for p, q in zip(pts[:-1], pts[1:]):
        L = math.dist(p, q)
        if left <= 0: break
        u = min(1, left / L); d.line([p, (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)], fill=GOLD + (int(255 * a),), width=8); left -= L
    if prog > 0.95:
        d.polygon(pts[:4], fill=GOLD + (int(40 * a),))
        mx = (pts[0][0] + pts[1][0]) / 2; my = (pts[0][1] + pts[1][1]) / 2
        tc(d, mx, my - 72, "~1200 m", F(IK, 46), GOLD + (int(255 * a),), 4)
        lab = Image.new("RGBA", (360, 80), (0, 0, 0, 0)); tc(ImageDraw.Draw(lab), 180, 8, "~800 m", F(IK, 46), GOLD + (int(255 * a),), 4)
        lab = lab.rotate(90, expand=True); rx = max(pts[1][0], pts[2][0]); ry = (pts[1][1] + pts[2][1]) / 2
        lay.alpha_composite(lab, (int(min(W - 90, rx + 8)), int(ry - 180)))
    g = lay.filter(ImageFilter.GaussianBlur(8)); fr.alpha_composite(g); fr.alpha_composite(lay)
    return
def _old_box(fr, cam, center, a, prog):
    if a <= 0: return
    lat, lon, wkm, ang = cam
    _, (cx, cy, s, c, si) = R.affine(R.CHD, *cam)
    mpp = R.CHD.mpp(lat) * s  # metres per screen px
    x, y = R.to_screen(R.CHD, cam, *center)
    w2, h2 = 800 / mpp / 2, 1200 / mpp / 2
    lay = layer(); d = ImageDraw.Draw(lay)
    pts = [(x - w2, y - h2), (x + w2, y - h2), (x + w2, y + h2), (x - w2, y + h2), (x - w2, y - h2)]
    per = sum(math.dist(p, q) for p, q in zip(pts[:-1], pts[1:])); left = per * prog
    for p, q in zip(pts[:-1], pts[1:]):
        L = math.dist(p, q)
        if left <= 0: break
        u = min(1, left / L); d.line([p, (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)], fill=GOLD + (int(255 * a),), width=8); left -= L
    if prog > 0.95:
        d.rectangle([x - w2, y - h2, x + w2, y + h2], fill=GOLD + (int(40 * a),))
        tc(d, x, y - h2 - 70, "~800 m", F(IK, 46), GOLD + (int(255 * a),), 4);
        lab = Image.new("RGBA", (400, 80), (0, 0, 0, 0)); tc(ImageDraw.Draw(lab), 200, 8, "~1200 m", F(IK, 46), GOLD + (int(255 * a),), 4)
        lab = lab.rotate(90, expand=True); lay.alpha_composite(lab, (int(x + w2 + 10), int(y - 200)))
    g = lay.filter(ImageFilter.GaussianBlur(8)); fr.alpha_composite(g); fr.alpha_composite(lay)
    return (x, y, w2, h2)

# ---------------- board diagrams (extra) ----------------
def D_frame(p):
    hl = p.get("hl", 0); Pr = []
    col = lambda k: GOLD if hl == k else E.LINE
    Pr += [("rect", (180, 140, 720, 175), col(1), 5, (80, 66, 30) if hl == 1 else None)]            # slab
    Pr += [("rect", (180, 175, 240, 215), col(2), 5, None), ("rect", (660, 175, 720, 215), col(2), 5, None), ("rect", (420, 175, 480, 215), col(2), 5, None)]
    for x in (195, 435, 675): Pr += [("rect", (x, 215, x + 30, 470), col(3), 5, None)]
    for x in (210, 450, 690): Pr += [("rect", (x - 60, 470, x + 60, 505), col(4), 5, None)]
    Pr += [("line", [(80, 455), (820, 455)], E.DIM, 2)]
    if hl >= 5:
        for x in (210, 450, 690):
            for dx in (-50, 0, 50): Pr += [("arrow", (x + dx, 510), (x + dx * 1.6, 590), GREEN, 3)]
    if hl >= 1: Pr += [("arrow", (450, 60), (450, 132), GOLD, 5), ("text", (450, 10), "LOAD", 32, GOLD)]
    if hl == 8: Pr += [("line", [(420, 250), (510, 430)], RED, 10), ("line", [(510, 250), (420, 430)], RED, 10)]
    return Pr
def D_beams2(p):
    hl = p.get("hl", 0); Pr = []
    Pr += [("rect", (60, 420, 360, 462), GOLD if hl == 1 else E.LINE, 5, (60, 50, 20) if hl == 1 else None), ("text", (210, 485), "b × d (flat)", 32, E.DIM)]
    Pr += [("rect", (600, 252, 642, 462), GOLD if hl == 2 else E.LINE, 5, (60, 50, 20) if hl == 2 else None), ("text", (621, 485), "d × b (deep)", 32, E.DIM)]
    if hl == 1: Pr += [("rect", (60, 378, 360, 420), GOLD, 4, None), ("text", (210, 300), "2× width → 2×", 40, GOLD)]
    if hl == 2: Pr += [("rect", (600, 42, 642, 252), GOLD, 4, None), ("text", (790, 200), "2× depth", 40, GOLD), ("text", (790, 250), "→ 8×", 56, GOLD)]
    return Pr
def D_cant2(p):
    hl = p.get("hl", 0)
    Pr = [("rect", (60, 140, 140, 520), E.LINE, 4, None), ("hatch", (60, 140, 140, 520), E.DIM), ("rect", (140, 300, 780, 360), E.LINE, 4, None)]
    Pr += [("arrow", (760, 180), (760, 292), GOLD, 5)]
    if hl >= 1: Pr += [("line", [(140, 330), (420, 360), (780, 440)], CYAN, 3), ("text", (520, 470), "jhukaav", 30, CYAN)]
    if hl >= 2: Pr += [("rect", (140, 300, 780, 318), RED, 3, (140, 40, 40)), ("text", (460, 240), "TENSION (top)", 34, RED)]
    if hl >= 3: Pr += [("line", [(60, 312), (770, 312)], GOLD, 7), ("text", (460, 400), "main steel", 32, GOLD)]
    if hl >= 4: Pr += [("line", [(60, 312), (60, 460)], GOLD, 7), ("text", (210, 560), "anchorage", 30, GOLD)]
    return Pr
def D_vroads(p):
    hl = p.get("hl", 0); Pr = []
    def c(k, base): return base if hl == k or hl == 99 else (70, 80, 100)
    Pr += [("rect", (40, 40, 860, 560), c(1, (255, 140, 60)), 10, None), ("text", (450, -10), "V1 / V2", 30, c(1, (255, 140, 60)))]
    Pr += [("rect", (160, 110, 740, 500), c(3, RED), 8, None), ("text", (800, 280), "V3", 34, c(3, RED))]
    Pr += [("line", [(160, 300), (740, 300)], c(4, GOLD), 8), ("text", (300, 255), "V4 shops", 30, c(4, GOLD))]
    Pr += [("line", [(250, 160), (250, 440), (650, 440), (650, 160), (250, 160)], c(5, CYAN), 5), ("text", (450, 472), "V5", 30, c(5, CYAN))]
    for x in (300, 360, 420, 540, 600): Pr += [("line", [(x, 160), (x, 210)], c(6, WHITE), 3)]
    Pr += [("text", (600, 220), "V6", 28, c(6, WHITE))]
    Pr += [("line", [(450, 110), (450, 500)], c(7, GREEN), 6), ("text", (500, 360), "V7", 30, c(7, GREEN))]
    return Pr
def D_rattrap(p):
    Pr = []
    for row in range(4):
        y = 480 - row * 90
        for i in range(5):
            x = 80 + i * 160
            Pr += [("rect", (x, y - 80, x + 150, y - 70), E.LINE, 3, None), ("rect", (x, y - 70, x + 18, y), E.LINE, 3, None), ("rect", (x + 132, y - 70, x + 150, y), E.LINE, 3, None)]
            Pr += [("text", (x + 75, y - 52), "cavity", 20, (120, 190, 255))] if row == 1 and i == 2 else []
    return Pr
def D_lintel(p):
    hl = p.get("hl", 0)
    Pr = [("rect", (60, 60, 840, 520), E.LINE, 3, None), ("rect", (330, 300, 570, 520), E.DIM, 3, (14, 18, 26)), ("text", (450, 420), "opening", 30, E.DIM)]
    if hl >= 1: Pr += [("rect", (290, 260, 610, 300), GOLD, 5, (60, 50, 20)), ("text", (450, 330), "LINTEL", 30, GOLD)]
    if hl >= 2: Pr += [("arrow", (310, 170), (310, 252), GOLD, 5), ("arrow", (590, 170), (590, 252), GOLD, 5), ("arrow", (310, 310), (310, 400), CYAN, 5), ("arrow", (590, 310), (590, 400), CYAN, 5)]
    if hl >= 3: Pr += [("rect", (290, 260, 330, 300), CYAN, 5, None), ("rect", (570, 260, 610, 300), CYAN, 5, None), ("text", (180, 280), "≥150 mm", 32, CYAN), ("text", (720, 280), "≥150 mm", 32, CYAN)]
    if hl >= 4: Pr += [("line", [(330, 258), (450, 50), (570, 258), (330, 258)], RED, 5), ("text", (300, 215), "60°", 30, RED)]
    if hl >= 5: Pr += [("arrow", (400, 120), (180, 200), CYAN, 4), ("arrow", (500, 120), (720, 200), CYAN, 4), ("text", (180, 150), "arching", 30, CYAN)]
    return Pr
def D_chajja(p):
    hl = p.get("hl", 0)
    Pr = [("rect", (600, 40, 660, 540), E.LINE, 3, None), ("hatch", (600, 40, 660, 540), E.DIM), ("rect", (600, 200, 660, 420), E.LINE, 3, (14, 18, 26)), ("rect", (380, 180, 600, 200), GOLD, 5, (60, 50, 20))]
    if hl >= 1: Pr += [("line", [(230, 33), (600, 420)], RED, 4), ("text", (200, 70), "garmi", 32, RED)]
    if hl >= 2: Pr += [("line", [(60, 340), (600, 385)], CYAN, 4), ("text", (120, 300), "sardi", 32, CYAN)]
    if hl >= 3: Pr += [("text", (720, 310), "H", 40, WHITE), ("text", (490, 120), "P", 40, GOLD), ("text", (545, 395), "θ", 34, RED)]
    if hl >= 4: Pr += [("text", (300, 470), "P = H ÷ tan θ", 46, GOLD)]
    if hl >= 5: Pr += [("text", (300, 530), "1.5 ÷ tan 60° ≈ 0.87 m", 36, WHITE)]
    return Pr
def D_dpc(p):
    hl = p.get("hl", 0)
    Pr = [("hatch", (40, 380, 860, 540), E.DIM), ("line", [(40, 380), (860, 380)], E.LINE, 4), ("rect", (360, 40, 540, 540), E.LINE, 4, None), ("text", (760, 410), "ground", 28, E.DIM)]
    if hl == 1: Pr += [("arrow", (410, 520), (410, 140), CYAN, 5), ("arrow", (490, 520), (490, 140), CYAN, 5), ("text", (690, 140), "seelan ↑", 34, RED), ("rect", (362, 100, 538, 300), RED, 2, None)]
    if hl >= 2: Pr += [("rect", (330, 300, 570, 320), GOLD, 4, (60, 50, 20)), ("arrow", (410, 520), (410, 330), CYAN, 5), ("arrow", (490, 520), (490, 330), CYAN, 5)]
    if hl >= 3: Pr += [("text", (700, 310), "DPC · 40 mm", 34, GOLD)]
    if hl >= 4: Pr += [("rect", (440, 298, 462, 322), RED, 4, (14, 18, 26)), ("arrow", (451, 520), (451, 150), RED, 5), ("text", (690, 200), "1 gap = leak", 32, RED)]
    if hl >= 5: Pr += [("rect", (340, 150, 358, 470), RED, 3, (90, 30, 30)), ("text", (190, 210), "plaster", 30, RED), ("text", (190, 250), "bridge ✗", 30, RED)]
    return Pr
def D_ejoint(p):
    hl = p.get("hl", 0); Pr = [("line", [(20, 520), (880, 520)], E.DIM, 3)]
    if hl <= 1:
        Pr += [("rect", (60, 160, 840, 520), E.LINE, 4, None)] + [("rect", (100 + i * 125, 220 + j * 110, 160 + i * 125, 280 + j * 110), E.DIM, 2, None) for i in range(6) for j in range(3)]
        if hl == 1: Pr += [("line", [(450, 160), (430, 240), (465, 320), (440, 400), (458, 520)], RED, 5), ("text", (600, 100), "CRACK", 40, RED)]
    else:
        Pr += [("rect", (60, 160, 438, 520), E.LINE, 4, None), ("rect", (462, 160, 840, 520), E.LINE, 4, None), ("rect", (438, 160, 462, 520), GOLD, 3, (60, 50, 20))]
        Pr += [("rect", (100 + i * 125, 220 + j * 110, 160 + i * 125, 280 + j * 110), E.DIM, 2, None) for i in range(6) for j in range(3) if not (i in (2, 3) and False)]
    if hl >= 3: Pr += [("line", [(60, 100), (840, 100)], WHITE, 2), ("text", (450, 60), "> 45 m", 40, WHITE)]
    if hl >= 4: Pr += [("arrow", (260, 340), (420, 340), CYAN, 5), ("arrow", (640, 340), (480, 340), CYAN, 5)]
    if hl >= 5: Pr += [("text", (680, 130), "filler + sealant", 30, GOLD)]
    return Pr
E.DIAG.update(lintel=D_lintel, chajja=D_chajja, dpc=D_dpc, ejoint=D_ejoint)
E.DIAG.update(frame=D_frame, beams2=D_beams2, cant2=D_cant2, vroads=D_vroads, rattrap=D_rattrap)

# ---------------- episode specs ----------------
NX = {"cd02": ("EPISODE 03", "Sheher = insaan ka shareer?", "Tumhe kaunsa plan behtar lagta?"),
      "cd03": ("EPISODE 04", "Ek sector, ek chhota sheher", "Tum kaunse sector mein ho?"),
      "cd04": ("EPISODE 05", "Sector 13 kahan gaya?", "Tumhara sector kitna bada lagta hai?"),
      "cd05": ("EPISODE 06", "V1 se V7: sadkon ki rank", "Kaunsi kahani sach hai?"),
      "cd06": ("EPISODE 07", "Sukhna insaan ne banayi", "Aaj kaunsi V pe chale?"),
      "cd07": ("EPISODE 08", "Rock Garden ki kahani", "Sukhna ko kaise bachaoge?"),
      "ae01": ("EPISODE 02", "Beam gehra kyun?", "Kabhi column hatate dekha hai?"),
      "ae02": ("EPISODE 03", "Cantilever ka steel", "Scale wala test kiya?"),
      "ae03": ("EPISODE 04", "Seedhi ka formula", "Site pe ye galti dekhi hai?"),
      "ae04": ("EPISODE 05", "Brick bonds", "Tumhari seedhi ka R aur T?"),
      "cd08": ("EPISODE 09", "Capitol Complex: UNESCO", "Rock Garden gaye ho kabhi?"),
      "cd09": ("EPISODE 10", "Sector 17: no cars", "Open Hand ka matlab samjha?"),
      "cd10": ("EPISODE 11", "Jald aa raha hai", "Plaza mein favourite spot?"),
      "ae06": ("EPISODE 07", "Chhajja ka formula", "Lintel pe crack dekha hai?"),
      "ae07": ("EPISODE 08", "DPC aur seelan", "Tumhara chhajja kitna bahar hai?"),
      "ae08": ("EPISODE 09", "Expansion joint", "Ghar mein seelan hai?"),
      "ae09": ("EPISODE 10", "Jald aa raha hai", "Joint kahan dekha?"),
      "ae05": ("EPISODE 06", "Lintel ka kaam", "Tumhare ghar ka bond?")}

CENTER = (30.7403, 76.7828)
SPEC = {
 "cd02": dict(mode="map", cams={0: (30.738, 76.786, 8.6, ANG), 1: (30.752, 76.800, 24, 0), 3: (30.752, 76.80, 22, 0), 7: (30.745, 76.795, 20, 0), 8: (30.748, 76.790, 9.0, 0), 9: (30.740, 76.788, 8.6, ANG)},
      big={0: ("PEHLA PLAN?", None), 5: ("1950", "Plane crash"), 7: ("1951", "Le Corbusier aaye")}, tcard={1: ("ALBERT MAYER", "American planner · 1950"), 2: ("MATTHEW NOWICKI", "Polish architect")},
      fan=(3, 6), glow={0: 0.8, 1: 0.0, 9: 1.0, 10: 1.0}, pins={8: [("CAP", "CAPITOL"), ("S17", "CITY CENTRE")]}),
 "cd03": dict(mode="map", cams={0: (30.735, 76.790, 13, 0)}, big={0: ("1 SHEHER", "= 1 INSAAN")},
      pins={2: [("CAP", "SIR · Capitol", 1, -80)], 3: [("S17", "DIL · Sector 17", 1, 40)], 4: [("LV", "PHEPHDE · Leisure Valley", 1, -50)], 5: [("PU", "DIMAAG · University", 1, -150)], 6: [("IND", "PET · Industrial", -1, 130)]},
      keep_pins=True, glow={7: 1.0, 8: 1.0, 9: 1.0}),
 "cd04": dict(mode="map", cams={0: (30.736, 76.782, 8.6, ANG), 1: (CENTER[0], CENTER[1], 3.0, ANG)}, big={0: ("1 SECTOR", "= 1 chhota sheher"), 2: ("10 MIN", "paidal")},
      box=(1, CENTER), glow={0: 0.7, 1: 0.6, 7: 1.0}),
 "cd05": dict(mode="map", cams={0: (30.738, 76.786, 8.6, ANG), 5: (30.735, 76.815, 13, 0)}, big={0: ("SECTOR 13?", None), 1: ("1, 2 ... 12, 14", "13 gayab"), 4: ("2 + 11 = 13", "aamne-saamne"), 5: ("2020", None), 7: ("GRID KE BAHAR", None)},
      pins={6: [("MMJ", "SECTOR 13 · Mani Majra")], 7: [("MMJ", "SECTOR 13 · Mani Majra")]}, glow={0: 0.7, 1: 0.7, 2: 0.7, 3: 0.7, 4: 0.7}),
 "cd06": dict(mode="board", diag={0: ("vroads", {"hl": 99}), 2: ("vroads", {"hl": 1}), 3: ("vroads", {"hl": 1}), 4: ("vroads", {"hl": 3}), 5: ("vroads", {"hl": 4}), 6: ("vroads", {"hl": 5}), 7: ("vroads", {"hl": 6}), 8: ("vroads", {"hl": 7}), 9: ("vroads", {"hl": 7}), 10: ("vroads", {"hl": 99})},
      big={0: ("7 Vs", "sadkon ki rank"), 2: ("V1", None), 3: ("V2", None), 4: ("V3", None), 5: ("V4", None), 6: ("V5", None), 7: ("V6", None), 8: ("V7", None), 9: ("V8", "cycle track")}),
 "cd07": dict(mode="map", cams={0: (30.745, 76.818, 6.0, 0), 1: (30.760, 76.835, 12, 0), 3: (30.744, 76.818, 4.5, 0), 5: (30.760, 76.835, 11, 0), 7: (30.744, 76.818, 5.0, 0)},
      big={0: ("SUKHNA", "natural nahi"), 1: ("1958", "dam bana"), 3: ("~3 km²", None), 5: ("SILT", "mitti bhar gayi"), 6: ("1974", "choe mod di"), 7: ("~1.3 km²", "2016 tak")},
      pins={1: [("SUK", "SUKHNA LAKE", 1, -110)], 2: [("SUK", "SUKHNA LAKE", 1, -110)], 3: [("SUK", "SUKHNA LAKE", 1, -110)]}, card={2: ("ph_assembly.jpg", "Le Corbusier ka Capitol, lake ke paas", "Photo: UnpetitproleX, CC BY-SA 4.0")}),
 "ae01": dict(mode="board", diag={0: ("frame", {"hl": 0}), 1: ("frame", {"hl": 1}), 2: ("frame", {"hl": 2}), 3: ("frame", {"hl": 3}), 4: ("frame", {"hl": 4}), 5: ("frame", {"hl": 5}), 6: ("frame", {"hl": 5}), 7: ("frame", {"hl": 5}), 8: ("frame", {"hl": 8}), 9: ("frame", {"hl": 5})},
      big={0: ("LOAD PATH", None), 6: ("LOAD PATH", "slab → beam → column → footing → mitti")}),
 "ae02": dict(mode="board", diag={0: ("beams2", {"hl": 0}), 2: ("beams2", {"hl": 0}), 3: ("beams2", {"hl": 1}), 4: ("beams2", {"hl": 2}), 5: ("beams2", {"hl": 2}), 6: ("beams2", {"hl": 2}), 7: ("beams2", {"hl": 2})},
      big={0: ("GEHRA YA CHAUDA?", None), 1: ("I = bd³/12", None), 4: ("8×", "stiffness")}),
 "ae03": dict(mode="board", diag={0: ("cant2", {"hl": 2}), 1: ("beam_udl", {"label": "", "span": ""}), 2: ("cant2", {"hl": 1}), 3: ("cant2", {"hl": 3}), 4: ("cant2", {"hl": 4}), 5: ("cant2", {"hl": 4}), 6: ("cant2", {"hl": 4})},
      big={0: ("CRACK?", "balcony"), 3: ("STEEL TOP MEIN", None)}),
 "ae04": dict(mode="board", diag={0: ("stair", {"r": "R", "tr": "T"}), 1: ("stair", {"r": "R", "tr": "T"}), 3: ("stair", {"r": "150", "tr": "300"}), 4: ("stair", {"r": "200", "tr": "200", "rpx": 85, "tpx": 70}), 5: ("stair", {"r": "≤190", "tr": "≥250"}), 6: ("stair", {"r": "?", "tr": "?"})},
      big={1: ("2R + T", "≈ 600-630 mm"), 3: ("= 600", "perfect"), 4: ("TOO STEEP", None), 5: ("NBC", "R ≤ 190 · T ≥ 250")}),
 "ae05": dict(mode="board", diag={0: ("bond", {"kind": "english"}), 1: ("bond", {"kind": "english"}), 2: ("bond", {"kind": "english"}), 3: ("bond", {"kind": "flemish"}), 4: ("bond", {"kind": "flemish"}), 5: ("bond", {"kind": "stretcher"}), 6: ("rattrap", {}), 7: ("bond", {"kind": "flemish"})},
      big={0: ("BOND?", None), 1: ("ENGLISH", None), 3: ("FLEMISH", None), 5: ("STRETCHER", None), 6: ("RAT-TRAP", "Laurie Baker")}),
 "cd08": dict(mode="map", cams={0: (30.748, 76.800, 9.0, 0), 1: (30.752, 76.807, 3.2, 0), 4: (30.752, 76.807, 2.6, 0), 6: (30.750, 76.805, 4.0, 0), 8: (30.748, 76.800, 8.0, 0)},
      big={0: ("KACHRE SE", "bana garden"), 1: ("1957", "Nek Chand"), 3: ("FOREST BUFFER", "banana mana"), 4: ("18 SAAL", "secret"), 5: ("12 ACRE", "1975"), 6: ("1976", "public ke liye"), 7: ("~40 ACRE", None)},
      pins={1: [("RG", "ROCK GARDEN", 1, -110)], 2: [("RG", "ROCK GARDEN", 1, -110)], 5: [("RG", "ROCK GARDEN", 1, -110)], 7: [("RG", "ROCK GARDEN", 1, -110)]}, glow={0: 0.5, 8: 0.6}),
 "cd09": dict(mode="map", cams={0: (30.750, 76.790, 13, 0), 1: (30.759, 76.804, 3.0, 0), 3: (30.760, 76.805, 2.6, 0), 6: (30.761, 76.803, 2.5, 0), 8: (30.745, 76.790, 9.0, ANG)},
      big={0: ("UNESCO", "World Heritage"), 1: ("SECTOR 1", "sheher ka sir"), 2: ("3 BUILDINGS", None), 4: ("OPEN HAND", "dena · lena"), 7: ("2016", "World Heritage Site")},
      pins={1: [("CAP", "CAPITOL COMPLEX", 1, -120)], 2: [("ASM", "VIDHAN SABHA", 1, -120)], 3: [("CAP", "CAPITOL COMPLEX", 1, -120)]}, card={6: ("ph_assembly.jpg", "Palace of Assembly, raw concrete", "Photo: UnpetitproleX, CC BY-SA 4.0")}, glow={0: 0.6, 8: 0.8}),
 "cd10": dict(mode="map", cams={0: (30.736, 76.782, 8.6, ANG), 1: (CENTER[0], CENTER[1], 3.0, ANG), 5: (CENTER[0], CENTER[1], 2.6, ANG), 8: (30.738, 76.786, 8.0, ANG)},
      big={0: ("NO CARS", None), 2: ("PEDESTRIAN", "paradise"), 4: ("PLAZA", None), 7: ("SAB PAAS", None)}, box=(1, CENTER), glow={0: 0.8, 3: 1.0, 8: 1.0}),
 "ae06": dict(mode="board", diag={0: ("lintel", {"hl": 0}), 1: ("lintel", {"hl": 1}), 2: ("lintel", {"hl": 1}), 3: ("lintel", {"hl": 2}), 4: ("lintel", {"hl": 3}), 5: ("lintel", {"hl": 4}), 6: ("lintel", {"hl": 5}), 7: ("lintel", {"hl": 5}), 8: ("lintel", {"hl": 5})},
      big={1: ("LINTEL", None), 5: ("60°", "load triangle")}),
 "ae07": dict(mode="board", diag={0: ("chajja", {"hl": 0}), 1: ("chajja", {"hl": 2}), 2: ("chajja", {"hl": 2}), 3: ("chajja", {"hl": 4}), 4: ("chajja", {"hl": 4}), 5: ("chajja", {"hl": 5}), 6: ("chajja", {"hl": 5}), 7: ("chajja", {"hl": 5}), 8: ("chajja", {"hl": 5})},
      big={0: ("GEOMETRY", None), 3: ("P = H / TAN", "sun angle"), 5: ("0.87 M", "lagbhag"), 7: ("FINS", "east · west")}),
 "ae08": dict(mode="board", diag={0: ("dpc", {"hl": 1}), 1: ("dpc", {"hl": 1}), 2: ("dpc", {"hl": 2}), 3: ("dpc", {"hl": 3}), 4: ("dpc", {"hl": 3}), 5: ("dpc", {"hl": 3}), 6: ("dpc", {"hl": 4}), 7: ("dpc", {"hl": 5}), 8: ("dpc", {"hl": 3})},
      big={0: ("SEELAN?", None), 2: ("DPC", "damp proof course"), 6: ("1 GAP", "= leak")}),
 "ae09": dict(mode="board", diag={0: ("ejoint", {"hl": 2}), 1: ("ejoint", {"hl": 0}), 2: ("ejoint", {"hl": 1}), 3: ("ejoint", {"hl": 3}), 4: ("ejoint", {"hl": 3}), 5: ("ejoint", {"hl": 5}), 6: ("ejoint", {"hl": 5}), 7: ("ejoint", {"hl": 5}), 8: ("ejoint", {"hl": 5})},
      big={0: ("GAP?", "jaan boojh ke"), 2: ("CRACK", None), 3: ("> 45 m", "IS 456")}),
}

def latest(d, li):
    ks = [k for k in d if k <= li]; return d[max(ks)] if ks else None

class Ep:
    def __init__(self, key, audio):
        self.key = key; self.spec = SPEC[key]; self.times, self.vdur = line_times(key, audio)
        self.dur = self.vdur + 3.6
        if self.spec["mode"] == "board":
            hues = [(30, 40, 70), (22, 50, 58), (52, 34, 70), (60, 42, 26), (24, 46, 40)]
            self.BG = E.make_bg(hues[S[key]["ep"] % 5])
    def cam_at(self, t):
        cams = self.spec["cams"]; keys = sorted(cams)
        st = [self.times[k][0] if k < len(self.times) else self.vdur for k in keys]
        if t <= st[0]: return cams[keys[0]]
        for i in range(len(keys) - 1):
            if st[i] <= t < st[i + 1]:
                a = cams[keys[i]]; b = cams[keys[i + 1]]; t0 = st[i + 1] - 1.4; u = eio((t - t0) / 1.4) if t > t0 else 0
                lw = math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * u
                return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, math.exp(lw), a[3] + (b[3] - a[3]) * u)
        a = cams[keys[-1]]; drift = (t - st[-1]) * 0.012
        return (a[0], a[1], a[2] * (1 - min(0.15, drift)), a[3])
    def line_at(self, t):
        for i, (a, b) in enumerate(self.times):
            if a - 0.05 <= t < b: return i, t - a, b - a
        return len(self.times) - 1 if t >= self.times[-1][0] else 0, t - self.times[-1][0], self.times[-1][1] - self.times[-1][0]

    def frame(self, t):
        sp = self.spec; li, lt, ld = self.line_at(t)
        endA = ease((t - self.vdur + 0.2) / 0.5)
        if sp["mode"] == "map":
            cam = self.cam_at(t); im, _ = R.base_frame(cam)
            a = R.grade(im, 0.80 - 0.4 * endA)
            g = latest(sp.get("glow", {}), li) or 0
            if li not in sp.get("glow", {}) and sp.get("glow") and max(sp["glow"]) < li and li >= max(sp["glow"]): g = sp["glow"][max(sp["glow"])]
            if g > 0 and cam[2] < 26:
                m = np.asarray(R.sample(R.CHD, cam, R.ROAD)).astype(np.float32) / 255
                gg = np.asarray(R.sample(R.CHD, cam, R.ROADG)).astype(np.float32) / 255
                k = g * ease(lt / 1.0) if li in sp.get("glow", {}) and (li - 1) not in sp.get("glow", {}) else g
                col = np.array(GOLD, np.float32)
                a = a * (1 - 0.5 * m[..., None] * k) + col * (m * 0.9 + gg * 1.5)[..., None] * k
            gi = R.GRAIN[int(t * FPS) % 6]; a += np.repeat(np.repeat(gi, 2, 0), 2, 1)[..., None]
            fr = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
            if "fan" in sp:
                f0, f1 = sp["fan"]
                if f0 <= li <= f1:
                    fa = ease((t - self.times[f0][0]) / 0.5) * (1 - ease((t - self.times[f1][0] - 0.3) / 0.6)) if li == f1 else ease((t - self.times[f0][0]) / 0.5)
                    fan(fr, cam, eio((t - self.times[f0][0]) / 2.2), fa)
            if "box" in sp:
                b0, c = sp["box"]
                if li >= b0: sector_box(fr, cam, c, 1 - endA, eio((t - self.times[b0][0]) / 1.5))
            pinsd = sp.get("pins", {})
            show = []
            if sp.get("keep_pins"):
                for k in sorted(pinsd):
                    if k <= li: show += [(pp, self.times[k][0]) for pp in pinsd[k]]
            elif li in pinsd: show = [(pp, self.times[li][0]) for pp in pinsd[li]]
            ov = layer()
            for pp, t0 in show:
                key, label = pp[0], pp[1]; x, y = R.to_screen(R.PUN, cam, *P[key])
                side = pp[2] if len(pp) > 2 else (-1 if x > W * 0.6 else 1); dy = pp[3] if len(pp) > 3 else 0
                R.pin(ov, x, y, label, t0 + 0.1, t, side=side, dy=dy)
            ov.putalpha(ov.split()[3].point(lambda v: int(v * (1 - endA))))
            fr.alpha_composite(ov)
            if li in sp.get("card", {}):
                ph, lab, cr = sp["card"][li]; R.card(fr, ph, W / 2, 400, 660, 420, lab, cr, self.times[li][0] + 0.2, self.times[li][1], t, rot=2)
        else:
            fr = E.bg_frame(self.BG, t)
            dg = latest(sp.get("diag", {}), li)
            if dg:
                prims = E.DIAG[dg[0]](dg[1]); k0 = max(k for k in sp["diag"] if k <= li)
                prog = eio((t - self.times[k0][0]) / 1.2) if sp["diag"].get(k0 - 1) is None or sp["diag"].get(k0 - 1)[0] != dg[0] else 1.0
                E.draw_diagram(fr, prims, prog, ox=(W - 900 * 1.0) / 2, oy=600, a=1 - 0.85 * endA, sc=1.0)
            if li not in sp.get("big", {}):
                lay = layer(); d = ImageDraw.Draw(lay); ta = 0.9 * max(0.0, 1 - endA * 3)
                tc(d, W / 2, 380, S[self.key]["title"].upper(), F(ANTON, 96), (255, 255, 255, int(255 * ta)), 5)
                fr.alpha_composite(lay)
        # titles
        if li in sp.get("big", {}):
            s1, sub = sp["big"][li]; a = ease(lt / 0.3) * (1 - ease((lt - ld + 0.1) / 0.25))
            big(fr, s1, 360 if sp["mode"] == "board" else 420, a * (1 - endA), size=150 if len(s1) > 10 else 190, sub=sub)
        if li in sp.get("tcard", {}):
            ttl, sub = sp["tcard"][li]; a = ease(lt / 0.35) * (1 - ease((lt - ld + 0.1) / 0.25)); tcard(fr, ttl, sub, a)
        header(fr, self.key)
        if t < self.vdur + 0.1: subtitle(fr, self.key, li, lt, ld)
        if sp["mode"] == "map":
            d = ImageDraw.Draw(fr); d.text((62, 306), "Imagery: Esri, Maxar, Earthstar Geographics", font=F(IS, 22), fill=(235, 235, 235, 190))
        nx = NX[self.key]; endcard(fr, self.key, endA, nx[:2], nx[2])
        return fr.convert("RGB")

def music(dur, seed, path, vo):
    SR = 44100; n = int(dur * SR); rng = np.random.default_rng(seed); M = np.zeros(n); Sx = np.zeros(n)
    v = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", vo, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
    V = np.zeros(n); vv = np.frombuffer(v, np.float32); V[:min(n, len(vv))] = vv[:n]
    def add(B, at, sig, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if 0 <= i < n: B[i:j] += sig[:j - i] * g
    progs = [[73.42, 58.27, 65.41, 55.0], [65.41, 55.0, 61.74, 49.0], [55.0, 43.65, 49.0, 41.2]]
    pr = progs[seed % 3]
    for b in range(int(dur / 7) + 2):
        k = np.arange(int(8.5 * SR)) / SR; f0 = pr[b % 4]
        s = sum(np.sin(2 * np.pi * f * k + 0.3 * np.sin(2 * np.pi * 0.2 * k)) for f in (f0, f0 * 1.5, f0 * 2, f0 * 2.52)) * 0.05
        s *= np.minimum(1, k / 1.5) * np.minimum(1, (8.5 - k) / 1.5); add(M, b * 7.0, s)
    beat = 60 / 84
    for i in range(int(dur / beat)):
        k = np.arange(int(0.4 * SR)) / SR; add(M, i * beat, np.sin(2 * np.pi * (45 + 60 * np.exp(-k / 0.04)) * k) * np.exp(-k / 0.18) * 0.2)
        if i % 2: add(M, i * beat, rng.normal(0, 1, int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR / 0.01) * 0.03)
    def whoosh(L=0.6):
        s = rng.normal(0, 1, int(L * SR)); s = np.convolve(s, np.ones(40) / 40, 'same'); k = np.arange(len(s)) / SR; return s * np.sin(np.pi * k / L) ** 2 * 0.8
    def boom():
        k = np.arange(int(1.4 * SR)) / SR; return np.sin(2 * np.pi * (38 + 40 * np.exp(-k / 0.08)) * k) * np.exp(-k / 0.5) * 0.6
    add(Sx, 0, boom()); add(Sx, dur - 3.8, whoosh(0.8), 0.7); add(Sx, dur - 3.5, boom(), 0.7)
    env = np.convolve(np.abs(V), np.ones(4410) / 4410, 'same'); duck = np.where(env > 0.01, 0.35, 1.0); duck = np.convolve(duck, np.ones(8820) / 8820, 'same')
    M *= duck; t = np.arange(n) / SR; fd = t > dur - 1.5; M[fd] *= (dur - t[fd]) / 1.5
    mix = V + M * 0.9 + Sx * 0.8; mix /= np.abs(mix).max() / 0.95
    import wave
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())

def render(key, audio, outdir, stills=None):
    ep = Ep(key, audio); os.makedirs(outdir, exist_ok=True)
    if stills:
        for f in stills:
            T = ep.times[int(f)][0] + (f - int(f)) * (ep.times[int(f)][1] - ep.times[int(f)][0]) if f < len(ep.times) else ep.vdur + 1.5
            ep.frame(T).save(f"{outdir}/st_{key}_{f:05.2f}.jpg", quality=86)
        return ep
    vt = f"{outdir}/{key}_v.mp4"; nfr = round(ep.dur * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", vt], stdin=subprocess.PIPE)
    for i in range(nfr): p.stdin.write(ep.frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    music(ep.dur, S[key]["ep"], f"{outdir}/{key}_a.wav", audio)
    sc = S[key]; name = f"{sc['series'].title()} Ep{sc['ep']:02d} {sc['title'].replace('?', '').replace(':', '').replace('=', '')}".strip()
    out = f"{outdir}/{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vt, "-i", f"{outdir}/{key}_a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "22",
                    "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out); os.remove(vt); os.remove(f"{outdir}/{key}_a.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.2", "-i", out, "-frames:v", "1", f"{outdir}/{name} cover.jpg"], check=True)
    return out

if __name__ == "__main__":
    key = sys.argv[1]; audio = f"/home/claude/story/audio/{key}.mp3"
    if len(sys.argv) > 2: render(key, audio, "/home/claude/story/out", stills=[float(x) for x in sys.argv[2:]])
    else: print(render(key, audio, "/home/claude/story/out"), flush=True)
