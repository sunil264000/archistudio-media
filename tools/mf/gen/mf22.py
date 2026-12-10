"""Builds tools/mf/specs/mf22.json (Ramp aur accessibility ke 3 myths). Facts: pipeline/research/mf22.md
(Harmonised Guidelines 2016 Cl 7.2.2/7.2.5/7.2.6/7.3 + 2021 MoHUA summary; RPwD Act 2016 Sec 44 + Vidhi)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def chair(x, y, c):  # simple wheelchair: big wheel, seat, back, person head
    return [C(x, y, 34, c, 4), C(x + 46, y + 22, 12, c, 3), L([[x - 10, y - 30], [x + 46, y - 30], [x + 46, y + 10]], c, 4),
            L([[x - 10, y - 30], [x - 18, y - 90]], c, 4), C(x + 4, y - 112, 16, c, 4), L([[x + 4, y - 96], [x + 4, y - 40]], c, 4)]
def bldg(x, y, w, h, name, c, ramp=False, stair=True):
    p = [R([x, y - h, x + w, y], c, 4, PAPER), R([x + w / 2 - 18, y - 60, x + w / 2 + 18, y], c, 3), T(x + w / 2, y - h - 46, name, 32, c)]
    if stair: p += [L([[x - 60, y], [x - 60, y - 15], [x - 40, y - 15], [x - 40, y - 30], [x - 20, y - 30], [x - 20, y - 45], [x, y - 45]], LINE, 3)]
    if ramp: p += [L([[x + w, y - 40], [x + w + 120, y]], GREEN, 5)]
    return p
# 1 steep ramp
m1 = [L([[200, 450], [620, 450], [620, 210], [200, 450]], LINE, 5)] + chair(430, 300, WHITE) + [
      T(720, 330, "1 : 2", 40, RED), A([330, 330], [250, 390], RED, 4), T(410, 120, "jitni jagah, utni ramp?", 38, DIM)]
f1 = [L([[60, 440], [800, 440], [800, 380], [60, 440]], GREEN, 5), T(430, 455, "12 m", 36, GOLD), T(850, 410, "1 m", 36, GOLD),
      L([[60, 508], [800, 508]], GOLD, 2), L([[830, 380], [830, 440]], GOLD, 2),
      T(430, 290, "MAX 1 : 12", 70, GREEN), T(430, 220, "rise zyada? 1:15 / 1:20", 36, WHITE),
      T(430, 160, "har 9 m pe level landing (1.5 m)", 36, WHITE), T(450, 40, "Ramp ka slope fixed hai", 36, GOLD)]
# 2 only hospitals
m2 = bldg(140, 450, 200, 220, "HOSPITAL", WHITE, ramp=True, stair=False) + [T(450, 400, "ramp", 34, GREEN),
      R([560, 230, 760, 450], DIM, 3, PAPER), T(660, 200, "baaki sab", 34, DIM), T(660, 330, "?", 60, DIM), T(450, 520, "baaki ko kya zaroorat?", 36, DIM)]
f2 = bldg(80, 390, 150, 150, "MALL", LINE, ramp=True, stair=False) + bldg(350, 390, 150, 190, "OFFICE", LINE, ramp=True, stair=False) + \
     bldg(620, 390, 150, 130, "SCHOOL", LINE, ramp=True, stair=False) + [
      T(450, 425, "plan pass + completion tabhi", 38, GREEN), T(450, 478, "jab accessibility norms follow hon", 34, WHITE),
      T(450, 30, "RPwD Act 2016, Sec 44", 36, GOLD)]
# 3 railing optional
m3 = [L([[150, 450], [250, 450], [250, 400], [350, 400], [350, 350], [450, 350], [450, 300], [550, 300], [550, 250], [700, 250]], LINE, 5),
      C(470, 200, 16, WHITE, 4), L([[470, 216], [470, 280]], WHITE, 4), T(430, 110, "railing? design ka shauk", 38, DIM),
      T(650, 400, "dadi / dadu", 34, WHITE)]
f3 = [L([[120, 470], [760, 330]], LINE, 6), L([[120, 300], [760, 160]], GREEN, 5), L([[120, 340], [760, 200]], GREEN, 3),
      L([[60, 300], [120, 300]], GREEN, 5), L([[760, 160], [820, 160]], GREEN, 5), T(330, 470, "dono taraf railing", 36, GREEN),
      L([[560, 375], [560, 248]], GOLD, 2), T(665, 392, "760-900 mm", 36, GOLD), T(110, 250, "+300 mm", 32, GOLD),
      T(440, 40, "Rise > 150 mm? Dono side handrail", 34, GOLD)]
spec = {"ep": 22, "id": "mf22", "title": "Ramp aur accessibility ke 3 myths", "hue": [20, 50, 60], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "Ramp slope?", "myth": "Ramp jitna bhi steep ho, chalega",
                   "fact": "Ramp max 1:12: 1 m upar jaane ke liye 12 m lambi. Zyada oonchai ho toh aur dheemi (1:15, 1:20), har 9 m pe level landing",
                   "src": "Harmonised Guidelines (MoUD) Cl 7.2.2, 7.2.5", "myth_d": m1, "fact_d": f1},
                  {"short": "Sirf hospital?", "myth": "Ramp aur accessibility sirf hospital ke liye hai",
                   "fact": "Mall, office, school, cinema: kisi bhi establishment ka plan pass aur completion certificate tabhi, jab accessibility norms follow hon",
                   "src": "RPwD Act 2016 Sec 44; Vidhi Legal Policy", "myth_d": m2, "fact_d": f2},
                  {"short": "Railing?", "myth": "Ramp ya seedhi pe railing optional hai",
                   "fact": "150 mm se zyada rise wali ramp pe dono taraf railing, 760-900 mm oonchi, landing pe bhi lagatar. Seedhi ki railing 300 mm aage tak",
                   "src": "Harmonised Guidelines (MoUD) Cl 7.2.6, 7.3", "myth_d": m3, "fact_d": f3}],
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Solar aur energy ke 3 myths",
        "comment": "Tumhare college / office / mall ki ramp 1:12 hai ya seedhi chadhai? Comment karo 👇 (Jinke ghar buzurg hain, unko bhejo)",
        "sources": ["MoUD Harmonised Guidelines and Space Standards for Barrier-Free Built Environment for Persons with Disabilities and Elderly Persons (2016), Cl 7.2.2 Table 7-1 (1:12 up to 750 mm rise, 1:15 / 1:20 for bigger rise), 7.2.5 (landings >= 1500 mm, max 9 m apart), 7.2.6 (handrails both sides for rise > 150 mm, 760-900 mm), 7.3 (stair handrail 300 mm beyond top and bottom step)",
                    "MoHUA Harmonised Guidelines and Standards for Universal Accessibility in India 2021: ramp gradient 1:12, min clear width 1200 mm (summary, gktoday.in)",
                    "Rights of Persons with Disabilities Act 2016, Sec 44: no establishment gets permission to build, a completion certificate or occupation unless it follows the accessibility rules under Sec 40",
                    "Vidhi Centre for Legal Policy, Building Accessibility: no building can be granted permission, completion or occupancy certificates without meeting accessibility norms"],
        "yt_title": "Ramp ka Slope kitna? Accessibility ke 3 Myths | Myth vs Fact Ep 22 #shorts",
        "tags": ["ramp design", "ramp slope 1:12", "accessibility", "universal design", "barrier free", "harmonised guidelines", "rpwd act 2016",
                 "handrail height", "myth vs fact", "architecture", "hinglish", "the arch studio"]}
json.dump(spec, open("tools/mf/specs/mf22.json", "w"), indent=1, ensure_ascii=False)
print("ok")
