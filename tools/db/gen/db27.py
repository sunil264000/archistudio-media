"""Builds tools/db/specs/db27.json (Section kahan kaatein? 3 galtiyan, silent). Facts: pipeline/research/db27.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
X0, Y0, X1, Y1 = 170, 110, 730, 430
def plan(c=LINE):
    out = [R([X0, Y0, X1, Y1], c, 5, PAPER),
           L([[450, Y0], [450, 235]], c, 4), L([[450, 310], [450, Y1]], c, 4),                      # middle wall with a door gap
           R([540, 128, 700, 258], c, 3, [44, 52, 70])]                                             # stair
    out += [L([[540, y], [700, y]], c, 2) for y in range(147, 258, 19)]
    out += [R([190, 322, 300, 412], c, 3, [44, 52, 70]), C(245, 372, 20, c, 3)]                     # toilet + WC
    out += [L([[570, Y0], [670, Y0]], BLUE, 9), L([[570, Y1], [670, Y1]], BLUE, 9), L([[215, Y1], [275, Y1]], BLUE, 9),
            L([[260, Y0], [360, Y0]], BLUE, 9)]                                                     # windows
    return out
def sec(pts, c, w=5, dash=18):
    """section line drawn as long dashes along a polyline"""
    out = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        n = max(1, int((abs(xb - xa) + abs(yb - ya)) / (dash * 2)))
        for k in range(n):
            u0, u1 = k / n, (k + 0.62) / n
            out.append(L([[round(xa + (xb - xa) * u0), round(ya + (yb - ya) * u0)], [round(xa + (xb - xa) * u1), round(ya + (yb - ya) * u1)]], c, w))
    return out
# 1 cut through nothing -> cut where most is revealed (stair, openings, level change)
m1 = plan() + sec([[120, 285], [780, 285]], RED) + [T(450, 16, "Beech se kaat diya", 44, DIM), T(450, 480, "seedhi? khidki? kuch nahi", 42, RED)]
f1 = plan() + sec([[620, 78], [620, 466]], GOLD, 6) + [T(420, 10, "Seedhi + khidki se kaato", 42, GREEN),
      T(310, 238, "seedhi", 36, GOLD), A([378, 250], [535, 205], GOLD, 4), T(450, 486, "jahan sabse zyada dikhe", 40, GOLD)]
# 2 bare line -> arrows (direction of view) + name A-A
m2 = plan() + [L([[620, 78], [620, 466]], RED, 5), T(440, 10, "Bas ek line kheench di", 44, DIM),
      A([610, 285], [545, 285], RED, 5), A([630, 285], [695, 285], RED, 5), T(545, 312, "?", 48, RED), T(695, 312, "?", 48, RED), T(450, 486, "dekhna kidhar hai?", 42, RED)]
f2 = plan() + sec([[620, 84], [620, 466]], GOLD, 6) + [A([620, 84], [540, 84], GOLD, 6), A([620, 464], [540, 464], GOLD, 6),
      T(660, 48, "A", 46, GOLD), T(660, 438, "A", 46, GOLD), T(300, 8, "Arrow = dekhne ki disha", 40, GREEN),
      T(450, 508, "naam: SECTION A-A", 42, GOLD)]
# 3 straight only -> a jog (offset) lets one section catch stair + toilet
m3 = plan() + sec([[620, 78], [620, 466]], RED, 5) + [T(430, 10, "Seedhi kati, toilet chhoot gaya", 40, DIM),
      A([345, 285], [272, 332], RED, 4), T(385, 250, "ye?", 40, RED), T(450, 486, "line seedhi hi honi chahiye?", 40, RED)]
f3 = plan() + sec([[620, 84], [620, 285], [245, 285], [245, 466]], GOLD, 6) + [A([620, 84], [540, 84], GOLD, 6), A([245, 464], [165, 464], GOLD, 6),
      T(660, 48, "A", 46, GOLD), T(286, 438, "A", 46, GOLD), T(300, 8, "Line ko JOG kar sakte ho", 40, GREEN),
      T(450, 508, "seedhi + toilet, ek section", 40, GOLD)]
spec = dict(DB, **{"ep": 27, "id": "db27", "title": "Section kahan kaatein? 3 galtiyan",
        "hook": ["Section kahin se bhi kaat diya?", "Section line ki 3 galtiyan"],
        "myths": [{"short": "Khaali jagah", "myth": "Section kahin se bhi kaat do, building to wahi hai",
                   "fact": "Wahan kaato jahan sabse zyada dikhe: seedhi, level ka fark, khidki-darwaze, double height",
                   "src": "Illustrarch; Section Drawings lecture", "myth_d": m1, "fact_d": f1},
                  {"short": "Arrow nahi", "myth": "Plan pe bas ek line kheench do, kaafi hai",
                   "fact": "Section line ke dono sire pe arrow (dekhne ki disha) aur naam A-A. Drawing ka title: SECTION A-A",
                   "src": "Designing Buildings Wiki; Illustrarch", "myth_d": m2, "fact_d": f2},
                  {"short": "Seedhi line", "myth": "Section line hamesha seedhi hi hoti hai",
                   "fact": "Line ko jog (offset) kar sakte ho: ek hi section mein seedhi aur toilet, dono aa jaate hain",
                   "src": "Cho (LibreTexts); Aalto House plan", "myth_d": m3, "fact_d": f3}],
        "note": "Note: section line plan ke bahar se shuru aur bahar khatam karo, aur jog plan pe saaf dikhao. Jo cheez kat-ti hai (deewar, slab, seedhi) wo sabse moti line mein, peeche dikhne wali cheezein halki line mein. Ek building mein kam se kam 2 section: ek lambai mein, ek chaudai mein.",
        "end": ["Agli sheet se pehle", "ye 3 check karna"], "ask": "Save karo, section banate waqt kaam aayega", "next": "Next: Elevation ki 3 galtiyan",
        "comment": "Tumne apna pehla section kahan se kaata tha: seedhi se ya khaali kamre se? Likho 👇 (Batchmate ko bhejo)",
        "sources": ["Illustrarch, How to draw an architectural section (7 steps): aim the cut through the most telling parts - stairs, double-height rooms, major structural spans, changes in level; mark it with a bold section line, arrows for the viewing direction and a reference tag such as A-A; whatever the plane cuts gets the heaviest line",
                    "Section Drawings (working drawing lecture, SlideShare): the cutting plane is recommended to pass through stairs (vertical circulation), openings (windows and doors) and important interior spaces",
                    "Designing Buildings Wiki, Section drawing: the section plane is shown on plan by a line of long and short dashes, with letters at each end naming the section and an arrow showing the direction of the view",
                    "Cho, Tutorials of Visual Graphic Communication Programs for Interior Design (LibreTexts), Ch 4: the section line can be broken and offset to focus on key elements; it should start and stop outside the plan, with a mark for the view direction",
                    "Basic Drafting: Section / Elevations (SlideShare), Alvar and Aino Aalto House, Helsinki 1935: plan with section markers A-A, B-B, C-C, including a jogged section A-A"],
        "yt_title": "Section Kahan Se Kaatein? Section Line Ki 3 Galtiyan | Drawing Basics Ep 27 #shorts",
        "tags": ["section drawing", "section line", "building section", "architectural section", "how to draw section", "floor plan",
                 "architecture drawing", "drawing basics", "barch", "architecture student", "civil engineering", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db27.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
