"""Builds tools/mf/specs/mf10.json (Ret / sand ke 3 myths). Facts: pipeline/research/mf10.md (IS 456 Cl 8.2.5.2 Table 7, IS 383 Table 1, IS 383:2016 M-sand)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
SAND = [214, 178, 110]; BROWN = [150, 100, 60]; RUST = [196, 92, 40]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def heap(cx, base, w, h, c):
    return [L([[cx - w, base], [cx - w * .55, base - h * .7], [cx, base - h], [cx + w * .55, base - h * .7], [cx + w, base]], c, 6), L([[cx - w - 20, base], [cx + w + 20, base]], LINE, 4)]
def wave(y, x0, x1, c):
    pts = []; x = x0; k = 0
    while x <= x1: pts.append([x, y + (-14 if k % 2 else 14)]); x += 40; k += 1
    return L(pts, c, 4)
# 1 sea sand
m1 = [wave(170, 150, 750, BLUE), wave(215, 150, 750, BLUE)] + heap(450, 420, 200, 150, SAND) + \
     [T(450, 440, "samundar ki ret", 30, SAND), T(450, 60, "samundar ki ret seedhe chalegi", 38, WHITE)]
f1 = [R([170, 170, 730, 330], LINE, 5, [50, 55, 70]), C(300, 280, 18, RUST, 5, [120, 60, 30]), C(450, 280, 18, RUST, 5, [120, 60, 30]), C(600, 280, 18, RUST, 5, [120, 60, 30]),
      T(250, 205, "Cl", 26, RED), T(380, 215, "Cl", 26, RED), T(530, 205, "Cl", 26, RED), T(660, 215, "Cl", 26, RED),
      ["arrow", [262, 228], [292, 262], RED, 3], ["arrow", [520, 228], [592, 262], RED, 3],
      T(450, 350, "RCC: sariya pe zang", 28, RUST), T(450, 395, "chloride max 0.6 kg/cu m", 30, GOLD),
      T(450, 60, "sea sand mein namak (chloride)", 38, GOLD), T(450, 110, "bina dhoye = sariya pe zang", 28, WHITE)]
# 2 silt / mitti
dots = [C(x, y, 7, BROWN, 3, BROWN) for x, y in [(380, 340), (420, 370), (470, 330), (510, 380), (440, 300), (540, 350), (360, 390), (490, 405)]]
m2 = heap(450, 420, 200, 150, SAND) + dots + [T(450, 440, "ret + mitti", 30, BROWN), T(450, 60, "thodi mitti se farak nahi", 38, WHITE)]
f2 = [R([230, 170, 330, 420], LINE, 4), R([230, 412, 330, 420], GOLD, 4, GOLD), T(280, 440, "max 3%", 28, GOLD), T(280, 116, "75 micron se baarik", 28, WHITE),
      R([570, 170, 670, 420], LINE, 4), R([570, 417, 670, 420], GOLD, 4, GOLD), T(620, 440, "max 1%", 28, GOLD), T(620, 116, "clay lumps", 28, WHITE),
      T(450, 300, "by weight", 30, DIM), T(450, 60, "natural sand: limit fix hai", 38, GOLD)]
# 3 M-sand
m3 = heap(450, 420, 200, 150, [170, 170, 180]) + [T(450, 440, "M-sand", 30, LINE), T(450, 300, "?", 60, RED), T(450, 60, "M-sand kamzor hoti hai", 38, WHITE)]
f3 = [R([200, 230, 380, 410], LINE, 5, [60, 58, 52]), T(290, 300, "river", 26, SAND), T(290, 335, "sand", 26, SAND),
      R([520, 230, 700, 410], GREEN, 5, [40, 62, 52]), T(610, 300, "M-sand", 28, GREEN), T(610, 335, "concrete", 22, WHITE),
      T(450, 330, "=", 54, GOLD), T(450, 190, "sahi grading + washing", 28, WHITE),
      T(450, 60, "IS 383:2016 mein recognised", 38, GOLD), T(450, 110, "manufactured sand", 28, WHITE)]
spec = {"ep": 10, "id": "mf10", "title": "Ret (sand) ke 3 myths", "hue": [40, 45, 35], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Samundar ki ret?", "myth": "Samundar ki ret seedhe chalegi",
                   "fact": "Sea sand mein namak (chloride) hota hai. RCC mein total chloride max 0.6 kg/cu m; bina dhoye ret sariya ko zang lagati hai",
                   "src": "IS 456:2000 Cl 8.2.5.2, Table 7", "myth_d": m1, "fact_d": f1},
                  {"short": "Mitti chalegi?", "myth": "Ret mein thodi mitti se farak nahi padta",
                   "fact": "Natural sand mein 75 micron se baarik material max 3% aur clay lumps max 1% (by weight). Zyada mitti = kamzor concrete",
                   "src": "IS 383, Table 1", "myth_d": m2, "fact_d": f2},
                  {"short": "M-sand kamzor?", "myth": "M-sand kamzor hoti hai",
                   "fact": "IS 383:2016 mein manufactured sand recognised fine aggregate hai. Sahi grading + washing ho to strength river sand jitni ya zyada",
                   "src": "IS 383:2016; UltraTech test data", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Architect ke 3 myths",
        "comment": "Tumhare sheher mein kaunsi ret milti hai: river sand ya M-sand? Sheher ke naam ke saath likho 👇",
        "sources": ["IS 456:2000 Cl 8.2.5.2 + Table 7 (chloride limits; law.resource.org)",
                    "IS 383:1970 Table 1 and IS 383:2016 Cl 5.3.1 (deleterious materials: finer than 75 micron 3% natural sand, clay lumps 1%)",
                    "EPJ Web of Conferences AIMACE 2025 03001 (IS 383:2016 introduced 'Manufactured Sand')",
                    "UltraTech Cement tech digest 'Manufactured Sand' (M20/M30 strength, M-sand vs river sand)",
                    "NBM&CW, 'Use of sea sand as fine aggregate in concrete making' (chlorides, washing)"],
        "yt_title": "Samundar Ki Ret Ghar Mein? M-Sand vs River Sand | Ret Ke 3 Myths | Myth vs Fact Ep 10 #shorts",
        "tags": ["sand for construction", "m sand vs river sand", "sea sand", "manufactured sand", "silt in sand", "IS 383", "concrete tips",
                 "house construction tips", "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf10.json", "w"), indent=1, ensure_ascii=False)
print("ok")
