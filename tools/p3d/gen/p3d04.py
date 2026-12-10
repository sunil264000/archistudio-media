"""p3d04 spec: 2BHK on a 30x40 ft plot (9.14 x 12.19 m), house 7.5 x 9.6 m, own plan. Run: python3 tools/p3d/gen/p3d04.py"""
import json, os
E, I = 0.23, 0.115
W, D = 7.5, 9.6
PX0, PX1, PY0, PY1 = -(9.144 - W) / 2, W + (9.144 - W) / 2, -1.5, -1.5 + 12.192   # plot: front 1.5, sides 0.822, rear 1.092
WOOD, TEAL, CREAM, GREY, WHITE = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95]
CW = 0.23; CH = 1.2
S = {
 "id": "p3d04", "ep": 4, "W": W, "D": D, "dur": 26.0, "min_dur": 26.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "2BHK · 30x40 plot",
 "hook": ["30x40 ka plot.", "Setback ke baad 2BHK?"],
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [0, 0, W, 0, E, [[0.5, 1.5, "window"], [2.6, 1.0, "door"], [5.4, 1.2, "window"]]],
  [W, 0, W, D, E, [[3.9, 0.9, "vent"], [6.9, 1.5, "window"]]],
  [W, D, 0, D, E, [[1.2, 1.8, "window"], [4.8, 1.5, "window"]]],
  [0, 0, 0, D, E, [[1.5, 1.5, "window"], [6.9, 1.5, "window"]]],
  [4.5, 0, 4.5, 3.0, I, [[0.9, 1.0, "door"]]],
  [4.5, 3.0, W, 3.0, I, []],
  [4.5, 3.0, 4.5, 5.7, I, [[0.6, 1.2, "open"]]],
  [5.7, 3.0, 5.7, 5.7, I, [[0.5, 0.75, "door"]]],
  [0, 5.7, W, 5.7, I, [[2.4, 0.9, "door"], [4.65, 0.9, "door"]]],
  [3.6, 5.7, 3.6, D, I, []],
 ],
 "parapets": [
  [PX0, PY0, 0.8, PY0, CW, CH], [3.8, PY0, PX1, PY0, CW, CH],
  [PX1, PY0, PX1, PY1, CW, CH], [PX1, PY1, PX0, PY1, CW, CH], [PX0, PY1, PX0, PY0, CW, CH],
 ],
 "rooms": [
  {"name": "LIVING + DINING", "label": "4.5 x 5.7 m", "x0": 0, "y0": 0, "x1": 4.5, "y1": 5.7},
  {"name": "KITCHEN", "label": "3.0 x 3.0 m", "x0": 4.5, "y0": 0, "x1": W, "y1": 3.0},
  {"name": "TOILET", "label": "1.8 x 2.7", "x0": 5.7, "y0": 3.0, "x1": W, "y1": 5.7, "wet": True},
  {"name": "passage", "x0": 4.5, "y0": 3.0, "x1": 5.7, "y1": 5.7},
  {"name": "BEDROOM 1", "label": "3.6 x 3.9 m", "x0": 0, "y0": 5.7, "x1": 3.6, "y1": D},
  {"name": "BEDROOM 2", "label": "3.9 x 3.9 m", "x0": 3.6, "y0": 5.7, "x1": W, "y1": D},
 ],
 "furniture": [
  [0.4, 2.0, 0, 0.8, 2.0, 0.8, TEAL], [3.2, 2.0, 0, 0.6, 1.0, 0.4, WOOD], [2.4, 4.4, 0, 1.4, 0.9, 0.75, WOOD],   # sofa, table, dining
  [6.0, 0.42, 0, 2.6, 0.6, 0.85, GREY], [7.08, 1.6, 0, 0.6, 1.8, 0.85, GREY],                                  # kitchen L
  [1.5, 7.9, 0, 1.8, 2.0, 0.5, CREAM], [0.42, 6.5, 0, 0.6, 1.4, 2.1, WOOD],                                     # bed 1 + wardrobe
  [5.7, 7.9, 0, 1.8, 2.0, 0.5, CREAM], [7.08, 6.6, 0, 0.6, 1.6, 2.1, WOOD],                                     # bed 2 + wardrobe
  [7.05, 5.1, 0, 0.6, 0.45, 0.4, WHITE], [6.0, 3.35, 0, 0.5, 0.45, 0.85, WHITE],                               # WC, basin
 ],
 "cam": [[0.0, [3.75, 4.6, 21.0], [3.75, 4.6, 0], 35], [5.6, [3.75, 4.6, 21.0], [3.75, 4.6, 0], 35],
         [8.6, [-6.0, -9.0, 15.0], [3.75, 4.4, 0.5], 28], [12.0, [-3.0, -8.5, 13.0], [3.75, 4.6, 0.0], 28],
         [15.0, [2.0, -6.0, 11.0], [3.75, 5.5, 0.0], 27], [17.0, [5.5, 0.5, 9.5], [2.0, 7.6, 0.4], 26],
         [19.0, [5.8, 1.5, 9.5], [2.0, 7.8, 0.4], 26], [21.0, [1.0, -5.5, 16.0], [3.75, 4.6, 0.0], 28],
         [26.0, [3.75, -4.5, 22.0], [3.75, 4.6, 0.0], 30]],
 "facts": [
  {"t": 10.0, "big": "PLOT 111.5 m²", "line": "30 x 40 ft = 1200 sq ft = 9.14 x 12.19 m. Ghar 7.5 x 9.6 m", "src": "Unit conversion (1 ft = 0.3048 m)"},
  {"t": 13.6, "big": "SETBACK ✓", "line": "Bengaluru (≤150 m² plot): front 0.9 m, side 0.7 m. Yahan front 1.5, side 0.82, rear 1.09 m", "src": "Bengaluru RMP 2015 amendment, Deccan Herald + Oneindia · apna local bye-law check karo"},
  {"t": 17.2, "big": "BEDROOM 12.8 m²", "line": "Carpet 3.43 x 3.73 m. Habitable room min 9.5 m², width 2.4 m: pass. Bedroom 2: 13.9 m²", "src": "Model Building Bye-Laws 2016 Table 4.2 · NBC 2016 via infralens.in"},
  {"t": 20.8, "big": "72 m² ≈ 775 sq ft", "line": "Built-up 7.5 x 9.6 m = plot ka 65%. 2 bedroom, living-dining, kitchen, toilet", "src": "The Arch Studio plan (centre-line sizes)"},
 ],
 "next": "Agla: 1RK studio",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d04.json"), "w"), indent=1, ensure_ascii=False)
def carpet(r):
    x0, y0, x1, y1 = r
    tl = E/2 if x0 == 0 else I/2; tr = E/2 if x1 == W else I/2
    tb = E/2 if y0 == 0 else I/2; tt = E/2 if y1 == D else I/2
    return (x1-x0-tl-tr), (y1-y0-tb-tt)
for r in S["rooms"]:
    w, d = carpet((r["x0"], r["y0"], r["x1"], r["y1"])); print(r["name"], round(w,3), round(d,3), round(w*d,2))
print("built", round(W*D,2), round(W*D*10.764), "plot", round(9.144*12.192,2), "cover %", round(100*W*D/(9.144*12.192),1))
print("setbacks front", -PY0, "side", round(-PX0,3), "rear", round(PY1-D,3))
