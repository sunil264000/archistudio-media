"""Builds tools/mf/specs/mf26.json (Mitti / soil ke 3 myths). Facts: pipeline/research/mf26.md
(IS 1904:1986 Cl 5.2/7.5/18.1; IS 1892:1979 Cl 0.2.1/1.1/2.3.2; IS 2911 Pt 3:1980 Cl 5.1.1/5.1.2/5.1.4; CBRI 1961)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; BROWN = [176, 120, 72]; DARK = [110, 96, 86]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def HATCH(b, c, w): return ["hatch", b, c]
def house(x, y, c):   # small house elevation, base at y
    return [R([x - 70, y - 90, x + 70, y], c, 5, PAPER), L([[x - 85, y - 90], [x, y - 150], [x + 85, y - 90]], c, 5)]
def footing(x, y, w, c):  # column stub + footing, top of footing at y
    return [R([x - 12, y - 70, x + 12, y], c, 5, PAPER), R([x - w // 2, y, x + w // 2, y + 25], c, 5, PAPER)]

# 1 same foundation everywhere -> depends on soil
m1 = [L([[60, 250], [420, 250]], LINE, 4), L([[480, 250], [840, 250]], LINE, 4),
      HATCH([60, 250, 420, 440], DIM, 2), HATCH([480, 250, 840, 440], BROWN, 2)] + house(240, 250, WHITE) + house(660, 250, WHITE) + \
     footing(240, 320, 120, WHITE) + footing(660, 320, 120, WHITE) + [
      T(240, 425, "sakht mitti", 34, DIM), T(660, 425, "naram mitti", 34, BROWN),
      T(450, 40, "Dono jagah same neev?", 44, DIM), A([660, 350], [660, 395], RED, 6), T(780, 360, "dhansega", 34, RED)]
f1 = [L([[60, 250], [420, 250]], LINE, 4), L([[480, 250], [840, 250]], LINE, 4),
      HATCH([60, 250, 420, 440], DIM, 2), HATCH([480, 250, 840, 440], BROWN, 2)] + house(240, 250, WHITE) + house(660, 250, WHITE) + \
     footing(240, 320, 110, GREEN) + footing(660, 320, 270, GREEN) + [
      T(660, 390, "chaudi neev", 34, GOLD),
      T(240, 390, "sakht mitti", 34, DIM),
      T(450, 40, "Mitti ki taakat = neev ka size", 42, GREEN)]
# 2 black cotton soil: seasonal swell/shrink -> under-reamed pile below seasonal zone
G2 = 260
m2 = [L([[80, G2], [820, G2]], LINE, 4), HATCH([80, G2, 820, 460], DARK, 2)] + house(450, G2, WHITE) + [
      L([[300, G2], [330, G2 + 50], [310, G2 + 100]], RED, 5), L([[560, G2], [585, G2 + 55], [570, G2 + 105]], RED, 5),
      A([170, 400], [170, G2 + 15], ORANGE, 5), A([730, G2 + 15], [730, 400], ORANGE, 5),
      T(170, 425, "phoolti", 34, ORANGE), T(730, 425, "sikudti", 34, ORANGE),
      T(450, 30, "Black cotton soil pe ghar?", 44, DIM), T(450, 470, "daraar", 40, RED)]
def urpile(x, c):
    return [R([x - 14, G2, x + 14, 440], c, 5, PAPER), ["circle", [x, 360, 28], c, 5], ["circle", [x, 415, 28], c, 5]]
f2 = [L([[80, G2], [820, G2]], LINE, 4), HATCH([80, G2, 820, 320], DARK, 2), L([[80, 320], [820, 320]], GOLD, 3)] + house(450, G2, WHITE) + \
     [R([360, G2 - 14, 540, G2], GREEN, 4, PAPER)] + urpile(380, GREEN) + urpile(520, GREEN) + [
      T(210, 270, "mausami zone", 34, GOLD), T(660, 365, "bulb", 34, GREEN), T(720, 410, "kam se kam 3.5 m", 34, WHITE),
      T(450, 30, "Neev mausami zone ke neeche", 42, GREEN)]
# 3 soil test useless -> borehole shows layers + water
def layers(show):
    out = [R([120, 210, 780, 255], BROWN, 3, None), R([120, 255, 780, 335], DARK, 3, None), R([120, 335, 780, 425], DIM, 3, None)]
    if show:
        out += [HATCH([120, 210, 780, 255], BROWN, 2), HATCH([120, 255, 780, 335], DARK, 2), HATCH([120, 335, 780, 425], DIM, 2)]
    return out
m3 = [L([[80, 270], [820, 270]], LINE, 4), R([120, 270, 780, 440], DIM, 3, PAPER)] + house(450, 270, WHITE) + [
      T(450, 350, "?", 90, RED), T(450, 25, "Soil test = faltu kharcha?", 44, DIM), T(450, 470, "andar kya hai, pata nahi", 36, RED)]
f3 = [L([[80, 210], [820, 210]], LINE, 4)] + layers(True) + [R([430, 210, 470, 425], WHITE, 4, PAPER),
      L([[120, 300], [780, 300]], BLUE, 4), T(640, 280, "ground water", 34, BLUE),
      T(255, 222, "upar mitti", 34, WHITE), T(255, 315, "clay", 34, WHITE), T(255, 385, "sakht parat", 34, WHITE),
      T(620, 385, "borehole", 34, WHITE), T(450, 140, "Design se pehle test", 38, WHITE),
      T(450, 40, "Parat + paani + taakat", 44, GREEN)]
spec = {"ep": 26, "id": "mf26", "title": "Mitti (soil) ke 3 myths", "hue": [40, 28, 18], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Same neev?", "myth": "Har mitti pe same neev chalti hai, jo padosi ne banayi wahi",
                   "fact": "Neev ka type aur size mitti ki bearing capacity se tay hota hai, jo soil test data se nikalti hai. Naram mitti = chaudi ya alag neev",
                   "src": "IS 1904 Cl 3.2, 18.1; IS 1892 Cl 0.2.1", "myth_d": m1, "fact_d": f1},
                  {"short": "Black cotton?", "myth": "Black cotton soil pe ghar ban hi nahi sakta",
                   "fact": "Ban sakta hai. Ye mitti mausam ke saath phoolti aur sikudti hai, isliye neev us zone ke neeche jaati hai, jaise under-reamed piles (bulb wale, kam se kam 3.5 m)",
                   "src": "IS 1904 Cl 7.5; IS 2911 (Pt 3) Cl 5.1.1, 5.1.4", "myth_d": m2, "fact_d": f2},
                  {"short": "Test faltu?", "myth": "Soil test faltu kharcha hai, mitti dekh ke pata chal jaata hai",
                   "fact": "Soil investigation zameen ki parat, unki taakat aur ground water level batata hai. Design se pehle zaroori, borehole neev ki chaudai ke 1.5 guna neeche tak",
                   "src": "IS 1892 Cl 1.1, 2.3.2; IS 1904 Cl 5.2", "myth_d": m3, "fact_d": f3}],
        "note": "Note: pile ki length aur bulb ka size structural engineer soil report se tay karta hai; 3.5 m gehri black cotton parat ke liye minimum hai.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Pul aur bridge ke 3 myths",
        "comment": "Tumhare plot ki mitti kaisi hai? Kaali / Laal / Ret / Pata nahi likho 👇 (Plot lene wale dost ko bhejo)",
        "sources": ["IS 1904:1986 Design and construction of foundations in soils, general requirements: Cl 5.2 site investigation as per IS 1892; Cl 7.2 foundations at least 50 cm below natural ground level; Cl 7.5 expansive soils swell and shrink with seasonal moisture, place the bearing below the zone of seasonal variation; Cl 3.2.1(a)(6) under-reamed piles per IS 2911 (Part 3); Cl 18.1 safe bearing capacity per IS 6403 from soil test data",
                    "IS 1892:1979 Code of practice for subsurface investigation for foundations: Cl 0.2.1 investigation gives bearing capacity and other properties for economical foundation design; Cl 1.1 sequence and extent of strata, engineering properties, location of ground water; Cl 2.3.2 depth of exploration normally 1.5 times footing width below foundation level, at least beyond seasonal variation",
                    "IS 2911 (Part 3):1980 Under-reamed pile foundations: Foreword (bulb anchors against swelling uplift in expansive soils such as black cotton soil); Cl 5.1.1 minimum length 3.5 m in deep expansive deposits; Cl 5.1.2 bulb normally 2.5 times stem diameter; Cl 5.1.4 top bulb at least 1.75 m below ground in expansive soils",
                    "Mohan D. and Jain G.S., Central Building Research Institute Roorkee (1961), Bearing capacity of bored piles in expansive clays, ISSMGE 5th ICSMFE: under-reamed piles for buildings over deep black cotton soil"],
        "yt_title": "Black Cotton Soil Pe Ghar Nahi Banta? Mitti ke 3 Myths | Myth vs Fact Ep 26 #shorts",
        "tags": ["black cotton soil", "soil test", "foundation", "under reamed pile", "is 1904", "is 2911", "bearing capacity", "house construction",
                 "myth vs fact", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf26.json", "w"), indent=1, ensure_ascii=False)
print("ok")
