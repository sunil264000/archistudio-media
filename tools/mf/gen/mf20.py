"""Builds tools/mf/specs/mf20.json (Paani ki tanki aur plumbing ke 3 myths). Facts: pipeline/research/mf20.md
(head: diy.com water pressure guide 1 m = 0.1 bar + rho g h; gradient: IS 1742 Cl 4.6.1.2 0.75 m/s + NBC 2016 Part 9 via infralens 1:60;
trap seal: Indian Plumbing Association (UIPC-I) 50 mm + studiomatrx)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; WATER = [60, 120, 200]; BROWN = [150, 110, 70]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def drops(x, y, n, c):
    return [L([[x + 14 * i - 7 * (n - 1), y], [x + 14 * i - 7 * (n - 1) + (i - (n - 1) / 2) * 6, y + 40]], c, 3) for i in range(n)]
# 1 tank height
m1 = [L([[120, 470], [780, 470]], LINE, 4), R([220, 190, 600, 470], LINE, 4), L([[220, 330], [600, 330]], LINE, 3),
      R([430, 120, 540, 190], BLUE, 4, WATER), T(485, 80, "tanki", 30, BLUE),
      L([[540, 160], [570, 160], [570, 230], [510, 230]], BLUE, 4), R([480, 222, 512, 238], LINE, 3)] + drops(496, 245, 3, BLUE) + [
      T(330, 240, "top floor", 30, WHITE), T(330, 280, "shower", 30, WHITE), T(700, 250, "pressure", 30, DIM), T(700, 290, "motor se?", 30, DIM)]
f1 = [L([[100, 440], [800, 440]], LINE, 3),
      R([180, 230, 300, 290], BLUE, 4, WATER), L([[240, 290], [240, 340]], BLUE, 4), R([222, 340, 258, 352], LINE, 3)] + drops(240, 360, 2, BLUE) + [
      L([[330, 290], [330, 352]], GOLD, 3), T(380, 300, "1 m", 30, GOLD), T(240, 175, "0.1 bar", 40, RED),
      R([560, 130, 680, 190], BLUE, 4, WATER), L([[620, 190], [620, 340]], BLUE, 4), R([602, 340, 638, 352], LINE, 3)] + drops(620, 360, 5, BLUE) + [
      L([[720, 190], [720, 352]], GOLD, 3), T(770, 255, "3 m", 30, GOLD), T(620, 75, "0.3 bar", 40, GREEN),
      T(450, 15, "Har 1 m oonchai = ~0.1 bar", 36, GOLD)]
# 2 flat pipe
m2 = [R([120, 250, 780, 330], LINE, 4, PAPER), L([[130, 300], [770, 300]], BROWN, 6),
      C(260, 305, 14, BROWN, 4), C(420, 308, 18, BROWN, 4), C(600, 305, 15, BROWN, 4),
      T(450, 360, "seedha (flat) pipe", 32, WHITE), T(450, 160, "0 slope", 40, RED)]
f2 = [L([[140, 200], [760, 310]], LINE, 5), L([[140, 270], [760, 380]], LINE, 5), A([300, 260], [560, 306], GREEN, 5),
      L([[560, 420], [760, 420], [760, 385]], GOLD, 3), T(660, 430, "60", 30, GOLD), T(800, 385, "1", 30, GOLD),
      T(300, 340, "100 mm pipe", 30, WHITE), T(430, 140, "0.75 m/s: khud saaf", 34, GREEN),
      T(450, 60, "100 mm pipe: lagbhag 1 in 60 slope", 34, GOLD)]
# 3 trap
m3 = [L([[300, 120], [300, 430], [620, 430]], LINE, 5), L([[360, 120], [360, 370], [620, 370]], LINE, 5),
      T(330, 80, "seedha pipe", 30, WHITE), A([480, 400], [360, 250], BROWN, 4), A([560, 400], [330, 160], BROWN, 4),
      T(640, 300, "gas", 30, BROWN)]
f3 = [R([282, 180, 338, 398], WATER, 1, WATER), R([338, 342, 482, 398], WATER, 1, WATER), R([482, 180, 538, 398], WATER, 1, WATER),
      L([[280, 100], [280, 400], [540, 400], [540, 180], [760, 180]], LINE, 5), L([[340, 100], [340, 340], [480, 340], [480, 120], [760, 120]], LINE, 5),
      L([[585, 180], [585, 340]], GOLD, 3), L([[570, 180], [600, 180]], GOLD, 3), L([[570, 340], [600, 340]], GOLD, 3),
      T(660, 235, "50 mm", 32, GOLD), T(660, 275, "paani seal", 28, GOLD),
      A([750, 150], [580, 150], BROWN, 4), T(810, 130, "gas", 30, BROWN), T(560, 120, "X", 44, RED), T(180, 200, "gas", 30, GREEN), T(180, 235, "band", 30, GREEN),
      T(450, 20, "Trap ka paani = sewer gas ka darwaza band", 32, GOLD)]
spec = {"ep": 20, "id": "mf20", "title": "Paani ki tanki aur plumbing ke 3 myths", "hue": [10, 30, 60], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Tanki height?", "myth": "Tanki chhat pe kahin bhi rakh do, pressure same rahega",
                   "fact": "Pressure tanki ki oonchai se aata hai: har 1 m = lagbhag 0.1 bar. Shower tanki ke paas = dheema; oonchi tanki ya pump lagao",
                   "src": "B&Q water pressure guide; p = rho g h", "myth_d": m1, "fact_d": f1},
                  {"short": "Slope?", "myth": "Drain pipe seedha laga do, slope ki zaroorat nahi",
                   "fact": "Drain ko slope chahiye taaki paani 0.75 m/s se behe aur kachra khud saaf ho. 100 mm pipe: lagbhag 1 in 60",
                   "src": "IS 1742 Cl 4.6.1.2; NBC 2016 Part 9", "myth_d": m2, "fact_d": f2},
                  {"short": "Trap?", "myth": "Trap (U-bend) sirf design hai, seedha pipe bhi chalega",
                   "fact": "Trap mein kam se kam 50 mm paani rukta hai jo sewer gas aur keede rokta hai. Band bathroom mein seal sookhe toh badboo",
                   "src": "Indian Plumbing Assn (UIPC-I)", "myth_d": m3, "fact_d": f3}],
        "note": "Note: numbers normal ghar ke liye indicative hain; final plumbing design licensed plumber / engineer se.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Aag (fire safety) ke 3 myths",
        "comment": "Tumhare ghar mein top floor ka shower tez chalta hai ya dheema? Comment karo 👇 (Jo naya ghar bana raha hai use bhejo)",
        "sources": ["B&Q (diy.com), Water pressure guide: each metre of drop equates to 0.1 bar of pressure; 10 m of drop = 1.0 bar; measure from the bottom of the tank to the outlet",
                    "Hydrostatic pressure p = rho g h = 1000 x 9.81 x 1 m = 9.81 kPa = 0.098 bar per metre",
                    "IS 1742:1983 Code of practice for building drainage, Cl 4.6.1.2: gradients for a minimum self-cleansing velocity of 0.75 m/s (100 mm pipe about 1 in 57)",
                    "NBC 2016 Part 9 Sec 2 Cl 5.6.4 (via infralens): 1:60 for 100 mm soil pipe, self-cleansing velocity >= 0.75 m/s",
                    "Indian Plumbing Association, Traps & Interceptors (IPPL 2021): each fixture trap shall have a liquid seal of not less than 50 mm; the trap prevents sewer gas or vermin from entering; seal lost by siphonage, back pressure, evaporation",
                    "Studio Matrx, Bathroom plumbing codes India: about 50 mm typical minimum trap seal; 1:40 to 1:60 for a 100-110 mm soil line"],
        "yt_title": "Paani ki Tanki aur Plumbing ke 3 Myths | Myth vs Fact Ep 20 #shorts",
        "tags": ["plumbing", "water tank", "water pressure", "overhead tank", "drain pipe slope", "p trap", "bathroom smell", "home construction tips",
                 "myth vs fact", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf20.json", "w"), indent=1, ensure_ascii=False)
print("ok")
