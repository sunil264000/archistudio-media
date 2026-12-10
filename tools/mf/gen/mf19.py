"""Builds tools/mf/specs/mf19.json (Electrical wiring ke 3 myths). Facts: pipeline/research/mf19.md
(wire size: Puducherry Electricity Dept self-certification annexure + IS 732 summary; MCB vs RCD: CEA Safety Regs 2023 Reg 44 + Wikipedia RCD + ABB India;
sockets: Puducherry annexure 6 A lighting / 16 A power + BIS blog; 2000/230 = 8.7 A)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; COPPER = [214, 132, 70]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def person(x, y, c):
    return [C(x, y, 18, c, 4), L([[x, y + 18], [x, y + 95]], c, 4), L([[x, y + 95], [x - 22, y + 150]], c, 4), L([[x, y + 95], [x + 22, y + 150]], c, 4),
            L([[x, y + 45], [x - 50, y + 30]], c, 4), L([[x, y + 45], [x + 25, y + 85]], c, 4)]
def heat(x, y):
    return [["arc", [x - 12, y, x + 12, y + 30], 90, 270, RED, 3], ["arc", [x - 12, y + 30, x + 12, y + 60], 270, 450, RED, 3]]
# 1 thin wire
m1 = [R([90, 180, 200, 400], LINE, 4, PAPER), T(145, 145, "DB", 30, WHITE), R([115, 220, 175, 260], BLUE, 3), R([115, 290, 175, 330], BLUE, 3),
      L([[175, 310], [560, 310]], COPPER, 2), R([560, 240, 760, 380], LINE, 4, PAPER), T(660, 310, "AC", 48, WHITE),
      T(370, 280, "1 sq mm wire", 32, COPPER), T(450, 440, "patli wire bhi chalegi?", 40, RED)]
f1 = [C(220, 270, 40, LINE, 3, PAPER), C(220, 270, 22, COPPER, 2, COPPER), T(220, 345, "1 - 1.5 sq mm", 32, COPPER), T(220, 385, "light, pankha", 30, WHITE),
      C(560, 270, 62, LINE, 3, PAPER), C(560, 270, 40, COPPER, 2, COPPER), T(560, 370, "2.5 - 4 sq mm", 32, COPPER), T(560, 410, "AC, geyser, heater", 30, WHITE),
      T(780, 205, "patli wire", 30, RED), T(780, 240, "pe AC =", 30, RED)] + heat(760, 290) + heat(800, 290) + [T(780, 375, "garam, aag", 30, RED),
      T(450, 100, "Wire ka size load ke hisaab se", 40, GOLD)]
# 2 MCB vs RCCB
m2 = [R([120, 170, 300, 420], LINE, 4, PAPER), T(210, 135, "DB", 30, WHITE), R([150, 210, 270, 270], BLUE, 3, [40, 70, 110]), T(210, 240, "MCB", 32, BLUE),
      L([[300, 300], [470, 300]], COPPER, 3), R([470, 260, 530, 340], LINE, 3, PAPER)] + person(600, 220, WHITE) + [
      T(450, 470, "MCB hai, shock nahi lagega?", 40, RED)]
f2 = [T(250, 165, "MCB trip", 34, BLUE), R([150, 210, 350, 430], BLUE, 4, [40, 70, 110]), T(250, 285, "16 A", 56, BLUE), T(250, 345, "= 16000 mA", 30, WHITE),
      T(250, 395, "overload, short", 26, DIM),
      T(650, 165, "RCCB trip", 34, GREEN), R([550, 210, 750, 430], GREEN, 4, [30, 90, 60]), T(650, 285, "30 mA", 56, GREEN), T(650, 345, "= 0.03 A", 30, WHITE),
      T(650, 395, "shock se bachao", 26, WHITE), T(450, 320, "vs", 40, DIM),
      T(450, 100, "MCB overload ke liye, shock ke liye RCCB", 34, GOLD)]
# 3 one socket
m3 = [R([120, 200, 260, 340], LINE, 4, PAPER), C(165, 270, 12, LINE, 3), C(215, 270, 12, LINE, 3), C(190, 235, 9, LINE, 3), T(190, 370, "6A socket", 30, WHITE),
      L([[260, 270], [380, 270]], COPPER, 3), R([380, 240, 640, 300], LINE, 4, PAPER)]
for x in (420, 490, 560, 620):
    m3 += [C(x - 10, 270, 6, LINE, 2), C(x + 10, 270, 6, LINE, 2)]
m3 += [T(450, 350, "heater + iron + kettle", 32, ORANGE), T(450, 440, "ek socket, sab chalao?", 40, RED)]
f3 = [T(250, 190, "2000 W heater", 34, ORANGE), T(250, 250, "2000 / 230", 36, WHITE), T(250, 330, "8.7 A", 70, RED),
      T(450, 330, ">", 70, RED), T(640, 330, "6 A", 70, WHITE), T(640, 250, "light board", 30, DIM), T(640, 190, "socket", 34, WHITE),
      T(450, 420, "Heater, AC, geyser: 16A power socket", 32, GREEN),
      T(450, 100, "6A socket pe heater = overload", 40, GOLD)]
spec = {"ep": 19, "id": "mf19", "title": "Electrical wiring ke 3 myths", "hue": [30, 30, 10], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Patli wire?", "myth": "Patli wire bhi chalegi, current toh wahi hai",
                   "fact": "Wire load ke hisaab se: light/pankha 1-1.5 sq mm, AC/geyser/heater 2.5-4 sq mm copper, ISI mark. Patli wire garam hoti hai",
                   "src": "Puducherry Electricity Dept; IS 732", "myth_d": m1, "fact_d": f1},
                  {"short": "MCB = safe?", "myth": "MCB laga hai, toh shock (current) nahi lagega",
                   "fact": "MCB sirf overload/short circuit pe girta hai. Shock ke liye RCCB (RCD) 30 mA, ghar mein zaroori",
                   "src": "CEA Safety Regulations 2023, Reg 44", "myth_d": m2, "fact_d": f2},
                  {"short": "Ek socket?", "myth": "Extension laga ke ek socket pe sab chala lo",
                   "fact": "Socket ki rating hoti hai: light board 6 A, power 16 A. 2000 W heater = 8.7 A, 6 A socket overload",
                   "src": "Puducherry Electricity Dept; BIS", "myth_d": m3, "fact_d": f3}],
        "note": "Note: wiring ka kaam licensed electrician se karwao; ye awareness hai, design spec nahi.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Paani ki tanki aur plumbing ke 3 myths",
        "comment": "Tumhare ghar ke DB mein RCCB hai ya sirf MCB? Check karke comment karo 👇 (Jo naya ghar bana raha hai use bhejo)",
        "sources": ["Puducherry Electricity Department, Self-Certification Annexure: 2.5-4.0 sq mm for high-power appliances, 1.0/1.5 sq mm for lighting circuits; lighting-board sockets not more than 6 A; 16 A or 6/16 A sockets for power circuits; installation controlled by an RCD not exceeding 30 mA",
                    "IS 732 summary (infralens): minimum 1.0 sq mm copper for lighting circuits, 2.5 sq mm copper for power circuits",
                    "CEA (Measures relating to Safety and Electric Supply) Regulations 2023, Reg 44: domestic installations to use a residual current device with residual operating current not exceeding 30 mA",
                    "Wikipedia, Residual-current device: conventional circuit breakers or fuses only break the circuit when the total current is excessive; an RCD cannot protect against overload or short circuit",
                    "ABB India, Selecting the right RCCB: household RCCB 30 mA protects people from shock, used in series with an MCB or fuse",
                    "BIS, Standards for plugs, socket outlets and switches: higher-rating plugs shall not be inserted into lower-rated sockets; overloading causes abnormal heat",
                    "Delhi discom advisory (The Pioneer, 13 May 2026): ISI-marked wiring, avoid overloading sockets with multiple devices; 2000 W / 230 V = 8.7 A"],
        "yt_title": "Electrical Wiring ke 3 Myths: MCB se Shock nahi? | Myth vs Fact Ep 19 #shorts",
        "tags": ["electrical wiring", "house wiring", "mcb vs rccb", "rccb 30ma", "wire size", "socket overload", "electrical safety",
                 "home construction tips", "myth vs fact", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf19.json", "w"), indent=1, ensure_ascii=False)
print("ok")
