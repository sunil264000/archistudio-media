"""Builds tools/mf/specs/mf23.json (Solar aur energy ke 3 myths). Facts: pipeline/research/mf23.md
(Energy Saving Trust + SunPower; PIB Ministry of Power 2018 + Business Standard/BEE; BEE ENS 2024 Cl 5.2.1.3 + TERI 2021)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 60]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def sun(x, y, c):
    p = [C(x, y, 42, c, 5)]
    for dx, dy in [(0, -70), (0, 70), (-70, 0), (70, 0), (-50, -50), (50, -50), (-50, 50), (50, 50)]:
        p += [L([[x + dx * 0.8, y + dy * 0.8], [x + dx * 1.15, y + dy * 1.15]], c, 4)]
    return p
def cloud(x, y, c):
    return [C(x - 55, y + 10, 38, c, 4), C(x, y - 15, 50, c, 4), C(x + 60, y + 10, 38, c, 4), L([[x - 93, y + 48], [x + 98, y + 48]], c, 4)]
def panel(x, y, c):  # tilted panel with grid on a stand
    return [L([[x, y], [x + 260, y - 90], [x + 290, y - 40], [x + 30, y + 50], [x, y]], c, 5), L([[x + 87, y - 30], [x + 117, y + 20]], c, 2),
            L([[x + 173, y - 60], [x + 203, y - 10]], c, 2), L([[x + 15, y + 25], [x + 275, y - 65]], c, 2),
            L([[x + 40, y + 47], [x + 40, y + 120]], c, 4), L([[x + 250, y - 45], [x + 250, y + 120]], c, 4), L([[x - 20, y + 120], [x + 320, y + 120]], DIM, 3)]
# 1 solar in clouds
m1 = sun(230, 140, DIM) + cloud(330, 200, WHITE) + panel(330, 400, LINE) + [T(450, 590, "badal aaye = bijli ZERO?", 38, DIM),
      T(760, 330, "0 W ?", 48, RED)]
f1 = sun(160, 130, GOLD) + cloud(330, 170, WHITE) + panel(380, 400, BLUE) + [
      A([290, 230], [440, 370], GOLD, 3), A([350, 230], [520, 345], GOLD, 3), A([410, 230], [600, 315], GOLD, 3),
      T(470, 30, "light badal ke paar bhi aati hai", 36, GOLD), T(760, 200, "kam,", 40, GREEN), T(760, 255, "par zero nahi", 36, GREEN)]
# 2 AC at 16
def ac(x, y, setp, c, tc):
    return [R([x, y, x + 300, y + 90], c, 4, PAPER), T(x + 150, y + 38, setp, 46, tc)]
m2 = ac(300, 110, "16°C", LINE, BLUE) + [A([450, 220], [450, 330], BLUE, 5), A([350, 220], [300, 320], BLUE, 4), A([550, 220], [600, 320], BLUE, 4),
      T(450, 400, "jaldi thanda?", 44, WHITE), T(450, 470, "turbo mode!", 36, DIM)]
f2 = ac(60, 80, "16°C", LINE, BLUE) + ac(540, 80, "24°C", LINE, GREEN) + [
      T(210, 220, "compressor", 32, WHITE), T(690, 220, "compressor", 32, WHITE), T(450, 220, "=", 50, GOLD),
      T(210, 270, "same cooling", 30, DIM), T(690, 270, "same cooling", 30, DIM),
      R([110, 330, 310, 380], RED, 3, [120, 50, 50]), T(210, 410, "zyada der chalta", 30, RED),
      R([590, 330, 700, 380], GREEN, 3, [40, 100, 70]), T(690, 410, "kam bill", 30, GREEN),
      T(450, 500, "+1°C = ~6% bijli bachat", 42, GOLD)]
# 3 insulation only cold countries
def house(x, y, c, roof_ins=False):
    p = [R([x, y - 200, x + 300, y], c, 4, PAPER), L([[x - 20, y - 200], [x + 320, y - 200]], c, 6)]
    if roof_ins: p += [R([x - 20, y - 232, x + 320, y - 206], GOLD, 3, [110, 90, 40]), ["hatch", [x - 20, y - 232, x + 320, y - 206], GOLD]]
    return p
m3 = house(140, 470, LINE) + [T(290, 360, "AC", 44, WHITE), T(650, 200, "thande desh", 38, BLUE), T(650, 270, "insulation", 34, BLUE),
      T(650, 320, "sirf yahan?", 34, BLUE), T(450, 550, "hum toh garam desh hain", 34, DIM)]
f3 = sun(90, 90, ORANGE) + house(80, 500, LINE) + house(500, 500, LINE, roof_ins=True) + [
      A([200, 150], [200, 330], ORANGE, 5), A([280, 150], [280, 330], ORANGE, 5), A([620, 150], [620, 245], ORANGE, 5), A([700, 150], [700, 245], ORANGE, 5),
      T(230, 420, "top floor tapta", 32, RED), T(650, 420, "heat ruki", 32, GREEN),
      T(450, 30, "garmi bhi andar aane se roko", 34, WHITE)]
spec = {"ep": 23, "id": "mf23", "title": "Solar aur energy ke 3 myths", "hue": [60, 45, 15], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Badal mein solar?", "myth": "Badal aaye toh solar panel bilkul kaam nahi karta",
                   "fact": "Light badal ke paar bhi pahunchti hai. Cloudy din mein output kam hota hai, par zero nahi. Best performance direct dhoop mein",
                   "src": "Energy Saving Trust (UK); SunPower", "myth_d": m1, "fact_d": f1},
                  {"short": "AC 16°C?", "myth": "AC 16°C pe rakho toh kamra jaldi thanda hota hai",
                   "fact": "Compressor ki cooling har setting pe same hai, 16 pe bas zyada der chalta hai. Har 1°C upar = ~6% bijli bachat. BEE default: 24°C",
                   "src": "PIB, Ministry of Power (2018); BEE", "myth_d": m2, "fact_d": f2},
                  {"short": "Insulation?", "myth": "Insulation sirf thande deshon ke liye hai",
                   "fact": "Garmi bhi chhat se andar aati hai. India ka residential code har climate zone mein roof U-value max 1.2 W/m²K maangta hai. Top floor ko sabse zyada fayda",
                   "src": "BEE Eco Niwas Samhita 2024 Cl 5.2.1.3; TERI", "myth_d": m3, "fact_d": f3}],
        "note": "Note: bachat ke numbers estimate hain; asli bill AC model, kamre ke size aur mausam pe depend karta hai.", "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Darwaze aur khidki ke 3 myths",
        "comment": "Tumhare ghar AC kitne degree pe chalta hai? 16, 20 ya 24? Comment karo 👇 (Jo AC 16 pe chalate hain, unko bhejo)",
        "sources": ["Energy Saving Trust, 'Myths about solar': panels work best in direct sunlight but still generate electricity on cloudy days (light that passes through clouds)",
                    "SunPower, 'Do solar panels work on cloudy days?': output drops under clouds but does not stop",
                    "PIB, Ministry of Power, 22 Jun 2018 (PRID 1537124): cooling action of the compressor is the same at other settings; each 1 °C increase saves about 6% electricity; default 24 °C",
                    "Business Standard / ANI, 29 Jun 2018: BEE estimate, about 6% electricity saved per 1 °C",
                    "BEE Eco Niwas Samhita 2024 (Energy Conservation Building Code for Residential Buildings), Cl 5.2.1.3: maximum roof U-value 1.2 W/m2K; Cl 8.3.8.1(C): applies to hot-dry, warm-humid and other zones",
                    "TERI, Thermal Comfort Prescription (2021), Sec 4.3: a large reduction in heat gains is possible for the top floor with roof insulation"],
        "yt_title": "AC 16 pe jaldi thanda? Solar aur Energy ke 3 Myths | Myth vs Fact Ep 23 #shorts",
        "tags": ["ac temperature 24 degree", "solar panel cloudy day", "roof insulation india", "eco niwas samhita", "bee", "energy saving",
                 "bijli bill", "myth vs fact", "architecture", "civil engineering", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf23.json", "w"), indent=1, ensure_ascii=False)
print("ok")
