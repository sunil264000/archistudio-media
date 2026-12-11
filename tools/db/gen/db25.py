"""Builds tools/db/specs/db25.json (Toilet plan ki 3 galtiyan, silent). Facts: pipeline/research/db25.md"""
import json, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
def wc_up(cx, c=LINE):
    """WC in plan, tank on back wall (y 80), bowl facing down"""
    return [R([cx - 45, 85, cx + 45, 125], c, 3, PAPER), C(cx, 170, 40, c, 3)]
def wc_right(cy, c=LINE):
    """WC on right wall x 700, bowl facing left"""
    return [R([660, cy - 45, 700, cy + 45], c, 3, PAPER), C(615, cy, 40, c, 3)]
def dimh(x0, x1, y, c): return [L([[x0, y], [x1, y]], c, 4), L([[x0, y - 15], [x0, y + 15]], c, 4), L([[x1, y - 15], [x1, y + 15]], c, 4)]
def dimv(x, y0, y1, c): return [L([[x, y0], [x, y1]], c, 4), L([[x - 15, y0], [x + 15, y0]], c, 4), L([[x - 15, y1], [x + 15, y1]], c, 4)]
WALLS = [L([[200, 440], [200, 80], [720, 80]], LINE, 8)]
# 1 side clearance
m1 = WALLS + wc_up(250, RED) + [L([[250, 80], [250, 250]], RED, 2)] + dimh(200, 250, 270, RED) + [
      T(420, 250, "sirf 250 mm", 38, RED), T(450, 0, "WC deewar se chipka", 44, DIM), T(450, 380, "kohni deewar mein", 38, RED)]
f1 = WALLS + wc_up(400, GOLD) + [L([[400, 80], [400, 250]], GOLD, 2)] + dimh(200, 400, 270, GREEN) + [
      T(540, 245, "380+ mm", 38, GREEN), T(560, 330, "behtar 450 mm", 38, GOLD), T(450, 0, "Centre se deewar: 380 mm+", 44, GREEN)]
# 2 front clearance
m2 = [L([[150, 80], [750, 80]], LINE, 8), L([[150, 300], [750, 300]], RED, 8)] + wc_up(450, RED) + dimv(560, 210, 300, RED) + [
      T(690, 230, "300 mm", 38, RED), T(450, 0, "WC ke saamne bas 1 ft", 44, DIM), T(450, 340, "ghutne deewar se takraye", 38, RED)]
f2 = [L([[150, 80], [750, 80]], LINE, 8), L([[150, 420], [750, 420]], LINE, 8)] + wc_up(450, GOLD) + dimv(560, 210, 420, GREEN) + [
      T(680, 250, "530+ mm", 38, GREEN), T(680, 320, "behtar 760", 36, GOLD), T(450, 0, "Saamne kam se kam 530 mm", 44, GREEN)]
# 3 door swing
def arc(cx, cy, r, a0, a1, c, n=18):
    return L([[round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n))), round(cy - r * math.sin(math.radians(a0 + (a1 - a0) * k / n)))] for k in range(n + 1)], c, 3)
ROOM = [L([[200, 400], [200, 80], [700, 80], [700, 400], [650, 400]], LINE, 8), L([[200, 400], [450, 400]], LINE, 8)]
m3 = ROOM + wc_right(300, RED) + [L([[450, 400], [450, 200]], RED, 5), arc(450, 400, 200, 0, 90, RED),
      T(450, 0, "Darwaza andar khula, WC se takraya", 40, DIM), T(320, 430, "door yahan atka", 36, RED)]
f3 = ROOM + [R([200, 115, 240, 205], GOLD, 3, PAPER), C(285, 160, 40, GOLD, 3), L([[450, 400], [450, 200]], LINE, 5), arc(450, 400, 200, 0, 90, GREEN),
      T(540, 330, "khaali", 36, GREEN), T(450, 0, "Door ka ghera khaali rakho", 44, GREEN), T(450, 430, "chhota toilet: door bahar khule", 36, GOLD)]
spec = dict(DB, **{"ep": 25, "id": "db25", "title": "Toilet plan ki 3 galtiyan",
        "hook": ["Darwaza WC se takraya?", "Toilet plan ki 3 galtiyan"],
        "myths": [{"short": "WC deewar se chipka", "myth": "WC ko deewar se chipka do, jagah bachegi",
                   "fact": "WC ke centre se side wall kam se kam ~380 mm (15 in), behtar ~450 mm (18 in)",
                   "src": "IRC P2705.1; NKBA via Hunker, Bob Vila", "myth_d": m1, "fact_d": f1},
                  {"short": "Saamne 1 ft", "myth": "WC ke saamne 1 ft jagah kaafi hai",
                   "fact": "WC ke saamne kam se kam ~530 mm (21 in) khaali, behtar ~760 mm (30 in)",
                   "src": "IRC P2705.1; NKBA via Hunker, Bob Vila", "myth_d": m2, "fact_d": f2},
                  {"short": "Door swing", "myth": "Plan mein darwaza dikha diya, swing ki fikar nahi",
                   "fact": "Door ka ghera kisi fixture se na takraye. Chhota toilet ho to darwaza bahar khulne do",
                   "src": "NKBA Planning Guidelines 1.4; Bob Vila", "myth_d": m3, "fact_d": f3}],
        "note": "Note: 380/530 mm US plumbing code (IRC) ke minimum hain, 450/760 mm NKBA ki salah. India mein local bye-law ke toilet size bhi check karo.",
        "end": ["Agla plan banane se pehle", "ye 3 check karna"], "ask": "Save karo, toilet plan pe kaam aayega", "next": "Next: Staircase plan ki 3 galtiyan",
        "comment": "Tumhare ghar ke toilet mein kaunsi galti hai: 1, 2 ya 3? Likho 👇 (Plan bana rahe dost ko bhejo)",
        "sources": ["IRC 2021 P2705.1 water closet clearance (via jaspector.com): at least 15 in (381 mm) from centreline to any side wall, partition or vanity; not less than 21 in (533 mm) clearance in front",
                    "Hunker, What are the NKBA guidelines for bathrooms: NKBA 18 in from side wall, 30 in clear in front (IRC 15 in / 21 in); all doors open without interfering",
                    "Bob Vila, The basics of bathroom design: NKBA 18 in / code 15 in, NKBA 30 in / code 21 in; in a very small bath swing the door out",
                    "NKBA Kitchen & Bath Planning Guidelines 4th ed. 1.4: clear floor space may not be obstructed by a door leaf"],
        "yt_title": "Toilet Plan Ki 3 Galtiyan: WC Clearance, Door Swing | Drawing Basics Ep 25 #shorts",
        "tags": ["toilet plan", "bathroom layout", "wc clearance", "bathroom design rules", "toilet design", "door swing",
                 "architecture drawing", "drawing basics", "barch", "architecture student", "civil engineering", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db25.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
