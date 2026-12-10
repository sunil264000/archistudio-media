"""p3d06 spec: Row house on a 20x50 ft plot (6.10 x 15.24 m), ground floor 6.1 x 12.0 m, party walls both sides,
dog-leg stair + open-to-sky light well in the middle. Own plan. Run: python3 tools/p3d/gen/p3d06.py"""
import json, os
E, I = 0.23, 0.115
W, D = 6.1, 12.0
PX0, PX1, PY0, PY1 = 0.0, W, -2.4, -2.4 + 15.24          # plot: front 2.4, rear 0.84, sides 0 (row house)
WOOD, TEAL, CREAM, GREY, WHITE, STEP = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95], [0.72, 0.70, 0.66]
CW, CH = 0.23, 1.2
steps = []
for k in range(8):                                         # flight A (right, rising to the rear), 9 risers of ~0.167 m
    steps.append([1.61, 4.7 + 0.25 * k, 0, 0.95, 0.25, round(0.167 * (k + 1), 3), STEP])
steps.append([1.12, 7.0, 0, 1.96, 0.8, 1.5, STEP])          # landing
for k in range(8):                                         # flight B (left, rising back to the front)
    steps.append([0.61, 6.475 - 0.25 * k, 0, 0.95, 0.25, round(1.5 + 0.167 * (k + 1), 3), STEP])
S = {
 "id": "p3d06", "ep": 6, "W": W, "D": D, "dur": 26.0, "min_dur": 26.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "Row house · 20x50 plot",
 "hook": ["Sirf 20 ft chauda plot.", "Roshni kahan se aayegi?"],
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [0, 0, W, 0, E, [[0.9, 1.0, "door"], [3.0, 1.8, "window"]]],
  [W, 0, W, D, E, []],                                                     # party wall
  [W, D, 0, D, E, [[0.9, 0.6, "vent"], [3.6, 1.5, "window"]]],
  [0, 0, 0, D, E, []],                                                     # party wall
  [0, 4.5, W, 4.5, I, [[2.4, 1.8, "open"], [4.9, 1.0, "window"]]],
  [2.2, 4.5, 2.2, 7.5, I, [[0.15, 0.9, "open"]]],
  [4.6, 4.5, 4.6, 7.5, I, [[0.9, 1.2, "window"]]],
  [0, 7.5, W, 7.5, I, [[2.5, 0.9, "door"], [3.75, 0.8, "door"], [5.0, 0.9, "window"]]],
  [3.6, 7.5, 3.6, D, I, [[3.2, 0.75, "door"]]],
  [3.6, 10.3, W, 10.3, I, []],
 ],
 "parapets": [
  [PX0, PY0, 0.7, PY0, CW, CH], [3.6, PY0, PX1, PY0, CW, CH],
  [PX1, PY0, PX1, 0, CW, CH], [PX0, 0, PX0, PY0, CW, CH],
  [PX1, D, PX1, PY1, CW, CH], [PX1, PY1, PX0, PY1, CW, CH], [PX0, PY1, PX0, D, CW, CH],
 ],
 "rooms": [
  {"name": "LIVING", "label": "6.1 x 4.5 m", "x0": 0, "y0": 0, "x1": W, "y1": 4.5},
  {"name": "STAIR", "label": "2.2 x 3.0", "x0": 0, "y0": 4.5, "x1": 2.2, "y1": 7.5},
  {"name": "DINING", "label": "2.4 x 3.0", "x0": 2.2, "y0": 4.5, "x1": 4.6, "y1": 7.5},
  {"name": "LIGHT WELL", "label": "1.5 x 3.0", "x0": 4.6, "y0": 4.5, "x1": W, "y1": 7.5, "wet": True},
  {"name": "BEDROOM", "label": "3.6 x 4.5 m", "x0": 0, "y0": 7.5, "x1": 3.6, "y1": D},
  {"name": "KITCHEN", "label": "2.5 x 2.8 m", "x0": 3.6, "y0": 7.5, "x1": W, "y1": 10.3},
  {"name": "TOILET", "label": "2.5 x 1.7", "x0": 3.6, "y0": 10.3, "x1": W, "y1": D, "wet": True},
 ],
 "furniture": [
  [0.5, 2.0, 0, 0.8, 2.0, 0.8, TEAL], [1.8, 2.0, 0, 0.6, 1.0, 0.4, WOOD], [5.75, 2.2, 0, 0.45, 1.6, 0.6, WOOD],   # sofa, table, TV unit
  [3.4, 6.0, 0, 0.8, 1.2, 0.75, WOOD],                                                                         # dining
  [5.68, 8.9, 0, 0.6, 2.4, 0.85, GREY], [4.6, 9.9, 0, 1.5, 0.6, 0.85, GREY],                                    # kitchen L
  [1.8, 10.85, 0, 1.8, 2.0, 0.5, CREAM], [0.42, 8.6, 0, 0.6, 1.6, 2.1, WOOD],                                   # bed + wardrobe
  [5.75, 11.55, 0, 0.6, 0.45, 0.4, WHITE], [3.95, 11.0, 0, 0.45, 0.5, 0.85, WHITE],                             # WC, basin
 ] + steps,
 "cam": [[0.0, [3.05, 6.0, 25.0], [3.05, 6.0, 0], 35], [5.6, [3.05, 6.0, 25.0], [3.05, 6.0, 0], 35],
         [8.6, [-6.5, -9.5, 17.0], [3.05, 5.8, 0.5], 28], [12.0, [-3.5, -9.0, 15.0], [3.05, 6.0, 0.0], 28],
         [15.0, [1.0, -10.0, 17.0], [3.05, 6.0, 0.0], 27], [17.0, [6.0, 1.5, 10.0], [4.2, 7.0, 0.4], 26],
         [19.0, [6.3, 2.5, 10.0], [3.6, 8.6, 0.4], 26], [21.0, [1.5, -6.5, 18.0], [3.05, 6.0, 0.0], 28],
         [26.0, [3.05, -6.0, 26.0], [3.05, 6.0, 0.0], 30]],
 "facts": [
  {"t": 10.0, "big": "PLOT 92.9 m²", "line": "20 x 50 ft = 1000 sq ft = 6.1 x 15.24 m. Dono side ki deewar padosi se share", "src": "Unit conversion (1 ft = 0.3048 m)"},
  {"t": 13.6, "big": "LIGHT WELL", "line": "Beech mein khula shaft 1.5 x 3.0 m. 9 m tak ki building: min 1.5 m², side 1.0 m", "src": "Model Building Bye-Laws 2016, Table 4.5"},
  {"t": 17.2, "big": "STAIR 0.9 m", "line": "Dog-leg stair 2.2 x 3.0 m, har flight ~0.95 m. Low-rise ghar mein min 0.9 m", "src": "Model Building Bye-Laws 2016, cl 4.8.6"},
  {"t": 20.8, "big": "73 m² ≈ 788 sq ft", "line": "Ground floor 6.1 x 12.0 m: living, dining, kitchen, bedroom + toilet", "src": "The Arch Studio plan (centre-line sizes)"},
 ],
 "next": "Agla: 3BHK duplex",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d06.json"), "w"), indent=1, ensure_ascii=False)
def carpet(r):
    x0, y0, x1, y1 = r
    tl = E/2 if x0 == 0 else I/2; tr = E/2 if x1 == W else I/2
    tb = E/2 if y0 == 0 else I/2; tt = E/2 if y1 == D else I/2
    return (x1-x0-tl-tr), (y1-y0-tb-tt)
for r in S["rooms"]:
    w, d = carpet((r["x0"], r["y0"], r["x1"], r["y1"])); print(r["name"], round(w,3), round(d,3), round(w*d,2))
print("built", round(W*D,2), round(W*D*10.764), "plot", round(6.096*15.24,2), "rear", round(PY1-D,2))
