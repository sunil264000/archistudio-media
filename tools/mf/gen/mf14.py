"""Builds tools/mf/specs/mf14.json (Plaster ke 3 myths). Facts: pipeline/research/mf14.md
(IS 2402:1963 Cl 6.13.1 undercoat 8-12 mm, 6.6.2 shrinkage cracks, 9.1/9.2 curing 2 + 7 days; IS 2395-1:1994 Cl 5.1/5.2.2 alkali + moisture before paint)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; PLAST = [150, 150, 140]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def H(b, c): return ["hatch", b, c]
def wall(x0, x1, y0, y1):  # brick wall in section (hatched)
    return [R([x0, y0, x1, y1], LINE, 4, PAPER), H([x0 + 4, y0 + 4, x1 - 4, y1 - 4], DIM)]
# 1 thick plaster
m1 = wall(250, 400, 150, 450) + [R([400, 150, 520, 450], RED, 5, PLAST), T(460, 300, "40", 40, WHITE), T(460, 340, "mm", 26, WHITE),
      T(450, 60, "plaster jitna mota, utna majboot?", 36, WHITE), T(680, 260, "ek baar mein", 30, RED), T(680, 300, "mota thop do", 30, RED)]
f1 = wall(150, 290, 160, 400) + [R([290, 160, 335, 400], BLUE, 4, PLAST), R([335, 160, 352, 400], GREEN, 4, PLAST),
      T(480, 200, "undercoat: 8-12 mm", 26, BLUE), L([[335, 200], [372, 200]], BLUE, 2),
      T(480, 245, "final coat: 3-8 mm", 26, GREEN), L([[352, 245], [380, 245]], GREEN, 2),
      R([640, 230, 780, 400], RED, 4, PLAST), L([[680, 240], [700, 290], [685, 330], [705, 395]], RED, 4), L([[745, 235], [730, 280], [750, 325]], RED, 4),
      T(710, 172, "mota = crack", 26, RED),
      T(450, 60, "Ek coat: 12 mm se zyada nahi", 38, GOLD), T(450, 110, "zyada chahiye? ek aur coat", 30, WHITE)]
# 2 curing
def sun(x, y, c):
    o = [C(x, y, 34, c, 5)]
    for dx, dy in ((0, -60), (0, 60), (-60, 0), (60, 0), (42, 42), (-42, -42), (42, -42), (-42, 42)):
        o.append(L([[x + dx * 0.75, y + dy * 0.75], [x + dx, y + dy]], c, 4))
    return o
m2 = wall(200, 340, 150, 450) + [R([340, 150, 375, 450], LINE, 4, PLAST)] + sun(650, 250, GOLD) + [
      T(450, 60, "plaster khud sukh jayega", 38, WHITE), T(650, 380, "paani kyun dena?", 30, RED)]
f2 = [L([[120, 290], [800, 290]], DIM, 3)]
f2 += [R([130, 240, 300, 290], BLUE, 4, PAPER), T(215, 265, "har coat", 24, WHITE), T(215, 320, "2 din geela", 26, BLUE),
       R([340, 240, 790, 290], GREEN, 4, PAPER), T(565, 265, "final coat ke baad", 24, WHITE), T(565, 320, "kam se kam 7 din geela", 28, GREEN)]
for i in range(7):
    x = 375 + i * 62
    f2 += [L([[x, 362], [x, 376]], DIM, 2), T(x, 396, str(i + 1), 20, DIM)]
for x in (180, 250, 420, 520, 620, 720):
    f2 += [L([[x, 170], [x - 8, 195]], BLUE, 4), L([[x, 170], [x + 8, 195]], BLUE, 4), C(x, 202, 10, BLUE, 3)]
f2 += [T(450, 60, "Curing: har coat 2 din, final 7 din", 36, GOLD), T(450, 110, "tez dhoop/hawa? gunny bag geela rakho", 28, WHITE)]
# 3 paint on fresh plaster
def roller(x, y, c):
    return [R([x, y, x + 120, y + 40], c, 5, PAPER), L([[x + 60, y + 40], [x + 60, y + 80], [x + 140, y + 80], [x + 140, y + 200]], c, 5)]
m3 = wall(200, 340, 150, 450) + [R([340, 150, 375, 450], BLUE, 4, PLAST)] + roller(400, 200, LINE) + [
      T(450, 60, "kal plaster, aaj paint", 40, WHITE), T(700, 300, "jaldi khatam!", 30, RED)]
f3 = wall(150, 290, 150, 450) + [R([290, 150, 330, 450], LINE, 4, PLAST), L([[330, 150], [330, 260]], GREEN, 6),
      L([[330, 270], [356, 290], [352, 330], [330, 345]], RED, 5), L([[330, 360], [350, 380], [345, 410], [330, 420]], RED, 5),
      A([270, 300], [325, 300], BLUE, 4), A([270, 390], [325, 390], BLUE, 4),
      T(590, 210, "nami andar band", 28, BLUE), T(590, 260, "+ alkali", 28, ORANGE), T(590, 310, "= paint utarta,", 28, RED), T(590, 350, "daag padte", 28, RED),
      T(450, 60, "Pehle sookhne do, phir paint", 38, GOLD)]
spec = {"ep": 14, "id": "mf14", "title": "Plaster ke 3 myths", "hue": [30, 40, 50], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Mota = majboot?", "myth": "Plaster jitna mota, deewar utni majboot. Ek baar mein mota thop do",
                   "fact": "Plaster sookhte waqt sikudta hai. Ek baar mein mota coat = zyada crack aur deewar se alag. Ek undercoat 8-12 mm; zyada chahiye to ek aur coat",
                   "src": "IS 2402 Cl 6.6.2, 6.13.1", "myth_d": m1, "fact_d": f1},
                  {"short": "Curing nahi chahiye?", "myth": "Plaster khud sukh jayega, us par paani dena bekaar hai",
                   "fact": "Har coat kam se kam 2 din geela rakho. Final coat ke baad kam se kam 7 din geela. Tabhi plaster majboot aur ghana banta hai",
                   "src": "IS 2402 Cl 9.1, 9.2", "myth_d": m2, "fact_d": f2},
                  {"short": "Turant paint?", "myth": "Kal plaster hua, aaj paint kar do, kaam jaldi khatam",
                   "fact": "Naya plaster geela aur alkaline hota hai: paint pe alkali attack, nami andar band. Pehle curing, phir poora sookhne do, tab paint",
                   "src": "IS 2395 (Part 1) Cl 5.1, 5.2", "myth_d": m3, "fact_d": f3}],
        "note": "Note: exact thickness aur mix tumhare site engineer / spec ke hisaab se; ye awareness hai, spec nahi.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Tiles aur flooring ke 3 myths",
        "comment": "Tumhare ghar mein plaster ke baad kitne din curing hui thi? Aur paint kitne din baad hua? Batao 👇 (Jo ghar banwa raha hai use bhejo)",
        "sources": ["IS 2402:1963 Code of practice for external rendered finishes, Cl 6.13.1: an undercoat not less than 8 mm nor more than 12 mm; more thickness = additional undercoats; Cl 6.13.2 final coat 3-8 mm",
                    "IS 2402 Cl 6.6.2: rendering shrinks on drying, rigid background restrains it -> cracking and loss of adhesion; Cl 6.6.3 each coat not stronger than the one below",
                    "IS 2402 Cl 9.1: each coat kept damp continuously for at least two days; Cl 9.2: after the final coat kept wet for at least seven days",
                    "IS 2395 (Part 1):1994 painting concrete, masonry and plaster surfaces, Cl 5.1 alkali attack on paint, Cl 5.2/5.2.2 do not seal in moisture, paint when excess moisture has dried out",
                    "Asian Paints SmartCare Primero data sheet: allow 28 days curing for new masonry before painting (paint-maker advice)"],
        "yt_title": "Plaster Myths | Plaster Thickness, Curing Days, Paint on New Plaster | Ep 14 #shorts",
        "tags": ["plaster thickness", "cement plaster", "plaster curing days", "wall plaster cracks", "paint on new plaster", "is 2402", "is 2395",
                 "house construction tips", "civil engineering", "site engineer", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf14.json", "w"), indent=1, ensure_ascii=False)
print("ok")
