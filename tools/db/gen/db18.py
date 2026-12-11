"""Builds tools/db/specs/db18.json (Levels: +0.00 ki 3 galtiyan, silent). Facts: pipeline/research/db18.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
def lev(y, s, c, ly=None, sz=38):
    """section level: thin extension line from the house to x 80, triangle at x 100, label to the right above the line"""
    return [L([[80, y], [400, y]], DIM, 2), L([[84, y - 26], [116, y - 26], [100, y], [84, y - 26]], c, 4), T(245, (y - 50) if ly is None else ly, s, sz, c)]
def house(gy, fy):
    """ground at gy, floor top at fy (section); house x 400..760, roof slab y 150..180"""
    return [L([[60, gy], [840, gy]], ORANGE, 5), HATCH([60, gy, 840, gy + 40], ORANGE),
            R([400, fy, 760, gy], LINE, 5, PAPER), R([400, 180, 435, fy], LINE, 5), R([725, 180, 760, fy], LINE, 5), R([385, 150, 775, 180], LINE, 5, PAPER)]
def dim45(lbl):
    return [L([[805, 300], [805, 380]], GOLD, 4), L([[790, 300], [820, 300]], GOLD, 4), L([[790, 380], [820, 380]], GOLD, 4), T(840 - len(lbl) * 9, 400, lbl, 38, GOLD)]
# 1 +0.00 = ground?
m1 = house(380, 330) + [A([200, 250], [200, 372], RED, 5), T(200, 190, "+0.00 ?", 42, RED),
      T(450, 0, "+0.00 matlab zameen?", 44, DIM), T(450, 470, "galat jagah se naapa", 40, RED)]
f1 = house(380, 300) + lev(150, "+3.30", GOLD, 100) + lev(300, "+0.00 FFL", GREEN, 250, 40) + lev(380, "-0.45 road", ORANGE, 320) + dim45("45 cm") + [
      T(450, 0, "Datum = ground floor FFL", 44, GREEN)]
# 2 FFL = slab?
m2 = [R([120, 230, 780, 330], LINE, 5, PAPER), HATCH([120, 230, 780, 330], DIM), L([[450, 230], [450, 160]], RED, 4), T(450, 105, "+3.30 = sab kuch?", 42, RED),
      T(450, 15, "Ek hi line, ek hi level", 44, DIM), T(450, 400, "tiles kahan gayi?", 40, RED)]
f2 = [R([120, 260, 780, 360], LINE, 5, PAPER), HATCH([120, 260, 780, 360], DIM), R([120, 232, 780, 260], ORANGE, 4), R([120, 214, 780, 232], WHITE, 4),
      L([[120, 214], [40, 214]], GREEN, 4), T(250, 105, "FFL +3.300", 40, GREEN), A([250, 165], [250, 212], GREEN, 4),
      T(640, 105, "slab +3.240", 40, BLUE), A([640, 165], [640, 258], BLUE, 4),
      T(450, 380, "tiles + bedding = 60 mm (example)", 36, GOLD),
      T(450, 0, "FFL = tiles ke upar", 44, GREEN)]
# 3 plinth too low
m3 = house(380, 365) + [A([60, 360], [390, 360], BLUE, 5), A([100, 372], [395, 372], BLUE, 5), T(200, 290, "baarish", 38, BLUE),
      T(450, 0, "Plinth road ke barabar?", 44, DIM), T(450, 470, "paani seedha andar", 40, RED)]
f3 = house(380, 300) + lev(300, "+0.00", GREEN, 250, 40) + lev(380, "-0.45", ORANGE, 320) + dim45("kam se kam 45 cm") + [
      T(450, 0, "Plinth: road se 45 cm upar", 44, GREEN)]
spec = dict(DB, **{"ep": 18, "id": "db18", "title": "Levels: +0.00 ki 3 galtiyan",
        "hook": ["+0.00 matlab zameen?", "Sheet pe 3 galtiyan"],
        "myths": [{"short": "+0.00 = zameen", "myth": "+0.00 matlab zameen ka level",
                   "fact": "Levels ek datum se naape jaate hain. Aksar ground floor FFL = +0.00; bahar zameen/road minus mein, jaise -0.45",
                   "src": "draftsperson.net; designingbuildings.co.uk", "myth_d": m1, "fact_d": f1},
                  {"short": "FFL = slab", "myth": "FFL aur slab level ek hi hai",
                   "fact": "FFL = finished floor ka top (tiles ke upar). Slab level usse neeche, tiles + bedding jitna (example: 60 mm)",
                   "src": "draftsperson.net; designingbuildings.co.uk", "myth_d": m2, "fact_d": f2},
                  {"short": "Plinth neecha", "myth": "Plinth kitna bhi neecha chalega",
                   "fact": "Bye-laws: plinth road / zameen se kam se kam 45 cm upar. Sheet pe: floor +0.00, road -0.45",
                   "src": "MoHUA MBBL 2016 Cl 4.2.1; NBC 2016", "myth_d": m3, "fact_d": f3}],
        "note": "Note: 45 cm Model Building Bye-Laws ka minimum hai; apne sheher ke bye-laws aur site ka drainage level bhi check karo.",
        "end": ["Tumhari sheet pe", "+0.00 kahan hai?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Isometric vs perspective",
        "comment": "Tumhare ghar ka plinth road se kitna upar hai? cm mein likho 👇 (Jury se pehle batchmate ko bhejo)",
        "sources": ["blog.draftsperson.net, What does FFL mean on a drawing (levels from a datum; ground floor often taken as 0.000 or 100.000; FFL vs structural slab level example FFL 24.350 / SSL 24.290; FFL +3.300 example)",
                    "designingbuildings.co.uk, Finished floor level (height above a defined datum; level symbols on plans and sections)",
                    "MoHUA Model Building Bye-Laws 2016 Cl 4.2.1 via advocatetanmoy.com (plinth not less than 45 cm above the surrounding road level)",
                    "infralens.in NBC 2016 Part 3 summary (plinth 450 mm)"],
        "yt_title": "Drawing Mein +0.00 Ka Matlab? Levels Ki 3 Galtiyan | Drawing Basics Ep 18 #shorts",
        "tags": ["levels in drawing", "ffl", "finished floor level", "plinth level", "section drawing", "architecture drawing", "technical drawing",
                 "drawing basics", "barch", "architecture student", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db18.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
