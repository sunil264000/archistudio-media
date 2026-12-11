"""Builds tools/mf/specs/mf30.json (Lakdi / timber ke 3 myths). Facts: pipeline/research/mf30.md
(AWC Fire Performance + AWC TR10 1.5 in/hr; EN 1995-1-2 via Designing Buildings; Oregon State Extension EM 8600 + Missouri S&T FSP ~30%;
CTBUH Skyscraper Center + Dezeen: Ascent 86.6 m / 25 storeys / 2022)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; WOOD = [176, 118, 64]; CHAR = [34, 30, 30]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def flame(x, y, h=70, c=ORANGE):
    return [L([[x - 22, y], [x - 8, y - h * 0.6], [x, y - h], [x + 8, y - h * 0.6], [x + 22, y], [x - 22, y]], c, 5),
            L([[x - 9, y], [x, y - h * 0.45], [x + 9, y]], [255, 220, 120], 4)]
# 1 aag: lakdi sabse pehle girti? -> char layer protects the core
G1 = 470
m1 = [R([330, 170, 570, 370], WOOD, 4, WOOD)] + [L([[345, y], [555, y]], [150, 98, 52], 2) for y in range(195, 370, 30)] + \
     flame(360, G1) + flame(450, G1, 85) + flame(540, G1) + \
     [T(450, 60, "Lakdi ka beam, neeche aag", 40, DIM), T(170, 250, "pehle", 44, RED), T(170, 300, "girega?", 44, RED)]
f1 = [R([300, 140, 600, 440], LINE, 4, CHAR), R([345, 185, 555, 395], WOOD, 3, WOOD)] + \
     [A([200, 290], [296, 290], ORANGE, 5), A([700, 290], [604, 290], ORANGE, 5), A([450, 530], [450, 446], ORANGE, 5)] + \
     [T(450, 40, "Bahar koyla, andar majboot", 42, GREEN),
      T(160, 180, "char", 36, GOLD), T(160, 220, "(koyla)", 32, GOLD), A([200, 245], [318, 300], GOLD, 3),
      T(450, 285, "core", 40, WHITE), T(450, 330, "load uthata", 30, WHITE),
      T(770, 160, "~30-50 mm", 36, GOLD), T(770, 200, "per ghanta", 32, GOLD)]
# 2 geeli lakdi seedha lagao? -> shrinks / warps / splits below ~30% moisture
m2 = [R([150, 260, 750, 330], WOOD, 4, WOOD)] + [L([[170, y], [730, y]], [150, 98, 52], 2) for y in (280, 300, 315)] + \
     [C(x, 210, 12, BLUE, 4) for x in (240, 360, 480, 600)] + [C(x, 385, 12, BLUE, 4) for x in (300, 420, 540, 660)] + \
     [T(450, 60, "Geeli (kachchi) lakdi", 40, DIM), T(450, 470, "seedha frame bana do?", 40, RED)]
bow = [[150, 330], [300, 300], [450, 290], [600, 300], [750, 330]]
bow2 = [[150, 395], [300, 365], [450, 355], [600, 365], [750, 395]]
f2 = [L(bow, WOOD, 8), L(bow2, WOOD, 8), L([[150, 330], [150, 395]], WOOD, 6), L([[750, 330], [750, 395]], WOOD, 6),
      L([[150, 450], [750, 450]], DIM, 2), A([450, 445], [450, 362], RED, 4),
      L([[690, 340], [650, 355], [620, 352]], RED, 4), L([[220, 342], [255, 355]], RED, 4),
      T(450, 40, "Sookhte hi sikudti, mudti, phat-ti", 40, GREEN),
      T(450, 150, "Moisture ~30% se neeche:", 38, GOLD), T(450, 200, "sikudna shuru", 38, GOLD),
      T(450, 510, "Pehle seasoning, phir kaam", 38, WHITE)]
# 3 lakdi se oonchi building nahi -> Ascent, Milwaukee 86.6 m, 25 storeys
G3 = 540
m3 = [L([[60, G3], [840, G3]], DIM, 3), R([340, 380, 560, G3], WOOD, 4, WOOD), L([[340, 460], [560, 460]], [150, 98, 52], 3),
      L([[320, 380], [450, 300], [580, 380]], WOOD, 5),
      T(450, 60, "Lakdi ka ghar?", 42, DIM), T(450, 140, "max 2-3 manzil?", 44, RED)]
tw = [R([360, 120, 540, G3], LINE, 4, PAPER), R([360, 120, 540, 175], DIM, 2, None)]
for i in range(25):
    y = G3 - (i + 1) * (G3 - 120) / 25
    tw.append(L([[365, y], [535, y]], WOOD, 3))
f3 = [L([[60, G3], [840, G3]], DIM, 3)] + tw + [
      L([[600, 120], [600, G3]], GOLD, 3), A([600, 300], [600, 124], GOLD, 3), A([600, 360], [600, G3 - 4], GOLD, 3),
      T(690, 310, "86.6 m", 40, GOLD), T(190, 260, "25", 56, WHITE), T(190, 320, "manzil", 36, WHITE),
      T(450, 40, "Ascent, Milwaukee (2022)", 40, GREEN), T(200, 450, "CLT +", 32, GOLD), T(200, 490, "glulam", 32, GOLD)]
spec = {"ep": 30, "id": "mf30", "title": "Lakdi (timber) ke 3 myths", "hue": [40, 26, 14], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Aag mein pehle?", "myth": "Aag lagi to lakdi ka beam sabse pehle girega",
                   "fact": "Moti lakdi bahar se koyla banti hai (~30-50 mm/ghanta). Ye koyla andar ki lakdi bachata hai",
                   "src": "American Wood Council; EN 1995-1-2", "myth_d": m1, "fact_d": f1},
                  {"short": "Seasoning faltu?", "myth": "Geeli lakdi seedha laga do, seasoning faltu hai",
                   "fact": "Moisture ~30% se neeche jaate hi lakdi sikudti, mudti aur phat-ti hai. Pehle seasoning, phir kaam",
                   "src": "Oregon State Univ. Extension; Missouri S&T", "myth_d": m2, "fact_d": f2},
                  {"short": "Oonchi nahi?", "myth": "Lakdi se 2-3 manzil se oonchi building nahi banti",
                   "fact": "Ascent, Milwaukee: 25 manzil, 86.6 m. CLT + glulam timber, core concrete ka",
                   "src": "CTBUH Skyscraper Center; Dezeen", "myth_d": m3, "fact_d": f3}],
        "note": "Note: char layer khud strength nahi deta, wo sirf andar ki lakdi ko garmi se bachata hai (AWC). Fire design mein char depth ghata ke bachi lakdi ki strength check hoti hai (AWC TR10). Ascent mein concrete base + lift/stair core, baaki CLT + glulam.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Glass building ke 3 myths",
        "comment": "Tumhare ghar mein darwaza/khidki ki lakdi kabhi mudi ya phati hai? Haan / Nahi likho 👇 (carpenter dost ko bhejo)",
        "sources": ["American Wood Council, Fire Performance of Wood (awc.org): the char layer insulates the underlying wood and slows charring; the char layer contributes no strength",
                    "American Wood Council TR10, Calculating the fire resistance of wood members and assemblies: nominal char rate 1.5 in/hr (about 38 mm per hour)",
                    "EN 1995-1-2:2004 via Designing Buildings Wiki, Charring rate: 0.5-0.8 mm/min depending on timber type (about 30-48 mm per hour)",
                    "Oregon State University Extension EM 8600, Wood moisture relationships: fiber saturation point about 25-30% moisture content for most species; wood shrinks below FSP; construction lumber dried below 20%",
                    "Missouri S&T wood moisture notes: FSP approximately 30% MC, shrinkage below FSP, seasoning checks and warping as drying defects",
                    "CTBUH Skyscraper Center, Ascent (Milwaukee): 86.6 m, 25 floors, completed 2022, concrete-timber composite",
                    "Dezeen (3 Aug 2022), Ascent tower: 86.6 m / 284 ft, 25 storeys, CLT and glulam with concrete base and concrete lift and stair shafts"],
        "yt_title": "Lakdi Aag Mein Pehle Girti Hai? Timber ke 3 Myths | Myth vs Fact Ep 30 #shorts",
        "tags": ["timber", "wood", "mass timber", "CLT", "seasoning of timber", "fire resistance", "char layer", "tallest timber building",
                 "myth vs fact", "architecture", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf30.json", "w"), indent=1, ensure_ascii=False)
print("ok")
