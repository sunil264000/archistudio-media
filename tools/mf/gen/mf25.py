"""Builds tools/mf/specs/mf25.json (Chhat aur terrace ke 3 myths). Facts: pipeline/research/mf25.md
(IS 3067:1988 Cl 3.2(b)/6.2.1; IS 2527:1984 Cl 5.1/5.3.2/5.3.4; MoHUA MBBL 2016 Cl 4.12; Delhi UBBL 2016 Cl 7.22; IS 875 Pt 2 Table 2)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def HATCH(b, c, w): return ["hatch", b, c]

# 1 roof drainage (section)
m1 = [R([90, 300, 810, 345], LINE, 5, PAPER), R([90, 215, 120, 300], LINE, 5, PAPER), R([780, 215, 810, 300], LINE, 5, PAPER),
      L([[330, 293], [370, 289], [410, 293], [450, 289], [490, 293], [530, 289], [570, 293]], BLUE, 5),
      L([[300, 298], [600, 298]], BLUE, 4),
      T(450, 30, "Flat chhat = bilkul flat?", 44, DIM),
      T(450, 400, "paani khada rehta", 40, RED), T(450, 450, "= seelan + leakage", 40, RED)]
f1 = [L([[120, 255], [770, 295]], LINE, 6), L([[90, 345], [810, 345]], LINE, 6), L([[90, 215], [90, 345]], LINE, 5), L([[120, 215], [120, 255]], LINE, 5),
      L([[90, 215], [120, 215]], LINE, 5), R([780, 215, 810, 345], LINE, 5, PAPER),
      R([815, 290, 845, 420], BLUE, 5), A([830, 310], [830, 405], BLUE, 5),
      A([200, 240], [380, 252], BLUE, 5), A([450, 257], [640, 269], BLUE, 5),
      T(430, 170, "dhalaan: outlet ki taraf", 40, GOLD),
      T(430, 95, "pipe size + ginti = chhat ka area", 36, WHITE),
      T(660, 390, "downpipe", 36, BLUE)]
# 2 parapet (section, 170 px = 1 m)
def person(x, c):
    return [C(x, 200, 28, c, 5), L([[x, 228], [x, 370]], c, 6), L([[x, 370], [x - 30, 460]], c, 6), L([[x, 370], [x + 30, 460]], c, 6),
            L([[x - 45, 290], [x, 260], [x + 45, 290]], c, 6)]
m2 = [L([[80, 460], [640, 460]], LINE, 6), L([[640, 460], [640, 590]], DIM, 4), R([600, 383, 640, 460], LINE, 5, PAPER)] + person(520, WHITE) + [
      A([600, 300], [740, 470], RED, 6), T(780, 520, "khatra", 40, RED),
      T(450, 40, "Parapet = sirf design?", 44, DIM), T(250, 520, "neechi deewar", 38, RED)]
f2 = [L([[80, 460], [640, 460]], LINE, 6), L([[640, 460], [640, 590]], DIM, 4), R([600, 290, 640, 460], GREEN, 5, PAPER)] + person(500, WHITE) + [
      L([[665, 290], [665, 460]], GOLD, 4), L([[650, 290], [680, 290]], GOLD, 4), L([[650, 460], [680, 460]], GOLD, 4),
      T(805, 345, "kam se", 40, GOLD), T(805, 395, "kam 1.0 m", 40, GOLD),
      T(450, 40, "Parapet = suraksha", 44, GREEN), T(260, 525, "chhat / balcony ka kinara", 36, WHITE)]
# 3 roof load (section)
def frame():
    return [R([100, 380, 800, 420], LINE, 5, PAPER), R([130, 420, 165, 570], LINE, 5, PAPER), R([735, 420, 770, 570], LINE, 5, PAPER)]
m3 = frame() + [R([150, 240, 300, 380], WHITE, 5), T(225, 290, "tanki", 36, WHITE),
      R([340, 300, 470, 380], ORANGE, 5), HATCH([340, 300, 470, 380], ORANGE, 2), T(405, 255, "mitti", 36, ORANGE),
      R([510, 170, 780, 380], WHITE, 5), T(645, 260, "naya", 38, WHITE), T(645, 305, "kamra", 38, WHITE),
      T(450, 30, "Terrace pe kuch bhi bana lo?", 42, DIM), T(450, 480, "?", 70, RED)]
f3 = frame() + [L([[450, 300], [450, 380]], DIM, 3)] + \
     [A([x, 330], [x, 375], BLUE, 4) for x in (170, 230, 290, 350, 410)] + \
     [A([x, 230], [x, 375], GOLD, 5) for x in (490, 550, 610, 670, 730)] + [
      T(285, 205, "bina access", 36, BLUE), T(285, 255, "0.75 kN/m²", 38, BLUE),
      T(615, 120, "access wali", 36, GOLD), T(615, 170, "1.5 kN/m²", 38, GOLD),
      T(450, 15, "Chhat ek fixed load ke liye bani", 40, GOLD)]
spec = {"ep": 25, "id": "mf25", "title": "Chhat aur terrace ke 3 myths", "hue": [15, 35, 65], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Flat chhat?", "myth": "Flat chhat bilkul flat hoti hai, paani apne aap nikal jaata hai",
                   "fact": "Chhat ko outlets ki taraf dhalaan (grading) di jaati hai taaki paani khada na rahe. Outlets aur downpipes ki size + ginti chhat ke area se tay hoti hai",
                   "src": "IS 3067 Cl 3.2, 6.2.1; IS 2527 Cl 5.3", "myth_d": m1, "fact_d": f1},
                  {"short": "Parapet design?", "myth": "Parapet sirf design ke liye hai, chhoti bhi chalegi",
                   "fact": "Parapet suraksha ki deewar hai. Bye-laws: terrace aur balcony ke kinare parapet ya railing kam se kam 1.0 m oonchi",
                   "src": "MoHUA MBBL 2016 Cl 4.12; Delhi UBBL 2016 Cl 7.22", "myth_d": m2, "fact_d": f2},
                  {"short": "Kuch bhi banao?", "myth": "Terrace pe tanki, garden, kamra, kuch bhi bana lo",
                   "fact": "Chhat ek tay load ke liye design hoti hai: access wali 1.5 kN/m², bina access 0.75 kN/m². Tanki, mitti ya kamra = extra load, pehle structural engineer se check",
                   "src": "IS 875 (Part 2) Table 2", "myth_d": m3, "fact_d": f3}],
        "note": "Note: 1.0 m parapet rule us chhat ke liye hai jahan seedhi se log jaate hain; apne sheher ke bye-laws bhi check karo.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Mitti (soil) ke 3 myths",
        "comment": "Tumhari chhat pe baarish ke baad paani rukta hai? Haan / Na likho 👇 (Terrace garden plan karne wale ko bhejo)",
        "sources": ["IS 3067:1988 Code of practice for general design details and preparatory work for damp-proofing and waterproofing of buildings: Cl 6.2.1 roof surface regraded before waterproofing, drain outlets placed to prevent local accumulation of water; Cl 3.2(b) adequate openings in number and size as per Table 3 of IS 2527",
                    "IS 2527:1984 Code of practice for fixing rainwater gutters and downpipes for roof drainage: Cl 5.1 effectual drainage; Cl 5.3.2 + Table 3 downpipe size from roof area and rainfall intensity; Cl 5.3.4 proper slopes to the roof surface, about 6 m apart reasonable",
                    "MoHUA Model Building Bye-Laws 2016 Cl 4.12 Parapet: parapet walls and handrails on edges of roof terraces, balcony, verandah not less than 1.0 m (and not more than 1.2 m) from finished floor level",
                    "Delhi Unified Building Bye-Laws 2016 (DDA) Cl 7.22 Parapet: not less than 1.0 m (and not more than 1.5 m); not applicable where the roof terrace is not accessible by a staircase",
                    "IS 875 (Part 2):1987 Imposed loads, Table 2: flat roof up to 10 deg slope, access provided 1.5 kN/m2, access not provided except for maintenance 0.75 kN/m2 (Table 1: dwelling rooms 2.0 kN/m2)"],
        "yt_title": "Flat Chhat Flat Nahi Hoti? Chhat aur Terrace ke 3 Myths | Myth vs Fact Ep 25 #shorts",
        "tags": ["terrace", "roof waterproofing", "roof slope", "parapet height", "building bye laws", "is 875", "roof load", "terrace garden",
                 "myth vs fact", "architecture", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf25.json", "w"), indent=1, ensure_ascii=False)
print("ok")
