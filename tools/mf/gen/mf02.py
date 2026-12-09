"""Builds tools/mf/specs/mf02.json (Eent aur deewar ke 3 myths). Facts: pipeline/research/mf02.md"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
BR = [170, 82, 55]; MO = [150, 150, 150]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w=4): return ["arrow", p0, p1, c, w]
def wall(x0, y0, cols, rows, bw, bh, j, sun=False):
    P = []
    for r in range(rows):
        off = (bw + j) / 2 if r % 2 else 0; y = y0 + r * (bh + j)
        P.append(R([x0, y - j, x0 + cols * (bw + j) - j, y], MO, 1, MO))
        for c in range(cols + (1 if r % 2 else 0)):
            xa = x0 + c * (bw + j) - off; xb = xa + bw
            xa, xb = max(xa, x0), min(xb, x0 + cols * (bw + j) - j)
            if xb - xa > 10: P.append(R([xa, y, xb, y + bh], LINE, 2, BR))
    return P
# 1 soaking
m1 = [R([250, 120, 650, 240], LINE, 4, BR), T(450, 160, "sookhi eent", 36, WHITE), R([230, 240, 670, 280], LINE, 3, MO), T(450, 300, "sookhi eent = mortar zyada pakdega?", 34, GOLD), T(450, 380, "?", 90, GOLD)]
f1 = [R([40, 150, 380, 420], BLUE, 4, [30, 60, 100]), R([90, 250, 330, 320], LINE, 2, BR), R([90, 330, 330, 400], LINE, 2, BR),
      L([[60, 200], [110, 185], [160, 200], [210, 185], [260, 200], [310, 185], [360, 200]], BLUE, 3), T(210, 80, "~4 ghante bhigo", 36, BLUE),
      R([500, 160, 860, 280], LINE, 4, BR), R([480, 280, 880, 330], LINE, 3, MO), T(680, 200, "sookhi eent", 32, WHITE),
      A([560, 320], [560, 250], RED, 4), A([680, 320], [680, 250], RED, 4), A([800, 320], [800, 250], RED, 4), T(680, 360, "mortar ka paani choos li", 32, RED), T(680, 410, "= kamzor jod", 34, RED)]
# 2 joint thickness
m2 = wall(150, 140, 4, 4, 140, 60, 34) + [T(450, 60, "mota masala = mazboot?", 38, GOLD)]
f2 = wall(150, 140, 4, 5, 140, 60, 10) + [A([880, 120], [752, 196], GOLD, 4), T(450, 60, "joint ~10 mm (max 12 mm)", 38, GOLD),
      T(450, 500, "patla, barabar, poora bhara joint", 32, WHITE)]
# 3 curing of walls
def days(n):
    P = []
    for i in range(7):
        x = 60 + i * 115; fill = [40, 90, 150] if i < n else None
        P += [R([x, 330, x + 100, 430], LINE if fill else DIM, 3, fill), T(x + 50, 360, f"D{i + 1}", 30, WHITE if fill else DIM)]
    return P
m3 = wall(250, 60, 3, 3, 120, 50, 10) + [["circle", [800, 80, 45], GOLD, 5], T(450, 260, "deewar ko paani? zaroorat nahi", 36, WHITE)] + days(0)
f3 = wall(250, 60, 3, 3, 120, 50, 10) + [L([[220, 40], [240, 70], [220, 100], [240, 130]], BLUE, 4), L([[660, 40], [680, 70], [660, 100], [680, 130]], BLUE, 4),
      T(450, 260, "cement mortar wali deewar", 34, WHITE)] + days(7) + [T(450, 460, "7 din geela (bichhane ke 24 ghante baad se)", 30, BLUE)]
spec = {"ep": 2, "id": "mf02", "title": "Eent aur deewar ke 3 myths", "hue": [70, 40, 30], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Sookhi eent lagao?", "myth": "Sookhi eent lagao, mortar zyada pakdega", "fact": "Eent pehle bhigo do (~4 ghante). Sookhi eent mortar ka paani choos leti hai",
                   "src": "IS 2212:1991 Cl 10 · CBRI 2017", "myth_d": m1, "fact_d": f1},
                  {"short": "Mota masala = mazboot?", "myth": "Mota masala (joint) = mazboot deewar", "fact": "Joint lagbhag 10 mm. 12 mm se mota nahi",
                   "src": "IS 2212:1991 Cl 6.4.1 · CBRI 2017", "myth_d": m2, "fact_d": f2},
                  {"short": "Deewar ko curing nahi?", "myth": "Curing sirf slab ki, deewar ki nahi", "fact": "Cement mortar wali deewar: kam se kam 7 din geela rakho",
                   "src": "IS 2212:1991 Cl 11.10 · CBRI 2017", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Sariya ke 3 myths",
        "comment": "Tumhari site pe eent bhigoyi jaati hai? Haan / Nahi / Pata nahi 👇",
        "sources": ["IS 2212:1991 Brickwork code of practice (Cl 6.4.1, 10, 11.10; summary infralens.in/code/IS-2212-1991)", "CBRI Good Construction Practice 2017 (cbri.res.in)"],
        "yt_title": "Eent Bhigona Zaroori Hai? Deewar Ke 3 Myths | Myth vs Fact Ep 02 #shorts",
        "tags": ["brick masonry", "soaking bricks", "brickwork curing", "mortar joint thickness", "is 2212", "deewar construction", "ghar ka construction", "house construction tips", "civil engineering", "building construction", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf02.json", "w"), indent=1, ensure_ascii=False)
print("ok")
