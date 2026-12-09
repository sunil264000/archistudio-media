"""Builds tools/mf/specs/mf03.json (Sariya ke 3 myths). Facts: pipeline/research/mf03.md"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
ST = [150, 160, 175]; RUST = [170, 85, 40]; CON = [95, 100, 110]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w=4): return ["arrow", p0, p1, c, w]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w] if f is None else ["circle", [x, y, r], c, w, f]
def bar(y, x0=120, x1=780, col=ST, ribs=True):
    P = [R([x0, y - 14, x1, y + 14], LINE, 2, col)]
    if ribs: P += [L([[x, y - 14], [x + 14, y + 14]], [110, 118, 130], 3) for x in range(x0 + 20, x1 - 10, 40)]
    return P
# 1 rust: myth = rusty bar "bekaar" / or ignore; fact = loose rust + scale + oil + mud brushed off
m1 = bar(220, col=RUST) + [C(260, 215, 10, [200, 110, 50], 3, [200, 110, 50]), C(420, 228, 12, [200, 110, 50], 3, [200, 110, 50]), C(600, 212, 9, [200, 110, 50], 3, [200, 110, 50]),
     T(450, 90, "zang lagi sariya", 40, GOLD), T(450, 330, "\"bilkul bekaar\"  ya  \"chalta hai\"?", 36, WHITE), T(450, 430, "?", 90, GOLD)]
f1 = bar(150, col=RUST) + [T(450, 70, "LOOSE zang / scale / tel / mitti", 34, RED)] + bar(380, col=ST) + \
     [A([450, 200], [450, 330], GREEN, 5), T(620, 265, "wire brush", 32, GREEN), T(450, 460, "bond kamzor karne wali cheez hatao", 34, WHITE)]
# 2 more steel: congested beam section vs limit
def beam(x0, y0, w, h, n_top, n_bot, r):
    P = [R([x0, y0, x0 + w, y0 + h], LINE, 4, CON), R([x0 + 25, y0 + 25, x0 + w - 25, y0 + h - 25], [200, 200, 210], 2)]
    for k in range(n_top): P.append(C(x0 + 25 + r + k * (w - 50 - 2 * r) / max(1, n_top - 1), y0 + 25 + r, r, LINE, 2, ST))
    for k in range(n_bot): P.append(C(x0 + 25 + r + k * (w - 50 - 2 * r) / max(1, n_bot - 1), y0 + h - 25 - r, r, LINE, 2, ST))
    return P
m2 = beam(300, 110, 300, 420, 6, 7, 20) + [T(450, 60, "jitna sariya, utna strong?", 40, GOLD)]
f2 = beam(90, 110, 220, 300, 5, 6, 16) + [T(200, 60, "thoonsa hua", 34, RED), T(200, 455, "concrete ghus nahi paata", 30, RED),
      T(650, 90, "IS 456 limit", 36, GOLD), T(650, 170, "beam: max 4%", 42, WHITE), T(650, 225, "(0.04 bD)", 32, DIM), T(650, 310, "column: max 6%", 42, WHITE),
      T(650, 365, "(laps pe ~4%)", 32, DIM), T(650, 450, "design engineer karega", 30, GREEN)]
# 3 Fe500 meaning
m3 = bar(300, col=ST) + [T(450, 120, "Fe500", 90, GOLD), T(450, 420, "= 500 kg load uthayega?", 40, WHITE)]
f3 = [T(450, 50, "Fe500", 70, GOLD), T(450, 150, "500 N/mm² (MPa)", 56, WHITE),
      T(450, 215, "minimum yield / 0.2% proof stress", 32, BLUE), R([300, 270, 520, 350], LINE, 3, CON), T(410, 310, "1 mm²", 34, WHITE),
      A([700, 310], [540, 310], GREEN, 5), T(760, 310, "500 N", 38, GREEN), T(450, 410, "har mm² pe ~500 N tak, phir yield", 32, WHITE),
      T(450, 460, "bar ka load nahi, steel ki taakat", 30, DIM)]
spec = {"ep": 3, "id": "mf03", "title": "Sariya ke 3 myths", "hue": [40, 50, 70], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Zang = bekaar?", "myth": "Zang lagi sariya ya to bekaar, ya bina saaf kiye chalegi",
                   "fact": "Loose zang, scale, tel, mitti hatao (wire brush). Bond kamzor karne wali cheez nahi rehni chahiye",
                   "src": "IS 456:2000 Cl 5.6.1", "myth_d": m1, "fact_d": f1},
                  {"short": "Zyada sariya = strong?", "myth": "Jitna zyada sariya, utna strong ghar",
                   "fact": "Limit hai: beam mein max 4%, column mein max 6%. Thoonsa sariya = concrete theek se nahi bharta",
                   "src": "IS 456:2000 Cl 26.5.1.1, 26.5.3.1", "myth_d": m2, "fact_d": f2},
                  {"short": "Fe500 = 500 kg?", "myth": "Fe500 matlab sariya 500 kg uthayega",
                   "fact": "500 = steel ki minimum yield strength, 500 N/mm² (MPa). Weight ka number nahi",
                   "src": "IS 1786:2008", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Plinth aur DPC ke 3 myths",
        "comment": "Tumhare ghar mein kaunsa sariya laga: Fe415, Fe500 ya Fe550? Pata nahi bhi chalega 👇",
        "sources": ["IS 456:2000 Plain and reinforced concrete (Cl 5.6.1, 26.5.1.1, 26.5.3.1; law.resource.org/pub/in/bis/S03/is.456.2000.pdf)",
                    "IS 1786:2008 High strength deformed steel bars (grade = min 0.2% proof/yield stress in N/mm²)", "infralens.in/handbook/reinforcement-limits"],
        "yt_title": "Fe500 Ka Matlab 500 Kg? Sariya Ke 3 Myths | Myth vs Fact Ep 03 #shorts",
        "tags": ["sariya", "tmt bar", "fe500", "fe500 meaning", "rusted rebar", "reinforcement limits", "is 456", "is 1786", "ghar ka construction", "house construction tips",
                 "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf03.json", "w"), indent=1, ensure_ascii=False)
print("ok")
