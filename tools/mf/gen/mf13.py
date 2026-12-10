"""Builds tools/mf/specs/mf13.json (Bhookamp ke 3 myths). Facts: pipeline/research/mf13.md
(PIB/MoES ~59% land prone, zones; NICEE EQ Tip 21 Ahmedabad 2001 open ground storey + IS 1893 2.5x; IMD + CDC Drop Cover Hold On)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def H(b, c): return ["hatch", b, c]
def house(cx, gy, w, h, c):
    x0, x1 = cx - w // 2, cx + w // 2
    return [R([x0, gy - h, x1, gy], c, 5, PAPER), L([[x0 - 20, gy - h], [cx, gy - h - 90], [x1 + 20, gy - h]], c, 5), R([cx - 28, gy - 90, cx + 28, gy], c, 4)]
# 1 zones
m1 = house(330, 450, 200, 150, LINE) + [L([[120, 450], [800, 450]], DIM, 3), R([560, 230, 780, 330], GREEN, 4), T(670, 258, "SAFE ZONE", 34, GREEN),
      T(450, 60, "hamare sheher mein bhookamp nahi aata", 36, WHITE), T(670, 380, "design ki", 28, RED), T(670, 414, "zaroorat nahi?", 28, RED)]
bars = [("V", 11, RED), ("IV", 18, ORANGE), ("III", 30, GOLD), ("II", 41, BLUE)]
f1 = [L([[150, 420], [790, 420]], DIM, 3)]
x = 190
for nm, pct, col in bars:
    h = pct * 5
    f1 += [R([x, 420 - h, x + 110, 420], col, 4, PAPER), T(x + 55, 420 - h - 40, f"{pct}%", 30, col), T(x + 55, 428, "Zone " + nm, 26, WHITE)]
    x += 150
f1 += [T(450, 60, "~59% zameen: Zone III, IV, V", 38, GOLD), T(450, 110, "Zone II: sabse kam, zero nahi", 30, WHITE)]
# 2 RCC never falls
def frame(cx, gy, fl, bw, fh, c, infill=True, soft=False):
    o = []
    for k in range(fl):
        y1 = gy - k * fh; y0 = y1 - fh
        o.append(L([[cx - bw, y0], [cx + bw, y0]], c, 6))
        for xx in (cx - bw, cx, cx + bw): o.append(L([[xx, y0], [xx, y1]], c, 5))
        if infill and not (soft and k == 0):
            o += [H([cx - bw + 6, y0 + 6, cx - 6, y1 - 4], DIM), H([cx + 6, y0 + 6, cx + bw - 6, y1 - 4], DIM)]
    return o
m2 = frame(330, 450, 4, 110, 75, LINE) + [L([[120, 450], [800, 450]], DIM, 3), T(450, 60, "RCC ghar bhookamp mein nahi girta", 36, WHITE),
      T(650, 260, "RCC = safe?", 34, RED)]
f2 = frame(300, 450, 4, 110, 72, LINE, soft=True) + [L([[120, 450], [800, 450]], DIM, 3),
      R([212, 418, 262, 446], BLUE, 3), R([338, 418, 388, 446], BLUE, 3),
      A([150, 360], [110, 360], RED, 5), A([450, 360], [490, 360], RED, 5),
      T(620, 255, "upar deewarein", 26, WHITE), T(620, 290, "= sakht block", 26, WHITE),
      L([[430, 415], [520, 395]], GOLD, 3), T(640, 385, "neeche sirf column", 26, GOLD), T(640, 420, "(stilt parking)", 26, GOLD),
      T(450, 60, "Bhuj 2001: 100+ RC buildings giri", 38, GOLD), T(450, 110, "Ahmedabad, 225 km door", 30, WHITE)]
# 3 run outside
def person(x, y, c):
    return [C(x, y - 95, 16, c, 4), L([[x, y - 78], [x, y - 35]], c, 5), L([[x, y - 35], [x - 18, y]], c, 5), L([[x, y - 35], [x + 18, y]], c, 5), L([[x - 22, y - 65], [x + 22, y - 65]], c, 5)]
m3 = [R([150, 180, 750, 450], LINE, 5), R([600, 300, 680, 450], LINE, 4)] + person(380, 440, LINE) + [A([420, 370], [580, 370], RED, 6),
      T(450, 60, "bhookamp aaye to bahar bhaago", 38, WHITE), T(450, 130, "seedhi / darwaza / bahar?", 30, RED)]
tx0, tx1, ty = 300, 600, 330
f3 = [L([[150, 450], [750, 450]], DIM, 3), R([tx0, ty, tx1, ty + 18], GREEN, 4, PAPER), L([[tx0 + 20, ty + 18], [tx0 + 20, 450]], GREEN, 5), L([[tx1 - 20, ty + 18], [tx1 - 20, 450]], GREEN, 5),
      C(400, 410, 16, WHITE, 4), L([[414, 418], [500, 432]], WHITE, 6), L([[500, 432], [520, 450]], WHITE, 5), L([[470, 428], [480, 450]], WHITE, 5),
      L([[392, 396], [420, 380], [440, 400]], GOLD, 4), L([[560, 400], [580, 360]], GOLD, 4),
      T(200, 210, "DROP", 40, GOLD), T(450, 210, "COVER", 40, GOLD), T(700, 210, "HOLD ON", 40, GOLD),
      T(450, 60, "andar raho: table ke neeche", 38, GOLD), T(450, 268, "jab tak hilna band na ho", 28, WHITE)]
spec = {"ep": 13, "id": "mf13", "title": "Bhookamp ke 3 myths", "hue": [40, 30, 50], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Mera sheher safe?", "myth": "Hamare sheher mein bhookamp nahi aata, design ki zaroorat nahi",
                   "fact": "India ki ~59% zameen bhookamp-prone hai (Zone III, IV, V). Zone II sabse kam active hai, par zero nahi",
                   "src": "Ministry of Earth Sciences (PIB) · IS 1893:2016", "myth_d": m1, "fact_d": f1},
                  {"short": "RCC kabhi nahi girta?", "myth": "RCC ka ghar hai, bhookamp mein nahi girega",
                   "fact": "2001 Bhuj bhookamp mein Ahmedabad (225 km door) ki 100+ RC buildings giri: neeche khuli stilt parking wali. Code aise floor ke liye 2.5x force maangta hai",
                   "src": "NICEE EQ Tip 21 (IIT Kanpur) · IS 1893", "myth_d": m2, "fact_d": f2},
                  {"short": "Bahar bhaago?", "myth": "Zameen hile to turant seedhi se bahar bhaago",
                   "fact": "Andar raho: DROP, majboot table ke neeche COVER, HOLD ON jab tak hilna band na ho. Zyada chot bhaagte waqt lagti hai",
                   "src": "IMD do's & don'ts · US CDC", "myth_d": m3, "fact_d": f3}],
        "note": "Note: ghar ka earthquake design structural engineer IS 1893 aur IS 13920 ke hisaab se karta hai; ye awareness hai, design nahi.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Plaster ke 3 myths",
        "comment": "Tumhari building mein neeche stilt parking hai? Aur bhookamp aaye to tum kya karte the? Batao 👇 (Family group mein bhejo)",
        "sources": ["PIB / Ministry of Earth Sciences (PRID 1740656): ~59% of India's land mass prone to earthquakes; Zone V ~11%, IV ~18%, III ~30%, rest Zone II (least active)",
                    "IS 1893 (Part 1):2016 seismic zones II-V in force (BIS withdrew the 2025 Zone VI revision, gazette 3 Mar 2026)",
                    "NICEE / BMTPC Earthquake Tip 21 (IIT Kanpur), ddma.delhi.gov.in: 100+ open ground storey RC buildings collapsed in Ahmedabad in 2001 Bhuj earthquake; IS 1893 soft storey 2.5x forces",
                    "IMD earthquake do's and don'ts (Drop, Cover, Hold On; stay inside); US CDC: do not run outside during shaking"],
        "yt_title": "Earthquake Myths India | Stilt Parking, Seismic Zone, Drop Cover Hold | Ep 13 #shorts",
        "tags": ["earthquake myths", "earthquake safety india", "seismic zones india", "is 1893", "soft storey", "stilt parking building", "drop cover hold on",
                 "bhuj earthquake 2001", "earthquake resistant house", "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf13.json", "w"), indent=1, ensure_ascii=False)
print("ok")
