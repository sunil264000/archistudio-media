"""Builds tools/mf/specs/mf33.json (Cement ke 3 myths). Facts: pipeline/research/mf33.md
(JK Cement 43 vs 53 grade; storage loss table Gharpedia / Civil Engineering Blog; IS 456:2000 Table 5 water-cement ratio)."""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; BAG = [150, 140, 122]; BRICK = [176, 92, 66]; WATER = [80, 150, 220]; CONC = [138, 146, 158]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def bag(x, y, w, h, s, col=BAG, tc=WHITE, sub=None, fs=58):
    """cement bag: body, folded top and stitch line"""
    out = [R([x, y, x + w, y + h], LINE, 4, col), R([x + 12, y - 22, x + w - 12, y], LINE, 3, col), L([[x + 18, y - 10], [x + w - 18, y - 10]], LINE, 2),
           T(x + w / 2, y + h * (0.26 if fs > 50 else 0.18), s, fs, tc)]
    if sub: out.append(T(x + w / 2, y + h * (0.66 if fs > 50 else 0.58), sub, 30, tc))
    return out
def bricks(x, y, w, h, n=5):
    out = [R([x, y, x + w, y + h], LINE, 3, BRICK)]; rh = h / n
    for k in range(n):
        if k: out.append(L([[x, y + k * rh], [x + w, y + k * rh]], LINE, 2))
        for j in range(1, 4):
            xx = x + (j - (0.5 if k % 2 else 0)) * w / 3
            if x + 4 < xx < x + w - 4: out.append(L([[xx, y + k * rh], [xx, y + (k + 1) * rh]], LINE, 2))
    return out
# 1 grade: 53 everywhere -> choose by job
m1 = bag(210, 190, 170, 220, "43", sub="grade") + bag(520, 190, 170, 220, "53", col=[176, 112, 92], sub="grade") + [
      T(450, 265, "<", 90, RED), T(450, 40, "53 bada number hai na?", 44, DIM), T(450, 480, "to sab jagah 53?", 46, RED)]
f1 = bag(105, 120, 140, 170, "43", sub="/ PPC", fs=50) + [A([250, 200], [330, 200], GOLD, 5)] + bricks(345, 110, 130, 190) + [R([475, 110, 492, 300], LINE, 2, CONC),
      T(300, 335, "plaster + chinai", 38, GOLD)] + \
     bag(555, 120, 140, 170, "53", col=[176, 112, 92], sub="OPC", fs=50) + [A([700, 200], [752, 200], WHITE, 5), R([770, 110, 800, 300], LINE, 3, CONC), R([760, 96, 868, 126], LINE, 3, CONC), R([828, 126, 858, 300], LINE, 3, CONC),
      T(715, 335, "heavy RCC", 38, WHITE), T(450, 20, "Kaam dekh ke grade chuno", 42, GREEN), T(450, 440, "53 mein garmi zyada,", 40, WHITE), T(450, 495, "plaster mein daraar ka risk", 40, GOLD)]
# 2 storage: one year old bag -> strength left by age
m2 = bag(340, 170, 220, 260, "1 saal", sub="godown mein") + [T(450, 40, "Band bori hai, kharab kaise?", 44, DIM), T(450, 485, "hawa ki nami bori mein jaati hai", 40, RED)]
f2 = [T(450, 8, "28 din ki takat, kitni bachi (%)", 40, GREEN), L([[90, 440], [810, 440]], LINE, 4)]
for k, (lab, hi, lo) in enumerate((("fresh", 100, 100), ("3 mahine", 80, 70), ("6 mahine", 70, 60), ("1 saal", 60, 50))):
    x = 120 + k * 178; yh, yl = 440 - hi * 3.1, 440 - lo * 3.1; c = [70, 170, 120] if k == 0 else ([196, 160, 70] if k < 3 else [196, 88, 82])
    f2 += [R([x, yl, x + 96, 440], LINE, 3, c)]
    if hi != lo: f2 += [R([x, yh, x + 96, yl], LINE, 2, [90, 98, 116])]
    f2 += [T(x + 48, yh - 48, str(hi) if hi == lo else f"{lo}-{hi}", 38, WHITE if k == 0 else GOLD), T(x + 48, 456, lab, 32, WHITE)]
# 3 water: more water = easy -> w/c limit, 25 l per 50 kg bag at 0.50
m3 = [["poly", [[210, 430], [280, 372], [372, 330], [470, 322], [575, 352], [650, 392], [705, 430]], LINE, 4, CONC], ["poly", [[588, 118], [706, 160], [672, 262], [560, 214]], LINE, 4, WATER],
      L([[560, 214], [522, 262], [500, 322]], WATER, 12), L([[574, 222], [540, 272], [520, 326]], WATER, 8), L([[330, 372], [420, 360], [520, 366]], WATER, 4), L([[280, 400], [430, 392], [600, 402]], WATER, 4),
      T(450, 40, "Thoda aur paani, aaram se behega", 42, DIM), T(450, 480, "kaam aasan, concrete kamzor", 42, RED)]
f3 = bag(170, 150, 170, 210, "50 kg", sub="1 bori", fs=52) + [T(430, 215, ":", 90, GOLD), R([520, 170, 700, 360], LINE, 4, PAPER), R([524, 215, 696, 356], WATER, 2, WATER), T(610, 250, "25 L", 58, WHITE), T(610, 122, "paani", 36, BLUE),
      T(450, 20, "Paani naap ke: w/c ratio", 42, GREEN), T(450, 420, "0.55 | 0.50 | 0.45", 48, GOLD), T(450, 490, "mild | moderate | severe", 36, WHITE)]
spec = {"ep": 33, "id": "mf33", "title": "Cement ke 3 myths", "hue": [30, 34, 44], "hook": ["Cement pe ye 3 baatein...", "Sab galat"],
        "myths": [{"short": "53 hi best?", "myth": "53 grade sabse strong hai, to har jagah wahi",
                   "fact": "Plaster aur chinai mein 43 grade ya PPC behtar. 53 mein garmi aur daraar ka risk zyada",
                   "src": "JK Cement, 43 vs 53 grade", "myth_d": m1, "fact_d": f1},
                  {"short": "Purana cement?", "myth": "Band bori saal bhar rakho, kuch nahi hota",
                   "fact": "3 mahine mein 20-30% takat kam, 1 saal mein 40-50%. 3 mahine se purana ho to test karao",
                   "src": "Gharpedia; Civil Engineering Blog", "myth_d": m2, "fact_d": f2},
                  {"short": "Paani zyada?", "myth": "Paani badhao, concrete aaram se bharega",
                   "fact": "IS 456: w/c 0.50 matlab 50 kg bori pe max 25 litre paani. Zyada paani = kam takat",
                   "src": "IS 456:2000 Table 5", "myth_d": m3, "fact_d": f3}],
        "note": "Note: 0.55 / 0.50 / 0.45 RCC ke max free water-cement ratio hain (mild / moderate / severe exposure, IS 456 Table 5). 25 litre mein ret ki nami bhi ginti hai. Behne wala concrete chahiye to paani nahi, admixture ya sahi mix design. Storage loss nami aur godown ke hisaab se badalta hai.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: AAC block ke 3 myths",
        "comment": "Tumhari site pe paani naap ke daalte hain ya andaaze se? Likho 👇 (Site wale dost ko bhejo)",
        "sources": ["JK Cement, Difference between 43 grade and 53 grade cement: 53 grade has higher heat of hydration and a higher crack risk if curing is poor; for plastering and masonry work 43 grade cement is preferred to reduce cracking risk",
                    "Gharpedia, How long does cement last: reduction in strength 20-30 % at 3 months, 30-40 % at 6 months, 40-50 % at 12 months; use within 3 months of manufacture",
                    "Civil Engineering Blog, Effect of storage on strength of cement: relative strength at 28 days 100 % fresh, 80 % after 3 months, 70 % after 6 months, 60 % after 1 year",
                    "IS 456:2000 Table 5 (BIS): maximum free water-cement ratio for reinforced concrete 0.55 mild, 0.50 moderate, 0.45 severe and very severe, 0.40 extreme"],
        "yt_title": "53 Grade Cement Har Jagah? Cement ke 3 Myths | Myth vs Fact Ep 33 #shorts",
        "tags": ["cement", "43 grade cement", "53 grade cement", "PPC cement", "water cement ratio", "IS 456", "cement storage", "concrete",
                 "myth vs fact", "civil engineering", "architecture", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf33.json", "w"), indent=1, ensure_ascii=False)
print("ok")
