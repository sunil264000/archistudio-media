"""Builds tools/mf/specs/mf11.json (Architect vs engineer vs thekedaar ke 3 myths). Facts: pipeline/research/mf11.md (Architects Act 1972 Sec 37, SC 17-Mar-2020 Council of Architecture v Mukesh Goyal, MBBL 2016 Cl 2.11.1)"""
import json
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]
def T(x, y, s, sz, c): return ["text", [x, y], s, sz, c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w, f=None): return ["circle", [x, y, r], c, w, f]
def card(x0, y0, x1, y1, name, title, tc):
    return [R([x0, y0, x1, y1], LINE, 5, PAPER), T((x0 + x1) // 2, y0 + 50, name, 34, WHITE), T((x0 + x1) // 2, y0 + 120, title, 44, tc),
            L([[x0 + 60, y1 - 50], [x1 - 60, y1 - 50]], DIM, 3), T((x0 + x1) // 2, y1 - 40, "98XXX XXXXX", 22, DIM)]
def lock(cx, cy, c):
    return [["arc", [cx - 26, cy - 62, cx + 26, cy - 10], 180, 360, c, 6], L([[cx - 26, cy - 36], [cx - 26, cy - 20]], c, 6), L([[cx + 26, cy - 36], [cx + 26, cy - 20]], c, 6),
            R([cx - 38, cy - 22, cx + 38, cy + 34], c, 5, c)]
def house(cx, base, w, h, c):
    return [L([[cx - w, base], [cx - w, base - h], [cx, base - h - w * .7], [cx + w, base - h], [cx + w, base], [cx - w, base]], c, 6),
            R([cx - 28, base - 90, cx + 28, base], c, 4)]
# 1 title
m1 = card(220, 160, 680, 420, "Raju Kumar", "ARCHITECT", GOLD) + [T(760, 230, "?", 70, RED), T(450, 60, "card pe 'Architect' koi bhi likhe", 38, WHITE)]
f1 = card(160, 160, 520, 380, "Raju Kumar", "ARCHITECT", DIM) + [L([[190, 300], [490, 260]], RED, 7),
      C(660, 250, 70, GREEN, 5), T(660, 230, "CoA", 34, GREEN), T(660, 272, "Reg. No.", 22, WHITE),
      T(450, 420, "1st baar: fine Rs 500 tak", 28, GOLD), T(450, 462, "phir: 6 mahine jail / Rs 1000", 28, RED),
      T(450, 60, "title sirf CoA-registered ka", 38, GOLD), T(450, 110, "Architects Act 1972, Sec 37", 28, WHITE)]
# 2 practice
m2 = house(450, 420, 150, 150, LINE) + lock(450, 300, RED) + [T(450, 445, "ghar ka design", 30, LINE), T(450, 60, "design sirf architect kar sakta hai", 36, WHITE)]
f2 = [R([140, 170, 420, 410], GREEN, 5, [40, 62, 52]), T(280, 205, "TITLE", 34, GREEN), T(280, 245, "'Architect'", 26, WHITE)] + lock(280, 340, GREEN) + \
     [R([480, 170, 760, 410], BLUE, 5, [40, 52, 70]), T(620, 205, "KAAM", 34, BLUE), T(620, 245, "design / practice", 24, WHITE),
      T(620, 330, "OPEN", 46, BLUE), T(280, 440, "protected", 26, GREEN), T(620, 440, "ban nahi", 26, BLUE),
      T(450, 60, "Act title bachata hai, kaam nahi", 38, GOLD), T(450, 110, "Supreme Court, 17 Mar 2020", 28, WHITE)]
# 3 signing
def sheet(x0, y0, x1, y1):
    return [R([x0, y0, x1, y1], LINE, 5, PAPER), R([x0 + 40, y0 + 30, x0 + 200, y0 + 140], DIM, 3), L([[x0 + 120, y0 + 30], [x0 + 120, y0 + 140]], DIM, 3),
            L([[x0 + 40, y0 + 85], [x0 + 200, y0 + 85]], DIM, 3)]
m3 = sheet(220, 160, 680, 420) + [T(560, 210, "NAKSHA", 30, WHITE), L([[480, 370], [640, 370]], LINE, 3), T(560, 390, "sign: koi bhi?", 24, RED),
      T(450, 60, "naksha pe kisi ka bhi sign chalega", 36, WHITE)]
f3 = sheet(140, 160, 760, 360) + [T(560, 205, "NAKSHA (plan)", 28, WHITE),
      L([[380, 300], [520, 300]], LINE, 3), T(450, 318, "Owner", 24, LINE), L([[560, 300], [720, 300]], GREEN, 3), T(640, 318, "Architect (CoA)", 22, GREEN),
      T(450, 410, "ya Engineer: sirf 500 sq m tak ka plot", 30, GOLD),
      T(450, 60, "owner + registered architect", 38, GOLD), T(450, 110, "Model Bye-Laws 2016, Cl 2.11.1", 28, WHITE)]
spec = {"ep": 11, "id": "mf11", "title": "Architect ke 3 myths", "hue": [30, 38, 52], "hook": ["Ye 3 baatein sab maante hain...", "Sab galat"],
        "myths": [{"short": "'Architect' koi bhi?", "myth": "Visiting card pe 'Architect' koi bhi likh sakta hai",
                   "fact": "Sirf Council of Architecture (CoA) registered hi 'architect' title use kar sakta hai. Pehli baar Rs 500 tak fine, dobara 6 mahine tak jail ya Rs 1000",
                   "src": "Architects Act 1972, Sec 37", "myth_d": m1, "fact_d": f1},
                  {"short": "Design sirf architect?", "myth": "Kanoon kehta hai design sirf architect kar sakta hai",
                   "fact": "Architects Act sirf TITLE protect karta hai, kaam nahi. Bina registration design karna ban nahi, par khud ko 'architect' kehna ban hai",
                   "src": "Supreme Court, CoA v. Mukesh Goyal, 17 Mar 2020", "myth_d": m2, "fact_d": f2},
                  {"short": "Kisi ka bhi sign?", "myth": "Naksha pass? Kisi ka bhi sign chalega",
                   "fact": "Plans pe owner ke saath CoA-registered architect ka sign; engineer sirf 500 sq m tak ke plot ke liye (state bye-laws alag ho sakte hain)",
                   "src": "Model Building Bye-Laws 2016, Cl 2.11.1", "myth_d": m3, "fact_d": f3}],
        "note": "Note: plan signing ka rule Model Building Bye-Laws 2016 ka hai; apne sheher/state ke bye-laws dekho. Architect ki registration Council of Architecture (coa.gov.in) pe check kar sakte ho.",
        "end": ["Kaunsa myth", "tum maante the?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Column aur beam ke 3 myths",
        "comment": "Tumhara ghar kisne design kiya: architect, engineer ya thekedaar? Comment mein batao 👇 (Ghar banwane wale dost ko bhejo)",
        "sources": ["Architects Act 1972, Sec 37(1)-(2) (India Code A1972-20, indiacode.nic.in)",
                    "Supreme Court of India, Council of Architecture v. Mukesh Goyal, judgment 17 Mar 2020 (api.sci.gov.in); SCC Online and LiveLaw reports",
                    "Model Building Bye-Laws 2016, MoHUA, Cl 2.11.1 Signing the Building Plans (mohua.gov.in)"],
        "yt_title": "Architect Kaun Hai? Architects Act + Supreme Court | Architect Ke 3 Myths | Ep 11 #shorts",
        "tags": ["architect vs engineer", "architects act 1972", "council of architecture", "who can sign building plan", "building plan approval",
                 "model building bye laws 2016", "house construction tips", "architecture student", "civil engineering", "hinglish", "myth vs fact", "the arch studio", "barch"]}
json.dump(spec, open("tools/mf/specs/mf11.json", "w"), indent=1, ensure_ascii=False)
print("ok")
