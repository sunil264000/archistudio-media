"""Builds tools/db/specs/db24.json (Kitchen plan ki 3 galtiyan, silent). Facts: pipeline/research/db24.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
def box(x0, y0, x1, y1, lab, c=LINE, sz=34):
    return [R([x0, y0, x1, y1], c, 4, PAPER), T((x0 + x1) / 2, (y0 + y1) / 2 - 22, lab, sz, c)]
# 1 work triangle: straight long run vs L kitchen
m1 = [R([60, 120, 840, 200], LINE, 4, PAPER)] + box(70, 125, 170, 195, "F", RED) + box(400, 125, 500, 195, "S") + box(730, 125, 830, 195, "H", RED) + [
      L([[120, 240], [780, 240]], RED, 4), L([[120, 225], [120, 255]], RED, 4), L([[780, 225], [780, 255]], RED, 4), T(450, 255, "fridge se chulha 5 m+", 38, RED),
      T(450, 0, "Jahan jagah mili, wahan rakh diya", 40, DIM), T(450, 360, "din bhar aana-jaana", 38, RED)]
f1 = [R([150, 70, 230, 420], LINE, 4, PAPER), R([150, 70, 700, 150], LINE, 4, PAPER)] + box(155, 330, 225, 410, "F", GOLD) + box(400, 75, 480, 145, "S", GOLD) + box(610, 75, 690, 145, "H", GOLD) + [
      L([[240, 360], [440, 160]], GOLD, 4), L([[440, 160], [640, 160]], GOLD, 4), L([[640, 160], [240, 370]], GOLD, 4),
      T(640, 300, "har side 1.2-2.7 m", 36, GOLD), T(640, 365, "total 7.9 m se kam", 38, GREEN),
      T(450, 0, "Sink-chulha-fridge triangle", 42, GREEN)]
# 2 aisle too narrow (plan)
m2 = [R([120, 80, 780, 160], LINE, 4, PAPER), R([120, 250, 780, 330], LINE, 4, PAPER), T(450, 95, "counter", 34, DIM), T(450, 265, "counter", 34, DIM),
      L([[820, 160], [820, 250]], RED, 4), L([[805, 160], [835, 160]], RED, 4), L([[805, 250], [835, 250]], RED, 4), T(450, 185, "beech mein 750 mm", 38, RED),
      T(450, 0, "Do counter, beech mein 2.5 ft", 42, DIM), T(450, 370, "drawer khula, raasta band", 38, RED)]
f2 = [R([120, 100, 780, 180], LINE, 4, PAPER), R([120, 360, 780, 440], LINE, 4, PAPER), T(450, 115, "counter", 34, DIM), T(450, 375, "counter", 34, DIM),
      L([[820, 180], [820, 360]], GOLD, 4), L([[805, 180], [835, 180]], GOLD, 4), L([[805, 360], [835, 360]], GOLD, 4),
      T(450, 200, "1 cook: ~1.05 m (3.5 ft)", 38, GOLD), T(450, 270, "2 log: ~1.2 m (4 ft)", 38, GREEN),
      T(450, 0, "Aisle kam se kam ~1.05 m", 44, GREEN)]
# 3 hob landing space (counter plan)
m3 = [L([[100, 80], [100, 380]], LINE, 10), R([100, 150, 800, 250], LINE, 4, PAPER), R([105, 160, 260, 240], RED, 4, None),
      C(145, 200, 22, RED, 3), C(220, 200, 22, RED, 3), T(310, 270, "deewar se chipka", 36, RED), T(560, 180, "counter", 34, DIM),
      T(450, 0, "Chulha corner mein ghusa diya", 42, DIM), T(450, 360, "garam bartan kahan rakhoge?", 38, RED)]
f3 = [L([[100, 80], [100, 380]], LINE, 10), R([100, 150, 800, 250], LINE, 4, PAPER), R([360, 160, 515, 240], GOLD, 4, None),
      C(400, 200, 22, GOLD, 3), C(475, 200, 22, GOLD, 3),
      L([[105, 290], [355, 290]], GREEN, 4), L([[105, 275], [105, 305]], GREEN, 4), L([[355, 275], [355, 305]], GREEN, 4), T(230, 305, "380+ mm", 36, GREEN),
      L([[520, 290], [770, 290]], GREEN, 4), L([[520, 275], [520, 305]], GREEN, 4), L([[770, 275], [770, 305]], GREEN, 4), T(645, 305, "300+ mm", 36, GREEN),
      T(450, 0, "Chulhe ke dono taraf counter", 42, GREEN), T(450, 380, "ek taraf 300, doosri 380 mm", 36, GOLD)]
spec = dict(DB, **{"ep": 24, "id": "db24", "title": "Kitchen plan ki 3 galtiyan",
        "hook": ["Chulha deewar se chipka?", "Kitchen plan ki 3 galtiyan"],
        "myths": [{"short": "Bada triangle", "myth": "Fridge, sink, chulha jahan jagah mile rakh do",
                   "fact": "Sink, chulha, fridge ka triangle: har side 1.2-2.7 m, teeno ka total 7.9 m se kam",
                   "src": "NKBA Kitchen Planning Guidelines; Houzz", "myth_d": m1, "fact_d": f1},
                  {"short": "Tang aisle", "myth": "Do counter ke beech 2-2.5 ft kaafi hai",
                   "fact": "Aisle kam se kam ~1.05 m (42 in) ek cook ke liye, ~1.2 m (48 in) do log ke liye",
                   "src": "NKBA Kitchen Planning Guidelines", "myth_d": m2, "fact_d": f2},
                  {"short": "Chulha corner mein", "myth": "Chulha deewar ya corner se chipka do",
                   "fact": "Chulhe ke ek taraf kam se kam ~300 mm, doosri taraf ~380 mm counter chhodo (garam bartan ke liye)",
                   "src": "NKBA Kitchen Planning Guidelines", "myth_d": m3, "fact_d": f3}],
        "note": "Note: ye numbers NKBA (US) kitchen guidelines se hain. Chhote Indian kitchen mein inhe check-list ki tarah use karo, kanoon nahi; local bye-laws aur site alag ho sakte hain.",
        "end": ["Agla plan banane se pehle", "ye 3 check karna"], "ask": "Save karo, kitchen plan pe kaam aayega", "next": "Next: Toilet plan ki 3 galtiyan",
        "comment": "Tumhare ghar ke kitchen mein kaunsi galti hai: 1, 2 ya 3? Likho 👇 (Plan bana rahe dost ko bhejo)",
        "sources": ["NKBA Kitchen Planning Guidelines (kb.nkba.org): work triangle each leg 4-9 ft (1.2-2.7 m), sum max 26 ft (7.9 m); work aisle 42 in (1067 mm) one cook, 48 in (1219 mm) multiple cooks; cooking surface landing 12 in (305 mm) one side, 15 in (381 mm) other",
                    "Houzz India, How to set up a kitchen work triangle (each side 4-9 ft, total 13-26 ft)",
                    "WC Supply, Kitchen design guidelines and standard clearances (42/48 in aisles, 12/15 in cooktop landing, 26 ft triangle)"],
        "yt_title": "Kitchen Plan Ki 3 Galtiyan: Work Triangle, Aisle | Drawing Basics Ep 24 #shorts",
        "tags": ["kitchen work triangle", "kitchen planning", "kitchen design rules", "kitchen aisle width", "kitchen plan",
                 "architecture drawing", "drawing basics", "barch", "architecture student", "civil engineering", "interior design", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db24.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
