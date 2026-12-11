"""Builds tools/db/specs/db19.json (Isometric ki 3 galtiyan, silent). Facts: pipeline/research/db19.md"""
import json, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
C30, S30 = math.cos(math.radians(30)), 0.5
def iso_box(x, y, a, b, h, k, c, w=5):
    """isometric box, bottom-front corner at (x, y); a along right axis, b along left axis, h up; k px per unit"""
    def P(u, v, z): return [round(x + (u - v) * C30 * k), round(y - (u + v) * S30 * k - z * k)]
    f, r, l, bk = P(0, 0, 0), P(a, 0, 0), P(0, b, 0), P(a, b, 0)
    F, Rr, Ll, B = P(0, 0, h), P(a, 0, h), P(0, b, h), P(a, b, h)
    return [L([l, f, r], c, w), L([f, F], c, w), L([r, Rr], c, w), L([l, Ll], c, w), L([Ll, F, Rr, B, Ll], c, w)], dict(f=f, r=r, l=l, F=F, R=Rr, L=Ll, B=B)
# 1: perspective box called isometric (2-point, VPs on horizon y 120)
vl, vr = [60, 140], [840, 140]
fb, ft = [450, 430], [450, 210]
def towards(p, v, t): return [round(p[0] + (v[0] - p[0]) * t), round(p[1] + (v[1] - p[1]) * t)]
lb, lt, rb, rt = towards(fb, vl, 0.45), towards(ft, vl, 0.45), towards(fb, vr, 0.45), towards(ft, vr, 0.45)
m1 = [L([[40, 140], [860, 140]], DIM, 2), L([lb, fb, rb], LINE, 5), L([lt, ft, rt], LINE, 5), L([fb, ft], LINE, 5), L([lb, lt], LINE, 5), L([rb, rt], LINE, 5),
      L([lt, vl], RED, 2), L([lb, vl], RED, 2), L([rt, vr], RED, 2), L([rb, vr], RED, 2), C(60, 140, 10, RED, 4), C(840, 140, 10, RED, 4),
      T(60, 70, "VP", 38, RED), T(840, 70, "VP", 38, RED), T(450, 0, "Ye isometric hai?", 44, DIM), T(450, 470, "lines ek point pe mil rahi", 40, RED)]
bx, P1 = iso_box(450, 450, 2.2, 2.2, 1.8, 85, LINE)
f1 = bx + [T(450, 0, "Isometric: koi VP nahi", 44, GREEN),
      L([P1["l"], P1["f"]], GREEN, 9), L([P1["L"], P1["F"]], GREEN, 9), L([P1["R"], P1["B"]], GREEN, 9),
      T(160, 250, "parallel", 40, GREEN), T(160, 300, "= parallel", 40, GREEN)]
# 2: 45 degree receding lines (oblique look)
m2 = [R([250, 220, 520, 430], LINE, 5), L([[250, 220], [370, 100], [640, 100], [520, 220]], LINE, 5), L([[640, 100], [640, 310], [520, 430]], LINE, 5),
      ["arc", [430, 340, 610, 520], 315, 360, RED, 4], T(700, 380, "45°", 44, RED),
      T(450, 0, "Sab side lines 45° pe?", 44, DIM), T(450, 470, "ye isometric nahi", 40, RED)]
bx2, P2 = iso_box(450, 430, 2.2, 2.2, 1.6, 85, LINE)
f2 = bx2 + [L([[120, 430], [780, 430]], DIM, 2), ["arc", [330, 310, 570, 550], 330, 360, GOLD, 4], ["arc", [330, 310, 570, 550], 180, 210, GOLD, 4],
      T(650, 440, "30°", 42, GOLD), T(250, 440, "30°", 42, GOLD), T(450, 0, "Teeno axes 120° door", 44, GREEN)]
# 3: shrinking lengths in an isometric drawing
bx3a, Q = iso_box(450, 430, 2.0, 2.0, 1.6, 75, DIM)
m3 = bx3a + [T(190, 330, "3 m x 0.8?", 40, RED), T(710, 330, "3 m x 0.8?", 40, RED),
      T(450, 0, "Har length chhoti karo?", 44, DIM), T(450, 470, "isometric drawing mein nahi", 40, RED)]
bx3, P3 = iso_box(450, 420, 2.4, 2.4, 1.6, 82, LINE)
f3 = bx3 + [T(240, 370, "3 m", 42, GOLD), T(660, 370, "3 m", 42, GOLD), T(130, 200, "2 m", 42, GOLD),
      T(450, 0, "Drawing: axes pe poori length", 44, GREEN), T(450, 450, "0.816 scale = sirf projection", 38, GOLD)]
spec = dict(DB, **{"ep": 19, "id": "db19", "title": "Isometric ki 3 galtiyan",
        "hook": ["Isometric = perspective?", "Ye 3 galtiyan mat karna"],
        "myths": [{"short": "Iso = perspective", "myth": "Isometric aur perspective same hain",
                   "fact": "Isometric mein parallel lines parallel hi rehti hain, koi vanishing point nahi. Perspective mein door ki lines VP pe milti hain",
                   "src": "Columbia GSAPP; Wikipedia", "myth_d": m1, "fact_d": f1},
                  {"short": "45° lines", "myth": "Isometric mein side lines 45° pe",
                   "fact": "Isometric ke teen axes ek doosre se 120° pe: do lines horizontal se 30° pe, teesri seedhi vertical",
                   "src": "Wikipedia; Autodesk AutoCAD help", "myth_d": m2, "fact_d": f2},
                  {"short": "Length chhoti", "myth": "Isometric drawing mein lengths chhoti karte hain",
                   "fact": "Isometric DRAWING mein axes pe poori (true) length. 0.816 wala isometric scale sirf isometric PROJECTION mein",
                   "src": "NPTEL (IIT); BYJU'S", "myth_d": m3, "fact_d": f3}],
        "note": "Note: sheet pe teacher ne projection maanga hai ya drawing, ye pehle check karo; dono mein scale alag hai.",
        "end": ["Tumhari sheet mein", "kaunsi galti thi?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Furniture plan, sahi size",
        "comment": "Isometric sheet mein sabse mushkil kya lagta hai: angle, scale ya circles? Likho 👇 (Jury se pehle batchmate ko bhejo)",
        "sources": ["Columbia GSAPP Smorgasbord, 13.2 Projection (parallel projection: lines parallel in 3D stay parallel on the page; perspective: parallel lines converge at vanishing points; isometric keeps relative X/Y/Z dimensions)",
                    "Wikipedia, Isometric projection (three axes, angle between any two is 120 degrees; equal scale along each axis; unlike perspective)",
                    "Autodesk AutoCAD LT help, About Isometric Drawing (isometric plane axes at 30, 90 and 150 degrees; a 2D representation)",
                    "NPTEL (IIT) Engineering Drawing Module 4 Lec 38 (projected lengths 0.81647 x true length = isometric projection; full scale = isometric drawing, 1.23:1 larger)",
                    "BYJU'S, Difference between isometric drawing and isometric projection (drawing uses actual dimensions, projection uses isometric scale)"],
        "yt_title": "Isometric vs Perspective: 3 Galtiyan | Drawing Basics Ep 19 #shorts",
        "tags": ["isometric drawing", "isometric projection", "perspective drawing", "isometric scale", "engineering drawing", "architecture drawing",
                 "technical drawing", "drawing basics", "barch", "architecture student", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db19.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
