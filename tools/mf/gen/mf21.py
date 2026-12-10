"""Builds tools/mf/specs/mf21.json (Aag / fire safety ke 3 myths). Facts: pipeline/research/mf21.md
(lift: Delhi Fire Service + Fire and Rescue NSW; water: DFS electrical fire + West Sussex FRS chip pan; smoke: Tennessee SFMO + Nagaland SDMA + MSU)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]; SMOKE = [150, 150, 160]; SAND = [214, 180, 120]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def flame(x, y, s=1.0, c=ORANGE):
    return [L([[x - 22 * s, y], [x - 26 * s, y - 30 * s], [x - 10 * s, y - 20 * s], [x, y - 60 * s], [x + 10 * s, y - 22 * s], [x + 24 * s, y - 34 * s], [x + 22 * s, y], [x - 22 * s, y]], c, 4)]
def person(x, y, c, crawl=False):
    if crawl:
        return [C(x + 70, y + 110, 16, c, 4), L([[x + 55, y + 118], [x - 30, y + 125]], c, 4), L([[x + 40, y + 120], [x + 45, y + 150]], c, 4),
                L([[x - 30, y + 125], [x - 50, y + 150], [x - 80, y + 150]], c, 4)]
    return [C(x, y, 16, c, 4), L([[x, y + 16], [x, y + 85]], c, 4), L([[x, y + 85], [x - 20, y + 140]], c, 4), L([[x, y + 85], [x + 20, y + 140]], c, 4),
            L([[x, y + 40], [x - 25, y + 70]], c, 4), L([[x, y + 40], [x + 25, y + 70]], c, 4)]
# 1 lift
m1 = [R([200, 100, 700, 460], LINE, 4), L([[200, 220], [700, 220]], LINE, 2), L([[200, 340], [700, 340]], LINE, 2),
      R([300, 100, 400, 460], LINE, 3, PAPER), T(350, 50, "LIFT", 32, WHITE), R([310, 360, 390, 450], BLUE, 3)] + person(350, 375, WHITE)[:1] + \
     flame(560, 450) + flame(610, 450, 0.7) + [T(560, 250, "aag", 32, ORANGE), A([350, 370], [350, 250], DIM, 3), T(560, 140, "jaldi niklo?", 32, DIM)]
f1 = [R([170, 100, 330, 440], LINE, 4, PAPER), T(250, 50, "LIFT", 32, RED), A([250, 430], [250, 130], SMOKE, 6), A([215, 400], [215, 160], SMOKE, 4), A([285, 400], [285, 160], SMOKE, 4),
      T(410, 250, "dhuan", 30, SMOKE), T(250, 470, "chimney ban jaati hai", 28, RED), T(250, 505, "bijli jaaye toh fasoge", 28, RED),
      L([[520, 440], [580, 440], [580, 380], [640, 380], [640, 320], [700, 320], [700, 260], [760, 260], [760, 200]], GREEN, 5),
      T(640, 140, "SEEDHI", 40, GREEN), A([760, 230], [560, 420], GREEN, 3),
      T(450, 10, "Aag mein lift nahi, seedhi", 36, GOLD)]
# 2 water on every fire
m2 = [R([150, 320, 360, 360], LINE, 4, PAPER), L([[180, 320], [200, 280], [310, 280], [330, 320]], LINE, 4)] + flame(255, 275, 1.2) + [
      T(255, 400, "tel ki kadhai", 28, WHITE),
      R([560, 180, 700, 340], LINE, 4, PAPER), C(600, 260, 14, LINE, 3), C(660, 260, 14, LINE, 3)] + flame(630, 175, 0.9) + [T(630, 400, "bijli board", 28, WHITE),
      L([[470, 150], [470, 220]], BLUE, 6), L([[440, 150], [500, 150]], BLUE, 6), T(470, 90, "paani?", 34, BLUE)]
f2 = [R([120, 330, 330, 370], LINE, 4, PAPER), L([[150, 330], [170, 290], [280, 290], [300, 330]], LINE, 4),
      C(225, 220, 90, RED, 5), C(225, 220, 55, ORANGE, 4), T(225, 90, "FIREBALL", 34, RED), T(225, 400, "tel + paani", 28, WHITE),
      T(225, 440, "aanch band, dhakkan", 28, GREEN),
      R([560, 230, 700, 370], LINE, 4, PAPER), C(600, 300, 13, LINE, 3), C(660, 300, 13, LINE, 3),
      T(630, 150, "1. MAIN OFF", 30, GREEN), T(630, 400, "2. sand / CO2", 30, SAND), T(630, 440, "dry powder", 28, SAND),
      T(450, 30, "Har aag paani se nahi bujhti", 36, GOLD)]
# 3 smoke
m3 = [R([150, 120, 750, 460], LINE, 4)] + flame(250, 455, 1.1) + person(560, 310, WHITE) + [A([610, 380], [740, 380], DIM, 4),
      T(450, 170, "khade hoke bhaago", 32, DIM)]
f3 = [R([150, 100, 750, 460], LINE, 4), R([152, 102, 748, 260], SMOKE, 2, [90, 90, 100]), T(450, 150, "garam dhuan + zehreeli gas: upar", 30, WHITE),
      A([300, 200], [300, 250], SMOKE, 3), A([600, 200], [600, 250], SMOKE, 3)] + person(560, 310, GREEN, crawl=True) + [
      A([620, 440], [740, 440], GREEN, 4), T(380, 330, "neeche saaf hawa", 30, GREEN), T(380, 370, "geela kapda naak pe", 26, GREEN),
      T(450, 30, "Zyadatar maut dhuen se: jhuk ke niklo", 32, GOLD)]
spec = {"ep": 21, "id": "mf21", "title": "Aag (fire safety) ke 3 myths", "hue": [60, 20, 10], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Lift?", "myth": "Aag lage toh lift se jaldi neeche niklo",
                   "fact": "Aag mein lift kabhi nahi: shaft mein dhuan bharta hai, bijli jaaye toh andar fasoge. Seedhi / fire exit use karo",
                   "src": "Delhi Fire Service; Fire & Rescue NSW", "myth_d": m1, "fact_d": f1},
                  {"short": "Paani?", "myth": "Har aag paani daalke bujha do",
                   "fact": "Tel ki aag pe paani = fireball: aanch band, dhakkan ya fire blanket. Bijli ki aag: pehle main switch off, phir sand / CO2 / dry powder",
                   "src": "Delhi Fire Service; West Sussex FRS", "myth_d": m2, "fact_d": f2},
                  {"short": "Bhaago?", "myth": "Aag mein log jalne se marte hain, khade hoke bhaago",
                   "fact": "Zyadatar maut dhuen se hoti hai. Garam dhuan chhat pe jama hota hai: neeche jhuk ke niklo, naak pe geela kapda",
                   "src": "Tennessee State Fire Marshal; Nagaland SDMA", "myth_d": m3, "fact_d": f3}],
        "note": "Note: aag lage toh pehle sabko bahar nikalo aur fire brigade 101 / emergency 112 ko call karo. Ye awareness hai, training nahi.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Ramp aur accessibility ke 3 myths",
        "comment": "Tumhari building / ghar mein fire exit ya doosri seedhi hai? Comment karo 👇 (Family group mein bhejo, kisi ki jaan bach sakti hai)",
        "sources": ["Delhi Fire Service, Fire precautions (dfs.delhi.gov.in): do not use lift as a means of escape; switch off the electric supply of the fire affected areas; use dry sand, CO2, dry powder or Halon extinguishers on electrical fires",
                    "Fire and Rescue NSW, High-rise fire safety: don't use lifts in a fire, use emergency exits or fire stairs",
                    "West Sussex Fire & Rescue Service, Kitchen safety: never use water on a chip pan fire, it will cause a fireball; turn off the heat if safe; fire blanket over the pan",
                    "Tennessee State Fire Marshal's Office (2018): most home fire fatalities are not caused by burns but by smoke inhalation; get low and go under the smoke",
                    "Nagaland State Disaster Management Authority, Dos and don'ts during fire: crawl low under smoke, heavy smoke and poisonous gases collect first along the ceiling; cover nose and mouth with a moist cloth",
                    "Michigan State University Extension: smoke inhalation is the most common cause of death in house fires"],
        "yt_title": "Aag lage toh Lift? Fire Safety ke 3 Myths | Myth vs Fact Ep 21 #shorts",
        "tags": ["fire safety", "fire safety tips", "home fire", "kitchen fire", "electrical fire", "smoke inhalation", "fire exit", "building safety",
                 "myth vs fact", "architecture", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf21.json", "w"), indent=1, ensure_ascii=False)
print("ok")
