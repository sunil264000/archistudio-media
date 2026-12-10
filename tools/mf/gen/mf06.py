"""Builds tools/mf/specs/mf06.json (Waterproofing ke 3 myths). Facts: pipeline/research/mf06.md"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
CONC = [150, 150, 155]; BIT = [40, 40, 45]; FELT = [170, 140, 90]; GRAV = [190, 180, 160]; TILE = [225, 225, 235]; WATER = [70, 140, 230]; FILL = [120, 100, 80]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w=4): return ["arrow", p0, p1, c, w]
def H(b, c): return ["hatch", b, c]
# 1 one coat vs 5 courses
m1 = [R([100, 300, 800, 400], LINE, 3, CONC), H([100, 300, 800, 400], [185, 185, 190]), R([100, 288, 800, 300], WATER, 2, WATER),
      A([620, 200], [560, 286], GOLD, 4), T(660, 180, "sirf 1 coat", 36, GOLD), T(450, 440, "RCC slab", 28, DIM), T(450, 80, "bas itna kaafi?", 40, WHITE)]
lay = [("primer", [90, 80, 60]), ("bitumen", BIT), ("felt", FELT), ("bitumen", BIT), ("gravel", GRAV)]
f1 = [R([80, 380, 520, 450], LINE, 3, CONC), H([80, 380, 520, 450], [185, 185, 190]), T(300, 415, "RCC slab", 26, WHITE)]
y = 380
for k, (nm, c) in enumerate(lay):
    y0 = 340 - k * 52
    f1 += [R([80 + k * 6, y0, 520 - k * 6, y0 + 34], LINE, 2, c), L([[530, y0 + 17], [580, y0 + 17]], DIM, 2), T(660, y0 + 17, f"{k + 1}. {nm}", 28, WHITE)]
f1 += [T(300, 50, "IS 1346: 5 courses", 38, GOLD)]
# 2 slope
m2 = [R([100, 280, 800, 360], LINE, 3, CONC), H([100, 280, 800, 360], [185, 185, 190]), R([60, 200, 100, 360], LINE, 3, [150, 80, 60]), R([800, 200, 840, 360], LINE, 3, [150, 80, 60]),
      R([200, 270, 330, 280], WATER, 0, WATER), R([430, 268, 600, 280], WATER, 0, WATER), R([660, 272, 760, 280], WATER, 0, WATER),
      T(450, 150, "paani ruk gaya", 40, RED), T(450, 410, "flat chhat, slope zero", 30, DIM)]
f2 = [R([100, 320, 800, 380], LINE, 3, CONC), H([100, 320, 800, 380], [185, 185, 190]), L([[100, 250], [760, 300]], GOLD, 5), L([[100, 250], [100, 320]], GOLD, 3),
      R([760, 300, 800, 330], LINE, 3, BIT), A([180, 230], [360, 245], WATER, 4), A([420, 250], [600, 264], WATER, 4), A([640, 266], [750, 278], WATER, 4),
      T(780, 360 + 40, "drain", 26, BLUE), T(450, 120, "min slope 1 : 100", 42, GOLD), T(450, 175, "10 m chhat = 10 cm dhalaan", 30, WHITE)]
# 3 tiles
m3 = [R([100, 300, 800, 330], LINE, 2, TILE)] + [L([[x, 300], [x, 330]], DIM, 2) for x in range(180, 800, 80)] + \
     [R([100, 330, 800, 420], LINE, 3, CONC), H([100, 330, 800, 420], [185, 185, 190]), T(450, 150, "tiles = waterproof?", 42, GOLD), T(450, 220, "bathroom floor", 30, DIM)]
f3 = [R([100, 250, 620, 275], LINE, 2, TILE)] + [L([[x, 250], [x, 275]], DIM, 2) for x in range(180, 620, 80)] + \
     [R([100, 275, 620, 330], LINE, 2, FILL), R([100, 330, 620, 345], WATER, 2, WATER), R([100, 345, 620, 420], LINE, 3, CONC), H([100, 345, 620, 420], [185, 185, 190]),
      A([260, 170], [260, 262], WATER, 4), A([500, 170], [500, 262], WATER, 4), T(380, 145, "joints + tile se paani", 30, RED),
      T(740, 262, "tiles", 28, WHITE), T(740, 302, "filling", 28, DIM), L([[630, 337], [660, 337]], BLUE, 3), T(770, 337, "waterproofing", 28, BLUE), T(740, 385, "RCC slab", 28, DIM),
      T(450, 70, "wall tiles: 10%+ paani sokhti", 32, GOLD)]
spec = {"ep": 6, "id": "mf06", "title": "Waterproofing ke 3 myths", "hue": [25, 40, 60], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Ek coat kaafi?", "myth": "Chhat pe ek coat waterproofing laga do, kaam khatam",
                   "fact": "Bitumen felt ka normal treatment 5 courses: primer, bitumen, felt, bitumen, gravel. Heavy mein 7, extra heavy mein 9",
                   "src": "IS 1346:1991 Cl 6.2", "myth_d": m1, "fact_d": f1},
                  {"short": "Slope zaroori nahi?", "myth": "Flat chhat ko slope ki zaroorat nahi, paani apne aap sukh jaayega",
                   "fact": "Ruka paani hi leak banta hai. Chhat ko kam se kam 1 in 100 slope do, drain mouth ki taraf",
                   "src": "IS 1346:1991 Cl 7.2", "myth_d": m2, "fact_d": f2},
                  {"short": "Tiles waterproof?", "myth": "Bathroom mein tiles laga do, waterproofing ki zaroorat nahi",
                   "fact": "Glazed wall tiles 10% se zyada paani sokh sakti hain, joints alag. Sunken bathroom mein tiles se pehle alag waterproofing",
                   "src": "IS 15622 Cl 4.1 + CPWD Spec 22.5", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Seedhi (staircase) ke 3 myths",
        "comment": "Tumhare ghar mein seelan sabse zyada kahan aati hai? Chhat, bathroom ya deewar? Likho 👇",
        "sources": ["IS 1346:1991 Waterproofing of roofs with bitumen felts, Cl 6.2, 7.2, 7.2.3 (law.resource.org/pub/in/bis/S03/is.1346.1991.html)",
                    "IS 15622:2006 Pressed ceramic tiles, Cl 4.1 water absorption groups (law.resource.org/pub/in/bis/S03/is.15622.2006.pdf)",
                    "CPWD Specifications 2019 Vol 2, sub-head 22 Water proofing, Cl 22.3, 22.5"],
        "yt_title": "Ek Coat Waterproofing Kaafi Hai? Waterproofing Ke 3 Myths | Myth vs Fact Ep 06 #shorts",
        "tags": ["waterproofing", "terrace waterproofing", "roof slope", "bathroom waterproofing", "seepage", "seelan", "bitumen felt", "is 1346",
                 "house construction tips", "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf06.json", "w"), indent=1, ensure_ascii=False)
print("ok")
