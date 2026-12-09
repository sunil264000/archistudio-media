"""p3d02 spec: 3BHK, 2 toilets, 10.8 x 11.7 m (own plan). Run: python3 tools/p3d/gen/p3d02.py"""
import json, os
E, I = 0.23, 0.115
WOOD, TEAL, CREAM, GREY, WHITE = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95]
S = {
 "id": "p3d02", "ep": 2, "W": 10.8, "D": 11.7, "dur": 26.0, "min_dur": 26.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "3BHK · 10.8 x 11.7 m",
 "hook": ["1360 sq ft ka 3BHK.", "2 toilet, 1 hi deewar."],
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [0, 0, 10.8, 0, E, [[1.8, 1.8, "window"], [5.6, 1.0, "door"], [8.1, 1.5, "window"]]],      # front
  [10.8, 0, 10.8, 9.9, E, [[0.9, 1.2, "window"], [3.6, 1.5, "window"], [6.6, 1.8, "window"]]],  # right
  [7.5, 11.7, 0, 11.7, E, [[0.8, 0.6, "vent"], [2.7, 0.6, "vent"], [5.1, 1.8, "window"]]],     # back (x 7.5 -> 0)
  [0, 0, 0, 11.7, E, [[1.5, 1.5, "window"], [5.4, 1.8, "window"], [9.0, 1.8, "window"]]],      # left
  [0, 4.5, 3.6, 4.5, I, []],                                   # living / bedroom 2
  [7.2, 0, 7.2, 3.0, I, []],                                   # foyer / kitchen
  [7.2, 3.0, 10.8, 3.0, I, [[0.4, 1.2, "open"]]],              # kitchen / dining
  [3.6, 4.5, 3.6, 11.7, I, [[2.4, 0.9, "door"], [3.9, 0.9, "door"]]],   # bedrooms 2,3 / lobby + toilet
  [0, 8.1, 3.6, 8.1, I, []],                                   # bedroom 2 / 3
  [3.6, 9.6, 5.4, 9.6, I, [[0.5, 0.75, "door"]]],              # lobby / common toilet
  [5.4, 6.0, 5.4, 11.7, I, [[0.6, 0.9, "door"]]],              # lobby / master (plumbing wall at the toilets)
  [5.4, 6.0, 10.8, 6.0, I, []],                                # dining / master
  [5.4, 9.9, 10.8, 9.9, I, [[0.6, 0.75, "door"], [2.7, 1.2, "door"]]],  # master / attached toilet + balcony
  [7.5, 9.9, 7.5, 11.7, I, []],                                # attached toilet / balcony
 ],
 "parapets": [[10.8, 9.9, 10.8, 11.7, E, 1.0], [10.8, 11.7, 7.5, 11.7, E, 1.0]],
 "rooms": [
  {"name": "LIVING", "label": "5.4 x 4.5 m", "x0": 0, "y0": 0, "x1": 5.4, "y1": 4.5},
  {"name": "KITCHEN", "label": "3.6 x 3.0 m", "x0": 7.2, "y0": 0, "x1": 10.8, "y1": 3.0},
  {"name": "DINING", "label": "5.4 x 3.0 m", "x0": 5.4, "y0": 3.0, "x1": 10.8, "y1": 6.0},
  {"name": "BEDROOM 2", "label": "3.6 x 3.6 m", "x0": 0, "y0": 4.5, "x1": 3.6, "y1": 8.1},
  {"name": "BEDROOM 3", "label": "3.6 x 3.6 m", "x0": 0, "y0": 8.1, "x1": 3.6, "y1": 11.7},
  {"name": "MASTER BED", "label": "5.4 x 3.9 m", "x0": 5.4, "y0": 6.0, "x1": 10.8, "y1": 9.9},
  {"name": "TOILET", "label": "1.8 x 2.1", "x0": 3.6, "y0": 9.6, "x1": 5.4, "y1": 11.7, "wet": True},
  {"name": "TOILET 2", "label": "2.1 x 1.8", "x0": 5.4, "y0": 9.9, "x1": 7.5, "y1": 11.7, "wet": True},
  {"name": "BALCONY", "label": "3.3 x 1.8 m", "x0": 7.5, "y0": 9.9, "x1": 10.8, "y1": 11.7},
  {"name": "foyer", "x0": 5.4, "y0": 0, "x1": 7.2, "y1": 3.0},
  {"name": "lobby", "x0": 3.6, "y0": 4.5, "x1": 5.4, "y1": 9.6},
 ],
 "furniture": [
  [3.7, 2.2, 0, 0.8, 2.2, 0.8, TEAL], [0.35, 2.2, 0, 0.4, 1.8, 0.6, WOOD], [2.1, 2.2, 0, 0.6, 1.0, 0.4, WOOD],      # living
  [9.0, 0.42, 0, 3.4, 0.6, 0.85, GREY], [10.38, 1.6, 0, 0.6, 2.0, 0.85, GREY],                                     # kitchen
  [8.1, 4.5, 0, 1.6, 0.9, 0.75, WOOD],                                                                              # dining table
  [1.12, 6.3, 0, 2.0, 1.8, 0.5, CREAM], [2.2, 4.88, 0, 1.6, 0.6, 2.1, WOOD],                                       # bedroom 2
  [1.12, 9.9, 0, 2.0, 1.8, 0.5, CREAM], [2.2, 8.48, 0, 1.6, 0.6, 2.1, WOOD],                                       # bedroom 3
  [9.68, 7.95, 0, 2.0, 1.8, 0.5, CREAM], [7.4, 6.38, 0, 2.0, 0.6, 2.1, WOOD],                                      # master
  [4.9, 11.25, 0, 0.4, 0.6, 0.4, WHITE], [3.95, 10.0, 0, 0.45, 0.5, 0.85, WHITE],                                  # common toilet
  [5.9, 11.25, 0, 0.4, 0.6, 0.4, WHITE], [7.1, 10.3, 0, 0.45, 0.5, 0.85, WHITE],                                   # attached toilet
 ],
 "cam": [
  [0.0, [5.4, 5.85, 25.5], [5.4, 5.85, 0], 35], [5.6, [5.4, 5.85, 25.5], [5.4, 5.85, 0], 35],
  [8.6, [-6.5, -10.5, 16], [5.4, 5.4, 0.5], 28],
  [9.8, [2.2, -5.5, 11.5], [3.4, 5.6, 0.4], 27],
  [11.2, [6.2, 1.0, 7.4], [1.7, 6.4, 0.4], 26],
  [14.4, [5.4, 4.6, 8.0], [5.4, 10.7, 0.4], 26],
  [18.0, [2.6, 2.6, 7.2], [8.2, 8.0, 0.4], 26],
  [21.4, [5.4, -5.0, 20], [5.4, 6.0, 0], 28],
  [26.0, [5.4, -3.0, 24], [5.4, 6.0, 0], 30],
 ],
 "facts": [
  {"t": 10.0, "big": "WINDOW ≥ 1/10 FLOOR", "line": "Bye-law: window floor area ka 1/10 (garam-nam ilaake mein 1/6). Bedroom 11.9 m², window 2.16 m²: pass", "src": "Model Building Bye-Laws 4.10.2 · theconstructor.org"},
  {"t": 13.6, "big": "2 TOILET, 1 DEEWAR", "line": "Attached + common toilet peeth se peeth: ek plumbing wall, kam pipe. Dono ~3.2 m² carpet (min 2.8)", "src": "The Arch Studio plan · NBC 2016 via infralens.in"},
  {"t": 17.2, "big": "MASTER 5.4 x 3.9 m", "line": "~19.8 m² carpet: bed, wardrobe, balcony door. Habitable room min 9.5 m², width 2.4 m", "src": "Model Building Bye-Laws Table 4.2 · NBC 2016 via infralens.in"},
  {"t": 20.8, "big": "126 m²  ≈  1360 sq ft", "line": "Poora ghar 10.8 x 11.7 m built-up. 3 bedroom, 2 toilet, open living-dining", "src": "The Arch Studio plan (centre-line sizes)"},
 ],
 "next": "Agla: 1BHK compact",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d02.json"), "w"), indent=1, ensure_ascii=False)
# carpet check
def carpet(r, walls_ext):
    x0, y0, x1, y1 = r
    tl = E/2 if x0 == 0 else I/2; tr = E/2 if x1 == 10.8 else I/2
    tb = E/2 if y0 == 0 else I/2; tt = E/2 if y1 == 11.7 else I/2
    return (x1-x0-tl-tr), (y1-y0-tb-tt)
for n, r in [("bed2", (0,4.5,3.6,8.1)), ("bed3", (0,8.1,3.6,11.7)), ("master", (5.4,6.0,10.8,9.9)), ("ctoilet", (3.6,9.6,5.4,11.7)), ("atoilet", (5.4,9.9,7.5,11.7)), ("kitchen", (7.2,0,10.8,3.0)), ("living",(0,0,5.4,4.5))]:
    w, d = carpet(r, 0); print(n, round(w,3), round(d,3), round(w*d,2))
print("built", 10.8*11.7, round(10.8*11.7*10.764))
