"""Builds tools/mf/specs/mf18.json (Seelan / dampness ke 3 myths). Facts: pipeline/research/mf18.md
(coatings trap moisture: RICS isurv + SPAB TAN; health: WHO 2009 dampness & mould guidelines + CDC summary, up to 75% greater risk;
causes: BRE 'Diagnosing the causes of dampness' + BRE GR5 via Designing Buildings Wiki)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; DAMP = [96, 118, 84]; SOIL = [150, 120, 90]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def H(b, c): return ["hatch", b, c]
def wall(x0, x1, y0, y1):
    return [R([x0, y0, x1, y1], LINE, 4, PAPER), H([x0 + 4, y0 + 4, x1 - 4, y1 - 4], DIM)]
def ground(x0, x1, y):
    return [R([x0, y, x1, y + 40], SOIL, 3, [70, 60, 50]), H([x0 + 3, y + 3, x1 - 3, y + 37], SOIL)]
def drop(x, y, c):
    return [L([[x, y], [x - 9, y + 18]], c, 3), L([[x, y], [x + 9, y + 18]], c, 3), C(x, y + 24, 10, c, 3)]
# 1 waterproof paint
m1 = wall(240, 380, 150, 440) + ground(140, 520, 440) + [R([380, 150, 398, 440], BLUE, 4, BLUE),
      C(310, 395, 32, DAMP, 2, DAMP), T(660, 240, "waterproof paint", 36, BLUE), A([560, 250], [405, 250], BLUE, 4),
      T(660, 330, "seelan khatam?", 40, RED)]
f1 = wall(190, 330, 160, 440) + ground(110, 470, 440) + [R([330, 160, 346, 440], BLUE, 4, BLUE)]
for x in (225, 260, 295):
    f1 += [A([x, 430], [x, 250], ORANGE, 4)]
f1 += [L([[190, 330], [330, 330]], DIM, 2), L([[190, 235], [330, 235]], RED, 3),
       ["arc", [340, 270, 372, 310], 270, 450, RED, 4], ["arc", [340, 350, 368, 386], 270, 450, RED, 4],
       T(640, 205, "nami bahar sookh", 34, ORANGE), T(640, 243, "nahi paati", 34, ORANGE),
       T(640, 305, "paint phoolta, utarta", 32, RED), T(640, 370, "seelan aur upar", 34, RED), T(640, 405, "chadh jaati hai", 34, RED),
       T(450, 100, "Paint nami ko andar band karta hai", 38, GOLD)]
# 2 cosmetic only
m2 = wall(180, 520, 150, 460) + [C(300, 380, 55, DAMP, 2, DAMP), C(380, 410, 40, DAMP, 2, DAMP), C(440, 360, 30, DAMP, 2, DAMP),
      T(720, 290, "bas daag hai,", 40, RED), T(720, 345, "chhod do", 40, RED)]
f2 = [C(170, 300, 80, DAMP, 2, DAMP), C(120, 230, 26, [90, 110, 90], 2, [90, 110, 90]), C(225, 360, 30, [90, 110, 90], 2, [90, 110, 90]),
      T(170, 420, "seelan + fungus", 30, WHITE), A([270, 300], [360, 300], ORANGE, 5),
      ["arc", [400, 200, 520, 420], 90, 270, BLUE, 5], ["arc", [530, 200, 650, 420], 270, 450, BLUE, 5], L([[525, 160], [525, 260]], BLUE, 5),
      L([[525, 260], [470, 300]], BLUE, 4), L([[525, 260], [580, 300]], BLUE, 4),
      T(775, 245, "75%", 80, GOLD), T(775, 345, "tak zyada", 32, WHITE), T(775, 385, "risk", 32, WHITE),
      T(450, 470, "saans ki takleef + asthma", 36, RED),
      T(450, 100, "Seelan + fungus = sehat ka risk", 40, GOLD)]
# 3 one cure for all
m3 = wall(200, 340, 150, 450) + [C(270, 400, 40, DAMP, 2, DAMP), R([520, 200, 600, 380], RED, 5, PAPER), R([545, 170, 575, 200], RED, 4),
      T(560, 290, "1", 60, RED), T(750, 260, "ek ilaaj,", 40, RED), T(750, 315, "sab theek", 40, RED)]
# house section: roof slab, two walls, floor, ground
f3 = [R([150, 175, 590, 195], LINE, 4, PAPER), R([150, 195, 180, 430], LINE, 4, PAPER), R([560, 195, 590, 430], LINE, 4, PAPER),
      L([[120, 430], [620, 430]], LINE, 4)] + ground(100, 640, 432) + [
      A([60, 300], [145, 300], BLUE, 5), A([165, 470], [165, 380], ORANGE, 5),
      L([[575, 210], [575, 410]], GREEN, 4), C(575, 300, 10, GREEN, 3, GREEN)] + drop(370, 205, WHITE) + drop(420, 225, WHITE) + [
      T(80, 260, "1", 30, BLUE), T(215, 400, "2", 30, ORANGE), T(540, 300, "3", 30, GREEN), T(395, 290, "4", 30, WHITE),
      T(760, 205, "1 baarish andar", 32, BLUE), T(760, 255, "2 zameen se upar", 32, ORANGE), T(760, 305, "3 leak pipe/chhat", 32, GREEN),
      T(760, 355, "4 condensation", 32, WHITE), T(760, 390, "(bhaap, hawa band)", 26, DIM),
      T(450, 100, "Seelan ke kai raaste: pehle cause pakdo", 36, GOLD)]
spec = {"ep": 18, "id": "mf18", "title": "Seelan (dampness) ke 3 myths", "hue": [20, 40, 30], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Paint se khatam?", "myth": "Seelan pe waterproof paint laga do, seelan khatam",
                   "fact": "Paint paani ka source band nahi karta. Nami andar band hoti hai, paint phoolta hai aur seelan upar chadhti hai",
                   "src": "RICS isurv; SPAB Technical Advice Note", "myth_d": m1, "fact_d": f1},
                  {"short": "Sirf daag?", "myth": "Seelan sirf dikhne ki problem hai, chhod do",
                   "fact": "WHO: seelan aur fungus wale ghar mein saans ki takleef aur asthma ka risk 75% tak zyada",
                   "src": "WHO 2009 Dampness & Mould guidelines", "myth_d": m2, "fact_d": f2},
                  {"short": "Ek ilaaj?", "myth": "Har seelan ka ek hi ilaaj: chemical ya DPC",
                   "fact": "Seelan ke kai cause: baarish, zameen se nami, leak pipe ya chhat, condensation. Galat diagnosis = paisa barbaad",
                   "src": "BRE: Diagnosing the causes of dampness", "myth_d": m3, "fact_d": f3}],
        "note": "Note: seelan ka sahi ilaaj site pe inspection ke baad; ye awareness hai, spec nahi.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Electrical wiring ke 3 myths",
        "comment": "Tumhare ghar mein seelan kahan hai: neeche, chhat ke paas ya bathroom ke peeche? Comment karo 👇 (Jiske ghar mein seelan hai use bhejo)",
        "sources": ["RICS isurv, 'Waterproof coatings: problems protecting traditional buildings': any coating greatly reduces evaporation so moisture in the wall increases; whatever the source of water, the coating hampers drying",
                    "SPAB Technical Advice Note 'The need for old buildings to breathe': moisture behind a paint film causes blistering; dense plaster over rising damp may drive the moisture higher up the wall",
                    "WHO Europe, 16 Jul 2009, 'WHO publishes first indoor air quality guidelines on dampness and mould': occupants of damp or mouldy buildings have up to 75% greater risk of respiratory symptoms and asthma",
                    "CDC summary of the 2009 WHO Guidelines for Indoor Air Quality: Dampness and Mould: dampness and mould problems should be prevented, and remediated when they occur",
                    "BRE, 'Diagnosing the causes of dampness in buildings': condensation, rising, penetrating and falling damp; dampness is very often misdiagnosed",
                    "BRE Good Repair Guide 5 (Designing Buildings Wiki): condensation, rain penetration, rising damp, construction moisture, leaking pipes and roofs; first step is to diagnose the cause"],
        "yt_title": "Seelan (Dampness) ke 3 Myths: Waterproof Paint? | Myth vs Fact Ep 18 #shorts",
        "tags": ["seelan", "dampness in walls", "damp wall solution", "waterproof paint", "rising damp", "seepage in wall", "mould health",
                 "home construction tips", "myth vs fact", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf18.json", "w"), indent=1, ensure_ascii=False)
print("ok")
