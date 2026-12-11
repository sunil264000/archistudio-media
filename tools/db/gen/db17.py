"""Builds tools/db/specs/db17.json (Roof plan ki 3 galtiyan, silent). Facts: pipeline/research/db17.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
# roof outline 10 x 8 m approx -> plan box x 90..810, y 90..420
def parapet():
    return [R([90, 90, 810, 420], LINE, 6), R([110, 110, 790, 400], LINE, 3)]
# 1: floor plan copied as roof plan
m1 = [R([90, 90, 810, 420], LINE, 6), L([[420, 90], [420, 300]], LINE, 5), L([[90, 260], [420, 260]], LINE, 5), L([[420, 300], [810, 300]], LINE, 5),
      L([[620, 300], [620, 420]], LINE, 5), ["arc", [350, 190, 490, 330], 180, 270, WHITE, 3], ["arc", [520, 230, 660, 370], 270, 360, WHITE, 3],
      T(250, 155, "bedroom", 38, WHITE), T(640, 170, "living", 38, WHITE), T(250, 320, "kitchen", 38, WHITE), T(715, 340, "toilet", 36, WHITE),
      T(450, 15, "Floor plan copy-paste?", 44, DIM), T(450, 460, "chhat ki koi info nahi", 40, RED)]
f1 = parapet() + [R([130, 130, 360, 280], GOLD, 5, PAPER), HATCH([130, 130, 360, 280], GOLD), T(245, 180, "mumty", 38, WHITE),
      R([420, 135, 580, 235], BLUE, 5), T(500, 162, "tanki", 36, BLUE),
      C(140, 370, 15, BLUE, 5), C(760, 370, 15, BLUE, 5), T(250, 335, "outlet", 36, BLUE), T(650, 335, "outlet", 36, BLUE),
      T(680, 175, "parapet", 36, GOLD), A([700, 225], [785, 260], GOLD, 4),
      T(450, 15, "Upar se: jo chhat pe hai", 44, GREEN)]
# 2: no slope shown
m2 = parapet() + [C(300, 220, 45, BLUE, 4), C(580, 290, 60, BLUE, 4), C(420, 345, 32, BLUE, 4),
      T(450, 15, "Slope dikhaya hi nahi", 44, DIM), T(450, 460, "paani yahin rukega", 40, RED)]
f2 = parapet() + [C(140, 370, 15, BLUE, 5), C(760, 370, 15, BLUE, 5),
      A([230, 140], [150, 352], BLUE, 5), A([670, 140], [750, 352], BLUE, 5), A([380, 290], [160, 365], BLUE, 5), A([520, 290], [740, 365], BLUE, 5),
      T(450, 135, "1 : 100", 44, GOLD), T(450, 195, "= 1 m pe 1 cm", 38, GOLD),
      T(450, 15, "Arrows: paani kidhar jaayega", 44, GREEN)]
# 3: one outlet for big roof
m3 = parapet() + [C(140, 370, 15, BLUE, 5), T(450, 170, "10 m x 8 m", 46, WHITE), T(450, 235, "= 80 m²", 46, WHITE), T(300, 335, "sirf 1 outlet", 38, RED),
      T(450, 15, "Ek outlet kaafi hai?", 44, DIM), T(450, 460, "block hua = chhat talaab", 40, RED)]
f3 = parapet() + [C(140, 370, 15, BLUE, 5), C(760, 370, 15, BLUE, 5), L([[450, 110], [450, 400]], DIM, 3),
      T(270, 190, "40 m²", 46, WHITE), T(630, 190, "40 m²", 46, WHITE), T(270, 255, "1 pipe", 38, BLUE), T(630, 255, "1 pipe", 38, BLUE),
      T(450, 15, "1 pipe (100 mm) ~ 40 m² chhat", 42, GREEN)]
spec = dict(DB, **{"ep": 17, "id": "db17", "title": "Roof plan ki 3 galtiyan",
        "hook": ["Roof plan ki ye 3 galtiyan", "= chhat pe paani"],
        "myths": [{"short": "Floor plan copy", "myth": "Roof plan = floor plan ka copy",
                   "fact": "Roof plan upar se dikhata hai jo chhat pe hai: parapet, mumty, tanki, outlets. Kamre aur darwaze nahi",
                   "src": "N. Somerset drawing standards; Vectorworks", "myth_d": m1, "fact_d": f1},
                  {"short": "Slope nahi dikhaya", "myth": "Terrace flat hai, slope kyun dikhana?",
                   "fact": "Flat terrace bhi outlet ki taraf dhalaan pe banti hai, lagbhag 1 in 100 (1 m pe 1 cm). Plan pe arrows outlet ki taraf",
                   "src": "studiomatrx; infralens; IS 3036", "myth_d": m2, "fact_d": f2},
                  {"short": "Ek outlet kaafi", "myth": "Poori chhat ke liye ek outlet kaafi",
                   "fact": "Har ~40 m² chhat pe ek 100 mm rainwater pipe. Aur kam se kam 2 outlets: ek block ho toh doosra chale",
                   "src": "IS 3036:1992 Cl 8.2.2; studiomatrx", "myth_d": m3, "fact_d": f3}],
        "note": "Note: slope aur pipe ginti baarish aur waterproofing ke hisaab se badalti hai; final design structural/plumbing consultant ke saath.",
        "end": ["Tumhari sheet mein", "kaunsi galti thi?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Levels +0.00 ka matlab",
        "comment": "Tumhare ghar ki chhat pe kitne outlets hain? Number likho 👇 (Jury se pehle batchmate ko bhejo)",
        "sources": ["North Somerset Council, Drawing standard: roof plan (view from above: roof form, parapets, rooflights, plant etc.)",
                    "Vectorworks, What is a roof plan (top-down view of the roof: slopes, drainage, features)",
                    "studiomatrx.org Roof drainage guide India (flat roof fall ~1 in 100 = 10 mm per metre; fall arrows to rainwater outlets; at least two outlets so one blocked outlet does not flood the roof)",
                    "infralens.in terrace waterproofing thumb rules (1:100 to 1:80 slope to outlets)",
                    "IS 3036:1992 Laying lime concrete for waterproofed roof finish, Cl 8.2.2 (one 100 mm rainwater pipe for every 40 m2 of roof area); Cl 7.2 terracing slope",
                    "IS 2527:1984 Table 3 (100 mm downpipe ~42.7 m2 at 100 mm/h rainfall)"],
        "yt_title": "Roof Plan Kaise Banate Hain? 3 Galtiyan | Drawing Basics Ep 17 #shorts",
        "tags": ["roof plan", "terrace slope", "rainwater outlet", "roof drainage", "architecture drawing", "technical drawing", "drawing basics",
                 "barch", "architecture student", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db17.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
