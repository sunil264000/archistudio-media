"""Builds tools/mf/specs/mf09.json (Room size ke 3 myths). Facts: pipeline/research/mf09.md (MBBL 2016 Cl 4.3.1.1, 4.3.2, 4.5.2)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def dim_h(y, x0, x1, s, c):
    return [L([[x0, y - 12], [x0, y + 12]], c, 3), L([[x1, y - 12], [x1, y + 12]], c, 3), L([[x0, y], [x1, y]], c, 2), T((x0 + x1) / 2, y + 30, s, 26, c)]
FILL = [40, 46, 60]
# scale: 1 ft = 26 px
# 1 bedroom 8x8 ft vs 9.5 m2
m1 = [R([346, 200, 554, 408], RED, 6, FILL), T(450, 290, "8 x 8 ft", 34, RED), T(450, 330, "bed + almari?", 26, DIM), T(450, 60, "8x8 ka bedroom chalega", 38, WHITE)]
f1 = [R([240, 170, 520, 440], GOLD, 5, [70, 60, 35]), R([300, 250, 460, 440], RED, 4, FILL), T(380, 345, "8x8 ft", 28, RED), T(380, 380, "~5.9 sq m", 24, RED),
      T(380, 205, "min 9.5 sq m", 30, GOLD), T(690, 260, "~102 sq ft", 32, GOLD), T(690, 305, "width min", 26, WHITE), T(690, 340, "2.4 m (~7.9 ft)", 28, WHITE),
      T(450, 60, "kam se kam ek room 9.5 sq m", 38, GOLD)]
# 2 bathroom
m2 = [R([372, 200, 528, 304], RED, 6, FILL), ["circle", [410, 260, 22], LINE, 3], T(450, 345, "3 x 4 ft", 32, RED), T(450, 60, "3x4 ft ka bathroom kaafi", 38, WHITE)]
f2 = [R([200, 170, 440, 440], GOLD, 5, [70, 60, 35]), ["circle", [250, 395, 26], LINE, 3], R([360, 190, 425, 250], LINE, 3), T(320, 300, "bath + WC", 28, GOLD), T(320, 335, "min 2.8 sq m", 28, GOLD),
      R([520, 300, 600, 405], RED, 4, FILL), T(560, 440, "3x4 ft", 24, RED), T(735, 330, "= sirf WC", 28, RED), T(735, 365, "(1.1 sq m)", 26, RED)] + dim_h(470, 200, 440, "", DIM)[:3] + \
     [T(450, 60, "bath + WC: 2.8 sq m, 1.2 m chauda", 34, GOLD), T(450, 110, "(~30 sq ft, ~4 ft)", 28, WHITE)]
# 3 height section
def person(x, y, h, c):
    hd = h * 0.13
    return [["circle", [x, y - h + hd, hd], c, 3], L([[x, y - h + 2 * hd], [x, y - h * 0.45]], c, 4), L([[x - 22, y], [x, y - h * 0.45], [x + 22, y]], c, 4), L([[x - 26, y - h * 0.72], [x, y - h * 0.8], [x + 26, y - h * 0.72]], c, 4)]
m3 = [L([[150, 440], [750, 440]], LINE, 6), L([[150, 230], [750, 230]], RED, 8), T(600, 280, "chhat sirf 8 ft", 30, RED)] + person(450, 440, 180, LINE) + [T(450, 60, "8 ft ki chhat bhi chalegi", 38, WHITE)]
f3 = [L([[150, 440], [750, 440]], LINE, 6), L([[150, 190], [750, 190]], GOLD, 8), L([[150, 230], [750, 230]], RED, 3)] + person(330, 440, 180, LINE) + \
     [L([[600, 190], [600, 440]], GOLD, 2), L([[585, 190], [615, 190]], GOLD, 3), L([[585, 440], [615, 440]], GOLD, 3), T(680, 300, "2.75 m", 32, GOLD), T(680, 340, "(~9 ft)", 26, WHITE),
      T(450, 60, "habitable room: min 2.75 m", 38, GOLD), T(450, 110, "floor se chhat ke sabse neeche point tak", 26, WHITE)]
spec = {"ep": 9, "id": "mf09", "title": "Room size ke 3 myths", "hue": [35, 50, 45], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "8x8 bedroom chalega?", "myth": "8x8 ft ka bedroom bhi chalta hai",
                   "fact": "Kam se kam ek room 9.5 sq m (~102 sq ft), chaudai min 2.4 m. 8x8 ft sirf ~5.9 sq m hai",
                   "src": "MBBL 2016 Cl 4.3.2", "myth_d": m1, "fact_d": f1},
                  {"short": "3x4 bathroom kaafi?", "myth": "3x4 ft ka bathroom kaafi hai",
                   "fact": "Bath + WC saath: min 2.8 sq m (~30 sq ft), chaudai 1.2 m. 3x4 ft (~1.1 sq m) sirf WC ka size hai",
                   "src": "MBBL 2016 Cl 4.5.2", "myth_d": m2, "fact_d": f2},
                  {"short": "8 ft chhat chalegi?", "myth": "8 ft oonchi chhat bhi chalegi",
                   "fact": "Rehne wale kamre ki oonchai min 2.75 m (~9 ft), floor se chhat ke sabse neeche point tak",
                   "src": "MBBL 2016 Cl 4.3.1.1", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Ret (sand) ke 3 myths",
        "comment": "Tumhare bedroom ka size kitna hai? Feet mein likho, hum batayenge rule ke andar hai ya nahi 📐👇",
        "sources": ["Model Building Bye-Laws 2016 (MoHUA/TCPO), Cl 4.3.1.1 (room height), 4.3.2 (habitable room size), 4.5.2 (bathroom / WC size) (mohua.gov.in)",
                    "MBBL Table 4.2 reproduction, advocatetanmoy.com (same 9.5 / 2.4 / 2.8 / 2.75 values)"],
        "yt_title": "Bedroom Ka Minimum Size Kya Hai? 8x8 Galat | Room Size Ke 3 Myths | Myth vs Fact Ep 09 #shorts",
        "tags": ["minimum room size", "bedroom size", "bathroom size", "room height", "ceiling height", "building bye laws", "house planning", "home design",
                 "house construction tips", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf09.json", "w"), indent=1, ensure_ascii=False)
print("ok")
