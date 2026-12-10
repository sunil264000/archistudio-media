"""Builds tools/mf/specs/mf12.json (Column aur beam ke 3 myths). Facts: pipeline/research/mf12.md
(IS 456:2000 Cl 26.5.3.1; IS 13920 135-degree hooks + close ties near joints via NICEE/BMTPC/DDMA Earthquake Tips 18-19)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
# 1 column bars (section)
def colsec(cx, cy, h, bar_r, bc, n4=True):
    o = [R([cx - h, cy - h, cx + h, cy + h], LINE, 5, PAPER), R([cx - h + 22, cy - h + 22, cx + h - 22, cy + h - 22], DIM, 3)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            o.append(C(cx + sx * (h - 34), cy + sy * (h - 34), bar_r, bc, 3, bc))
    return o
m1 = colsec(450, 280, 120, 8, RED) + [T(450, 60, "column mein 10 mm ke 4 sariye", 38, WHITE), T(450, 440, "patle sariye = kaafi?", 30, RED)]
gs = [C(670, 270, 85, LINE, 5, PAPER)]
import math
for k in range(6):
    a = math.radians(90 + k * 60); gs.append(C(670 + 58 * math.cos(a), 270 - 58 * math.sin(a), 11, GREEN, 3, GREEN))
f1 = colsec(260, 270, 110, 14, GREEN) + gs + [T(260, 410, "chaukor: min 4 bars", 28, GREEN), T(670, 410, "gol: min 6 bars", 28, GREEN),
      T(450, 60, "sariya min 12 mm, steel >= 0.8%", 38, GOLD), T(450, 110, "IS 456:2000, Cl 26.5.3.1", 28, WHITE)]
# 2 ring hooks
def ring(cx, cy, h, c, kind):
    x0, y0 = cx - h, cy - h
    o = [R([x0, y0, cx + h, cy + h], c, 7)]
    if kind == 90:
        o += [L([[x0 + 14, y0], [x0 + 14, y0 + 66]], c, 7), L([[x0, y0 + 14], [x0 + 66, y0 + 14]], c, 7)]
    else:
        o += [L([[x0 + 14, y0], [x0 + 74, y0 + 60]], c, 7), L([[x0, y0 + 14], [x0 + 60, y0 + 74]], c, 7)]
    return o
m2 = ring(450, 280, 130, LINE, 90) + [C(336, 166, 44, RED, 4), T(450, 445, "90° hook", 32, RED), T(450, 60, "ring ke sire 90° pe mod do", 38, WHITE)]
cx, cy, h = 260, 280, 115
f2a = ring(cx, cy, h, DIM, 90) + [T(cx, 425, "90°: bhookamp mein khulta", 26, RED),
       L([[cx + 50, cy + 10], [cx + 90, cy + 50]], RED, 6), L([[cx + 90, cy + 10], [cx + 50, cy + 50]], RED, 6)]
f2b = ring(640, cy, h, GREEN, 135) + [T(640, 425, "135°: core mein jakda", 26, GREEN)]
f2 = f2a + f2b + [T(450, 60, "ring ke dono sire 135° hook", 38, GOLD), T(450, 110, "IS 13920 · NICEE EQ Tip 19", 28, WHITE)]
# 3 tie spacing (column elevation)
def colel(cx, ys, c):
    o = [R([cx - 60, 180, cx + 60, 445], LINE, 5, PAPER), R([cx - 160, 162, cx + 160, 180], DIM, 3, [70, 80, 100]), R([cx - 160, 445, cx + 160, 463], DIM, 3, [70, 80, 100])]
    for y in ys: o.append(L([[cx - 52, y], [cx + 52, y]], c, 4))
    return o
m3 = colel(450, list(range(210, 440, 38)), LINE) + [T(450, 60, "ring har jagah ek jaisi doori pe", 38, WHITE), T(700, 300, "same gap?", 28, RED)]
dense = list(range(192, 246, 13)) + [282, 314, 346] + list(range(385, 440, 13))
f3 = colel(300, dense, GREEN) + [L([[400, 190], [400, 245]], GOLD, 3), T(590, 212, "joint ke paas: paas-paas", 28, GOLD),
      L([[400, 275], [400, 355]], DIM, 3), T(560, 315, "beech mein: door", 28, WHITE), L([[400, 385], [400, 440]], GOLD, 3), T(590, 415, "joint ke paas: paas-paas", 28, GOLD),
      T(450, 60, "joint ke paas ring paas-paas", 38, GOLD)]
spec = {"ep": 12, "id": "mf12", "title": "Column aur beam ke 3 myths", "hue": [34, 36, 50], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "4 patle sariye?", "myth": "Column mein 10 mm ke 4 sariye kaafi hain",
                   "fact": "Column ka main sariya kam se kam 12 mm. Chaukor column mein min 4 bars, gol mein min 6, aur steel 0.8% se kam nahi",
                   "src": "IS 456:2000, Cl 26.5.3.1", "myth_d": m1, "fact_d": f1},
                  {"short": "Ring ka 90° hook?", "myth": "Ring (stirrup) ke sire 90° pe mod do, chalega",
                   "fact": "Bhookamp mein 90° hook khul jaata hai aur column phat jaata hai. Ring ke dono sire 135° hook, andar core tak",
                   "src": "IS 13920 · NICEE EQ Tip 19 (IIT Kanpur)", "myth_d": m2, "fact_d": f2},
                  {"short": "Ring same gap pe?", "myth": "Ring poore column aur beam mein ek jaisi doori pe",
                   "fact": "Joint ke paas (column ke dono sire, beam ka sira) ring paas-paas; beech mein design ke hisaab se door",
                   "src": "IS 13920 · NICEE EQ Tips 18-19", "myth_d": m3, "fact_d": f3}],
        "note": "Note: sariya, size aur ring ki doori structural engineer design se tay karta hai; ye code ki minimum shartein hain, design nahi.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Bhookamp ke 3 myths",
        "comment": "Tumhare ghar ke column mein ring ka hook 90° hai ya 135°? Site pe dekha ho to batao 👇 (Ghar banwane wale dost ko bhejo)",
        "sources": ["IS 456:2000 Plain and Reinforced Concrete, Cl 26.5.3.1 (min 0.8% / max 6% steel, min 4 bars rectangular / 6 circular, bars min 12 mm); testbook + brainkart summaries",
                    "NICEE / BMTPC Earthquake Tip 19 (IIT Kanpur), ddma.delhi.gov.in: ties with 135 deg hooks, closely spaced ties at column ends (IS 13920)",
                    "NICEE Earthquake Tips (beams): 135 deg stirrup hooks do not open in strong shaking; tighter stirrup spacing near column faces (IS 13920)"],
        "yt_title": "Column Beam Sariya Myths | 12 mm, 135° Hook | IS 456 + IS 13920 | Ep 12 #shorts",
        "tags": ["column reinforcement", "is 456 column", "is 13920 ductile detailing", "135 degree hook", "stirrup spacing", "column beam myths",
                 "house construction tips", "earthquake resistant house", "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf12.json", "w"), indent=1, ensure_ascii=False)
print("ok")
