"""Builds tools/mf/specs/mf32.json (Parking ke 3 myths). Facts: pipeline/research/mf32.md
(NBC 2016 Part 3 Cl 10.3 bay sizes; ECS incl. circulation 23 / 28 / 32 sq m (NBC 2016 Part 3, MPD-2021, DUAC parking study);
MBBL 2016 Table 3.1 residential plotted housing parking standard)."""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ROAD = [38, 44, 58]; CARC = [96, 150, 210]; CARR = [200, 96, 96]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def car(x, y, w, h, col=CARC):
    """top view of a car inside the box x, y, w, h (long side = the bigger of w / h)"""
    out = [R([x, y, x + w, y + h], LINE, 3, col)]
    if h >= w: out += [R([x + w * 0.16, y + h * 0.22, x + w * 0.84, y + h * 0.36], LINE, 2, PAPER), R([x + w * 0.16, y + h * 0.66, x + w * 0.84, y + h * 0.78], LINE, 2, PAPER)]
    else: out += [R([x + w * 0.22, y + h * 0.16, x + w * 0.36, y + h * 0.84], LINE, 2, PAPER), R([x + w * 0.66, y + h * 0.16, x + w * 0.78, y + h * 0.84], LINE, 2, PAPER)]
    return out
# 1 bay size: "2.5 x 5 dabba kaafi" -> NBC: common bay 2.75 x 5, individual 3 x 6, two-wheeler 1.25 sq m   (60 px = 1 m)
m1 = [R([375, 150, 525, 450], RED, 4, ROAD)] + car(387, 165, 126, 270) + [
      A([330, 300], [372, 300], RED, 4), A([570, 300], [528, 300], RED, 4),
      T(450, 50, "Car ke barabar dabba", 42, DIM), T(450, 500, "darwaza khulega?", 42, RED)]
f1 = [R([120, 170, 285, 470], GOLD, 4, ROAD)] + car(142, 195, 120, 250) + [R([380, 110, 560, 470], LINE, 4, ROAD)] + car(410, 150, 120, 270) + \
     [R([680, 350, 718, 470], LINE, 3, ROAD), R([690, 365, 708, 455], LINE, 2, CARC),
      T(202, 486, "2.75 x 5 m", 38, GOLD), T(202, 542, "common", 34, WHITE),
      T(470, 486, "3 x 6 m", 38, WHITE), T(470, 542, "garage", 34, DIM),
      T(725, 486, "1.25 sq m", 36, WHITE), T(725, 542, "scooter", 34, DIM),
      T(450, 30, "NBC: bay ka size tay hai", 42, GREEN)]
# 2 count: area / bay area -> ECS includes aisle + turning: 23 open / 28 stilt / 32 basement
LX0, LY0, LX1, LY1 = 170, 130, 730, 450
m2 = [R([LX0, LY0, LX1, LY1], LINE, 4, ROAD)]
for r in range(3):
    for c in range(7):
        m2 += car(LX0 + 10 + c * 79, LY0 + 8 + r * 105, 66, 92, CARR)
m2 += [T(450, 40, "300 sq m / 13.75 = 21 car?", 42, DIM), T(450, 510, "nikalengi kaise?", 44, RED)]
f2 = [R([LX0, LY0, LX1, LY1], LINE, 4, ROAD)]
for c in range(7): f2 += car(LX0 + 10 + c * 79, LY0 + 8, 66, 100)
for c in range(6): f2 += car(LX0 + 10 + c * 79, LY1 - 108, 66, 100)
f2 += [A([LX1 - 20, 318], [LX0 + 60, 318], GOLD, 5), T(450, 256, "aisle + turning", 36, GOLD),
       T(450, 30, "Bay + raasta: 21 nahi, ~13 car", 42, GREEN),
       T(450, 476, "23 | 28 | 32 sq m per car", 40, GOLD), T(450, 540, "open | stilt | basement", 34, WHITE)]
# 3 street parking is not your parking -> off-street, inside the plot; MBBL 2016 Table 3.1
m3 = [R([250, 135, 650, 345], LINE, 4, PAPER), R([330, 170, 570, 315], LINE, 3, [70, 80, 100]), T(450, 222, "ghar", 36, DIM),
      R([90, 365, 810, 475], DIM, 3, ROAD), L([[110, 420], [200, 420]], DIM, 3), L([[700, 420], [790, 420]], DIM, 3)] + \
     car(270, 377, 150, 62, CARR) + car(470, 377, 150, 62, CARR) + \
     [T(450, 30, "Parking? Sadak hai na", 44, DIM), T(450, 520, "sadak aadhi, jaam poora", 42, RED)]
f3 = [R([210, 110, 690, 400], GOLD, 4, PAPER), R([360, 130, 660, 290], LINE, 3, [70, 80, 100]), T(510, 190, "ghar", 36, DIM)] + \
     car(235, 150, 62, 130) + car(235, 300, 150, 62) + \
     [R([90, 418, 810, 470], DIM, 3, ROAD), A([560, 446], [560, 372], GREEN, 5), T(630, 318, "gate", 34, GREEN),
      T(450, 30, "Parking plot ke ANDAR", 42, GREEN),
      T(450, 492, "250-300 sq m plot: 2 car", 38, GOLD), T(450, 548, "bada plot: har 100 sq m pe 1", 34, WHITE)]
spec = {"ep": 32, "id": "mf32", "title": "Parking ke 3 myths", "hue": [16, 28, 46], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Car jitna dabba?", "myth": "Car jitna dabba chhod do, parking ho gayi",
                   "fact": "NBC: common parking bay 2.75 x 5 m, alag garage 3 x 6 m. Scooter ko 1.25 sq m",
                   "src": "NBC 2016 Pt 3 Cl 10.3", "myth_d": m1, "fact_d": f1},
                  {"short": "Area / bay?", "myth": "Khuli jagah ko bay se divide karo, utni cars",
                   "fact": "Aisle aur turning bhi chahiye: ek car pe 23 sq m khule mein, 28 stilt, 32 basement mein",
                   "src": "NBC 2016 Pt 3; MPD-2021 (DUAC)", "myth_d": m2, "fact_d": f2},
                  {"short": "Sadak pe?", "myth": "Ghar ke saamne ki sadak hi meri parking hai",
                   "fact": "Parking plot ke andar deni hoti hai. Model bye-laws: 250-300 sq m plot pe 2, bade plot pe har 100 sq m pe 1",
                   "src": "MBBL 2016 Table 3.1; NBC 2016 Pt 3 Cl 10", "myth_d": m3, "fact_d": f3}],
        "note": "Note: ye NBC 2016 aur Model Building Bye-Laws 2016 ke model norms hain. Asli ginti tumhare shehar ke bye-laws se aati hai (kuch purane bye-laws mein 18 / 23 / 28 sq m per car likha hai). 100 sq m = built-up area. ECS = Equivalent Car Space.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Cement ke 3 myths",
        "comment": "Tumhari gali mein gaadiyan sadak pe khadi hoti hain? Haan / Nahi likho 👇 (naya ghar banwa rahe dost ko bhejo)",
        "sources": ["NBC 2016 Part 3 Cl 10.3 (off-street parking spaces): car 3 m x 6 m when individual parking space is required and 2.75 m x 5 m when common parking space is required; scooter / two wheeler not less than 1.25 sq m, bicycle 1.00 sq m",
                    "NBC 2016 Part 3 (off-street parking) and Master Plan for Delhi 2021, as tabulated in the DUAC parking study: area per Equivalent Car Space inclusive of circulation = 23 sq m open, 28 sq m ground floor covered, 32 sq m basement",
                    "Model Building Bye-Laws 2016 (TCPO, MoHUA) Table 3.1 Parking standards: residential plotted housing = 2 ECS in plots of 250-300 sq m and 1 ECS for every 100 sq m built-up area in plots exceeding 300 sq m",
                    "Older development code text (MoHUA Chapter 3 / NAREDCO copy): 18 / 23 / 28 sq m per ECS for open / ground floor covered / basement, so always read the local bye-laws"],
        "yt_title": "Ghar Ke Saamne Sadak = Meri Parking? Parking ke 3 Myths | Myth vs Fact Ep 32 #shorts",
        "tags": ["parking", "car parking size", "parking norms", "ECS", "equivalent car space", "NBC 2016", "building bye laws", "basement parking",
                 "stilt parking", "myth vs fact", "architecture", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf32.json", "w"), indent=1, ensure_ascii=False)
print("ok")
