"""Builds tools/mf/specs/mf15.json (Tiles aur flooring ke 3 myths). Facts: pipeline/research/mf15.md
(IS 1443:1972 Cl 9.1.1/9.1.2 bedding 1:6, 10-30 mm; Cl 10.1/10.3 mallet + joints; Cl 10.6 7 days moist, heavy traffic 14 days;
DAE Specs for Civil Works 2015 Items 20.5/20.6/22.2.1/22.3.3; TileLetter/Pompo voids)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; MORT = [110, 110, 104]; TILE = [200, 190, 170]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def H(b, c): return ["hatch", b, c]
def slab(x0, x1, y0, y1): return [R([x0, y0, x1, y1], LINE, 4, PAPER), H([x0 + 4, y0 + 4, x1 - 4, y1 - 4], DIM)]
def mallet(x, y, c):  # wooden mallet head + handle, striking down at (x, y)
    return [R([x - 40, y - 60, x + 40, y - 20], c, 5, PAPER), L([[x + 40, y - 40], [x + 140, y - 110]], c, 6)]
# 1 hollow tile ok?
m1 = slab(130, 770, 400, 460)
for x0 in (150, 330, 510, 690):  # spot dabs only
    m1 += [R([x0, 360, x0 + 60, 400], LINE, 3, MORT)]
m1 += [R([130, 330, 770, 360], LINE, 4, TILE), T(285, 380, "khali", 22, RED), T(465, 380, "khali", 22, RED), T(645, 380, "khali", 22, RED)]
m1 += mallet(420, 330, GOLD) + [T(250, 230, "tak-tak", 32, ORANGE),
      T(450, 60, "thodi khokhli tile chalti hai", 38, WHITE), T(450, 110, "upar se to theek dikhti hai", 28, RED)]
f1 = slab(100, 420, 340, 380) + [R([100, 310, 150, 340], LINE, 3, MORT), R([370, 310, 420, 340], LINE, 3, MORT),
      R([100, 280, 420, 310], RED, 4, TILE), L([[250, 282], [265, 295], [258, 308]], RED, 4), L([[285, 282], [275, 296], [290, 308]], RED, 4),
      A([268, 190], [268, 272], ORANGE, 5), T(215, 215, "load", 26, ORANGE), T(345, 245, "crack", 24, RED), T(260, 410, "void (khali)", 24, RED)]
f1 += slab(500, 820, 340, 380) + [R([500, 310, 820, 340], GREEN, 3, MORT), R([500, 280, 820, 310], GREEN, 4, TILE),
      A([660, 190], [660, 272], ORANGE, 5), T(607, 215, "load", 26, ORANGE), T(660, 410, "poora bed", 26, GREEN),
      T(450, 60, "Khokhli awaaz = neeche khali jagah", 36, GOLD), T(450, 110, "aisi tile nikaalo, dobara lagao", 30, WHITE)]
# 2 more mortar = stronger?
m2 = slab(200, 700, 410, 460) + [R([200, 250, 700, 410], RED, 4, MORT), R([200, 220, 700, 250], LINE, 4, TILE),
      L([[740, 250], [740, 410]], RED, 3), L([[728, 250], [752, 250]], RED, 3), L([[728, 410], [752, 410]], RED, 3), T(800, 330, "?? mm", 30, RED),
      T(450, 330, "masala, masala, masala", 30, WHITE), T(450, 60, "zyada masala = zyada majboot", 38, WHITE), T(450, 110, "jitna mota bed, utna accha", 28, RED)]
f2 = slab(120, 560, 400, 460) + [R([120, 320, 560, 400], BLUE, 4, MORT), R([120, 308, 560, 320], ORANGE, 3, PAPER), R([120, 270, 560, 308], GREEN, 4, TILE),
      L([[600, 320], [600, 400]], GOLD, 3), L([[588, 320], [612, 320]], GOLD, 3), L([[588, 400], [612, 400]], GOLD, 3),
      T(730, 345, "10 - 30 mm", 32, GOLD), T(730, 385, "(avg ~20 mm)", 24, WHITE), T(340, 365, "1 cement : 6 ret", 28, WHITE),
      T(730, 290, "cement slurry", 24, ORANGE), L([[560, 314], [640, 300]], ORANGE, 2), T(340, 290, "tile", 24, WHITE),
      T(450, 60, "Bedding: 10 se 30 mm, 1:6", 38, GOLD), T(450, 110, "limit fixed hai, zyada = faayda nahi", 28, WHITE)]
# 3 walk next day
def foot(x, y, c): return [C(x, y, 16, c, 4), C(x + 4, y - 30, 9, c, 3)]
m3 = slab(130, 770, 400, 460) + [R([130, 370, 770, 400], LINE, 4, TILE)]
for x in (180, 300, 420, 540, 660): m3 += [L([[x, 370], [x, 400]], DIM, 2)]
m3 += foot(250, 320, RED) + foot(360, 300, RED) + foot(470, 320, RED) + foot(580, 300, RED) + [
      T(450, 60, "aaj tile lagi, kal se chalo", 38, WHITE), T(450, 200, "almari bhi rakh do!", 30, RED)]
f3 = [L([[120, 300], [800, 300]], DIM, 3)]
f3 += [R([120, 250, 420, 300], BLUE, 4, PAPER), T(270, 275, "din 0-7", 24, WHITE), T(270, 335, "geela rakho, mat chalo", 26, BLUE),
       R([420, 250, 720, 300], GREEN, 4, PAPER), T(570, 275, "din 7-14", 24, WHITE), T(570, 335, "sirf halka chalna", 26, GREEN),
       R([720, 250, 800, 300], GOLD, 4, PAPER), T(760, 275, "14+", 24, WHITE), T(700, 400, "bhaari load: 14 din baad", 28, GOLD)]
for x in (180, 270, 360): f3 += [L([[x, 160], [x - 8, 185]], BLUE, 4), L([[x, 160], [x + 8, 185]], BLUE, 4), C(x, 192, 10, BLUE, 3)]
f3 += [T(450, 60, "7 din curing, 14 din bhaari load nahi", 36, GOLD)]
spec = {"ep": 15, "id": "mf15", "title": "Tiles aur flooring ke 3 myths", "hue": [36, 34, 44], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Khokhla chalta hai?", "myth": "Thodi khokhli tile chalti hai, upar se theek hai",
                   "fact": "Khokhli awaaz = neeche khali jagah. Load pe tile tootegi ya ukhdegi. Spec: floor tap karne pe khokhla na bole",
                   "src": "DAE Civil Specs 2015, 20.5, 22.3.3", "myth_d": m1, "fact_d": f1},
                  {"short": "Zyada masala?", "myth": "Tile ke neeche jitna zyada masala, floor utna majboot",
                   "fact": "Bedding ki limit fixed hai: 10 se 30 mm, 1 cement : 6 ret. Upar cement slurry, phir tile ko mallet se thok ke level karo",
                   "src": "IS 1443 Cl 9.1, 10.1", "myth_d": m2, "fact_d": f2},
                  {"short": "Agle din chalo?", "myth": "Aaj tile lagi, kal se chalo aur saaman rakh do",
                   "fact": "Naya floor 7 din geela aur undisturbed rakho. Uske baad halka chalna. Bhaari load kam se kam 14 din baad",
                   "src": "IS 1443 Cl 10.6", "myth_d": m3, "fact_d": f3}],
        "note": "Note: exact mortar, adhesive aur curing tumhare tile type aur site engineer / spec ke hisaab se; ye awareness hai, spec nahi.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Chhat ki oonchai ke 3 myths",
        "comment": "Apne ghar ka floor sikke ya chaabi se halka tap karke dekho: kahin khokhli awaaz aati hai? Batao 👇 (Jo ghar mein tiles lagwa raha hai use bhejo)",
        "sources": ["IS 1443:1972 Code of practice for laying and finishing of cement concrete flooring tiles, Cl 9.1.1 bedding 1 cement : 6 coarse sand; Cl 9.1.2 bedding not less than 10 mm, not more than 30 mm",
                    "IS 1443 Cl 10.1 cement slurry on bed, each tile tapped with wooden mallet till properly bedded, joints ~1.5 mm; Cl 10.3 joints filled with matching cement grout",
                    "IS 1443 Cl 10.6: kept moist and undisturbed for 7 days; heavy traffic not for at least 14 days after fixing",
                    "DAE (Directorate of Construction, Services & Estate Mgmt) Specifications for Civil Works 2015: Item 20.5 slab with hollow sound removed and reset; 22.2.1 ceramic/vitrified tile bedding CM 1:6, 20 mm average, 10 mm minimum; 22.3.3 finished floor shall not sound hollow when tapped",
                    "Donato Pompo (CTaSC), TileLetter: hollow-sounding tiles may be debonded or never bonded; voids under tile weaken it and cause breaking (industry practice: 80% mortar contact residential, 95% wet/commercial)"],
        "yt_title": "Tile Flooring Myths | Hollow Tiles, Mortar Bed Thickness, Curing Days | Ep 15 #shorts",
        "tags": ["tile flooring", "hollow tiles", "tile laying", "vitrified tiles", "tile mortar thickness", "is 1443", "floor tiles cracking",
                 "house construction tips", "civil engineering", "site engineer", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf15.json", "w"), indent=1, ensure_ascii=False)
print("ok")
