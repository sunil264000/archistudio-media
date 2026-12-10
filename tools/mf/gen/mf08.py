"""Builds tools/mf/specs/mf08.json (Khidki aur hawa ke 3 myths). Facts: pipeline/research/mf08.md (MBBL 2016 Cl 4.30.1, 4.5.3)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def A(p0, p1, c, w=4): return ["arrow", p0, p1, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def H(b, c): return ["hatch", b, c]
def dim_h(y, x0, x1, s, c):
    return [L([[x0, y - 12], [x0, y + 12]], c, 3), L([[x1, y - 12], [x1, y + 12]], c, 3), L([[x0, y], [x1, y]], c, 2), T((x0 + x1) / 2, y + 30, s, 28, c)]
def dim_v(x, y0, y1, s, c):
    return [L([[x - 12, y0], [x + 12, y0]], c, 3), L([[x - 12, y1], [x + 12, y1]], c, 3), L([[x, y0], [x, y1]], c, 2), T(x - 60, (y0 + y1) / 2, s, 28, c)]
FILL = [40, 46, 60]
# 1 window size
m1 = [R([250, 150, 650, 430], LINE, 6, FILL), L([[420, 150], [470, 150]], RED, 12), T(445, 100, "chhoti si khidki", 30, RED),
      T(450, 290, "bedroom", 34, DIM), T(450, 50, "size ka koi rule nahi?", 38, WHITE)]
f1 = [R([250, 170, 610, 440], LINE, 6, FILL), L([[340, 170], [520, 170]], GOLD, 14), T(430, 120, "khidki", 28, GOLD),
      T(430, 300, "3 m x 4 m = 12 sq m", 32, WHITE), T(430, 345, "khidki min 1.2 sq m", 32, GOLD),
      T(450, 50, "khidki >= 1/10 floor area", 40, GOLD)] + dim_h(470, 250, 610, "4 m", DIM)[:3] + \
     [T(760, 220, "garam + nami", 26, BLUE), T(760, 255, "wala ilaaka:", 26, BLUE), T(760, 295, "1/6", 40, BLUE)]
# 2 depth 7.5 m
m2 = [R([80, 180, 820, 400], LINE, 6, FILL), L([[80, 240], [80, 340]], RED, 12)] + \
     [A([100, 290 + dy], [700, 290 + dy * 1.6], RED, 3) for dy in (-40, 0, 40)] + \
     [T(450, 60, "ek khidki = poora kamra roshan?", 36, WHITE), T(450, 440, "12 m lamba kamra", 30, RED)]
f2 = [R([80, 180, 820, 400], LINE, 6, FILL), ["rect", [80, 180, 543, 400], GOLD, 0, [92, 80, 40]], H([543, 180, 820, 400], DIM),
      R([80, 180, 820, 400], LINE, 6, None), L([[80, 240], [80, 340]], GOLD, 12),
      T(310, 290, "roshan maana", 30, GOLD), T(682, 290, "nahi", 34, RED)] + dim_h(430, 80, 543, "7.5 m", GOLD) + \
     [T(450, 60, "khidki se 7.5 m tak hi lit", 38, GOLD), T(450, 110, "usse door: aur khidki chahiye", 28, WHITE)]
# 3 bathroom
m3 = [R([300, 160, 600, 430], LINE, 8, FILL), ["circle", [380, 360, 32], LINE, 3], R([500, 190, 580, 260], LINE, 3),
      T(450, 120, "chaaron taraf band", 30, RED), T(450, 50, "bathroom ko khidki? na", 38, WHITE)]
f3 = [H([620, 150, 860, 440], DIM), T(740, 395, "bahar", 30, BLUE), T(740, 428, "ki hawa", 30, BLUE),
      R([300, 170, 620, 440], LINE, 8, FILL), L([[620, 230], [620, 320]], GOLD, 14), T(500, 220, "ventilator", 26, GOLD),
      ["circle", [380, 380, 30], LINE, 3],
      A([840, 200], [660, 245], BLUE, 4), A([600, 290], [470, 320], BLUE, 3), A([660, 300], [840, 330], BLUE, 4),
      T(450, 50, "ek deewar bahar ki hawa pe", 36, GOLD), T(450, 100, "+ khidki / ventilator", 32, WHITE)]
spec = {"ep": 8, "id": "mf08", "title": "Khidki aur hawa ke 3 myths", "hue": [55, 40, 55], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Khidki size ka rule nahi?", "myth": "Khidki chhoti ho ya badi, koi rule nahi",
                   "fact": "Khidki (darwaze chhod ke) kam se kam floor area ka 1/10. Garam-nami wale ilaake mein 1/6",
                   "src": "MBBL 2016 Cl 4.30.1.1", "myth_d": m1, "fact_d": f1},
                  {"short": "Ek khidki, lamba kamra?", "myth": "Ek khidki se poora lamba kamra roshan ho jaata hai",
                   "fact": "Khidki se 7.5 m se door wala hissa roshan nahi maana jaata. Wahan aur khidki chahiye",
                   "src": "MBBL 2016 Cl 4.30.1.3", "myth_d": m2, "fact_d": f2},
                  {"short": "Bathroom bina khidki?", "myth": "Bathroom ko khidki ki zaroorat nahi",
                   "fact": "Bathroom / WC ki kam se kam ek deewar bahar ki hawa pe khule, khidki ya ventilator ke saath",
                   "src": "MBBL 2016 Cl 4.5.3", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Room size ke 3 myths",
        "comment": "Apne bedroom ka size aur khidki ka size likho, hum 1/10 rule check karenge 🪟👇",
        "sources": ["Model Building Bye-Laws 2016 (MoHUA/TCPO), Cl 4.30.1.1, 4.30.1.2, 4.30.1.3 (lighting and ventilation), Cl 4.5.3 (bathrooms and WC) (mohua.gov.in)",
                    "theconstructor.org: Lighting and ventilation requirements of rooms (1/10 dry hot, 1/6 wet hot, 7.5 m)"],
        "yt_title": "Khidki Kitni Badi Honi Chahiye? 1/10 Rule | Window Ke 3 Myths | Myth vs Fact Ep 08 #shorts",
        "tags": ["window size", "window size rule", "lighting and ventilation", "building bye laws", "1/10 floor area", "natural light", "bathroom ventilation",
                 "house construction tips", "home design", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf08.json", "w"), indent=1, ensure_ascii=False)
print("ok")
