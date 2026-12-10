"""p3d03 spec: compact 1BHK, 6.3 x 8.4 m (~570 sq ft, own plan). Run: python3 tools/p3d/gen/p3d03.py"""
import json, os
E, I = 0.23, 0.115
W, D = 6.3, 8.4
WOOD, TEAL, CREAM, GREY, WHITE = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95]
S = {
 "id": "p3d03", "ep": 3, "W": W, "D": D, "dur": 26.0, "min_dur": 26.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "1BHK · 6.3 x 8.4 m",
 "hook": ["570 sq ft ka 1BHK.", "Har room NBC pass?"],
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [0, 0, W, 0, E, [[0.9, 1.5, "window"], [2.4, 1.0, "door"], [4.35, 1.2, "window"]]],          # front: living window, entry, kitchen window
  [W, 0, W, D, E, [[3.0, 1.2, "window"], [4.8, 0.9, "vent"], [6.9, 0.9, "vent"]]],             # right: dining window, wash vent, toilet vent
  [W, D, 0, D, E, [[3.9, 1.8, "window"]]],                                                      # back (x 6.3 -> 0): bedroom window x 0.6-2.4
  [0, 0, 0, D, E, [[1.5, 1.5, "window"], [5.7, 1.5, "window"]]],                               # left: living, bedroom
  [3.6, 0, 3.6, 2.7, I, []],                                   # living / kitchen
  [3.6, 2.7, W, 2.7, I, [[0.3, 1.0, "open"]]],                 # kitchen / dining (open doorway)
  [0, 4.5, 3.6, 4.5, I, []],                                   # living / bedroom
  [3.6, 4.5, 3.6, D, I, [[0.6, 0.9, "door"]]],                 # bedroom / passage
  [4.8, 4.5, 4.8, D, I, [[0.2, 1.0, "open"], [2.1, 0.75, "door"]]],   # passage / wash + toilet
  [4.8, 4.5, W, 4.5, I, []],                                   # dining / wash
  [4.8, 6.0, W, 6.0, I, []],                                   # wash / toilet
 ],
 "parapets": [],
 "rooms": [
  {"name": "LIVING", "label": "3.6 x 4.5 m", "x0": 0, "y0": 0, "x1": 3.6, "y1": 4.5},
  {"name": "KITCHEN", "label": "2.7 x 2.7 m", "x0": 3.6, "y0": 0, "x1": W, "y1": 2.7},
  {"name": "DINING", "label": "2.7 x 1.8 m", "x0": 3.6, "y0": 2.7, "x1": W, "y1": 4.5},
  {"name": "BEDROOM", "label": "3.6 x 3.9 m", "x0": 0, "y0": 4.5, "x1": 3.6, "y1": D},
  {"name": "WASH", "label": "1.5 x 1.5", "x0": 4.8, "y0": 4.5, "x1": W, "y1": 6.0},
  {"name": "TOILET", "label": "1.5 x 2.4", "x0": 4.8, "y0": 6.0, "x1": W, "y1": D, "wet": True},
  {"name": "passage", "x0": 3.6, "y0": 4.5, "x1": 4.8, "y1": D},
 ],
 "furniture": [
  [3.0, 2.3, 0, 0.8, 2.0, 0.8, TEAL], [0.35, 2.3, 0, 0.4, 1.6, 0.6, WOOD], [1.8, 2.3, 0, 0.6, 0.9, 0.4, WOOD],     # living
  [4.95, 0.42, 0, 2.4, 0.6, 0.85, GREY], [5.88, 1.55, 0, 0.6, 1.5, 0.85, GREY],                                    # kitchen L
  [4.95, 3.6, 0, 1.2, 0.75, 0.75, WOOD],                                                                            # dining table
  [1.12, 6.45, 0, 2.0, 1.8, 0.5, CREAM], [3.24, 7.45, 0, 0.6, 1.6, 2.1, WOOD],                                     # bed + wardrobe
  [5.9, 7.95, 0, 0.4, 0.6, 0.4, WHITE], [5.15, 6.35, 0, 0.45, 0.5, 0.85, WHITE],                                   # WC, basin
  [5.95, 5.25, 0, 0.6, 0.6, 0.85, WHITE],                                                                           # washing machine
 ],
 "cam": [[0.0, [3.15, 4.2, 15.5], [3.15, 4.2, 0], 35], [5.6, [3.15, 4.2, 15.5], [3.15, 4.2, 0], 35], [8.6, [-4.5, -7.5, 12], [3.15, 4.0, 0.5], 28], [9.8, [1.5, -4.5, 9.5], [2.4, 4.4, 0.4], 27], [11.2, [5.6, -1.5, 8.0], [1.8, 5.4, 0.4], 26], [14.4, [1.2, 3.0, 8.0], [5.2, 7.4, 0.4], 26], [16.2, [2.0, 6.0, 9.0], [4.8, 3.0, 0.3], 26], [18.0, [3.2, 5.4, 8.5], [5.0, 1.3, 0.3], 26], [19.8, [-4.0, 3.5, 13.0], [3.15, 3.5, 0.0], 27], [20.6, [-3.5, -3.5, 14.0], [3.15, 4.2, 0.0], 28], [21.4, [3.15, -4.0, 15.0], [3.15, 4.2, 0.0], 28], [26.0, [3.15, -2.4, 18], [3.15, 4.2, 0], 30]],
 "facts": [
  {"t": 10.0, "big": "BEDROOM 12.8 m²", "line": "Carpet 3.43 x 3.73 m. Habitable room min 9.5 m², width 2.4 m: pass. 2 khidkiyan", "src": "Model Building Bye-Laws Table 4.2 · NBC 2016 via infralens.in"},
  {"t": 13.6, "big": "TOILET ≥ 2.8 m²", "line": "Bath + WC ek saath: min 2.8 m², width 1.2 m. Yahan 2.96 m², width 1.33 m", "src": "Model Building Bye-Laws Table 4.2 · NBC 2016 via infralens.in"},
  {"t": 17.2, "big": "KITCHEN 6.4 m²", "line": "Alag kitchen: min 5.0 m², width 1.8 m. Khidki min 1 m²: yahan 1.44 m²", "src": "NBC 2016 Pt 4 (infralens.in) · Model Building Bye-Laws 4.5.1"},
  {"t": 20.8, "big": "53 m²  ≈  570 sq ft", "line": "Poora 1BHK 6.3 x 8.4 m built-up. Living, dining, kitchen, bedroom, toilet, wash", "src": "The Arch Studio plan (centre-line sizes)"},
 ],
 "next": "Agla: 2BHK on 30x40 plot",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d03.json"), "w"), indent=1, ensure_ascii=False)
def carpet(r):
    x0, y0, x1, y1 = r
    tl = E/2 if x0 == 0 else I/2; tr = E/2 if x1 == W else I/2
    tb = E/2 if y0 == 0 else I/2; tt = E/2 if y1 == D else I/2
    return (x1-x0-tl-tr), (y1-y0-tb-tt)
for r in S["rooms"]:
    w, d = carpet((r["x0"], r["y0"], r["x1"], r["y1"])); print(r["name"], round(w,3), round(d,3), round(w*d,2))
print("built", round(W*D,2), round(W*D*10.764))
