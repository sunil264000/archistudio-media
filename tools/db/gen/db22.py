"""Builds tools/db/specs/db22.json (Door-window schedule ki 3 galtiyan, silent). Facts: pipeline/research/db22.md"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
def door(x, y, c=LINE, w=90):
    """door opening in a horizontal wall at y, hinge at x, swing up"""
    return [L([[x, y], [x, y - w]], c, 4), ["arc", [x - w, y - w, x + w, y + w], 270, 360, c, 3]]
def wall(y, x0=120, x1=780): return [L([[x0, y], [x1, y]], LINE, 8)]
def tag(x, y, s, c=GOLD): return [C(x, y, 42, c, 4), T(x, y - 22, s, 30, c)]
def table(x0, y0, rows, widths, c=LINE, rh=56, hc=GOLD):
    out = []; x = x0; tw = sum(widths)
    for i, r in enumerate(rows):
        y = y0 + i * rh; out.append(R([x0, y, x0 + tw, y + rh], c, 3, PAPER if i else None))
        xx = x0
        for wv, cell in zip(widths, r):
            out.append(T(xx + wv / 2, y + 8, cell, 32, hc if i == 0 else WHITE)); xx += wv
            if xx < x0 + tw: out.append(L([[xx, y], [xx, y + rh]], c, 2))
    return out
# 1 sizes written on every door in plan
m1 = wall(330) + door(200, 330) + door(420, 330) + door(640, 330) + [
      T(215, 150, "1000x2100", 32, RED), T(435, 150, "900x2100", 32, RED), T(655, 150, "1000x2100", 32, RED),
      T(215, 190, "teak, flush", 30, RED), T(435, 190, "PVC", 30, RED), T(655, 190, "teak, flush", 30, RED),
      T(450, 0, "Har darwaze pe poori detail", 44, DIM), T(450, 400, "sheet bhar gayi, padh nahi sakte", 38, RED)]
f1 = wall(250, 160, 740) + door(260, 250, w=70) + door(460, 250, w=70) + door(660, 250, w=70) + tag(300, 140, "D1") + tag(500, 140, "D2") + tag(700, 140, "D1") + \
     table(170, 300, [["TAG", "SIZE (mm)", "TYPE"], ["D1", "1000x2100", "flush"], ["D2", "900x2100", "PVC"]], [140, 260, 160]) + [
      T(450, 0, "Plan pe tag, detail table mein", 44, GREEN)]
# 2 same door different codes
m2 = wall(260) + door(200, 260) + door(420, 260) + door(640, 260) + tag(250, 150, "D1", RED) + tag(470, 150, "D2", RED) + tag(690, 150, "D3", RED) + [
      T(450, 300, "teeno same darwaze", 38, RED), T(450, 350, "par 3 alag naam", 38, RED), T(450, 0, "Har darwaze ka naya code", 44, DIM)]
f2 = wall(220, 160, 740) + door(260, 220, w=70) + door(460, 220, w=70) + door(660, 220, w=70) + tag(300, 110, "D1") + tag(500, 110, "D1") + tag(700, 110, "D1") + \
     table(190, 270, [["TAG", "SIZE (mm)", "NOS"], ["D1", "1000x2100", "3"]], [140, 260, 120]) + [T(450, 0, "Ek type = ek code + ginti", 44, GREEN)]
# 3 only width
m3 = table(190, 140, [["TAG", "SIZE"], ["W1", "1500"], ["D1", "1000"]], [200, 320], hc=DIM) + [
      T(450, 0, "Sirf chaudai likh di", 44, DIM), T(450, 340, "height? material? kuch nahi", 38, RED)]
f3 = table(90, 110, [["TAG", "W x H (mm)", "TYPE", "HARDWARE"], ["W1", "1500x1200", "alu.", "lock"], ["D1", "1000x2100", "flush", "hinge+lock"]],
           [100, 240, 130, 250]) + [T(450, 0, "Size W x H + type + hardware", 44, GREEN), T(450, 300, "(example sizes)", 30, DIM)]
spec = dict(DB, **{"ep": 22, "id": "db22", "title": "Door-window schedule ki 3 galtiyan",
        "hook": ["Plan pe 'D1' ka matlab kya?", "Door-window schedule ki 3 galtiyan"],
        "myths": [{"short": "Plan pe sab", "myth": "Har darwaze ke paas size aur material likh do",
                   "fact": "Plan pe sirf tag (jaise D1, W1); size, type, material sab ek table (schedule) mein. Tag = table ki row",
                   "src": "designingbuildings; nobledesktop", "myth_d": m1, "fact_d": f1},
                  {"short": "Har door naya code", "myth": "Har darwaze ko alag code do: D1, D2, D3...",
                   "fact": "Ek jaisa darwaza = ek hi code, aur table mein ginti (Nos) likho. Alag size ya type ho tabhi naya code",
                   "src": "designingbuildings; nobledesktop", "myth_d": m2, "fact_d": f2},
                  {"short": "Sirf chaudai", "myth": "Schedule mein bas width likh do",
                   "fact": "Width x height, type ya material, finish aur hardware (lock, hinge) bhi likho, warna site pe andaaza lagega",
                   "src": "designingbuildings; nobledesktop", "myth_d": m3, "fact_d": f3}],
        "note": "Note: tag ka shape aur letters (D/W/V, circle ya hexagon) office ke standard se badalte hain; sizes is reel mein sirf example hain.",
        "end": ["Tumhari sheet mein", "kaunsi galti thi?"], "ask": "Comment mein number likho: 1, 2 ya 3", "next": "Next: Drawing ke short forms",
        "comment": "Tumhare ghar mein kitne type ke darwaze hain? Number likho 👇 (Working drawing wale dost ko bhejo)",
        "sources": ["designingbuildings.co.uk, Window and door schedules (code on drawings matches the schedule; columns: code, style, number required, size W/H/thickness, material, finish, hardware, fire/acoustic rating, remarks)",
                    "nobledesktop.com, Interior elevations and door-window schedules (tags on plan match schedule rows; door numbers in circles, window numbers in hexagons; size, type, hardware, frame, glazing)"],
        "yt_title": "Door Window Schedule Kaise Banayein? 3 Galtiyan | Drawing Basics Ep 22 #shorts",
        "tags": ["door schedule", "window schedule", "door window schedule", "working drawing", "architecture drawing", "autocad",
                 "drawing basics", "barch", "architecture student", "civil engineering", "hinglish", "the arch studio"]})
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "db22.json"), "w"), indent=1, ensure_ascii=False)
print("ok")
