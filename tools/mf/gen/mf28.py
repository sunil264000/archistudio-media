"""Builds tools/mf/specs/mf28.json (Lift ke 3 myths). Facts: pipeline/research/mf28.md
(KONE myths pages; Otis high-rise safety systems; Peters Research cabin ventilation (EN 81-1 1% + 1%); NBC 2016 Part 4 Cl 4.2.2/4.2.14/2.27; Cambridge FD)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]

def shaft(): return [L([[300, 125], [300, 460]], LINE, 4), L([[600, 125], [600, 460]], LINE, 4)]
def car(y, c): return [R([350, y, 550, y + 150], c, 5, PAPER), L([[450, y], [450, y + 150]], DIM, 2)]
# 1 one rope -> many ropes + rail safeties
m1 = shaft() + car(250, WHITE) + [L([[450, 135], [450, 175]], WHITE, 4), L([[450, 205], [450, 250]], WHITE, 4),
      L([[430, 178], [470, 202]], RED, 5), L([[430, 202], [470, 178]], RED, 5), A([450, 420], [450, 465], RED, 6),
      T(450, 40, "Ek rassi tooti...", 44, DIM), T(450, 495, "seedha neeche?", 40, RED)]
f1 = shaft() + car(250, WHITE) + [L([[x, 135], [x, 250]], GREEN, 4) for x in (400, 425, 450, 475, 500)] + [
      R([315, 300, 350, 350], GOLD, 5, PAPER), R([550, 300, 585, 350], GOLD, 5, PAPER),
      T(450, 40, "Kai ropes, har ek akeli kaafi", 42, GREEN), T(160, 315, "rail", 36, GOLD), T(160, 360, "brake", 36, GOLD),
      T(745, 315, "governor", 34, GOLD), T(745, 360, "rok deta", 34, GOLD)]
# 2 stuck lift = oxygen khatam -> ventilated cabin
m2 = [R([250, 140, 650, 440], WHITE, 6, PAPER), C(370, 250, 28, WHITE, 4), L([[370, 278], [370, 360]], WHITE, 4),
      C(530, 250, 28, WHITE, 4), L([[530, 278], [530, 360]], WHITE, 4),
      T(450, 40, "Lift atak gayi", 44, DIM), T(450, 190, "O2 ?", 40, RED), T(450, 495, "saans khatam?", 40, RED)]
vent = []
for x in range(215, 680, 45):
    vent += [R([x, 150, x + 25, 165], GREEN, 3, None), R([x, 415, x + 25, 430], GREEN, 3, None)]
f2 = [R([190, 140, 710, 440], WHITE, 6, PAPER)] + vent + [A([110, 400], [180, 400], BLUE, 5), A([720, 180], [790, 180], BLUE, 5),
      T(450, 40, "Cabin airtight nahi hota", 44, GREEN), T(450, 220, "upar 1% + neeche 1%", 36, GOLD), T(450, 265, "ventilation", 36, GOLD),
      T(450, 335, "(EN 81, floor area ka)", 30, WHITE), T(450, 495, "shaant raho, alarm dabao", 38, WHITE)]
# 3 aag mein lift jaldi -> lift exit nahi, seedhi lo
def bldg(): return [R([140, 90, 470, 450], LINE, 4, PAPER), L([[140, 210], [470, 210]], DIM, 2), L([[140, 330], [470, 330]], DIM, 2),
                    R([180, 100, 260, 440], WHITE, 4, None)]
m3 = bldg() + [R([195, 230, 245, 300], WHITE, 4, PAPER), A([220, 310], [220, 430], ORANGE, 6), T(330, 160, "AAG", 40, RED),
      T(680, 200, "jaldi lift", 40, DIM), T(680, 250, "se neeche!", 40, DIM)]
stair = [L([[330, 440], [330, 400], [370, 400], [370, 360], [410, 360], [410, 320], [450, 320]], GREEN, 5)]
f3 = bldg() + stair + [R([195, 230, 245, 300], RED, 4, PAPER), L([[180, 100], [260, 440]], RED, 6), L([[260, 100], [180, 440]], RED, 6),
      T(690, 120, "Lift = exit nahi", 40, GREEN), T(690, 170, "(NBC Part 4)", 32, WHITE), T(690, 260, "dhuan/garmi", 36, ORANGE),
      T(690, 305, "se beech mein", 36, ORANGE), T(690, 350, "atak sakti", 36, ORANGE), T(690, 440, "SEEDHI lo", 42, GOLD)]
spec = {"ep": 28, "id": "mf28", "title": "Lift ke 3 myths", "hue": [22, 30, 54], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Rassi tooti?", "myth": "Lift ek rassi pe latki hai, wo tooti to lift seedhi neeche",
                   "fact": "Lift mein kai steel ropes hote hain, har ek akeli bhari car utha sakti hai. Speed badhi to governor rail brake laga deta hai",
                   "src": "KONE elevator myths; Otis safety systems", "myth_d": m1, "fact_d": f1},
                  {"short": "Oxygen khatam?", "myth": "Lift atak gayi to andar oxygen khatam ho jaayegi",
                   "fact": "Cabin airtight nahi hota, code ventilation openings maangta hai. Shaant raho, alarm dabao, darwaza zabardasti mat kholo",
                   "src": "KONE; Peters Research (EN 81-1 vent 1%)", "myth_d": m2, "fact_d": f2},
                  {"short": "Aag mein lift?", "myth": "Aag lagi to jaldi se lift se neeche utro",
                   "fact": "Lift exit nahi maani jaati. Dhuan aur garmi se lift shaft mein atak sakti hai. Fire mein hamesha seedhi",
                   "src": "NBC 2016 Part 4 Cl 4.2.2; Cambridge Fire Dept", "myth_d": m3, "fact_d": f3}],
        "note": "Note: fireman's lift sirf fire brigade ke liye hoti hai (NBC Part 4 Cl 2.27). Lift ki yearly inspection / AMC ka record society se poochho.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Bijli girne ke 3 myths",
        "comment": "Tumhari building ki lift mein 'In case of fire use stairs' likha hai? Haan ya na likho 👇 (lift se darne wale dost ko bhejo)",
        "sources": ["KONE, Top 6 elevator myths debunked: multiple steel cables, each cable alone can support a fully loaded car; overspeed governor activates safety devices; cars are well ventilated; never use the hatch or pry doors, use the alarm",
                    "KONE, Goodbye to elevator fear: several cables, never just one, each can support the full weight of the car; oxygen will never run out simply because the car is not airtight",
                    "Otis, High-rise safety systems: governor detects overspeed, engages the machine brake then the car safeties, which grip the hoistway rails",
                    "Peters Research, Cabin Ventilation, Code Requirements and Experimental Results: EN 81-1 perforations in upper and lower cabin each 1% of cabin floor area; ASME A17.1 3.5%",
                    "National Building Code of India 2016 Part 4 Fire and Life Safety: Cl 4.2.2 lifts and escalators are not exits; Cl 4.2.14 not counted for egress; Cl 2.27 fireman's lift for fire services",
                    "Cambridge (MA) Fire Department, Do not use an elevator during a fire: smoke and heat can stall the elevator in the shaft"],
        "yt_title": "Lift Ki Rassi Tooti To? Lift ke 3 Myths | Myth vs Fact Ep 28 #shorts",
        "tags": ["lift", "elevator", "elevator safety", "fire safety", "nbc 2016", "governor", "ventilation", "building services",
                 "myth vs fact", "architecture", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf28.json", "w"), indent=1, ensure_ascii=False)
print("ok")
