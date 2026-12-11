"""Builds tools/mf/specs/mf31.json (Glass building ke 3 myths). Facts: pipeline/research/mf31.md
(Pilkington Toughened (EN 12150) up to 5x + Wikipedia Tempered glass ~4x; TERI glazed facades + GRIHA Manual Vol III / ECBC-2007 WWR 60%, SHGC 0.25/0.2;
Wikipedia Laminated glass + Pilkington fragments)."""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; GLASS = [70, 120, 150]; ORANGE = [255, 150, 70]; SUN = [255, 210, 80]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def sun(x, y, r=34):
    out = [C(x, y, r, SUN, 5)]
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7), (-0.7, -0.7)):
        out.append(L([[x + dx * (r + 8), y + dy * (r + 8)], [x + dx * (r + 22), y + dy * (r + 22)]], SUN, 4))
    return out
# 1 glass kamzor? -> toughened ~4-5x stronger than ordinary glass of same thickness
m1 = [R([330, 150, 570, 470], LINE, 4, GLASS), L([[450, 300], [410, 220], [380, 160]], WHITE, 3), L([[450, 300], [520, 250], [565, 230]], WHITE, 3),
      L([[450, 300], [470, 390], [455, 465]], WHITE, 3), L([[450, 300], [360, 340]], WHITE, 3), C(230, 300, 30, ORANGE, 5), A([265, 300], [325, 300], ORANGE, 5),
      T(450, 60, "Glass = zara sa dhakka", 40, DIM), T(450, 540, "aur toota?", 44, RED)]
B0 = 500
f1 = [L([[120, B0], [800, B0]], DIM, 3),
      R([200, B0 - 60, 340, B0], LINE, 3, GLASS), R([560, B0 - 280, 700, B0], GOLD, 4, [120, 170, 190]),
      T(270, B0 - 150, "1x", 48, WHITE), T(630, B0 - 370, "~4-5x", 48, GOLD),
      T(270, B0 + 45, "normal", 34, DIM), T(630, B0 + 45, "toughened", 34, GOLD),
      T(450, 40, "Same motai, alag taakat", 42, GREEN),
      T(270, 210, "garam karke", 30, WHITE), T(270, 250, "jaldi thanda", 30, WHITE), A([360, 250], [552, 290], WHITE, 3)]
# 2 zyada glass = behtar? -> solar gain = biggest cooling load; ECBC WWR max 60%, >40% needs lower SHGC
m2 = [R([330, 130, 570, 520], LINE, 4, GLASS)] + [L([[330, y], [570, y]], LINE, 2) for y in (208, 286, 364, 442)] + \
     [L([[450, 130], [450, 520]], LINE, 2)] + sun(160, 170) + \
     [T(450, 60, "Poori building glass ki", 40, DIM), T(720, 260, "roshni", 42, RED), T(720, 310, "hi roshni!", 42, RED)]
f2 = [R([380, 130, 640, 520], LINE, 4, PAPER), R([430, 220, 590, 400], LINE, 3, GLASS)] + sun(150, 150) + \
     [A([190, 190], [445, 300], SUN, 4), A([210, 160], [470, 250], SUN, 4),
      A([520, 300], [740, 300], RED, 5), A([520, 360], [740, 420], RED, 5), T(800, 245, "garmi", 36, RED), T(780, 470, "AC load", 36, RED),
      T(450, 40, "Dhoop = AC ka sabse bada bill", 40, GREEN),
      T(510, 565, "ECBC: glass max 60% wall", 32, GOLD), T(180, 400, "40%+ pe", 32, GOLD), T(180, 440, "low-heat glass", 32, GOLD)]
# 3 toota to nukile tukde -> toughened: small blunt pieces; laminated: pieces stick to PVB
m3 = [L([[200, 520], [260, 380], [300, 520]], RED, 4), L([[330, 520], [420, 300], [470, 520]], RED, 4), L([[500, 520], [560, 360], [640, 520]], RED, 4),
      L([[660, 520], [700, 420], [740, 520]], RED, 4), L([[150, 525], [780, 525]], DIM, 3),
      T(450, 60, "Glass toota =", 40, DIM), T(450, 140, "chaaku jaise tukde?", 44, RED)]
grid = []
for i in range(1, 6):
    x = 120 + i * 40; grid.append(L([[x, 170], [x, 450]], WHITE, 2))
for j in range(1, 7):
    y = 170 + j * 40; grid.append(L([[120, y], [360, y]], WHITE, 2))
web = [R([540, 170, 780, 450], LINE, 4, GLASS)]
cx, cy = 660, 310
for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (0.8, 0.6), (-0.8, 0.6), (0.8, -0.6), (-0.8, -0.6)):
    web.append(L([[cx, cy], [cx + dx * 115, cy + dy * 135]], WHITE, 2))
web += [C(cx, cy, 40, WHITE, 2), C(cx, cy, 80, WHITE, 2)]
f3 = [R([120, 170, 360, 450], LINE, 4, GLASS)] + grid + web + [
      T(450, 40, "Safety glass alag tootta hai", 42, GREEN),
      T(240, 505, "Toughened:", 34, GOLD), T(240, 550, "chhote kund daane", 30, WHITE),
      T(660, 505, "Laminated:", 34, GOLD), T(660, 550, "tukde chipke rehte", 30, WHITE)]
spec = {"ep": 31, "id": "mf31", "title": "Glass building ke 3 myths", "hue": [14, 30, 40], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Glass kamzor?", "myth": "Glass kamzor hota hai, zara sa dhakka aur toota",
                   "fact": "Toughened glass usi motai ke normal glass se ~4-5 guna mazboot hota hai",
                   "src": "Pilkington (EN 12150); Wikipedia", "myth_d": m1, "fact_d": f1},
                  {"short": "Zyada glass?", "myth": "Jitna zyada glass, utni achhi building",
                   "fact": "Khidki ki dhoop AC load ka sabse bada kaaran. ECBC: glass max 60% wall, 40% se upar low-heat glass",
                   "src": "TERI; ECBC 2007 (GRIHA manual)", "myth_d": m2, "fact_d": f2},
                  {"short": "Nukile tukde?", "myth": "Glass toota to hamesha chaaku jaise nukile tukde",
                   "fact": "Toughened chhote kund daanon mein tootta hai. Laminated ke tukde PVB parat se chipke rehte",
                   "src": "Pilkington; Wikipedia (laminated glass)", "myth_d": m3, "fact_d": f3}],
        "note": "Note: toughened glass ko baad mein kaata ya drill nahi kar sakte, size pehle final karo (cutting tempering se pehle). ECBC-2007 table (GRIHA manual): composite / hot-dry / warm-humid climate mein SHGC max 0.25 jab WWR 40% se kam, 0.2 jab 40-60%. Car ka windscreen laminated hota hai.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Parking ke 3 myths",
        "comment": "Tumhare ghar/office mein bade glass wali khidki se garmi aati hai? Haan / Nahi likho 👇 (glass wale dost ko bhejo)",
        "sources": ["Pilkington Toughened Glass (pilkington.com): up to 5 times stronger than ordinary glass of the same thickness; breaks into small, blunt-edged fragments; conforms to EN 12150-1, CE marked to EN 12150-2",
                    "Wikipedia, Tempered glass: about four times stronger than annealed glass; shatters into small granular chunks; any cutting or grinding must be done before tempering",
                    "TERI, Understanding thermal performance of glazed facades (teriin.org): solar heat gain through windows tends to be the single most significant factor in the cooling load; SHGC matters more than U-value; WWR 25-40% optimum in most cases",
                    "GRIHA Manual Vol III (TERI), Section 13.1.2-13.1.3 citing ECBC-2007 Tables 4.3/4.6: WWR max 60% of gross wall area; max SHGC 0.25 (WWR < 40%) and 0.2 (40-60%) in composite, hot-dry and warm-humid climates",
                    "Wikipedia, Laminated glass: PVB/EVA interlayer keeps the glass from breaking into large sharp pieces; spider-web crack pattern; used in car windshields, storefronts, curtain walls"],
        "yt_title": "Glass Building Kamzor Hoti Hai? Glass ke 3 Myths | Myth vs Fact Ep 31 #shorts",
        "tags": ["glass", "toughened glass", "laminated glass", "glass facade", "ECBC", "window wall ratio", "SHGC", "safety glass",
                 "myth vs fact", "architecture", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf31.json", "w"), indent=1, ensure_ascii=False)
print("ok")
