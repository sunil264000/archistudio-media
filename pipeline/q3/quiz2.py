"""Archi Quiz v2: high-energy layout inside IG/YT safe zones, kinetic reveals, beat music + SFX."""
import math, os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/claude/fx"); sys.path.insert(0, "/home/claude/q3")
_argv = sys.argv; sys.argv = ["x", "lib"]
import engine as E
sys.argv = _argv
import fx
from fx import W, H, FPS, GOLD, WHITE, INK, GREEN, RED, CYAN, F, IK, IB, IS, ANTON, ease, eio, back, layer, slam

INTRO, QD, TQ, OUTRO = 1.7, 8.2, 5.0, 4.8   # v2 (2026-12-09): hook-first, tighter for retention
T_REV = 1.0 + TQ
OPT_H, OPT_G, OPT_BOTTOM, OX0, OX1 = 104, 16, 1540, 60, W - 140

def wrap(d, s, f, maxw): return E.wrap(d, s, f, maxw)

def header(fr, quiz, qi, n, t_in):
    a = ease(t_in / 0.35); lay = layer(); d = ImageDraw.Draw(lay); x = 60 - (1 - a) * 260
    w = fx.chip(d, x, 218, "ARCHI QUIZ", F(IK, 30), GOLD + (255,), INK)
    fx.chip(d, x + w + 10, 218, f"EP {quiz['ep']:02d} · {quiz['short']}", F(IB, 30), (255, 255, 255, 230), INK)
    if qi is not None:
        seg = (fx.SAFE_X1 + 60 - 60 - (n - 1) * 10) / n
        for i in range(n):
            xx = 60 + i * (seg + 10); col = GOLD + (255,) if i < qi else (WHITE + (255,) if i == qi else (255, 255, 255, 55))
            d.rounded_rectangle([xx, 292, xx + seg, 302], 5, fill=col)
    fr.alpha_composite(lay)

def opt_top(no): return OPT_BOTTOM - no * (OPT_H + OPT_G) + OPT_G

def question(fr, quiz, qi, t):
    q = quiz["qs"][qi]; n = len(quiz["qs"]); no = len(q["o"]); top = opt_top(no)
    header(fr, quiz, qi, n, 1.0)
    reveal = ease((t - T_REV) / 0.25)
    # question text: slides in from right
    lay = layer(); d = ImageDraw.Draw(lay)
    qa = ease(t / 0.3); f = F(IK, 58); lines = wrap(d, q["q"], f, 870)
    if len(lines) > 3: f = F(IK, 48); lines = wrap(d, q["q"], f, 880)
    xo = (1 - qa) * 140
    fx.chip(d, 66 + xo, 330, f"Q{qi + 1}", F(ANTON, 40), GOLD + (int(255 * qa),), INK, pad=16, r=10)
    for i, ln in enumerate(lines):
        d.text((70 + xo, 400 + i * (f.size + 14)), ln, font=f, fill=WHITE + (int(255 * qa),), stroke_width=3, stroke_fill=(0, 0, 0, int(200 * qa)))
    fr.alpha_composite(lay)
    q_end = 400 + len(lines) * (f.size + 14)
    zone0, zone1 = q_end + 30, top - 95
    # diagram or ? centre
    prims = E.DIAG[q.get("dg", "none")](q.get("dp", {}))
    if prims:
        avail = zone1 - zone0; sc = min(0.95, avail / 560)
        E.draw_diagram(fr, prims, eio((t - 0.3) / 1.6), ox=(W - 900 * sc) / 2, oy=zone0 + (avail - 560 * sc) / 2, a=1 - 0.8 * reveal, sc=sc)
    else:
        cy = (zone0 + zone1) / 2; k = ease((t - 0.2) / 0.5) * (1 - 0.9 * reveal)
        if k > 0:
            lay = layer(); d2 = ImageDraw.Draw(lay); r = min(170, (zone1 - zone0) / 2 - 10) * (1 + 0.04 * math.sin(t * 4))
            d2.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], outline=GOLD + (int(140 * k),), width=5)
            d2.arc([W / 2 - r - 28, cy - r - 28, W / 2 + r + 28, cy + r + 28], t * 90, t * 90 + 230, fill=(120, 220, 255, int(110 * k)), width=4)
            fq = F(ANTON, int(r * 1.35)); fx_w = d2.textlength("?", font=fq)
            d2.text((W / 2 - fx_w / 2, cy - r * 0.86), "?", font=fq, fill=GOLD + (int(240 * k),))
            fr.alpha_composite(lay.filter(fx.ImageFilter.GaussianBlur(12))); fr.alpha_composite(lay)
    # options
    lay = layer(); d = ImageDraw.Draw(lay)
    for i, o in enumerate(q["o"]):
        ti = t - 0.55 - i * 0.12; p = back(ti / 0.42, 2.4); al = ease(ti / 0.22)
        if al <= 0: continue
        ok = i == q["a"]; y = top + i * (OPT_H + OPT_G)
        xoff = (1 - min(1, p)) * (W * 0.9) * (1 if i % 2 else -1)
        if reveal > 0 and not ok: xoff += math.sin((t - T_REV) * 60) * 14 * (1 - ease((t - T_REV) / 0.35))
        grow = 0
        if ok and reveal > 0: grow = 10 * math.sin(min(1, (t - T_REV) / 0.35) * math.pi)
        fade = 1 - 0.7 * reveal if not ok else 1
        x0, x1 = OX0 + xoff - grow, OX1 + xoff + grow; yy0, yy1 = y - grow / 2, y + OPT_H + grow / 2
        fill = (14, 17, 28, int(235 * al * fade)); outline = (255, 255, 255, int(70 * al * fade))
        if ok and reveal > 0: fill = GREEN + (int(250 * al),); outline = (255, 255, 255, int(255 * reveal))
        d.rounded_rectangle([x0, yy0, x1, yy1], 26, fill=fill, outline=outline, width=3)
        d.ellipse([x0 + 16, y + 15, x0 + 90, y + 89], fill=(WHITE if (ok and reveal > .5) else GOLD) + (int(255 * al * fade),))
        lw = d.textlength("ABCD"[i], font=F(IK, 42)); d.text((x0 + 53 - lw / 2, y + 23), "ABCD"[i], font=F(IK, 42), fill=INK + (int(255 * al * fade),))
        ff = F(IB, 44)
        if d.textlength(o, font=ff) > (x1 - x0) - 170: ff = F(IB, 36)
        d.text((x0 + 112, y + OPT_H / 2 - ff.size * 0.62), o, font=ff, fill=(INK if (ok and reveal > .5) else WHITE) + (int(255 * al * fade),))
        if ok and reveal > .4:
            cx, cy = x1 - 56, y + OPT_H / 2; s = 22 * ease((reveal - .4) / .6)
            d.line([(cx - s, cy), (cx - s * .3, cy + s * .7), (cx + s, cy - s * .8)], fill=INK + (255,), width=9)
    fr.alpha_composite(lay)
    # timer
    if t < T_REV + 0.3:
        tt = max(0, t - 1.0); frac = max(0, 1 - tt / TQ); num = max(1, int(math.ceil(TQ - tt - 1e-6)))
        a = ease((t - 0.6) / 0.3) * (1 - ease((t - T_REV) / 0.25))
        if a > 0:
            lay = layer(); d = ImageDraw.Draw(lay); y = top - 70; hot = num <= 2
            col = RED if hot else GOLD; pulse = 1 + (0.18 * (1 - ((tt % 1.0) / 1.0)) if hot else 0.06 * (1 - (tt % 1.0)))
            fn = F(ANTON, int(70 * pulse)); d.text((62, y - 34 - (pulse - 1) * 30), str(num), font=fn, fill=col + (int(255 * a),), stroke_width=3, stroke_fill=(0, 0, 0, int(255 * a)))
            d.rounded_rectangle([140, y, OX1, y + 16], 8, fill=(255, 255, 255, int(45 * a)))
            if frac > 0: d.rounded_rectangle([140, y, 140 + (OX1 - 140) * frac, y + 16], 8, fill=col + (int(255 * a),))
            if hot:
                v = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dv = ImageDraw.Draw(v)
                for k in range(6): dv.rectangle([k * 6, k * 6, W - k * 6, H - k * 6], outline=(255, 40, 40, int(30 * a * (1 - (tt % 1.0)))), width=6)
                fr.alpha_composite(v)
            fr.alpha_composite(lay)
    # explanation card in the diagram zone
    if reveal > 0:
        lay = layer(); d = ImageDraw.Draw(lay); fe = F(IB, 42); el = wrap(d, q["e"], fe, 860)
        bh = len(el) * 54 + 96; cy = (zone0 + zone1) / 2; y0 = cy - bh / 2 + (1 - reveal) * 50
        d.rounded_rectangle([60, y0, OX1 + 20, y0 + bh], 26, fill=(8, 10, 16, int(238 * reveal)), outline=GREEN + (int(230 * reveal),), width=4)
        fx.chip(d, 90, y0 - 24, "SAHI JAWAB", F(IK, 30), GREEN + (int(255 * reveal),), INK, pad=16, r=12)
        for i, l in enumerate(el):
            lw = d.textlength(l, font=fe); d.text(((60 + OX1 + 20) / 2 - lw / 2, y0 + 44 + i * 54), l, font=fe, fill=WHITE + (int(255 * reveal),))
        fr.alpha_composite(lay)
        fx.confetti(fr, t - T_REV, (OX0 + OX1) / 2, top + q["a"] * (OPT_H + OPT_G) + OPT_H / 2, seed=qi * 7 + quiz["ep"])

def intro(fr, quiz, t):
    # v2: the hook question IS the first frame (no slow title card); title shrinks to a chip
    header(fr, quiz, None, 0, t + 0.3)
    lay = layer(); d = ImageDraw.Draw(lay)
    hk = quiz["hook"]; f = F(ANTON, 104 if len(hk) < 34 else 92); ls = wrap(d, hk.upper(), f, 940)
    y0 = 560 - len(ls) * 56
    for i, l in enumerate(ls):
        a = min(1.0, back((t + 0.6 - i * 0.08) / 0.3)); al = ease((t + 0.6 - i * 0.08) / 0.2)
        if al <= 0: continue
        lw = d.textlength(l, font=f); sc = 1.0 + 0.25 * (1 - min(1, a))
        col = (GOLD if i == len(ls) - 1 else WHITE) + (int(255 * al),)
        d.text((W / 2 - lw / 2, y0 + i * (f.size * 1.08)), l, font=f, fill=col)
    L1, L2 = quiz["title"]; ft = F(IK, 40); s2 = f"{L1} {L2}"; w2 = d.textlength(s2, font=ft); e2 = ease((t - 0.45) / 0.25)
    if e2 > 0:
        d.rounded_rectangle([W / 2 - w2 / 2 - 26, 800, W / 2 + w2 / 2 + 26, 868], 20, fill=(255, 255, 255, int(235 * e2)))
        d.text((W / 2 - w2 / 2, 811), s2, font=ft, fill=INK + (int(255 * e2),))
    chips = [f"{len(quiz['qs'])} SAWAAL", "5 SEC EACH", "SCORE COMMENT KARO"]
    x = W / 2 - 440
    for i, s in enumerate(chips):
        e = ease((t - 0.7 - i * 0.1) / 0.2)
        if e <= 0: continue
        w = fx.chip(d, x, 940 + (1 - e) * 30, s, F(IK, 32), (GOLD if i == 2 else (255, 255, 255)) + (int(230 * e),), INK, pad=18); x += w + 16
    fr.alpha_composite(lay)
    prims = E.DIAG[quiz.get("intro_dg", "truss")](quiz.get("intro_dp", {}))
    E.draw_diagram(fr, prims, eio((t + 0.4) / 1.4), ox=140, oy=1090, a=0.35, sc=0.9)

def outro(fr, quiz, t):
    n = len(quiz["qs"]); header(fr, quiz, n, n, 1.0)
    slam(fr, "SCORE BATAO", 340, t - 0.05, size=150, color=WHITE)
    lay = layer(); d = ImageDraw.Draw(lay)
    tiers = [(f"0-{n // 3}", "Abhi practice chahiye"), (f"{n // 3 + 1}-{n - 2}", "Solid archi student"), (f"{n - 1}-{n}", "Architect level")]
    for i, (sc, lb) in enumerate(tiers):
        b = back((t - 0.2 - i * 0.1) / 0.35); al = ease((t - 0.2 - i * 0.1) / 0.2)
        if al <= 0: continue
        y = 610 + i * 112; x = 90 + (1 - min(1, b)) * -500
        d.rounded_rectangle([x, y, x + 840, y + 94], 24, fill=(GOLD if i == 2 else (16, 19, 30)) + (int(235 * al),), outline=(255, 255, 255, int(90 * al)), width=2)
        d.text((x + 30, y + 12), sc, font=F(ANTON, 60), fill=(INK if i == 2 else GOLD) + (int(255 * al),))
        d.text((x + 230, y + 22), lb, font=F(IK, 44), fill=(INK if i == 2 else WHITE) + (int(255 * al),))
    pa = back((t - 0.7) / 0.35); pal = ease((t - 0.7) / 0.2)
    if pal > 0:
        pulse = 1 + 0.04 * math.sin(max(0, t - 1.1) * 7); s = "FOLLOW + dost ko SEND karo"; f = F(IK, 44); w = d.textlength(s, font=f)
        bw, bh = (w + 90) * pulse * min(1.05, pa), 100 * pulse * min(1.05, pa); cy = 1010
        d.rounded_rectangle([W / 2 - bw / 2, cy - bh / 2, W / 2 + bw / 2, cy + bh / 2], int(bh / 2), fill=GOLD + (int(255 * pal),))
        if pa > 0.8: d.text((W / 2 - w / 2, cy - 27), s, font=f, fill=INK + (int(255 * pal),))
    c = back((t - 1.0) / 0.35); ca = ease((t - 1.0) / 0.2)
    if ca > 0:
        f3 = F(IK, 46); ls = wrap(d, quiz["ask"], f3, 800)
        bw = max(d.textlength(l, font=f3) for l in ls) + 90; bh = 76 + len(ls) * 60; x0, y0 = W / 2 - bw / 2, 1100 + (1 - min(1, c)) * 50
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 28, fill=(255, 255, 255, int(245 * ca)))
        d.polygon([(x0 + 70, y0 + bh - 2), (x0 + 120, y0 + bh - 2), (x0 + 60, y0 + bh + 36)], fill=(255, 255, 255, int(245 * ca)))
        d.text((x0 + 45, y0 + 16), "COMMENT KARO", font=F(IK, 26), fill=(120, 120, 130, int(255 * ca)))
        for i, l in enumerate(ls):
            lw = d.textlength(l, font=f3); d.text((W / 2 - lw / 2, y0 + 52 + i * 60), l, font=f3, fill=INK + (int(255 * ca),))
    g = ease((t - 1.4) / 0.3)
    if g > 0:
        for i, s in enumerate([quiz["next"], "Shuru se: Archi Quiz Ep 01 profile pe"]):
            f4 = F(IB, 32 if i == 0 else 30); w4 = d.textlength(s, font=f4); yy = 1340 + i * 62
            d.rounded_rectangle([W / 2 - w4 / 2 - 22, yy, W / 2 + w4 / 2 + 22, yy + 52], 26, fill=(8, 10, 16, int(215 * g)))
            d.text((W / 2 - w4 / 2, yy + 8), s, font=f4, fill=WHITE + (int(255 * g),))
    fr.alpha_composite(lay)

def duration(quiz): return INTRO + len(quiz["qs"]) * QD + OUTRO

class Quiz:
    def __init__(self, quiz):
        self.q = quiz; n = quiz["ep"]
        pals = [((8, 10, 24), (60, 40, 140), (10, 110, 130)), ((10, 8, 20), (130, 50, 90), (30, 80, 160)), ((6, 12, 18), (20, 110, 90), (90, 60, 150)),
                ((12, 9, 6), (150, 90, 20), (30, 60, 120)), ((8, 8, 22), (30, 70, 160), (120, 40, 110))]
        self.bd = fx.Backdrop(*pals[n % 5], seed=n); self.dur = duration(quiz)
        nq = len(quiz["qs"])
        self.qstarts = [INTRO + i * QD for i in range(nq)]; self.reveals = [s + T_REV for s in self.qstarts]; self.outro = INTRO + nq * QD
    def frame(self, T):
        fr = self.bd.frame(T); fr.alpha_composite(fx.overlay())
        nq = len(self.q["qs"])
        if T < INTRO: intro(fr, self.q, T)
        elif T < self.outro:
            u = T - INTRO; qi = int(u / QD); question(fr, self.q, qi, u - qi * QD)
        else: outro(fr, self.q, T - self.outro)
        d = ImageDraw.Draw(fr); fx.progress_bar(d, T / self.dur)
        im = fr.convert("RGB")
        z = 1 + 0.05 * (1 - ease(T / 0.8)) + fx.punch(T, self.qstarts + [self.outro], 0.05, 0.25) + fx.punch(T, self.reveals, 0.035, 0.2) + 0.01 * math.sin(T * 0.8)
        sx, sy = 0.0, 0.0  # growth v2.1: frame 1 must be crisp (no start shake)
        for r in self.reveals: a, b = fx.shake(T, r, 9, 0.25, seed=int(r)); sx += a; sy += b
        im = fx.cam_transform(im, z, sx, sy, 0.003 * math.sin(T * 0.6))
        kb = 0.0
        for s in self.qstarts + [self.outro]: kb = max(kb, 1 - abs(T - s) / 0.12)
        im = fx.zoom_blur(im, kb)
        pass  # growth v2.1: no white flash on frame 1 (hook must be readable at t=0)
        for r in self.reveals:
            if r <= T < r + 0.2: im = fx.flash(im, 0.25 * (1 - (T - r) / 0.2), (120, 255, 180))
        return im

def sound(Q, path):
    quiz = Q.q; m = fx.Mix(Q.dur, seed=quiz["ep"]); n = len(quiz["qs"])
    m.groove(bpm=[112, 118, 108, 120, 104][quiz["ep"] % 5], key=quiz["ep"], energy=1.0)
    m.add(m.S, 0.0, m.impact(), 0.9); m.add(m.S, 0.3, m.impact(0.6), 0.6)
    m.add(m.S, INTRO - 0.8, m.riser(0.8), 0.5)
    for qi, s0 in enumerate(Q.qstarts):
        m.add(m.S, s0 - 0.15, m.whoosh(0.4), 0.6)
        for i in range(len(quiz["qs"][qi]["o"])): m.add(m.S, s0 + 0.6 + i * 0.12, m.pop(), 0.35)
        for k in range(5): m.add(m.S, s0 + 1.0 + k, m.tick(1800 if k < 3 else 2400), 0.5 if k < 3 else 0.75)
        m.add(m.S, s0 + T_REV, m.ding(), 0.8); m.add(m.S, s0 + T_REV, m.impact(0.5), 0.5)
    m.add(m.S, Q.outro - 0.2, m.whoosh(0.5), 0.7); m.add(m.S, Q.outro, m.impact(), 0.8)
    m.add(m.S, Q.outro + 0.7, m.pop(1200, 500), 0.5); m.add(m.S, Q.outro + 1.0, m.pop(1000, 420), 0.5)
    m.write(path, music_gain=0.8)

def render(quiz, outdir, stills=None):
    os.makedirs(outdir, exist_ok=True); Q = Quiz(quiz)
    if stills:
        for T in stills: Q.frame(T).save(f"{outdir}/st_{T:05.2f}.jpg", quality=88)
        return
    nfr = round(Q.dur * FPS); vt = f"{outdir}/v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", vt], stdin=subprocess.PIPE)
    for i in range(nfr): p.stdin.write(Q.frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    sound(Q, f"{outdir}/a.wav")
    name = f"Archi Quiz Ep{quiz['ep']:02d} {quiz['short'].title()}"; name = "".join(ch for ch in name if ch.isalnum() or ch in " .-_").replace("  ", " ").strip()
    out = f"{outdir}/{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vt, "-i", f"{outdir}/a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out); os.remove(vt); os.remove(f"{outdir}/a.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.5", "-i", out, "-frames:v", "1", "-q:v", "2", f"{outdir}/{name} cover.jpg"], check=True)
    return out

if __name__ == "__main__":
    quizzes = json.load(open(sys.argv[1])); sel = [int(x) for x in sys.argv[2].split(",")]
    for qz in quizzes:
        if qz["ep"] in sel:
            od = f"/home/claude/q3/out2/ep{qz['ep']:02d}"
            if os.environ.get("QHOOK") == "b" and qz.get("hook_b"):   # trial-reel variant (GROWTH.md 11)
                qz = dict(qz, hook=qz["hook_b"]); od += "b"
            import glob
            if len(sys.argv) <= 3:
                if glob.glob(od + "/Archi Quiz*.mp4") and not glob.glob(od + "/*.tmp.mp4"): continue
                os.makedirs(od, exist_ok=True)
                try: os.close(os.open(od + "/.lock", os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
            if len(sys.argv) > 3: render(qz, od, stills=[float(x) for x in sys.argv[3:]])
            else: print(render(qz, od), flush=True)
