"""Builds tools/db/specs/db28.json (Elevation ki 3 galtiyan, silent). Facts: pipeline/research/db28.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SKY = [44, 52, 70]
def house(x0=250, gy=430, w=400, h=250, c=LINE, wo=4, wd=3, wg=4, fill=PAPER, ground=True):
    """front elevation of a small two-bay house: wo outline, wd details, wg ground line width"""
    t = gy - h
    o = [R([x0, t, x0 + w, gy], c, wo, fill), R([x0 - 18, t - 22, x0 + w + 18, t], c, wo, fill)]                       # wall + parapet slab
    o += [R([x0 + 150, gy - 150, x0 + 235, gy], c, wd, SKY), C(x0 + 222, gy - 72, 4, c, wd)]                          # door
    for wx in (x0 + 36, x0 + 280):
        o += [R([wx, gy - 160, wx + 84, gy - 76], c, wd, SKY), L([[wx + 42, gy - 160], [wx + 42, gy - 76]], c, wd), R([wx - 10, gy - 176, wx + 94, gy - 166], c, wd, fill)]
    o += [R([x0 + 140, gy - 12, x0 + 245, gy], c, wd, fill)]
    if ground: o += [L([[x0 - 110, gy], [x0 + w + 110, gy]], c, wg)]
    return o
# 1 side wall drawn in an elevation -> flat, straight from the front
dx, dy = 105, -62
m1 = [["poly", [[650, 180], [650 + dx, 180 + dy], [650 + dx, 430 + dy], [650, 430]], RED, 5, [92, 52, 60]], L([[650 + dx, 430 + dy], [650, 430]], RED, 5)] + house() + [
      T(420, 30, "Side ki deewar bhi dikha di", 42, DIM), T(450, 480, "ye elevation nahi, 3D view hai", 42, RED)]
f1 = house(c=LINE) + [L([[250, 430], [250, 505]], GOLD, 3), L([[650, 430], [650, 505]], GOLD, 3), A([450, 490], [256, 490], GOLD, 4), A([450, 490], [644, 490], GOLD, 4),
      T(450, 30, "Bilkul saamne se, flat", 44, GREEN), T(450, 508, "asli chaudai, asli oonchai", 40, GOLD)]
# 2 same line weight -> hierarchy
m2 = house(wo=3, wd=3, wg=3) + [T(450, 30, "Har line ek jaisi moti", 44, DIM), T(450, 480, "drawing flat lagti hai", 42, RED)]
f2 = house(c=WHITE, wo=6, wd=2, wg=13) + [T(450, 30, "Moti se patli: 3 level", 44, GREEN), T(450, 455, "1. Ground line   2. Outline", 38, GOLD), T(450, 508, "3. Khidki, texture: sabse patli", 38, WHITE)]
# 3 title only "front" -> compass direction of the face
m3 = house(gy=400, h=220) + [T(450, 30, "Title: FRONT ELEVATION", 44, DIM), T(450, 462, "kaunsi disha? kisko pata", 42, RED)]
f3 = [R([330, 190, 570, 340], LINE, 5, PAPER), T(450, 238, "plan", 36, DIM), L([[330, 190], [570, 190]], GOLD, 12),
      A([450, 96], [450, 176], GOLD, 6), C(450, 78, 16, GOLD, 5), T(648, 58, "tum yahan khade", 36, GOLD),
      A([200, 340], [200, 170], WHITE, 6), T(200, 112, "N", 50, WHITE), T(450, 372, "NORTH ELEVATION", 48, GREEN),
      T(450, 448, "jis taraf deewar ka muh,", 40, WHITE), T(450, 500, "wahi naam", 40, GOLD)]
spec = dict(DB, **{"ep": 28, "id": "db28", "title": "Elevation ki 3 galtiyan",
        "hook": ["Elevation banayi, sir ne kaat di?", "Elevation ki 3 galtiyan"],
        "myths": [{"short": "Side bhi dikhayi", "myth": "Elevation mein side ki deewar bhi thodi dikha do",
                   "fact": "Elevation flat hoti hai (orthographic): na perspective, na side ki deewar, sab asli size mein",
                   "src": "Designing Buildings Wiki, Elevations", "myth_d": m1, "fact_d": f1},
                  {"short": "Ek jaisi line", "myth": "Poori elevation ek hi pen se bana do",
                   "fact": "Ground line aur outline sabse moti, khidki-darwaze medium, texture sabse patla",
                   "src": "ISBE drafting unit; Univ. of Memphis", "myth_d": m2, "fact_d": f2},
                  {"short": "Sirf FRONT likha", "myth": "Title mein FRONT ELEVATION likh do, kaafi hai",
                   "fact": "Naam disha se: jis taraf deewar ka muh hai. North wali deewar = NORTH ELEVATION",
                   "src": "UAA AET121; Multiview projection (Wikipedia)", "myth_d": m3, "fact_d": f3}],
        "note": "Note: north elevation dekhte waqt tum khud south ki taraf dekh rahe hote ho, isi pe sabse zyada confusion hoti hai. Elevation pe levels bhi likho: plinth, sill, lintel, slab, parapet, sab +0.00 se.",
        "end": ["Agli sheet se pehle", "ye 3 check karna"], "ask": "Save karo, elevation banate waqt kaam aayega", "next": "Next: Site analysis ki 3 galtiyan",
        "comment": "Tumse kaunsi galti hoti hai: 1, 2 ya 3? Likho 👇 (Batchmate ko bhejo)",
        "sources": ["Designing Buildings Wiki, Elevations: an elevation is an orthographic projection of a face of the building; there is no foreshortening or perspective",
                    "Illinois State Board of Education, TEE 600077 (drafting unit): the ground line, the outline of a building and the outline of a section cut are the thickest lines; light lines show details within a material",
                    "University of Memphis, Department of Architecture, Drawing standards (after Ching): line weight shows depth in an elevation; heaviest pen for section cuts and ground lines",
                    "University of Alaska Anchorage, AET 121 Exterior elevations: elevations are titled by the compass side of the building; the viewer looks south to see the north elevation",
                    "Wikipedia, Multiview orthographic projection: the north elevation is the side that most closely faces true north"],
        "yt_title": "Elevation Mein Ye 3 Galtiyan Mat Karna | Drawing Basics Ep 28 #shorts",
        "tags": ["elevation drawing", "architectural elevation", "north elevation", "line weight", "how to draw elevation", "orthographic projection",
                 "architecture drawing", "drawing basics", "barch", "architecture student", "civil engineering", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db28.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
