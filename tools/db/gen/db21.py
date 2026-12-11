"""Builds tools/db/specs/db21.json (Grid lines ki 3 galtiyan, silent). Facts: pipeline/research/db21.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
def dash(p0, p1, c, w, on=26, gap=12, dot=True):
    """dash-dot centre line from p0 to p1 (axis aligned)"""
    out = []; (x0, y0), (x1, y1) = p0, p1
    n = max(abs(x1 - x0), abs(y1 - y0)); dx, dy = (x1 - x0) / n, (y1 - y0) / n; t = 0
    while t < n:
        e = min(t + on, n); out.append(L([[x0 + dx * t, y0 + dy * t], [x0 + dx * e, y0 + dy * e]], c, w)); t = e + gap
        if dot and t < n:
            out.append(L([[x0 + dx * t, y0 + dy * t], [x0 + dx * min(t + 4, n), y0 + dy * min(t + 4, n)]], c, w)); t += 4 + gap
    return out
def bub(x, y, s, c=GOLD, r=34): return [C(x, y, r, c, 4), T(x, y - 26, s, 36, c)]
def col(x, y, h=26, c=LINE): return [R([x - h, y - h, x + h, y + h], c, 4, PAPER), HATCH([x - h, y - h, x + h, y + h], DIM)]
# 1 grid on column face vs centre line
m1 = col(300, 280) + col(600, 280) + [L([[274, 140], [274, 430]], RED, 4), L([[574, 140], [574, 430]], RED, 4)] + bub(274, 110, "1", RED) + bub(574, 110, "2", RED) + [
      T(450, 0, "Grid column ke kinare pe", 44, DIM), T(450, 470, "site pe column khisak gaya", 40, RED)]
f1 = col(300, 280) + col(600, 280) + dash([300, 150], [300, 430], GOLD, 4) + dash([600, 150], [600, 430], GOLD, 4) + bub(300, 110, "1") + bub(600, 110, "2") + [
      L([[300, 380], [600, 380]], GOLD, 4), L([[300, 366], [300, 394]], GOLD, 4), L([[600, 366], [600, 394]], GOLD, 4), T(450, 330, "3600 c/c", 36, GOLD),
      T(450, 0, "Grid = column ka centre line", 44, GREEN)]
# 2 letters incl I and O
row = ["H", "I", "N", "O"]; m2 = [T(450, 0, "Grid letters: ...H I ... N O ...", 44, DIM)]
for i, s in enumerate(row):
    x = 180 + i * 180; bad = s in ("I", "O"); m2 += bub(x, 200, s, RED if bad else LINE, 48) + dash([x, 250], [x, 380], DIM, 3)
m2 += [T(360, 400, "I = 1 ?", 40, RED), T(720, 400, "O = 0 ?", 40, RED)]
row2 = ["H", "J", "N", "P"]; f2 = [T(450, 0, "I aur O skip: 1 aur 0 jaise dikhte", 40, GREEN)]
for i, s in enumerate(row2):
    x = 180 + i * 180; f2 += bub(x, 200, s, GOLD, 48) + dash([x, 250], [x, 380], DIM, 3)
f2 += [T(450, 400, "...H J K...  /  ...N P Q...", 38, GOLD)]
# 3 extra column gets next letter
def grid3(names, cols, c):
    g = []
    for x, s in zip((200, 450, 700), names): g += dash([x, 170], [x, 430], DIM, 3) + bub(x, 130, s, c)
    for x in cols: g += col(x, 300)
    return g
m3 = []
for x, s in ((200, "1"), (450, "2"), (700, "3")):
    m3 += dash([x, 170], [x, 430], RED if s == "2" else DIM, 3) + bub(x, 130, s, RED if s == "2" else LINE)
m3 += col(200, 300) + col(450, 300, c=RED) + col(700, 300) + [T(450, 0, "Beech mein naya column aaya", 44, DIM), T(450, 470, "purane 2, 3 ka naam badal diya", 38, RED)]
f3 = []
for x, s, c in ((200, "1", LINE), (450, "1a", GOLD), (700, "2", LINE)):
    f3 += dash([x, 170], [x, 430], GOLD if s == "1a" else DIM, 3) + bub(x, 130, s, c)
f3 += col(200, 300) + col(450, 300, c=GOLD) + col(700, 300) + [T(450, 0, "Naam: 1a ya B1, series same", 44, GREEN)]
spec = dict(DB, **{"ep": 21, "id": "db21", "title": "Grid lines ki 3 galtiyan",
        "hook": ["Grid mein 'I' kyun nahi hota?", "Grid lines ki 3 galtiyan"],
        "myths": [{"short": "Kinare pe grid", "myth": "Grid line column ke kinare se kheencho",
                   "fact": "Column grid aam taur pe column ka CENTRE line hota hai, aur spacing c/c (centre to centre) likhte hain",
                   "src": "studiomatrx; archinect", "myth_d": m1, "fact_d": f1},
                  {"short": "I aur O", "myth": "Letters A se Z tak sab chalte hain",
                   "fact": "Grid letters mein I aur O skip karte hain, kyunki ye 1 aur 0 jaise padhe jaate hain",
                   "src": "one-to-one CD checklist; faidtech", "myth_d": m2, "fact_d": f2},
                  {"short": "Extra column", "myth": "Beech mein column aaya to agla number de do",
                   "fact": "Beech wale extra column ko sub-grid naam do (jaise 1a ya B1), baaki series mat badlo",
                   "src": "one-to-one CD checklist; faidtech", "myth_d": m3, "fact_d": f3}],
        "note": "Note: letters kis side aur numbers kis side, ye office ya structure consultant ke standard se badalta hai; ek project mein ek hi system rakho.",
        "end": ["Tumhari sheet mein", "kaunsi galti thi?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Door-window schedule",
        "comment": "Grid letters mein I aur O ke alawa aur kaunsa letter confuse karta hai? 👇 (Working drawing wale dost ko bhejo)",
        "sources": ["studiomatrx.org, Understanding column layout drawings (grid lines are centre lines not faces; spacing c/c, e.g. 3600 c/c; bubble/grid head)",
                    "one-to-one-design CD checklist, Column reference grids (avoid I and O; extra columns as 2a or B1)",
                    "faidtech grid-line standard (O and I not used; secondary grids X.#)",
                    "cadsetterout.com, Grid reference frame (I and O not used, confused with 1 and 0)",
                    "archinect forum, Gridline labelling standards (offices differ; consistency within a project)"],
        "yt_title": "Grid Lines Kaise Banayein? 3 Galtiyan | Drawing Basics Ep 21 #shorts",
        "tags": ["grid lines", "column grid", "working drawing", "column layout", "structural grid", "architecture drawing", "autocad",
                 "drawing basics", "barch", "architecture student", "civil engineering", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db21.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
