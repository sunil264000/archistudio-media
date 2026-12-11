"""Builds tools/mf/specs/mf29.json (Bijli girna ke 3 myths). Facts: pipeline/research/mf29.md
(NWS Lightning Myths + Lightning and Cars + Lightning Protection Systems; NOAA story + JetStream; Lightning Protection Institute; ABB/Furse IEC 62305-3 guides; MoES Lok Sabha Q3235 NCRB)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; YEL = [255, 236, 120]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def bolt(x, y, h=110, c=YEL, w=6):
    s = h / 4
    return L([[x, y], [x - 22, y + s], [x + 10, y + 2 * s], [x - 14, y + 3 * s], [x + 6, y + h]], c, w)
GROUND = 455
def ground(): return [L([[60, GROUND], [840, GROUND]], DIM, 3)]
def tower(x0, x1, top):
    out = [R([x0, top, x1, GROUND], LINE, 4, PAPER)]
    for y in range(top + 40, GROUND - 10, 45): out.append(L([[x0 + 15, y], [x1 - 15, y]], DIM, 2))
    return out
# 1 do baar nahi girti -> tall building struck repeatedly
m1 = ground() + tower(390, 510, 250) + [L([[450, 250], [450, 210]], LINE, 4), bolt(452, 100, 108),
      T(200, 230, "1 baar", 40, GOLD), T(200, 280, "giri...", 40, GOLD),
      T(720, 230, "dobara", 40, RED), T(720, 280, "nahi?", 40, RED)]
f1 = ground() + tower(390, 510, 250) + [L([[450, 250], [450, 210]], LINE, 4), bolt(452, 100, 108), bolt(372, 110, 100, ORANGE, 5), bolt(540, 110, 100, ORANGE, 5),
      T(450, 40, "Oonchi building = baar-baar", 40, GREEN),
      T(190, 250, "Empire", 36, WHITE), T(190, 295, "State", 36, WHITE), T(700, 250, "20+ baar", 40, GOLD), T(700, 300, "har saal", 40, GOLD)]
# 2 rubber chappal / tyre -> metal shell of car
person = [C(450, 205, 30, WHITE, 4), L([[450, 235], [450, 345]], WHITE, 4), L([[450, 265], [400, 315]], WHITE, 4), L([[450, 265], [500, 315]], WHITE, 4),
          L([[450, 345], [415, 425]], WHITE, 4), L([[450, 345], [485, 425]], WHITE, 4),
          R([390, 425, 440, 445], ORANGE, 4, PAPER), R([460, 425, 510, 445], ORANGE, 4, PAPER)]
m2 = ground() + person + [bolt(300, 130, 110), T(680, 400, "rubber chappal", 36, ORANGE), A([620, 420], [525, 435], ORANGE, 4),
      T(450, 40, "Rubber pehna hai", 44, DIM), T(720, 200, "safe?", 44, RED)]
carb = [L([[170, 400], [170, 330], [270, 320], [340, 240], [560, 240], [640, 320], [730, 330], [730, 400], [170, 400]], WHITE, 5),
        L([[360, 255], [440, 255], [440, 320], [300, 320], [360, 255]], DIM, 3), L([[470, 255], [545, 255], [610, 320], [470, 320], [470, 255]], DIM, 3)]
tyres = [C(290, 412, 40, ORANGE, 5), C(610, 412, 40, ORANGE, 5)]
path = [L([[450, 135], [450, 232]], YEL, 5), A([440, 238], [205, 325], GREEN, 5), A([460, 238], [695, 325], GREEN, 5),
        A([175, 345], [175, 448], GREEN, 5), A([725, 345], [725, 448], GREEN, 5)]
f2 = ground() + carb + tyres + path + [T(450, 40, "Metal body bachati hai", 42, GREEN),
      T(210, 175, "current body", 32, GOLD), T(210, 212, "ke upar se", 32, GOLD), T(450, 500, "rubber tyre = 0 protection", 34, ORANGE)]
# 3 lightning rod attracts -> intercept + down conductor + earth
house = [R([300, 250, 600, GROUND], LINE, 4, PAPER), R([350, 300, 410, 360], DIM, 3, None), R([490, 300, 550, 360], DIM, 3, None), R([425, 380, 475, GROUND], DIM, 3, None)]
rod = [L([[560, 250], [560, 160]], GOLD, 6)]
m3 = ground() + house + rod + [bolt(420, 110, 100), bolt(562, 100, 58), bolt(700, 110, 100), A([430, 215], [540, 190], RED, 4), A([690, 215], [585, 190], RED, 4),
      T(170, 200, "rod bijli", 40, RED), T(170, 245, "kheenchega?", 40, RED)]
G3 = 380
house3 = [R([300, 190, 600, G3], LINE, 4, PAPER), R([350, 230, 410, 280], DIM, 3, None), R([490, 230, 550, 280], DIM, 3, None), R([425, 310, 475, G3], DIM, 3, None)]
f3 = [L([[60, G3], [840, G3]], DIM, 3)] + house3 + [L([[560, 190], [560, 125]], GOLD, 6), bolt(562, 100, 25),
      L([[560, 190], [640, 190], [640, G3]], GREEN, 6), L([[640, G3], [640, 430]], GREEN, 6), R([610, 430, 670, 455], GREEN, 4, PAPER),
      T(450, 40, "Bijli ko safe raasta", 44, GREEN),
      T(760, 130, "air terminal", 32, GOLD), A([680, 135], [575, 135], GOLD, 3), T(770, 280, "down", 32, GOLD), T(770, 318, "conductor", 32, GOLD),
      T(790, 440, "earthing", 32, GOLD), A([705, 443], [675, 443], GOLD, 3)]
spec = {"ep": 29, "id": "mf29", "title": "Bijli girne ke 3 myths", "hue": [20, 26, 56], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Do baar nahi?", "myth": "Bijli ek jagah do baar nahi girti",
                   "fact": "Oonchi building pe baar-baar girti hai. Empire State Building pe har saal 20+ baar",
                   "src": "NOAA; US National Weather Service", "myth_d": m1, "fact_d": f1},
                  {"short": "Rubber chappal?", "myth": "Rubber chappal ya car ke tyre bijli se bachate hain",
                   "fact": "Rubber se zero protection. Band car ki metal body current ko bahar se zameen tak le jaati hai",
                   "src": "US National Weather Service; NOAA JetStream", "myth_d": m2, "fact_d": f2},
                  {"short": "Rod kheenchta?", "myth": "Lightning rod bijli ko kheenchta hai",
                   "fact": "Rod bijli ko intercept karke down conductor se earthing tak safe le jaata hai",
                   "src": "NWS; IS/IEC 62305-3", "myth_d": m3, "fact_d": f3}],
        "note": "Note: IS/IEC 62305-3 mein down conductors ki doori class ke hisaab se 10-20 m. Garaj sunte hi andar jao, aakhri garaj ke 30 min baad tak ruko (NOAA/CDC). India mein 2021 mein 2,880 log bijli se mare (NCRB).",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Lakdi ke 3 myths",
        "comment": "Tumhari building ki chhat pe lightning rod laga hai? Haan / Nahi / Pata nahi likho 👇 (ghar walon ko bhejo)",
        "sources": ["US National Weather Service, Lightning Myths: lightning often strikes the same place repeatedly; Empire State Building hit an average of 23 times a year; rubber-soled shoes and rubber tires provide NO protection",
                    "NOAA, 5 striking facts versus myths about lightning: Empire State Building struck about 25 times per year",
                    "US National Weather Service, Lightning and Cars: the outer metal shell of hard-topped metal vehicles provides protection (windows closed); convertibles and open-cab vehicles do not",
                    "NOAA JetStream, Lightning safety: rubber tires are not insulators; when thunder roars, go indoors and stay until 30 minutes after the last thunder",
                    "US National Weather Service, Lightning Protection Systems: rods do not prevent or attract strikes, they intercept and conduct current to the grounding network",
                    "Lightning Protection Institute, Knowing fact from fiction: lightning rods do not attract lightning",
                    "IS/IEC 62305-3:2010 (via ABB and Furse IEC 62305 guides, Table 4): typical down conductor spacing 10 m (Class I/II), 15 m (III), 20 m (IV)",
                    "Ministry of Earth Sciences, Lok Sabha Unstarred Q 3235 (9 Aug 2023), NCRB data: 2,880 lightning deaths in 2021"],
        "yt_title": "Bijli Ek Jagah Do Baar Nahi Girti? Lightning ke 3 Myths | Myth vs Fact Ep 29 #shorts",
        "tags": ["lightning", "lightning protection", "lightning rod", "earthing", "IEC 62305", "monsoon safety", "building services",
                 "myth vs fact", "architecture", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf29.json", "w"), indent=1, ensure_ascii=False)
print("ok")
