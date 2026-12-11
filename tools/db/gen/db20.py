"""Builds tools/db/specs/db20.json (Furniture plan ki 3 galtiyan, silent). Facts: pipeline/research/db20.md. Plan scale ~150 px = 1 m."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
def dimv(x, y0, y1, s, tx, c=GOLD):
    return [L([[x, y0], [x, y1]], c, 4), L([[x - 14, y0], [x + 14, y0]], c, 4), L([[x - 14, y1], [x + 14, y1]], c, 4), T(tx, (y0 + y1) / 2 - 24, s, 36, c)]
def dimh(y, x0, x1, s, ty, c=GOLD):
    return [L([[x0, y], [x1, y]], c, 4), L([[x0, y - 14], [x0, y + 14]], c, 4), L([[x1, y - 14], [x1, y + 14]], c, 4), T((x0 + x1) / 2, ty, s, 36, c)]
def bed(x0, y0, w=228, l=300, c=LINE):
    return [R([x0, y0, x0 + w, y0 + l], c, 5, PAPER), R([x0 + 15, y0 + 15, x0 + w / 2 - 8, y0 + 70], c, 3), R([x0 + w / 2 + 8, y0 + 15, x0 + w - 15, y0 + 70], c, 3),
            L([[x0, y0 + 100], [x0 + w, y0 + 100]], c, 3)]
# 1 guessed size
m1 = [R([200, 100, 700, 470], LINE, 6)] + bed(380, 100, 110, 150, DIM) + [T(435, 290, "bed?", 40, RED), R([560, 330, 640, 370], DIM, 4), T(600, 390, "sofa?", 36, RED),
      T(450, 0, "Andaaze se block bana diya", 44, DIM), T(450, 470, "scale pe galat = plan galat", 40, RED)]
f1 = [R([246, 100, 654, 470], LINE, 6)] + bed(336, 100) + dimh(430, 336, 564, "", 0) + [T(450, 250, "queen", 38, GOLD), T(450, 300, "~5 ft (60 in)", 36, GOLD),
      T(450, 0, "Asli size, scale pe", 44, GREEN)]
# 2 no walking space
m2 = [R([300, 100, 640, 470], LINE, 6)] + bed(305, 100, 300, 300) + [L([[600, 415], [640, 455]], RED, 6), L([[640, 415], [600, 455]], RED, 6),
      T(450, 0, "Bed deewar se deewar", 44, DIM), T(450, 470, "chalne ki jagah zero", 40, RED)]
f2 = [R([246, 100, 654, 470], LINE, 6)] + bed(336, 100) + dimh(290, 246, 336, "", 0) + dimh(290, 564, 654, "", 0) + [
      T(150, 265, "60 cm", 38, GOLD), T(750, 265, "60 cm", 38, GOLD),
      T(450, 0, "Chalne wali side: kam se kam ~60 cm", 40, GREEN)]
# 3 dining chair no pull-out
def dining(wall_y):
    ch = []
    for x in (330, 420, 510):
        ch += [R([x, 270, x + 60, 330], LINE, 4, PAPER), R([x, 470, x + 60, 530], LINE, 4, PAPER)]
    return [L([[150, wall_y], [750, wall_y]], LINE, 8), HATCH([150, wall_y - 30, 750, wall_y], DIM), R([300, 335, 600, 465], LINE, 5, PAPER)] + ch
m3 = dining(225) + [T(730, 290, "kursi", 36, RED), T(730, 330, "nikle kaise?", 36, RED), T(450, 0, "Table fit, kaam khatam?", 44, DIM)]
f3 = dining(135) + dimv(370, 135, 270, "", 0) + [T(230, 175, "~90 cm", 40, GOLD), T(700, 180, "kheecho +", 36, GREEN), T(700, 220, "baitho", 36, GREEN),
      T(450, 0, "Kursi ke peeche ~90 cm", 44, GREEN)]
spec = dict(DB, **{"ep": 20, "id": "db20", "title": "Furniture plan ki 3 galtiyan",
        "hook": ["Plan pe bed fit, asli mein nahi?", "Furniture plan ki 3 galtiyan"],
        "myths": [{"short": "Andaaze se size", "myth": "Furniture andaaze se draw kar do",
                   "fact": "Furniture asli size mein, scale pe draw karo. Jaise queen bed lagbhag 5 ft (60 in) chauda hota hai",
                   "src": "studiomatrx; Wakefit", "myth_d": m1, "fact_d": f1},
                  {"short": "Jagah nahi chhodi", "myth": "Bed fit ho gaya, bas kaafi hai",
                   "fact": "Bed ke paas chalne ki jagah chahiye: jis side se utarte ho, kam se kam lagbhag 60 cm (2 ft)",
                   "src": "studiomatrx; Homes & Gardens", "myth_d": m2, "fact_d": f2},
                  {"short": "Kursi ki jagah", "myth": "Dining table room mein fit = done",
                   "fact": "Kursi kheech ke baithne ke liye uske peeche lagbhag 90 cm chahiye, deewar ya furniture tak",
                   "src": "studiomatrx; arcedior", "myth_d": m3, "fact_d": f3}],
        "note": "Note: ye comfortable thumb rules hain; mattress ke size brand ke hisaab se badalte hain, chhote ghar mein tight numbers bhi chalte hain.",
        "end": ["Tumhari sheet mein", "kaunsi galti thi?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Grid lines aur column marking",
        "comment": "Tumhare bedroom mein bed ke side kitni jagah hai? cm/ft mein likho 👇 (Jury se pehle batchmate ko bhejo)",
        "sources": ["studiomatrx.org Bed and mattress sizes India (queen typically 60 x 78 in or 60 x 80 in; Indian sizes not standardised; main walking side 600 mm tight, 700-750 mm comfortable)",
                    "Wakefit, Indian mattress bed size guide (queen 60 in wide)",
                    "studiomatrx.org Activity space clearances (600 mm plus down each side of the bed you use; hold 900 mm behind a dining chair to pull out and sit)",
                    "Homes & Gardens, Expert guide to bedroom clearances (queen bed 24-30 in each side)",
                    "arcedior.com, Chair clearance behind dining tables (900 mm comfortable pull-back, 800 mm tight)"],
        "yt_title": "Furniture Plan Kaise Banayein? 3 Galtiyan | Drawing Basics Ep 20 #shorts",
        "tags": ["furniture plan", "furniture layout", "bed size", "bedroom clearance", "dining clearance", "floor plan", "architecture drawing",
                 "interior design basics", "drawing basics", "barch", "architecture student", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db20.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
