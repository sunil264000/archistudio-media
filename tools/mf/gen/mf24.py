"""Builds tools/mf/specs/mf24.json (Darwaze aur khidki ke 3 myths). Facts: pipeline/research/mf24.md
(NBC 2016 Part 4 Cl 4.2.9 / 4.4.2.4.1 / 4.4.2.4.3.2(h); GIDM Gujarat assembly-building handbook; BEE ENS 2024 Cl 9.9; nzeb.in shading)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; WOOD = [190, 140, 90]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def ARC(b, a0, a1, c, w): return ["arc", b, a0, a1, c, w]
def room(ox=0):
    # plan: walls with a 120 wide opening on the right wall (y 220-340)
    return [L([[60 + ox, 90], [560 + ox, 90], [560 + ox, 220]], LINE, 7), L([[560 + ox, 340], [560 + ox, 460], [60 + ox, 460], [60 + ox, 90]], LINE, 7)]
def crowd(ox=0, c=WHITE):
    P = []
    for (x, y) in [(140, 160), (140, 280), (140, 400), (250, 210), (250, 350), (360, 280)]:
        P += [C(x + ox, y, 22, c, 5)]
    return P
# 1 exit door direction (plan)
m1 = room() + crowd() + [L([[560, 220], [440, 220]], RED, 8), ARC([440, 100, 680, 340], 90, 180, RED, 4),
      A([400, 280], [500, 280], DIM, 5), A([290, 170], [420, 225], DIM, 5), A([290, 390], [420, 330], DIM, 5),
      T(450, 5, "EXIT door andar khule?", 42, DIM), T(760, 230, "?", 90, RED), T(760, 360, "darwaza", 36, RED), T(760, 400, "band dabta", 36, RED),
      T(450, 530, "bheed darwaze ko band dabaati hai", 36, RED)]
f1 = room(-20) + crowd(-20, GREEN) + [L([[540, 220], [660, 220]], GREEN, 8), ARC([420, 100, 660, 340], 0, 90, GREEN, 4),
      A([360, 280], [850, 280], GREEN, 8), T(780, 175, "EXIT", 44, GREEN),
      T(745, 390, "bina chabi", 36, GOLD), T(745, 435, "andar se khule", 36, GOLD),
      T(450, 10, "NBC: exit ki direction mein khule", 40, GOLD)]
# 2 fire door (elevation)
def door(x0, c, fill):
    return [R([x0, 100, x0 + 210, 460], c, 6, fill), C(x0 + 180, 290, 10, c, 4)]
m2 = door(150, WOOD, PAPER) + [L([[190, 140], [190, 420]], WOOD, 3), L([[240, 130], [240, 430]], WOOD, 3), L([[300, 140], [300, 420]], WOOD, 3),
      A([500, 230], [380, 230], DIM, 4), T(690, 200, "50 mm solid", 42, DIM), T(690, 250, "lakdi", 42, DIM),
      T(660, 400, "= fire door?", 50, RED), T(450, 30, "mota lakdi ka darwaza", 42, WHITE)]
f2 = door(70, GREEN, PAPER) + [L([[76, 110], [76, 450]], GOLD, 4), L([[274, 110], [274, 450]], GOLD, 4),
      L([[120, 95], [210, 65], [255, 95]], LINE, 6), R([195, 55, 230, 80], LINE, 4),
      R([95, 190, 255, 250], GOLD, 4), T(175, 197, "120 min", 34, GOLD),
      T(590, 85, "tested + labelled", 40, GREEN), T(590, 170, "closer: khud band", 40, WHITE), T(590, 250, "seal: dhuan roke", 40, WHITE),
      L([[400, 360], [470, 410], [400, 410], [400, 360]], RED, 5), L([[380, 340], [490, 430]], RED, 6), L([[490, 340], [380, 430]], RED, 6),
      T(680, 365, "wedge se khula", 38, RED), T(680, 410, "mat rakho", 38, RED),
      T(450, 0, "Fire door = tested, 120 min", 40, GOLD)]
# 3 chajja (section, outside on the left)
def wall(c=LINE):
    return [R([560, 110, 610, 230], c, 5, PAPER), R([560, 390, 610, 460], c, 5, PAPER), L([[567, 230], [567, 390]], BLUE, 4), L([[603, 230], [603, 390]], BLUE, 4),
            R([420, 205, 610, 228], c, 5, PAPER), L([[40, 460], [860, 460]], DIM, 4)]
m3 = wall() + [L([[x, y], [x - 10, y + 36]], BLUE, 4) for (x, y) in [(450, 70), (510, 50), (560, 40), (470, 140), (530, 120), (420, 290), (480, 330), (450, 400)]] + [
      T(190, 200, "chajja =", 46, DIM), T(190, 255, "sirf baarish?", 46, DIM), T(750, 310, "kamra", 40, WHITE)]
f3 = wall() + [C(330, 70, 36, ORANGE, 6), A([360, 100], [470, 200], ORANGE, 6), A([320, 112], [440, 200], ORANGE, 5),
      T(150, 60, "garmi:", 40, ORANGE), T(150, 105, "oonchi dhoop", 40, ORANGE), T(150, 150, "ruk gayi", 40, ORANGE),
      C(70, 300, 30, GOLD, 6), A([105, 312], [740, 450], GOLD, 6),
      T(220, 405, "sardi: neechi dhoop", 38, GOLD), T(760, 380, "andar aati", 38, GOLD),
      T(750, 150, "South khidki", 38, GREEN), T(750, 195, "pe best", 38, GREEN)]
spec = {"ep": 24, "id": "mf24", "title": "Darwaze aur khidki ke 3 myths", "hue": [20, 45, 60], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Exit door?", "myth": "Exit darwaza kisi bhi taraf khule, kya farak padta hai",
                   "fact": "Emergency mein bheed bahar dhakelti hai. NBC: exit ke darwaze exit ki direction mein khulte hain, aur andar se bina chabi ke khulne chahiye",
                   "src": "NBC 2016 Part 4 Cl 4.2.9, 4.4.2.4.1; GIDM Gujarat", "myth_d": m1, "fact_d": f1},
                  {"short": "Mota = fire door?", "myth": "Koi bhi mota lakdi ka darwaza fire door hai",
                   "fact": "Fire door ek tested, labelled assembly hai. Exit staircase ka darwaza min 120 min fire rated, aur use kabhi wedge se khula mat rakho",
                   "src": "NBC 2016 Part 4 Cl 4.4.2.4.3.2(h); GIDM Gujarat", "myth_d": m2, "fact_d": f2},
                  {"short": "Chajja?", "myth": "Khidki ka chajja sirf baarish ke liye hota hai",
                   "fact": "Chajja garmiyon ki oonchi dhoop rokta hai, sardiyon ki neechi dhoop andar aane deta hai. Shading se khidki ki solar garmi kam hoti hai",
                   "src": "BEE Eco Niwas Samhita 2024 Cl 9.9; nzeb.in", "myth_d": m3, "fact_d": f3}],
        "note": "Note: exit door rule mall, cinema, school, office jaisi buildings ke exits ke liye hai; apne sheher ke fire NOC rules bhi check karo.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Chhat aur terrace ke 3 myths",
        "comment": "Tumhare office / college ka exit darwaza kis taraf khulta hai? Comment karo 👇 (Office group mein bhejo)",
        "sources": ["NBC 2016 Part 4 (Fire and Life Safety) Cl 4.2.9: doors in exits shall open in the direction of exit; Cl 4.4.2.4.1(c): exit doorways operable from the side they serve without a key; Cl 4.4.2.4.1(b): doorways min 1000 mm wide and 2000 mm high",
                    "NBC 2016 Part 4 Cl 4.4.2.4.3.2(h)(2): access to exit staircase through a fire door of minimum 120 min fire resistance rating; Cl 4.4.2.4.1(f): fire-rated doors with certificates and labels; Cl 2.22 Note 4: fire doors in exits not on hold-open",
                    "GIDM Gujarat, Handbook on fire safety for assembly buildings: exits unlocked and readily open in direction of travel; fire-resisting doors 120 minute; don't secure open fire and smoke check doors",
                    "BEE Eco Niwas Samhita 2024 Cl 9.9.1: equivalent SHGC of a window with a permanent external shading projection (overhang) = SHGC x external shading factor",
                    "nzeb.in (USAID / Environmental Design Solutions), Shading: overhangs on south-oriented windows block summer sun and admit winter sun"],
        "yt_title": "Exit Door Andar Khule? Darwaze aur Khidki ke 3 Myths | Myth vs Fact Ep 24 #shorts",
        "tags": ["fire exit door", "nbc 2016", "fire door", "fire safety india", "chajja", "sun shading", "window design", "eco niwas samhita",
                 "myth vs fact", "architecture", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf24.json", "w"), indent=1, ensure_ascii=False)
print("ok")
