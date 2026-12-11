"""Builds tools/db/specs/db23.json (Drawing ke short forms ki 3 galtiyan, silent). Facts: pipeline/research/db23.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
def win(x, y, w=150, c=LINE):
    """window in a horizontal wall at y"""
    return [R([x, y - 14, x + w, y + 14], c, 3, PAPER), L([[x, y], [x + w, y]], c, 2)]
# 1 own short forms, no list
m1 = [R([200, 90, 700, 430], LINE, 5, PAPER), T(450, 120, "KT. FLR", 40, RED), T(450, 190, "BRK W. 230", 40, RED), T(450, 260, "SLB LVL", 40, RED), T(450, 330, "WP / WTP / W.PRF", 36, RED),
      T(450, 0, "Apne short forms, koi list nahi", 42, DIM), T(450, 455, "site pe koi nahi samjha", 38, RED)]
f1 = [R([230, 80, 670, 430], LINE, 5, PAPER), T(450, 95, "ABBREVIATIONS", 38, GOLD), L([[250, 150], [650, 150]], DIM, 2),
      T(450, 170, "CL  = centre line", 36, WHITE), T(450, 225, "CLR = clear", 36, WHITE), T(450, 280, "TYP = typical", 36, WHITE), T(450, 335, "FFL = finished floor level", 32, WHITE),
      T(450, 0, "Set ke shuru mein list", 44, GREEN), T(450, 450, "cover sheet / pehla page", 36, GOLD)]
# 2 same dim repeated vs TYP
m2 = [L([[100, 260], [800, 260]], LINE, 8)] + win(130, 260) + win(375, 260) + win(620, 260) + [
      T(205, 170, "1500", 36, RED), T(450, 170, "1500", 36, RED), T(695, 170, "1500", 36, RED), T(205, 310, "sill 900", 32, RED), T(450, 310, "sill 900", 32, RED), T(695, 310, "sill 900", 32, RED),
      T(450, 0, "Har khidki pe wahi number", 44, DIM), T(450, 400, "ek badla, baaki bhool gaye", 38, RED)]
f2 = [L([[100, 260], [800, 260]], LINE, 8)] + win(130, 260, c=GOLD) + win(375, 260) + win(620, 260) + [
      T(330, 120, "1500 W, sill 900  TYP", 38, GOLD), A([205, 185], [205, 238], GOLD, 4),
      T(560, 330, "baaki sab same", 36, GREEN), T(450, 0, "TYP = typical: ek baar likho", 44, GREEN)]
# 3 CL read as clear
m3 = [R([180, 140, 260, 220], LINE, 4, PAPER), R([640, 140, 720, 220], LINE, 4, PAPER), L([[260, 300], [640, 300]], RED, 4), L([[260, 285], [260, 315]], RED, 4), L([[640, 285], [640, 315]], RED, 4),
      T(450, 225, "3600 CL ?", 40, RED), T(450, 340, "kinare se kinare naap liya", 36, RED), T(450, 0, "CL ko 'clear' samjha", 44, DIM)]
f3 = [R([180, 100, 260, 180], LINE, 4, PAPER), R([640, 100, 720, 180], LINE, 4, PAPER),
      L([[220, 90], [220, 250]], GOLD, 3), L([[680, 90], [680, 250]], GOLD, 3), L([[220, 230], [680, 230]], GOLD, 4), T(450, 245, "3600 CL to CL", 36, GOLD),
      L([[260, 340], [640, 340]], GREEN, 4), L([[260, 325], [260, 355]], GREEN, 4), L([[640, 325], [640, 355]], GREEN, 4), T(450, 365, "3370 CLR (beech ki khaali jagah)", 34, GREEN),
      T(450, 0, "CL = centre line, CLR = clear", 44, GREEN)]
spec = dict(DB, **{"ep": 23, "id": "db23", "title": "Drawing ke short forms ki 3 galtiyan",
        "hook": ["Drawing pe 'TYP' ka matlab?", "Short forms ki 3 galtiyan"],
        "myths": [{"short": "Apne short forms", "myth": "Jo short form man aaye, likh do",
                   "fact": "Short forms office ke hisaab se badalte hain, isliye drawing set ke shuru mein abbreviation list do",
                   "src": "archtoolbox; Board & Vellum", "myth_d": m1, "fact_d": f1},
                  {"short": "TYP nahi pata", "myth": "Har khidki pe wahi size dobara likho",
                   "fact": "TYP = typical: ek jagah likha note ya dimension, baaki same cheezon pe bhi lagu hota hai",
                   "src": "Board & Vellum; archtoolbox", "myth_d": m2, "fact_d": f2},
                  {"short": "CL vs CLR", "myth": "CL aur CLR ek hi baat hai",
                   "fact": "CL = centre line (centre se centre), CLR = clear (beech ki khaali jagah). Galat padha to size galat",
                   "src": "archtoolbox; Board & Vellum", "myth_d": m3, "fact_d": f3}],
        "note": "Note: 3600/3370 jaise numbers sirf example hain (230 mm column maana). Har office ki list alag ho sakti hai, sheet ki list hi final hai.",
        "end": ["Tumhari sheet mein", "kaunsi galti thi?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Kitchen plan ki 3 galtiyan",
        "comment": "Drawing ka kaunsa short form tumhe sabse zyada confuse karta hai? Likho 👇 (Site intern dost ko bhejo)",
        "sources": ["archtoolbox.com, Architectural abbreviations (list varies from office to office, check the front of the drawing set; TYP typical, CL center line, CLR clear, FFL finished floor level, SIM similar, EQ equal)",
                    "Board & Vellum, What do architects' acronyms mean (acronym list on the cover sheet; TYP: once listed, everything like it has the same note or dimension; CL symbol, L over the C)"],
        "yt_title": "Drawing Short Forms: TYP, CL, CLR Ka Matlab | Drawing Basics Ep 23 #shorts",
        "tags": ["architectural abbreviations", "drawing abbreviations", "typ meaning", "cl clr", "working drawing", "architecture drawing",
                 "drawing basics", "barch", "architecture student", "civil engineering", "site engineer", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db23.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
