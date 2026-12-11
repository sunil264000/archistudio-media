"""p3d09 spec: 4BHK villa, 15.0 x 13.2 m centre-lines, single storey, planned in 3 zones: public (living + dining) at the
front, service (kitchen + utility with its own side door) on the east, private (4 bedrooms) at the back off a 1.2 m
passage. 3 toilets (2 attached + 1 common). Own plan. Run: python3 tools/p3d/gen/p3d09.py"""
import json, os
E, I = 0.23, 0.115
W, D = 15.0, 13.2
WOOD, TEAL, CREAM, GREY, WHITE, GREEN = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95], [0.3, 0.5, 0.25]
CW, CH = 0.23, 1.2
PX0, PX1, PY0, PY1 = -0.9, W + 0.9, -3.0, D + 0.9
S = {
 "id": "p3d09", "ep": 9, "W": W, "D": D, "dur": 26.0, "min_dur": 26.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "4BHK villa · 15 x 13.2 m",
 "hook": ["Bada ghar, phir bhi uljha hua?", "Architect ka 3-zone rule"],
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [0, 0, W, 0, E, [[1.0, 1.8, "window"], [4.4, 1.2, "door"], [7.2, 1.8, "window"], [11.8, 1.5, "window"]]],
  [W, 0, W, D, E, [[1.0, 1.5, "window"], [3.9, 1.0, "door"], [5.6, 0.8, "window"], [9.0, 1.8, "window"]]],
  [W, D, 0, D, E, [[1.0, 1.6, "window"], [4.8, 1.5, "window"], [8.4, 1.6, "window"], [12.0, 1.8, "window"]]],
  [0, 0, 0, D, E, [[1.6, 1.8, "window"], [6.9, 0.6, "vent"], [9.8, 1.6, "window"]]],
  [0, 5.4, W, 5.4, I, [[7.2, 1.2, "open"], [12.6, 0.9, "door"]]],
  [6.0, 0, 6.0, 5.4, I, [[0.9, 3.6, "open"]]],
  [10.2, 0, 10.2, 5.4, I, [[1.2, 1.0, "door"]]],
  [10.2, 3.6, W, 3.6, I, [[2.4, 0.9, "door"]]],
  [0, 6.6, W, 6.6, I, [[2.8, 0.9, "door"], [6.9, 0.9, "door"], [8.7, 0.75, "door"], [10.35, 0.9, "door"], [11.9, 0.9, "door"]]],
  [2.4, 6.6, 2.4, 8.4, I, [[0.5, 0.75, "door"]]],
  [0, 8.4, 2.4, 8.4, I, []],
  [4.2, 6.6, 4.2, D, I, []],
  [6.6, 6.6, 6.6, 8.4, I, [[0.5, 0.75, "door"]]],
  [4.2, 8.4, 6.6, 8.4, I, []],
  [8.1, 6.6, 8.1, D, I, []],
  [8.1, 8.4, 10.2, 8.4, I, []],
  [10.2, 6.6, 10.2, 8.4, I, []],
  [11.4, 6.6, 11.4, D, I, []],
 ],
 "parapets": [
  [PX0, PY0, 3.9, PY0, CW, CH], [6.3, PY0, PX1, PY0, CW, CH],
  [PX1, PY0, PX1, PY1, CW, CH], [PX1, PY1, PX0, PY1, CW, CH], [PX0, PY1, PX0, PY0, CW, CH],
 ],
 "rooms": [
  {"name": "LIVING", "label": "6.0 x 5.4 m", "x0": 0, "y0": 0, "x1": 6.0, "y1": 5.4},
  {"name": "DINING", "label": "4.2 x 5.4 m", "x0": 6.0, "y0": 0, "x1": 10.2, "y1": 5.4},
  {"name": "KITCHEN", "label": "4.8 x 3.6 m", "x0": 10.2, "y0": 0, "x1": W, "y1": 3.6, "wet": True},
  {"name": "UTILITY", "label": "4.8 x 1.8", "x0": 10.2, "y0": 3.6, "x1": W, "y1": 5.4, "wet": True},
  {"name": "TOILET", "label": "2.4 x 1.8", "x0": 0, "y0": 6.6, "x1": 2.4, "y1": 8.4, "wet": True},
  {"name": "TOILET 2", "label": "2.4 x 1.8", "x0": 4.2, "y0": 6.6, "x1": 6.6, "y1": 8.4, "wet": True},
  {"name": "TOILET 3", "label": "2.1 x 1.8", "x0": 8.1, "y0": 6.6, "x1": 10.2, "y1": 8.4, "wet": True},
  {"name": "MASTER", "label": "4.2 x 4.8", "x0": 0, "y0": 8.4, "x1": 4.2, "y1": D},
  {"name": "BED 2", "label": "3.9 x 4.8", "x0": 4.2, "y0": 8.4, "x1": 8.1, "y1": D},
  {"name": "BED 3", "label": "3.3 x 4.8", "x0": 8.1, "y0": 8.4, "x1": 11.4, "y1": D},
  {"name": "BED 4", "label": "3.6 x 6.6", "x0": 11.4, "y0": 6.6, "x1": W, "y1": D},
 ],
 "furniture": [
  [0.6, 2.7, 0, 0.8, 2.4, 0.8, TEAL], [2.0, 2.7, 0, 0.8, 1.2, 0.4, WOOD], [3.0, 5.1, 0, 1.8, 0.4, 0.6, WOOD],       # sofa, table, TV unit
  [8.1, 2.7, 0, 1.0, 1.8, 0.75, WOOD],                                                                            # 6-seat dining
  [12.6, 0.42, 0, 4.0, 0.6, 0.85, GREY], [14.58, 2.0, 0, 0.6, 2.6, 0.85, GREY], [14.5, 4.5, 0, 0.6, 0.6, 0.85, WHITE],  # kitchen L + washer
  [2.1, 12.1, 0, 1.8, 2.0, 0.5, CREAM], [6.15, 12.1, 0, 1.6, 2.0, 0.5, CREAM], [9.75, 12.1, 0, 1.5, 2.0, 0.5, CREAM], [13.2, 12.1, 0, 1.6, 2.0, 0.5, CREAM],
  [3.84, 10.2, 0, 0.6, 1.8, 2.1, WOOD], [14.58, 8.0, 0, 0.6, 1.8, 2.1, WOOD],                                     # wardrobes
  [0.4, 7.0, 0, 0.45, 0.6, 0.4, WHITE], [1.9, 8.13, 0, 0.5, 0.4, 0.85, WHITE],
  [4.6, 7.0, 0, 0.45, 0.6, 0.4, WHITE], [6.1, 8.13, 0, 0.5, 0.4, 0.85, WHITE],
  [8.5, 7.0, 0, 0.45, 0.6, 0.4, WHITE], [9.75, 8.13, 0, 0.5, 0.4, 0.85, WHITE],
  [5.1, -1.8, 0, 1.2, 1.2, 0.9, GREEN], [-0.3, -2.4, 0, 0.8, 0.8, 1.2, GREEN],                                    # planters at the gate
 ],
 "cam": [[0.0, [7.5, 6.6, 42.0], [7.5, 6.6, 0], 35], [5.6, [7.5, 6.6, 42.0], [7.5, 6.6, 0], 35],
         [8.6, [-8.0, -12.0, 26.0], [7.5, 6.4, 0.5], 28], [12.0, [-1.0, -13.5, 23.0], [7.5, 6.6, 0.0], 28],
         [14.0, [6.5, -2.5, 15.0], [6.5, 4.0, 0.3], 26], [16.6, [7.5, 1.0, 14.0], [7.5, 8.5, 0.3], 26],
         [18.6, [16.0, -4.0, 18.0], [9.0, 7.0, 0.3], 27], [21.0, [5.0, -11.0, 27.0], [7.5, 6.6, 0.0], 28],
         [26.0, [7.5, -10.0, 40.0], [7.5, 6.6, 0.0], 30]],
 "facts": [
  {"t": 10.0, "big": "3 ZONE", "line": "Aage public (living-dining), side mein service (kitchen-utility), peeche private (bedrooms)", "src": "ICS House Planning (HUD archive) · SoftPlan Lesson 3.2"},
  {"t": 13.6, "big": "PASSAGE", "line": "Har bedroom passage se khulta: mehmaan kisi kamre se hokar nahi guzarte", "src": "SoftPlan Lesson 3.2 · ICS House Planning"},
  {"t": 17.2, "big": "4 BED", "line": "Chaaron bedroom 9.5 m² minimum se bade, har ek mein khidki", "src": "Model Building Bye-Laws 2016, Table 4.2"},
  {"t": 20.8, "big": "198 m²", "line": "15 x 13.2 m ≈ 2130 sq ft: 4 bedroom, 3 toilet, kitchen + utility", "src": "The Arch Studio plan (centre-line sizes)"},
 ],
 "next": "Agla: Villa Savoye plan",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d09.json"), "w"), indent=1, ensure_ascii=False)
def carpet(r):
    x0, y0, x1, y1 = r
    tl = E/2 if x0 == 0 else I/2; tr = E/2 if x1 == W else I/2
    tb = E/2 if y0 == 0 else I/2; tt = E/2 if y1 == D else I/2
    return (x1-x0-tl-tr), (y1-y0-tb-tt)
for r in S["rooms"]:
    w, d = carpet((r["x0"], r["y0"], r["x1"], r["y1"])); print(r["name"], round(w,3), round(d,3), round(w*d,2))
print("built", round(W*D,2), round(W*D*10.764))
