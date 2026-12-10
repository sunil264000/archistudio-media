"""Builds tools/mf/specs/mf17.json (Famous buildings ke 3 myths). Facts: pipeline/research/mf17.md
(Taj hands myth: Dawn/Reuters + Ebba Koch 'guides' tales', Outlook fact check; Qutub storeys: UNESCO WHC 233 + Incredible India;
Pisa: History.com + History Hit, lean began at 3rd storey, soft soil, 1990-2001 stabilised)"""
import json, math
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; SOIL = [150, 120, 90]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def H(b, c): return ["hatch", b, c]
def taj(cx, gy, c, s=1.0):  # simple Taj silhouette: plinth, body with arch, onion dome, 2 minarets
    w = 220 * s; h = 90 * s
    P = [R([cx - w / 2 - 40 * s, gy - 14 * s, cx + w / 2 + 40 * s, gy], c, 4), R([cx - w / 2, gy - 14 * s - h, cx + w / 2, gy - 14 * s], c, 4, PAPER),
         ["arc", [cx - 26 * s, gy - 14 * s - h + 20 * s, cx + 26 * s, gy - 14 * s - h + 72 * s], 180, 360, c, 3],
         L([[cx - 26 * s, gy - 14 * s - h + 46 * s], [cx - 26 * s, gy - 14 * s]], c, 3), L([[cx + 26 * s, gy - 14 * s - h + 46 * s], [cx + 26 * s, gy - 14 * s]], c, 3)]
    top = gy - 14 * s - h
    P += [["arc", [cx - 62 * s, top - 100 * s, cx + 62 * s, top + 30 * s], 180, 360, c, 5]]
    for mx in (cx - w / 2 - 30 * s, cx + w / 2 + 30 * s):
        P += [R([mx - 7 * s, top - 40 * s, mx + 7 * s, gy - 14 * s], c, 3)]
    return P
def tower(cx, gy, n, sh, w, ang, cols, lab=None, lx=None):
    """n storeys of height sh, width w, tilted ang deg about base centre; cols per storey."""
    a = math.radians(ang); P = []
    def pt(x, y): return [round(cx + x * math.cos(a) + y * math.sin(a), 1), round(gy - y * math.cos(a) + x * math.sin(a), 1)]
    for i in range(n):
        ww = w * (1 - 0.06 * i); y0, y1 = i * sh, (i + 1) * sh
        P.append(L([pt(-ww / 2, y0), pt(ww / 2, y0), pt(ww / 2, y1), pt(-ww / 2, y1), pt(-ww / 2, y0)], cols[i], 4))
    return P, pt
# 1 Taj hands
m1 = taj(300, 470, LINE, 1.45) + [L([[60, 470], [560, 470]], DIM, 3), C(720, 290, 75, RED, 6), L([[667, 237], [773, 343]], RED, 7), T(720, 410, "haath?", 30, RED),
      T(450, 60, "Taj ke baad kaarigaron ke", 38, WHITE), T(450, 110, "haath kata diye gaye?", 30, RED)]
f1 = taj(230, 460, GOLD, 1.05) + [L([[50, 460], [420, 460]], DIM, 3), A([430, 340], [545, 340], GREEN, 5), R([560, 250, 850, 440], GREEN, 4, PAPER),
      T(705, 305, "Shahjahanabad", 30, GREEN), T(705, 350, "(Delhi)", 26, WHITE), T(705, 395, "agla project", 24, DIM),
      T(450, 60, "Koi record nahi, sirf guides ki kahani", 34, GOLD), T(450, 110, "37 architects ke naam records mein", 28, WHITE)]
# 2 Qutub one king
qp, _ = tower(400, 470, 5, 56, 140, 0, [RED] * 5)
m2 = qp + [L([[180, 470], [620, 470]], DIM, 3), T(680, 330, "1 baadshah?", 34, RED), T(450, 60, "Qutub Minar ek hi baadshah", 38, WHITE), T(450, 110, "ne banwaya", 30, RED)]
qc = [BLUE, GOLD, GOLD, GREEN, GREEN]
qf, _ = tower(290, 470, 5, 56, 140, 0, qc)
f2 = qf + [L([[150, 470], [430, 470]], DIM, 3), T(620, 442, "1: Aibak (1199)", 30, BLUE), A([480, 442], [375, 442], BLUE, 3),
           T(620, 358, "2-3: Iltutmish", 30, GOLD), A([500, 358], [375, 358], GOLD, 3),
           T(620, 245, "4-5: Firuz Shah", 30, GREEN), A([500, 245], [365, 245], GREEN, 3), T(620, 285, "(bijli girne ke baad)", 22, DIM),
           T(450, 60, "Kai baadshah, kai sadiyan", 38, GOLD), T(450, 110, "72.5 m, 5 manzil", 28, WHITE)]
# 3 Pisa on purpose
pp, _ = tower(400, 470, 7, 40, 110, 6, [LINE] * 7)
m3 = pp + [L([[180, 470], [620, 470]], DIM, 3), T(690, 300, "design hi", 32, RED), T(690, 340, "aisa tha?", 32, RED),
      T(450, 60, "Pisa ki minar jaan-boojh", 38, WHITE), T(450, 110, "ke tedhi banayi", 30, RED)]
fp, pt = tower(430, 400, 3, 60, 120, 7, [GOLD] * 3)
f3 = [R([90, 400, 620, 470], SOIL, 3, [70, 60, 50]), H([94, 404, 616, 466], SOIL), T(215, 435, "naram mitti", 24, WHITE), T(215, 462, "(clay + ret)", 18, WHITE)] + fp + [
      A([520, 380], [520, 450], RED, 5), T(745, 250, "3rd manzil pe", 30, GOLD), T(745, 290, "hi jhuk gayi", 30, GOLD),
      T(745, 360, "1990-2001: mitti", 26, GREEN), T(745, 395, "nikaal ke stable", 26, GREEN),
      T(450, 60, "Galti thi: mitti beth gayi", 38, GOLD), T(450, 110, "neev kamzor, zameen naram", 28, WHITE)]
spec = {"ep": 17, "id": "mf17", "title": "Famous buildings ke 3 myths", "hue": [40, 30, 20], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Taj ke haath?", "myth": "Shah Jahan ne Taj ke kaarigaron ke haath kata diye",
                   "fact": "Koi historical record nahi. Historian Ebba Koch ise 'guides ki kahani' kehti hain",
                   "src": "Ebba Koch via Reuters; Outlook fact check", "myth_d": m1, "fact_d": f1},
                  {"short": "Qutub = 1 raja?", "myth": "Qutub Minar ek hi baadshah ne banwaya",
                   "fact": "Aibak ne 1199 mein sirf pehli manzil banayi. Iltutmish ne aage badhaya, Firuz Shah ne upar ki 2 manzil",
                   "src": "UNESCO WHC 233; Incredible India", "myth_d": m2, "fact_d": f2},
                  {"short": "Pisa design?", "myth": "Pisa ki minar jaan-boojh ke tedhi banayi gayi",
                   "fact": "Galti thi! 3rd manzil banate hi naram mitti beth gayi. 1990-2001 mein mitti nikaal ke stable ki",
                   "src": "History.com; History Hit", "myth_d": m3, "fact_d": f3}],
        "note": "Note: history ke facts UNESCO, Govt of India aur published historians se; guides ki kahaniyan aksar records se match nahi karti.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Seelan (dampness) ke 3 myths",
        "comment": "Guide ne tumhe kaunsi kahani sunayi thi jo baad mein galat nikli? Comment karo 👇 (Jo history lover hai use bhejo)",
        "sources": ["Reuters via Dawn, 'History: the Taj Mahal's macabre myth' (dawn.com/news/1667195): no evidence for the hands-cutting story; Mughal architecture historian Ebba Koch calls such stories 'guides' tales' (The Complete Taj Mahal and the Riverfront Gardens of Agra)",
                    "Outlook India fact check on Taj Mahal myths: no historical evidence; records list 37 architects; workers went on to build Shahjahanabad (Delhi)",
                    "UNESCO World Heritage List No. 233, Qutb Minar and its Monuments: begun by Qutbu'd-Din Aibak, 72.5 m, Firuz Shah Tughluq replaced the uppermost storey by two, repairs by Sikandar Lodi",
                    "Incredible India (Ministry of Tourism): Aibak began the tower in 1199 and built the first level, Iltutmish added three more",
                    "History.com, 'Why does the Leaning Tower of Pisa lean?': lean began at the third of eight storeys as the foundation on clay, sand and shells settled; closed 1990, soil removed + counterweights, reopened 2001",
                    "History Hit, 'Why does the Leaning Tower of Pisa lean?': lean unplanned, weak foundation on unstable sub-soil, soil removed under the north side, reopened 2001"],
        "yt_title": "Taj Mahal, Qutub Minar, Pisa: 3 Famous Myths Busted | Myth vs Fact Ep 17 #shorts",
        "tags": ["taj mahal myth", "taj mahal hands cut", "qutub minar history", "leaning tower of pisa", "why pisa tower leans", "architecture history",
                 "indian history", "myth vs fact", "architecture student", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf17.json", "w"), indent=1, ensure_ascii=False)
print("ok")
