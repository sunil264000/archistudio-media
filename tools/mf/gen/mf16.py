"""Builds tools/mf/specs/mf16.json (Chhat ki oonchai ke 3 myths). Facts: pipeline/research/mf16.md
(MBBL 2016 Cl 4.3.1.1 habitable 2.75 m to bottom of slab, AC room 2.4 m to lowest point of false ceiling/duct, 2.4 m clear under beam;
Cl 4.6.1-4.6.2 loft head-room 2.2 m, loft max 1.5 m, max 25% of floor; KMBR Rule 36; advocatetanmoy Table 4.2 Note 1 / Cl 4.5.3; infralens NBC 2016 Part 4)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; FC = [170, 160, 140]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def H(b, c): return ["hatch", b, c]
def slab(x0, x1, y0, y1): return [R([x0, y0, x1, y1], LINE, 4, PAPER), H([x0 + 4, y0 + 4, x1 - 4, y1 - 4], DIM)]
def room(x0, x1, top=210, fl=420):  # slab + floor + side walls
    return slab(x0 - 20, x1 + 20, top - 22, top) + [L([[x0 - 20, fl], [x1 + 20, fl]], LINE, 4), L([[x0, top], [x0, fl]], DIM, 3), L([[x1, top], [x1, fl]], DIM, 3)]
def dim(x, y0, y1, c, label, lx=None, sz=26):
    lx = x + 70 if lx is None else lx
    return [L([[x, y0], [x, y1]], c, 3), L([[x - 12, y0], [x + 12, y0]], c, 3), L([[x - 12, y1], [x + 12, y1]], c, 3), T(lx, (y0 + y1) / 2, label, sz, c)]
def man(x, fl, h, c):  # stick person, height h px, feet on floor line fl
    hd = fl - h + 14
    return [C(x, hd, 14, c, 3), L([[x, hd + 14], [x, fl - h * 0.45]], c, 4), L([[x, fl - h * 0.45], [x - 18, fl]], c, 4), L([[x, fl - h * 0.45], [x + 18, fl]], c, 4),
            L([[x - 22, hd + 45], [x + 22, hd + 45]], c, 4)]
# 1 false ceiling anywhere
m1 = room(140, 760) + [R([140, 300, 760, 316], RED, 4, FC), T(300, 345, "false ceiling", 26, RED)] + man(560, 420, 175, WHITE) + [
     T(680, 265, "sir takraya!", 26, ORANGE), T(450, 60, "false ceiling kitna bhi neeche", 38, WHITE), T(450, 110, "design hai, koi rule nahi", 28, RED)]
f1 = room(100, 400) + dim(250, 210, 420, GOLD, "2.75 m", 300)
f1 += room(520, 820) + [R([520, 246, 820, 260], BLUE, 4, FC)] + dim(670, 260, 420, BLUE, "AC 2.4 m", 735) + [
      T(450, 60, "AC room: 2.4 m, false ceiling tak", 36, GOLD), T(450, 110, "normal room 2.75 m, slab ke neeche tak", 26, WHITE)]
# 2 beam can hang anywhere
m2 = room(140, 760) + [R([380, 210, 520, 300], RED, 4, PAPER), H([384, 214, 516, 296], DIM), T(450, 330, "beam", 26, RED)] + dim(220, 210, 420, GOLD, "2.75 m", 290) + \
     dim(600, 300, 420, RED, "??", 650) + [T(450, 60, "2.75 m slab tak hai, bas", 38, WHITE), T(450, 110, "beam kitna bhi latke", 28, RED)]
f2 = room(140, 760) + [R([380, 210, 520, 256], GREEN, 4, PAPER), H([384, 214, 516, 252], DIM), T(600, 235, "beam", 24, GREEN)] + \
     dim(450, 256, 420, GREEN, "min 2.4 m", 560, 30) + man(260, 420, 175, WHITE) + [T(450, 60, "Beam ke neeche bhi min 2.4 m", 38, GOLD), T(450, 110, "clear headway, har beam ke neeche", 28, WHITE)]
# 3 loft any size
m3 = room(140, 760) + [R([140, 290, 760, 306], RED, 4, PAPER), H([144, 294, 756, 302], DIM)] + man(450, 420, 120, WHITE) + [
     T(450, 235, "poora room = loft", 28, RED), T(450, 60, "loft jitna chaho utna bada", 38, WHITE), T(450, 110, "free ka extra kamra", 28, RED)]
f3 = room(140, 760) + [R([600, 290, 760, 306], GREEN, 4, PAPER), H([604, 294, 756, 302], DIM)] + dim(680, 210, 290, GOLD, "max 1.5 m", 560, 24) + \
     dim(680, 306, 420, GREEN, "min 2.2 m", 560, 24) + man(300, 420, 175, WHITE) + [T(540, 298, "loft", 24, GREEN),
     T(450, 60, "Loft: floor ka max 25%", 38, GOLD), T(450, 110, "neeche min 2.2 m headroom", 28, WHITE)]
spec = {"ep": 16, "id": "mf16", "title": "Chhat ki oonchai ke 3 myths", "hue": [30, 40, 50], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "False ceiling?", "myth": "False ceiling kitna bhi neeche laga do, koi rule nahi",
                   "fact": "Normal room 2.75 m, slab tak. AC room 2.4 m chalega, par false ceiling / duct ke neeche tak naapo",
                   "src": "MBBL 2016 Cl 4.3.1.1", "myth_d": m1, "fact_d": f1},
                  {"short": "Beam ki height?", "myth": "2.75 m slab tak hai, beam kitna bhi neeche latke",
                   "fact": "Kisi bhi beam ke neeche clear height kam se kam 2.4 m (~7 ft 10 in) honi chahiye",
                   "src": "MBBL 2016 Cl 4.3.1.1 (Table 4.2 Note 1)", "myth_d": m2, "fact_d": f2},
                  {"short": "Loft = kamra?", "myth": "Loft jitna bada chaho bana lo, free ka extra kamra",
                   "fact": "Loft floor area ka max 25%. Loft ki oonchai max 1.5 m, aur uske neeche kam se kam 2.2 m headroom",
                   "src": "MBBL 2016 Cl 4.6.1, 4.6.2", "myth_d": m3, "fact_d": f3}],
        "note": "Note: ye Model Building Bye-Laws 2016 ke numbers hain; tumhare shehar ke local bye-laws alag ho sakte hain, map pass karwane se pehle check karo.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Famous buildings ke 3 myths",
        "comment": "Apne room mein beam ke neeche height naapo: 2.4 m (7 ft 10 in) se zyada hai ya kam? Batao 👇 (Jo false ceiling lagwa raha hai use bhejo)",
        "sources": ["Model Building Bye-Laws 2016 (MoHUA/TCPO) Cl 4.3.1.1: habitable rooms not less than 2.75 m from floor to lowest point of ceiling (bottom of slab); air-conditioned rooms not less than 2.4 m to the lowest point of the air-conditioning duct or false ceiling; minimum clear headway under any beam 2.4 m",
                    "Model Building Bye-Laws 2016 Cl 4.6.1-4.6.2: minimum head-room of loft 2.2 m, maximum height of loft 1.5 m, loft not more than 25 percent of the floor area",
                    "advocatetanmoy.com reproduction of MBBL general building requirements: Table 4.2 Note 1 clear headway under any beam not less than 2.4 m; Cl 4.5.3 loft restricted to 25% of covered area",
                    "Kerala Municipality Building Rules Rule 36: air-conditioned rooms height not less than 2.4 m (lsgkerala.gov.in)",
                    "infralens.in thumbrules (NBC 2016 Part 4): AC room 2.40 m; loft max 1.5 m, max 25% of floor, 2.2 m head-room below"],
        "yt_title": "Ceiling Height Rules India | False Ceiling, Beam, Loft | Myth vs Fact Ep 16 #shorts",
        "tags": ["ceiling height", "false ceiling height", "room height india", "loft height", "beam height", "building bye laws", "mbbl 2016",
                 "house construction tips", "interior design", "civil engineering", "architecture student", "hinglish", "myth vs fact", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf16.json", "w"), indent=1, ensure_ascii=False)
print("ok")
