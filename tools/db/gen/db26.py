"""Builds tools/db/specs/db26.json (Staircase plan ki 3 galtiyan, silent). Facts: pipeline/research/db26.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
X0, X1, Y0, Y1, N = 330, 570, 70, 430, 12
def treads(c=LINE, upto=None, dash_above=None):
    out = [R([X0, Y0, X1, Y1], c, 4, PAPER)]
    step = (Y1 - Y0) / N
    for k in range(1, N):
        y = round(Y0 + k * step)
        if dash_above is not None and y < dash_above:
            out += [L([[x, y], [min(x + 16, X1), y]], DIM, 2) for x in range(X0, X1, 30)]
        else:
            out.append(L([[X0, y], [X1, y]], c, 3))
    return out
# 1 no arrow
m1 = treads(RED) + [T(450, 0, "Seedhi bana di, arrow nahi", 44, DIM), T(720, 200, "upar?", 38, RED), T(720, 280, "neeche?", 38, RED)]
f1 = treads() + [C(450, 410, 10, GOLD, 4), A([450, 405], [450, 95], GOLD, 5), T(450, 445, "UP", 40, GOLD),
      T(720, 230, "pehli seedhi", 34, GREEN), T(720, 280, "se arrow", 34, GREEN), T(450, 0, "Arrow + UP / DN likho", 44, GREEN)]
# 2 no break line (plan = horizontal cut)
m2 = treads(RED) + [T(450, 0, "Poori flight dikha di", 44, DIM), T(720, 230, "cut kahan?", 38, RED)]
f2 = treads(dash_above=235) + [L([[X0 - 20, 270], [430, 255], [450, 225], [470, 245], [X1 + 20, 210]], GOLD, 5),
      T(730, 190, "break line", 36, GOLD), T(730, 245, "= plan ka cut", 34, GOLD), T(150, 130, "upar wala", 32, DIM), T(150, 170, "hissa dashed", 32, DIM),
      T(450, 0, "Plan yahan kata: break line", 42, GREEN)]
# 3 riser math
def profile(n, c, x0=120, y0=430, w=40, h=30):
    pts = [[x0, y0]]
    for k in range(n):
        pts += [[x0 + k * w, y0 - (k + 1) * h], [x0 + (k + 1) * w, y0 - (k + 1) * h]]
    return L(pts, c, 4)
m3 = [T(450, 0, "3000 / 190 = 15.8", 46, DIM), T(450, 110, "15 riser likh diye", 42, RED), T(450, 190, "3000 / 15 = 200 mm", 42, RED),
      T(450, 270, "NBC max 190 mm", 40, RED), profile(4, RED, 330, 455, 60, 22)]
f3 = [T(450, 0, "15.8 ko UPAR round karo", 44, GREEN), T(450, 100, "16 riser x 187.5 mm", 42, GOLD), T(450, 170, "187.5 < 190: OK", 40, GREEN),
      T(450, 250, "tread = 16 - 1 = 15", 42, GOLD), T(450, 320, "(upar ka floor = aakhri tread)", 32, DIM)]
spec = dict(DB, **{"ep": 26, "id": "db26", "title": "Staircase plan ki 3 galtiyan",
        "hook": ["Seedhi upar ya neeche?", "Staircase plan ki 3 galtiyan"],
        "myths": [{"short": "Arrow nahi", "myth": "Seedhiyan bana do, arrow ki zaroorat nahi",
                   "fact": "Plan mein arrow + UP/DN label do: pehli seedhi se shuru, chadhne ki disha batata hai",
                   "src": "Noble Desktop; Homestyler", "myth_d": m1, "fact_d": f1},
                  {"short": "Break line nahi", "myth": "Plan mein poori seedhi upar tak dikha do",
                   "fact": "Plan ek horizontal cut hai: upar jaati seedhi break line pe kat-ti hai, upar ka hissa dashed ya halka",
                   "src": "Noble Desktop; Homestyler", "myth_d": m2, "fact_d": f2},
                  {"short": "Riser math", "myth": "3000 / 190 = 15.8, to 15 riser theek",
                   "fact": "Max riser se divide kiya to UPAR round karo: 16 x 187.5 mm. Tread hamesha riser se 1 kam",
                   "src": "NBC 2016 Pt 4 Cl 4.4.2.4.3.1; Carpentry Refresher", "myth_d": m3, "fact_d": f3}],
        "note": "Note: example mein floor height 3000 mm maana. NBC 2016 residential: riser max 190 mm, tread min 250 mm, ek flight mein max 12 riser, isliye 16 riser = 2 flight (8 + 8) beech mein landing.",
        "end": ["Agli sheet se pehle", "ye 3 check karna"], "ask": "Save karo, stair drawing pe kaam aayega", "next": "Next: Section kahan kaatein? 3 galtiyan",
        "comment": "Tumhari pehli stair drawing mein kaunsi galti thi: 1, 2 ya 3? Likho 👇 (Batchmate ko bhejo)",
        "sources": ["Noble Desktop, Understanding stair drawings in floor plans: stairs going up end in a break line = section cut of the floor plan; UP/DN text marks where you stand, follow the arrow; double break line = up and down",
                    "Homestyler, How to read and draw stairs on a floor plan: arrow + concise UP/DN label; cut plane through the lower flight, upper part separated by line weight, dashed line or break line",
                    "Carpentry Refresher (pressbooks), Stair calculations: risers = total rise / proposed rise, round up when using the maximum rise; units of run always one less than units of rise; InspectAPedia, Stair calculations",
                    "NBC 2016 Part 4 Cl 4.4.2.4.3.1: residential riser max 190 mm, tread min 250 mm, max 12 risers per flight"],
        "yt_title": "Staircase Plan Ki 3 Galtiyan: UP Arrow, Break Line, Riser | Drawing Basics Ep 26 #shorts",
        "tags": ["staircase plan", "stair drawing", "riser tread calculation", "break line", "staircase design", "nbc 2016",
                 "architecture drawing", "drawing basics", "barch", "architecture student", "civil engineering", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db26.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
