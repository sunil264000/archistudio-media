"""Builds tools/mf/specs/mf04.json (Plinth aur DPC ke 3 myths). Facts: pipeline/research/mf04.md"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
BRICK = [150, 80, 60]; DPC = [40, 40, 48]; SOIL = [90, 70, 50]; WATER = [70, 140, 220]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w=4): return ["arrow", p0, p1, c, w]
def H(b, c): return ["hatch", b, c]
def wall(x0, x1, ytop, ybot, dpc_y=None, dpc_x=None):
    P = [R([x0, ytop, x1, ybot], LINE, 3, BRICK)]
    for y in range(ytop + 30, ybot, 30): P.append(L([[x0, y], [x1, y]], [120, 65, 50], 2))
    if dpc_y is not None:
        a, b = dpc_x if dpc_x else (x0, x1)
        P.append(R([a, dpc_y - 9, b, dpc_y + 9], GOLD, 2, DPC))
    return P
def ground(y, x0=60, x1=840): return [R([x0, y, x1, y + 70], LINE, 2, SOIL), H([x0, y, x1, y + 70], [140, 115, 90])]
# 1 rising damp
m1 = wall(380, 520, 150, 420) + ground(420) + [A([300, 60], [370, 150], WATER, 5), A([450, 40], [450, 140], WATER, 5), A([600, 60], [530, 150], WATER, 5),
     T(200, 250, "seelan sirf", 36, WHITE), T(200, 300, "upar se?", 40, GOLD)]
f1 = wall(160, 300, 110, 400) + ground(400, 60, 380) + wall(560, 700, 110, 400, 330) + ground(400, 460, 840) + \
     [A([200, 440], [200, 180], WATER, 5), A([260, 440], [260, 210], WATER, 5), A([600, 440], [600, 345], WATER, 5), A([660, 440], [660, 345], WATER, 5),
      T(230, 70, "bina DPC", 34, RED), T(630, 70, "DPC ke saath", 34, GREEN), T(780, 300, "DPC", 34, GOLD), L([[710, 330], [745, 305]], GOLD, 3),
      T(450, 280, "nami neeche", 28, BLUE), T(450, 315, "se chadhti hai", 28, BLUE)]
# 2 DPC set back
m2 = wall(330, 570, 110, 440, 300, (370, 570)) + [R([300, 110, 330, 440], LINE, 2, [200, 200, 200]),
     T(450, 60, "DPC thoda andar, bahar plaster", 34, WHITE), T(170, 300, "gap", 40, RED), A([210, 300], [325, 300], RED, 4)]
f2 = wall(330, 570, 110, 440, 270) + [R([300, 110, 330, 440], LINE, 2, [200, 200, 200]), R([570, 110, 600, 440], LINE, 2, [200, 200, 200]),
      A([300, 210], [600, 210], GREEN, 4), A([600, 210], [300, 210], GREEN, 4), T(450, 170, "poori motai", 32, GREEN),
      T(450, 60, "edge se edge", 38, GOLD), T(200, 330, "plaster", 30, DIM), T(700, 330, "plaster", 30, DIM)]
# 3 plinth vs road
road_m = [R([60, 360, 840, 380], LINE, 2, [70, 70, 80]), T(160, 410, "road", 30, DIM)]
m3 = road_m + [R([420, 200, 760, 360], LINE, 3, [60, 70, 90]), L([[400, 200], [590, 110], [780, 200]], LINE, 3), R([60, 345, 840, 360], WATER, 0, WATER),
     T(590, 280, "ghar = road level", 32, WHITE), T(450, 450, "plinth ki kya zaroorat?", 38, GOLD)]
f3 = [R([60, 400, 840, 420], LINE, 2, [70, 70, 80]), R([60, 388, 380, 400], WATER, 0, WATER), T(200, 450, "avg road level", 28, DIM),
      R([420, 300, 780, 400], LINE, 3, BRICK), R([420, 140, 780, 300], LINE, 3, [60, 70, 90]), L([[400, 140], [600, 60], [800, 140]], LINE, 3),
      L([[820, 300], [860, 300]], GOLD, 3), L([[820, 400], [860, 400]], GOLD, 3), A([840, 395], [840, 305], GOLD, 4), A([840, 305], [840, 395], GOLD, 4),
      T(600, 350, "PLINTH", 34, WHITE), T(230, 260, "min 45 cm", 44, GOLD), T(230, 315, "(bye-laws)", 28, DIM), A([380, 380], [330, 395], WATER, 3)]
spec = {"ep": 4, "id": "mf04", "title": "Plinth aur DPC ke 3 myths", "hue": [50, 45, 40], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Seelan sirf baarish?", "myth": "Deewar mein seelan sirf baarish se, upar se aati hai",
                   "fact": "Zameen ki nami capillary action se deewar mein upar chadhti hai (rising damp). Plinth level pe DPC isi ko rokta hai",
                   "src": "IS 3067:1988 Cl 6.1.1", "myth_d": m1, "fact_d": f1},
                  {"short": "DPC andar chalega?", "myth": "DPC thoda andar rakh do, bahar pointing / plaster kar denge",
                   "fact": "DPC deewar ki POORI motai pe (plaster chhodke). Pointing ke liye peeche set back nahi karna",
                   "src": "IS 3067:1988 Cl 6.1.1(d)", "myth_d": m2, "fact_d": f2},
                  {"short": "Neechi plinth chalegi?", "myth": "Plinth road ke barabar ho to bhi chalega",
                   "fact": "Plinth average road level se itni oonchi ki paani bahar nikle: kam se kam 45 cm. Apne sheher ke bye-laws check karo",
                   "src": "Model Building Bye-Laws (TCPO) Cl 4.2.1", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Neev (foundation) ke 3 myths",
        "comment": "Tumhare ghar ki plinth road se kitni oonchi hai? Andaza likho (cm / inch) 👇",
        "sources": ["IS 3067:1988 Damp-proofing and water-proofing of buildings, Cl 6.1.1 (law.resource.org/pub/in/bis/S03/is.3067.1988.pdf)",
                    "Model Building Bye-Laws (TCPO, MoUD) Cl 4.2.1 / 4.2.2", "infralens.in/term/damp-proof-course", "infralens.in/code/NBC-2016-Part-3-2016"],
        "yt_title": "Seelan Neeche Se Aati Hai! Plinth Aur DPC Ke 3 Myths | Myth vs Fact Ep 04 #shorts",
        "tags": ["dpc", "damp proof course", "plinth height", "rising damp", "seelan", "deewar mein seelan", "is 3067", "building bye laws", "ghar ka construction",
                 "house construction tips", "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf04.json", "w"), indent=1, ensure_ascii=False)
print("ok")
