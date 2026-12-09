"""Builds tools/mf/specs/mf05.json (Neev / foundation ke 3 myths). Facts: pipeline/research/mf05.md"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
SOIL = [90, 70, 50]; CLAY = [45, 40, 38]; ROCK = [110, 110, 120]; CONC = [150, 150, 155]; BRICK = [150, 80, 60]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w=4): return ["arrow", p0, p1, c, w]
def H(b, c): return ["hatch", b, c]
def footing(cx, ytop, w=160, h=40, col=40, colh=120):
    return [R([cx - col // 2, ytop - colh, cx + col // 2, ytop], LINE, 3, [80, 90, 110]), R([cx - w // 2, ytop, cx + w // 2, ytop + h], LINE, 3, CONC)]
def gl(y, x0=60, x1=840): return [L([[x0, y], [x1, y]], LINE, 3), T(x0 + 40, y - 22, "GL", 26, DIM)]
# 1 soil test
m1 = [R([60, 200, 420, 440], LINE, 2, SOIL), H([60, 200, 420, 440], [140, 115, 90]), R([480, 200, 840, 440], LINE, 2, SOIL), H([480, 200, 840, 440], [140, 115, 90])] + \
     footing(240, 280) + footing(660, 280) + [T(240, 120, "plot A", 30, WHITE), T(660, 120, "plot B", 30, WHITE), T(450, 60, "same footing, test kyun?", 36, GOLD)]
f1 = [R([60, 200, 420, 440], LINE, 2, ROCK), H([60, 200, 420, 440], [160, 160, 170]), R([480, 200, 840, 440], LINE, 2, CLAY), H([480, 200, 840, 440], [90, 80, 70])] + \
     footing(240, 280) + footing(660, 330) + [A([660, 250], [660, 320], RED, 5), T(240, 120, "sakht zameen", 30, GREEN), T(660, 120, "naram mitti", 30, RED),
      T(760, 300, "dhansna", 28, RED), T(450, 60, "SBC = soil test se", 38, GOLD)]
# 2 min depth
m2 = gl(200) + [R([60, 200, 840, 440], LINE, 0, SOIL), H([60, 200, 840, 440], [140, 115, 90]), R([330, 60, 570, 200], LINE, 3, BRICK)] + \
     [R([420, 200, 480, 230], LINE, 3, BRICK), R([300, 230, 600, 260], LINE, 3, CONC)] + [T(720, 110, "1 ft kaafi?", 44, GOLD), L([[620, 200], [660, 200]], RED, 3), L([[620, 245], [660, 245]], RED, 3), A([640, 205], [640, 240], RED, 3), T(740, 225, "~30 cm", 34, RED)]
f2 = gl(150) + [R([60, 150, 840, 440], LINE, 0, SOIL), H([60, 150, 840, 440], [140, 115, 90]), R([330, 40, 570, 150], LINE, 3, BRICK),
      R([420, 150, 480, 330], LINE, 3, BRICK)] + [R([300, 330, 600, 370], LINE, 3, CONC)] + \
     [L([[640, 150], [700, 150]], GOLD, 3), L([[640, 330], [700, 330]], GOLD, 3), A([670, 320], [670, 160], GOLD, 4), A([670, 160], [670, 320], GOLD, 4),
      T(770, 240, "min 50 cm", 38, GOLD), T(200, 240, "IS 1904", 32, GREEN), T(200, 280, "Cl 7.2", 28, DIM)]
# 3 black cotton
m3 = gl(160) + [R([60, 160, 840, 440], LINE, 0, CLAY), H([60, 160, 840, 440], [90, 80, 70]), R([330, 40, 570, 160], LINE, 3, BRICK)] + \
     [R([420, 160, 480, 180], LINE, 3, BRICK), R([300, 180, 600, 210], LINE, 3, CONC)] + [T(450, 300, "black cotton soil", 34, WHITE), T(450, 360, "normal neev chalegi?", 36, GOLD)]
f3 = gl(120) + [R([60, 120, 840, 440], LINE, 0, CLAY), H([60, 120, 840, 440], [90, 80, 70]), R([60, 120, 840, 230], BLUE, 2, None),
      T(330, 175, "phoolti / sikudti", 30, BLUE), A([110, 215], [110, 135], BLUE, 4), A([160, 135], [160, 215], BLUE, 4),
      R([540, 60, 580, 420], LINE, 3, CONC), ["circle", [560, 300, 45], LINE, 3], ["circle", [560, 390, 45], LINE, 3],
      T(720, 300, "bulb", 30, GOLD), L([[610, 300], [680, 300]], GOLD, 3), T(745, 405, "under-reamed pile", 26, GREEN)]
spec = {"ep": 5, "id": "mf05", "title": "Neev (foundation) ke 3 myths", "hue": [45, 38, 30], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Mitti test bekaar?", "myth": "Mitti test ki zaroorat nahi, har plot pe same footing chalegi",
                   "fact": "Har mitti ka wazan uthane ka dum (SBC) alag hota hai. SBC soil test data se nikalo, site investigation IS 1892 se",
                   "src": "IS 1904:1986 Cl 18.1, 5.2", "myth_d": m1, "fact_d": f1},
                  {"short": "1 ft neev kaafi?", "myth": "Chhota ghar hai, 1 ft khod ke neev daal do",
                   "fact": "Har neev kam se kam 50 cm natural ground level se neeche. Isse gehri kitni, ye mitti aur load decide karte hain",
                   "src": "IS 1904:1986 Cl 7.2", "myth_d": m2, "fact_d": f2},
                  {"short": "Kaali mitti normal?", "myth": "Black cotton soil pe bhi normal uthli neev chalegi",
                   "fact": "Kaali mitti mausam ke saath phoolti-sikudti hai. Neev us zone ke neeche, ya under-reamed pile jiska bulb uplift rokta hai",
                   "src": "IS 1904 Cl 7.5 + IS 2911 (Pt 3)", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Waterproofing ke 3 myths",
        "comment": "Tumhare area ki mitti kaisi hai? Kaali, laal, retili ya pathreeli? Likho 👇",
        "sources": ["IS 1904:1986 Design and construction of foundations in soils, Cl 5.2, 7.2, 7.5, 18.1 (law.resource.org/pub/in/bis/S03/is.1904.1986.pdf)",
                    "IS 2911 (Part 3):1980 Under-reamed piles, Foreword 0.3, Cl 5.1.4 (law.resource.org/pub/in/bis/S03/is.2911.3.1980.pdf)",
                    "IS 1892:1979 Subsurface investigation for foundations"],
        "yt_title": "1 Ft Neev Kaafi Hai? Foundation Ke 3 Myths | Myth vs Fact Ep 05 #shorts",
        "tags": ["foundation", "neev", "footing", "foundation depth", "soil test", "safe bearing capacity", "black cotton soil", "under reamed pile", "is 1904",
                 "house construction tips", "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf05.json", "w"), indent=1, ensure_ascii=False)
print("ok")
