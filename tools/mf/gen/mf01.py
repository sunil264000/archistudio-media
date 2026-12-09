"""Builds tools/mf/specs/mf01.json (Concrete ke 3 myths). Facts: pipeline/research/mf01.md"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w=4): return ["arrow", p0, p1, c, w]
# 1 cement
m1 = [L([[120, 480], [820, 480]], LINE, 4), L([[120, 480], [120, 60]], LINE, 4), T(470, 500, "cement (kg/m³) →", 30, DIM), T(120, 10, "strength", 30, DIM),
      L([[130, 460], [780, 90]], GOLD, 6), T(650, 200, "?", 90, GOLD), T(400, 120, "Bori pe bori...", 36, WHITE)]
f1 = [R([60, 80, 840, 150], LINE, 3, [60, 64, 74]), R([60, 80, 660, 150], LINE, 3, [70, 110, 90]), L([[660, 50], [660, 180]], GOLD, 6),
      T(660, 0, "max 450 kg/m³", 36, GOLD), T(360, 95, "theek", 32, WHITE), T(760, 95, "zyada", 32, RED),
      R([180, 260, 720, 460], LINE, 4, [90, 92, 100]), ["hatch", [180, 260, 720, 460], DIM],
      L([[300, 260], [320, 320], [290, 380], [315, 460]], RED, 5), L([[520, 260], [500, 330], [540, 390], [520, 460]], RED, 5),
      L([[620, 260], [640, 300], [610, 350]], RED, 4), T(450, 480, "drying shrinkage + heat = cracks", 32, RED)]
# 2 curing
def days(n_fill, extra):
    P = []
    for i in range(10):
        x = 10 + i * 88; fill = [40, 90, 150] if i < n_fill else ([30, 110, 110] if i < n_fill + extra else None)
        P += [R([x, 200, x + 78, 300], LINE if fill else DIM, 3, fill), T(x + 39, 225, f"D{i + 1}", 28, WHITE if fill else DIM)]
    return P
m2 = days(3, 0) + [T(450, 80, "3 din paani... phir band?", 38, WHITE), L([[275, 330], [880, 330]], RED, 5), T(580, 360, "jaldi sukha = kamzor + cracks", 32, RED)]
f2 = days(7, 3) + [L([[10, 170], [624, 170]], BLUE, 4), T(317, 110, "OPC: 7 din", 38, BLUE), L([[626, 330], [890, 330]], GREEN, 4), T(758, 350, "PPC: 10", 34, GREEN),
      T(317, 350, "lagataar geela", 32, WHITE)]
# 3 props
def frame3(sag):
    P = [R([90, 120, 140, 500], LINE, 4, [70, 74, 84]), R([760, 120, 810, 500], LINE, 4, [70, 74, 84])]
    if sag: P += [L([[140, 130], [300, 175], [450, 195], [600, 175], [760, 130]], RED, 8), L([[140, 170], [300, 215], [450, 235], [600, 215], [760, 170]], RED, 8),
                  L([[440, 235], [455, 205], [445, 180]], RED, 4), T(450, 300, "Day 3: props hata diye", 36, WHITE), T(450, 360, "slab latak gaya, crack", 34, RED)]
    else:
        P += [R([140, 130, 760, 170], LINE, 4, [90, 92, 100])]
        for x in (250, 370, 490, 610): P += [L([[x, 170], [x, 470]], GOLD, 6), L([[x - 30, 470], [x + 30, 470]], GOLD, 5)]
        P += [L([[140, 540], [760, 540]], DIM, 3), T(450, 500, "span", 30, DIM), T(450, 40, "≤ 4.5 m: 7 din  |  > 4.5 m: 14 din", 34, GOLD)]
    return P
spec = {"ep": 1, "id": "mf01", "title": "Concrete ke 3 myths", "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Zyada cement = strong?", "myth": "Zyada cement = zyada strong concrete", "fact": "IS 456: 450 kg/m³ se zyada cement nahi. Zyada cement = shrinkage cracks ka risk",
                   "src": "IS 456:2000 Cl 8.2.4.2", "myth_d": m1, "fact_d": f1},
                  {"short": "Curing 3 din kaafi?", "myth": "Curing 2-3 din kaafi hai", "fact": "Kam se kam 7 din lagataar geela (OPC). PPC / blended: 10 din",
                   "src": "IS 456:2000 Cl 13.5.1", "myth_d": m2, "fact_d": f2},
                  {"short": "Props 3 din mein hatao?", "myth": "Slab ke props 3 din mein hata do", "fact": "Slab ke props: 7 din (span 4.5 m tak), 14 din (4.5 m se zyada)",
                   "src": "IS 456:2000 Cl 11.3.1 (OPC, 15°C+)", "myth_d": frame3(True), "fact_d": frame3(False)}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Kal: Eent aur deewar ke 3 myths",
        "comment": "Sach batao: inme se kaunsa myth tum maante the? 1, 2 ya 3 likho 👇 (Sabse zyada votes wale pe detailed reel banaunga)",
        "sources": ["IS 456:2000 Cl 8.2.4.2, 13.5.1, 11.3.1 (law.resource.org/pub/in/bis/S03/is.456.2000.pdf)", "JK Cement: deshuttering time (jkcement.com/deshuttering-time)", "infralens.in IS 456 Cl 8.2 summary"],
        "yt_title": "Concrete Ke 3 Myths: Cement, Curing, Props | Myth vs Fact Ep 01 #shorts",
        "tags": ["concrete myths", "curing of concrete", "deshuttering time", "is 456", "cement content", "slab props", "civil engineering", "ghar ka construction", "building construction", "architecture student", "b arch", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf01.json", "w"), indent=1, ensure_ascii=False)
print("ok")
