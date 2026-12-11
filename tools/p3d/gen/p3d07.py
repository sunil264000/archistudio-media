"""p3d07 spec: 3BHK duplex, ground floor 8.4 x 12.6 m (centre-lines). GF = living (double height), dining, kitchen,
utility, 1 bedroom + attached toilet, common toilet, dog-leg stair near the entry. FF (not modelled) = 2 bedrooms + void.
Own plan. Run: python3 tools/p3d/gen/p3d07.py"""
import json, os
E, I = 0.23, 0.115
W, D = 8.4, 12.6
WOOD, TEAL, CREAM, GREY, WHITE, STEP = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95], [0.72, 0.70, 0.66]
CW, CH = 0.23, 1.2
PX0, PX1, PY0, PY1 = -0.6, W + 0.6, -3.0, D + 1.0        # plot ~9.6 x 16.6 m (front 3.0 m, sides 0.6, rear 1.0)
R = 0.167
steps = []
for k in range(8):                                         # flight A: rises along +x (front band), 9 risers incl. landing
    steps.append([5.6 + 0.25 * k, 0.69, 0, 0.25, 1.1, round(R * (k + 1), 3), STEP])
steps.append([7.86, 1.33, 0, 0.8, 2.38, round(R * 9, 3), STEP])   # landing at 1.5 m
for k in range(8):                                         # flight B: back along -x (rear band)
    steps.append([7.35 - 0.25 * k, 1.97, 0, 0.25, 1.1, round(R * 9 + R * (k + 1), 3), STEP])
S = {
 "id": "p3d07", "ep": 7, "W": W, "D": D, "dur": 26.0, "min_dur": 26.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "3BHK duplex · ground floor",
 "hook": ["3BHK duplex, 8.4 x 12.6 m.", "Seedhi ki jagah = poora game"],
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [0, 0, W, 0, E, [[1.0, 1.0, "door"], [2.6, 2.0, "window"], [6.3, 1.2, "window"]]],
  [W, 0, W, D, E, [[3.5, 0.6, "vent"], [6.0, 1.2, "window"], [9.2, 0.9, "door"], [11.3, 0.6, "vent"]]],
  [W, D, 0, D, E, [[1.3, 0.6, "vent"], [4.8, 1.8, "window"]]],
  [0, 0, 0, D, E, [[1.6, 1.8, "window"], [6.0, 1.6, "window"]]],
  [5.4, 0, 5.4, 5.0, I, [[0.15, 1.1, "open"], [3.3, 0.8, "door"]]],
  [5.4, 2.6, W, 2.6, I, []],
  [0, 5.0, W, 5.0, I, [[0.6, 3.6, "open"]]],
  [5.4, 5.0, 5.4, 8.6, I, [[1.0, 1.0, "open"]]],
  [0, 8.6, W, 8.6, I, [[4.2, 0.9, "door"], [6.2, 0.8, "door"]]],
  [5.4, 8.6, 5.4, D, I, [[2.5, 0.75, "door"]]],
  [5.4, 10.6, W, 10.6, I, []],
 ],
 "parapets": [
  [PX0, PY0, 0.6, PY0, CW, CH], [3.4, PY0, PX1, PY0, CW, CH],
  [PX1, PY0, PX1, PY1, CW, CH], [PX1, PY1, PX0, PY1, CW, CH], [PX0, PY1, PX0, PY0, CW, CH],
 ],
 "rooms": [
  {"name": "LIVING", "label": "5.4 x 5.0 m", "x0": 0, "y0": 0, "x1": 5.4, "y1": 5.0},
  {"name": "STAIR", "label": "3.0 x 2.6", "x0": 5.4, "y0": 0, "x1": W, "y1": 2.6},
  {"name": "TOILET", "label": "3.0 x 2.4", "x0": 5.4, "y0": 2.6, "x1": W, "y1": 5.0, "wet": True},
  {"name": "DINING", "label": "5.4 x 3.6 m", "x0": 0, "y0": 5.0, "x1": 5.4, "y1": 8.6},
  {"name": "KITCHEN", "label": "3.0 x 3.6 m", "x0": 5.4, "y0": 5.0, "x1": W, "y1": 8.6},
  {"name": "BEDROOM", "label": "5.4 x 4.0 m", "x0": 0, "y0": 8.6, "x1": 5.4, "y1": D},
  {"name": "UTILITY", "label": "3.0 x 2.0", "x0": 5.4, "y0": 8.6, "x1": W, "y1": 10.6, "wet": True},
  {"name": "TOILET 2", "label": "3.0 x 2.0", "x0": 5.4, "y0": 10.6, "x1": W, "y1": D, "wet": True},
 ],
 "furniture": [
  [0.55, 2.6, 0, 0.8, 2.2, 0.8, TEAL], [1.8, 2.6, 0, 0.6, 1.0, 0.4, WOOD], [5.1, 2.3, 0, 0.45, 1.6, 0.6, WOOD],   # sofa, table, TV unit
  [2.7, 6.8, 0, 1.6, 0.9, 0.75, WOOD],                                                                         # dining
  [7.98, 6.9, 0, 0.6, 3.0, 0.85, GREY], [6.8, 5.42, 0, 2.2, 0.6, 0.85, GREY],                                   # kitchen L
  [7.9, 9.3, 0, 0.6, 0.6, 0.85, WHITE],                                                                         # washing machine
  [2.7, 11.45, 0, 1.8, 2.0, 0.5, CREAM], [0.42, 10.0, 0, 0.6, 1.8, 2.1, WOOD],                                  # bed + wardrobe
  [7.95, 4.5, 0, 0.45, 0.6, 0.4, WHITE], [6.3, 4.7, 0, 0.5, 0.45, 0.85, WHITE],                                 # toilet: WC, basin
  [7.95, 12.1, 0, 0.45, 0.6, 0.4, WHITE], [6.3, 10.95, 0, 0.5, 0.45, 0.85, WHITE],                              # toilet 2: WC, basin
 ] + steps,
 "cam": [[0.0, [4.2, 6.3, 28.0], [4.2, 6.3, 0], 35], [5.6, [4.2, 6.3, 28.0], [4.2, 6.3, 0], 35],
         [8.6, [-6.0, -9.5, 18.0], [4.2, 6.1, 0.5], 28], [12.0, [-2.5, -9.5, 16.0], [4.2, 6.3, 0.0], 28],
         [15.0, [2.5, -10.5, 18.0], [4.2, 6.3, 0.0], 27], [16.8, [6.4, -3.2, 9.0], [6.8, 1.4, 0.8], 26],
         [19.0, [6.0, -2.6, 8.4], [6.8, 1.6, 0.8], 26], [20.6, [3.4, -1.0, 9.5], [2.9, 6.6, 0.4], 26], [22.2, [2.2, -7.5, 19.0], [4.2, 6.3, 0.0], 28],
         [26.0, [4.2, -7.0, 28.0], [4.2, 6.3, 0.0], 30]],
 "facts": [
  {"t": 10.0, "big": "1 + 2 BED", "line": "Neeche 1 bedroom + 2 toilet, upar 2 bedroom. Buzurg ko seedhi nahi chadhni", "src": "The Arch Studio plan"},
  {"t": 13.6, "big": "9.5 m² MIN", "line": "Bedroom 5.4 x 4.0 m = carpet ~20 m². Rule: habitable room min 9.5 m², 2.4 m chauda", "src": "Model Building Bye-Laws 2016, Table 4.2"},
  {"t": 17.2, "big": "RISER 167", "line": "Entry ke paas seedhi: 18 riser x 167 mm = 3.0 m. Ghar: riser max 190, tread min 250 mm", "src": "Model Building Bye-Laws 2016, cl 4.17.3-4.17.4"},
  {"t": 20.8, "big": "106 m²", "line": "Ground floor 8.4 x 12.6 m ≈ 1139 sq ft. Upar 2 bedroom + living ke upar void", "src": "The Arch Studio plan (centre-line sizes)"},
 ],
 "next": "Agla: Courtyard house",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d07.json"), "w"), indent=1, ensure_ascii=False)
def carpet(r):
    x0, y0, x1, y1 = r
    tl = E/2 if x0 == 0 else I/2; tr = E/2 if x1 == W else I/2
    tb = E/2 if y0 == 0 else I/2; tt = E/2 if y1 == D else I/2
    return (x1-x0-tl-tr), (y1-y0-tb-tt)
for r in S["rooms"]:
    w, d = carpet((r["x0"], r["y0"], r["x1"], r["y1"])); print(r["name"], round(w,3), round(d,3), round(w*d,2))
print("built", round(W*D,2), round(W*D*10.764))
