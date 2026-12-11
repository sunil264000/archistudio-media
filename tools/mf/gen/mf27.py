"""Builds tools/mf/specs/mf27.json (Pul aur bridge ke 3 myths). Facts: pipeline/research/mf27.md
(IRC:SP:69-2011 Cl 3, 4.1, 4.2, 10; MoDOT EPG 751.13 alpha steel; Ingenia + Wikipedia Millennium Bridge; Britannica + france.fr Pont du Gard)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; STONE = [214, 190, 150]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def HATCH(b, c): return ["hatch", b, c]
def ARC(cx, cy, r, c, w, a0=180, a1=360): return ["arc", [cx - r, cy - r, cx + r, cy + r], a0, a1, c, w]

# 1 joint gap = galti -> movement room
def deck(x0, x1, y, c): return R([x0, y, x1, y + 34], c, 5, PAPER)
def pier(x, y, c): return R([x - 22, y + 34, x + 22, 430], c, 5, PAPER)
m1 = [L([[40, 430], [860, 430]], LINE, 4), deck(60, 438, 260, WHITE), deck(462, 840, 260, WHITE), pier(180, 260, WHITE), pier(720, 260, WHITE),
      R([438, 248, 462, 306], RED, 5), A([450, 175], [450, 238], RED, 6), T(450, 95, "ye gap?", 40, RED),
      T(450, 40, "Flyover pe lohe ki patti", 44, DIM), T(450, 490, "kharab kaam?", 40, RED)]
f1 = [L([[40, 430], [860, 430]], LINE, 4), deck(60, 438, 260, WHITE), deck(462, 840, 260, WHITE), pier(180, 260, WHITE), pier(720, 260, WHITE),
      R([438, 248, 462, 306], GREEN, 5), A([300, 230], [425, 230], ORANGE, 6), A([600, 230], [475, 230], ORANGE, 6),
      T(200, 175, "garmi", 38, ORANGE), T(700, 175, "garmi", 38, ORANGE),
      T(450, 40, "Joint = khisakne ki jagah", 44, GREEN),
      T(450, 105, "100 m steel, 40°C farq = ~5 cm", 36, WHITE)]
# 2 pul hila = girega -> designed movement + dampers (Millennium Bridge)
def footbridge(c):
    return [L([[60, 300], [840, 300]], c, 8), L([[60, 330], [840, 330]], c, 5), L([[60, 300], [60, 330]], c, 5), L([[840, 300], [840, 330]], c, 5),
            R([420, 330, 480, 440], c, 5, PAPER), L([[40, 440], [860, 440]], LINE, 4)]
m2 = footbridge(WHITE) + [A([300, 250], [200, 250], RED, 6), A([600, 250], [700, 250], RED, 6),
      T(450, 230, "hil raha!", 42, RED), T(450, 40, "Pul hila = girne wala?", 44, DIM), T(450, 490, "bhaago!", 40, RED)]
damp = []
for x in (180, 330, 570, 720):
    damp += [L([[x, 330], [x, 360]], GREEN, 4), R([x - 18, 360, x + 18, 405], GREEN, 4, PAPER)]
f2 = footbridge(WHITE) + damp + [T(450, 40, "Movement design limit mein", 42, GREEN),
      T(450, 215, "London Millennium Bridge, 2000", 34, WHITE), T(255, 480, "37 dampers", 38, GOLD), T(680, 480, "2002 se phir chalu", 34, GREEN)]
# 3 bina sariya/cement pul nahi -> arch compression (Pont du Gard)
def arches(c, label_c):
    out = [L([[60, 440], [840, 440]], LINE, 4), R([90, 250, 810, 440], c, 5, PAPER)]
    for cx in (240, 450, 660):
        out += [ARC(cx, 370, 80, c, 6), L([[cx - 80, 370], [cx - 80, 440]], c, 6), L([[cx + 80, 370], [cx + 80, 440]], c, 6)]
    for x in range(150, 800, 60):
        out += [L([[x, 250], [x, 280]], label_c, 3)]
    out += [L([[90, 280], [810, 280]], label_c, 3)]
    return out
m3 = [L([[60, 440], [840, 440]], LINE, 4), R([90, 250, 810, 300], WHITE, 5, PAPER), R([150, 300, 190, 440], WHITE, 5, PAPER), R([710, 300, 750, 440], WHITE, 5, PAPER),
      L([[300, 300], [450, 360], [600, 300]], RED, 5), T(450, 40, "Bina sariya, bina cement?", 44, DIM), T(450, 210, "toot jayega", 40, RED)]
f3 = arches(STONE, STONE) + [A([345, 285], [345, 420], ORANGE, 5), A([555, 285], [555, 420], ORANGE, 5),
      T(450, 40, "Arch = dabav (compression)", 44, GREEN), T(450, 175, "Pont du Gard, France", 36, WHITE),
      T(450, 495, "arches bina mortar, ~2000 saal", 36, GOLD)]
spec = {"ep": 27, "id": "mf27", "title": "Pul aur bridge ke 3 myths", "hue": [20, 34, 52], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Gap galti?", "myth": "Flyover pe jo gap / lohe ki patti hai, wo kharab construction hai",
                   "fact": "Wo expansion joint hai. Garmi-sardi se deck lamba-chhota hota hai, joint use khisakne ki jagah deta hai",
                   "src": "IRC:SP:69-2011 Cl 3, 4.1, 4.2; MoDOT EPG 751.13", "myth_d": m1, "fact_d": f1},
                  {"short": "Hila = girega?", "myth": "Pul thoda bhi hila matlab girne wala hai",
                   "fact": "Har pul load aur hawa se thoda hilta hai, design limit ke andar. Zyada hile to dampers lagte hain",
                   "src": "Ingenia (RAEng); Millennium Bridge records", "myth_d": m2, "fact_d": f2},
                  {"short": "Sariya zaroori?", "myth": "Bina sariya aur cement ke pul tik hi nahi sakta",
                   "fact": "Arch mein patthar ek doosre ko dabate hain (compression). Pont du Gard ke arches bina mortar, ~2000 saal se khade",
                   "src": "Britannica; france.fr (Pont du Gard)", "myth_d": m3, "fact_d": f3}],
        "note": "Note: movement design limit ke andar normal hai. Pul pe nayi daraar, jhukav ya ajeeb awaaz dikhe to local authority ko report karo.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Lift ke 3 myths",
        "comment": "Tumhare shehar ke kis flyover pe ye joint dekha hai? Naam likho 👇 (pul se darne wale dost ko bhejo)",
        "sources": ["IRC:SP:69-2011 Guidelines and Specifications for Expansion Joints (Indian Roads Congress): Cl 3 joint must accommodate all deck movements; Cl 4.1 cater for movements with very low resistance; Cl 4.2 Table 4.1 ambient temperature, creep and shrinkage of concrete deck; Cl 10.3 inspection intervals",
                    "Missouri DOT Engineering Policy Guide 751.13 Expansion Joint Systems: thermal movement M = alpha x temperature range x length, alpha steel 0.0000065 per °F (~12 x 10^-6 per °C); 100 m x 12e-6 x 40 °C = 48 mm",
                    "Ingenia (Royal Academy of Engineering), Stabilising the London Millennium Bridge: opened 10 June 2000, closed 12 June 2000, synchronous lateral excitation, 37 fluid viscous dampers; Wikipedia, Millennium Bridge London: reopened 22 February 2002",
                    "Encyclopaedia Britannica, Pont du Gard: Roman aqueduct bridge, three tiers of arches, built without mortar; france.fr, The Pont du Gard: built with dry materials, 'hardly suffered the ravages of time in 20 centuries'"],
        "yt_title": "Flyover Ka Gap Galti Hai? Pul ke 3 Myths | Myth vs Fact Ep 27 #shorts",
        "tags": ["bridge", "expansion joint", "flyover", "millennium bridge", "pont du gard", "arch", "compression", "civil engineering",
                 "myth vs fact", "architecture", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf27.json", "w"), indent=1, ensure_ascii=False)
print("ok")
