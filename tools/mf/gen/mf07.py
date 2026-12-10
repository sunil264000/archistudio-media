"""Builds tools/mf/specs/mf07.json (Seedhi / staircase ke 3 myths). Facts: pipeline/research/mf07.md (MBBL 2016 Cl 4.17)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def A(p0, p1, c, w=4): return ["arrow", p0, p1, c, w]
def stair(x0, y0, r, t, n, c=LINE, w=4):
    pts = [[x0, y0]]; x, y = x0, y0
    for _ in range(n):
        y -= r; pts.append([x, y]); x += t; pts.append([x, y])
    return [L(pts, c, w)], (x, y)
def dim_v(x, y0, y1, s, c):  # vertical dimension
    return [L([[x - 12, y0], [x + 12, y0]], c, 3), L([[x - 12, y1], [x + 12, y1]], c, 3), L([[x, y0], [x, y1]], c, 2), T(x + 80, (y0 + y1) / 2, s, 30, c)]
def dim_h(y, x0, x1, s, c):
    return [L([[x0, y - 12], [x0, y + 12]], c, 3), L([[x1, y - 12], [x1, y + 12]], c, 3), L([[x0, y], [x1, y]], c, 2), T((x0 + x1) / 2, y + 34, s, 30, c)]
# 1 riser
s, _ = stair(200, 440, 80, 90, 4, RED); m1 = s + dim_v(170, 440, 360, "9 inch?", RED)[:3] + [T(90, 395, "9\"", 30, RED), T(300, 50, "oonchi seedhi, jagah bachao", 34, WHITE)]
s, _ = stair(150, 440, 55, 110, 5, LINE); f1 = s + [L([[130, 440], [130, 385]], GOLD, 3), L([[115, 440], [145, 440]], GOLD, 3), L([[115, 385], [145, 385]], GOLD, 3), T(70, 409, "R", 30, GOLD),
      T(300, 60, "riser max 190 mm", 42, GOLD), T(300, 115, "(~7.5 inch) ghar ke liye", 30, WHITE), T(700, 330, "baaki buildings:", 26, DIM), T(700, 365, "max 150 mm", 30, BLUE)]
# 2 tread
s, _ = stair(200, 430, 70, 75, 4, RED); m2 = s + [L([[200, 360], [275, 360]], RED, 3), T(237, 330, "8\"", 30, RED), ["circle", [570, 300, 60], RED, 3], T(570, 300, "pair?", 28, RED),
      T(450, 60, "8 inch tread kaafi?", 40, WHITE)]
s, _ = stair(120, 440, 55, 125, 5, LINE); f2 = s + [L([[120, 385], [245, 385]], GOLD, 4), T(182, 355, "T", 30, GOLD),
      T(300, 60, "tread min 250 mm", 42, GOLD), T(300, 115, "(~10 inch), nosing chhod ke", 30, WHITE), T(720, 360, "baaki: min 300 mm", 26, BLUE)]
# 3 flight
s, _ = stair(120, 450, 22, 34, 18, RED, 3); m3 = s + [T(560, 150, "18 seedhiyan", 36, RED), T(560, 200, "ek hi flight", 30, RED), T(450, 60, "landing? zaroorat nahi", 36, WHITE)]
s, (x, y) = stair(90, 450, 22, 30, 12, LINE, 3)
f3 = s + [L([[x, y], [x + 140, y]], GOLD, 6), T(x + 70, y + 32, "landing", 26, GOLD)]
s2, _ = stair(x + 140, y, 22, 30, 4, LINE, 3); f3 += s2
f3 += [T(260, 90, "max 12 risers / flight", 34, GOLD), L([[x + 110, y + 50], [x + 110, 450]], BLUE, 2), L([[x + 95, 450], [x + 125, 450]], BLUE, 2), L([[x + 95, y + 50], [x + 125, y + 50]], BLUE, 2),
       T(x + 250, 360, "headroom", 26, BLUE), T(x + 250, 395, "min 2.2 m", 28, BLUE), L([[60, 450], [840, 450]], DIM, 2)]
spec = {"ep": 7, "id": "mf07", "title": "Seedhi (staircase) ke 3 myths", "hue": [30, 45, 40], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Oonchi riser chalegi?", "myth": "Seedhi ki riser oonchi rakho, jagah bachegi",
                   "fact": "Ghar ki seedhi mein riser max 190 mm (~7.5 inch). Baaki buildings mein max 150 mm",
                   "src": "MBBL 2016 Cl 4.17.4.1", "myth_d": m1, "fact_d": f1},
                  {"short": "8 inch tread kaafi?", "myth": "8 inch ka tread kaafi hai, pair aa jaata hai",
                   "fact": "Ghar ki seedhi ka tread (nosing chhod ke) kam se kam 250 mm (~10 inch). Baaki buildings mein 300 mm",
                   "src": "MBBL 2016 Cl 4.17.3", "myth_d": m2, "fact_d": f2},
                  {"short": "Landing zaroori nahi?", "myth": "Ek hi flight mein jitni marzi seedhiyan, landing ki zaroorat nahi",
                   "fact": "Ek flight mein max 12 risers, phir landing. Landing ke neeche headroom kam se kam 2.2 m",
                   "src": "MBBL 2016 Cl 4.17.4", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Khidki aur hawa ke 3 myths",
        "comment": "Apne ghar ki seedhi naapo: riser kitne inch ki hai? Likho 📏👇",
        "sources": ["Model Building Bye-Laws 2016 (MoHUA/TCPO), Cl 4.17.3, 4.17.4.1, 4.17.4.2 (mohua.gov.in)",
                    "MBBL 2016 Cl 5.4.3 (high-rise: riser 0.19 m, tread 0.25 m residential, 15 risers per flight)", "NBC 2016 Part 4 (same residential riser/tread limits)"],
        "yt_title": "Seedhi Ki Riser Kitni Oonchi? Staircase Ke 3 Myths | Myth vs Fact Ep 07 #shorts",
        "tags": ["staircase", "staircase design", "riser and tread", "stair riser height", "tread width", "landing", "headroom", "building bye laws",
                 "house construction tips", "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf07.json", "w"), indent=1, ensure_ascii=False)
print("ok")
