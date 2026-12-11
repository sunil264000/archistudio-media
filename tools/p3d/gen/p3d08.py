"""p3d08 spec: Courtyard house (nalukettu-inspired), 12.0 x 12.0 m centre-lines. Rooms on 4 sides around an open-to-sky
aangan 3.6 x 3.6 m with a 1.2 m verandah ring (wooden posts). 3 bedrooms. Own plan. Run: python3 tools/p3d/gen/p3d08.py"""
import json, os
E, I = 0.23, 0.115
W, D = 12.0, 12.0
WOOD, TEAL, CREAM, GREY, WHITE, GREEN, STONE = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95], [0.3, 0.5, 0.25], [0.55, 0.53, 0.5]
CW, CH = 0.23, 1.2
PX0, PX1, PY0, PY1 = -0.6, W + 0.6, -2.4, D + 0.6
posts = [[x, y, 0, 0.25, 0.25, 3.0, WOOD] for (x, y) in
         [(4.2, 4.2), (6.0, 4.2), (7.8, 4.2), (4.2, 6.0), (7.8, 6.0), (4.2, 7.8), (6.0, 7.8), (7.8, 7.8)]]
S = {
 "id": "p3d08", "ep": 8, "W": W, "D": D, "dur": 26.0, "min_dur": 26.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "Courtyard house · 12 x 12 m",
 "hook": ["Ghar ke beech mein aasmaan.", "Kerala ka 'nalukettu' trick"],
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [0, 0, W, 0, E, [[0.8, 1.6, "window"], [4.4, 1.2, "door"], [9.0, 1.5, "window"]]],
  [W, 0, W, D, E, [[0.8, 1.4, "window"], [4.0, 0.6, "vent"], [6.4, 1.5, "window"], [9.8, 1.2, "window"]]],
  [W, D, 0, D, E, [[0.9, 1.2, "window"], [4.2, 1.8, "window"], [10.2, 0.6, "vent"]]],
  [0, 0, 0, D, E, [[0.8, 1.4, "window"], [4.3, 1.5, "window"], [7.9, 0.6, "vent"]]],
  [0, 3.0, W, 3.0, I, [[3.6, 3.0, "open"], [7.8, 0.9, "door"]]],
  [7.5, 0, 7.5, 3.0, I, []],
  [9.0, 3.0, 9.0, D, I, [[0.6, 0.75, "door"], [3.5, 0.9, "door"], [6.6, 1.0, "open"]]],
  [9.0, 5.4, W, 5.4, I, []],
  [9.0, 9.0, W, 9.0, I, []],
  [0, 9.0, 9.0, 9.0, I, [[3.6, 3.0, "open"]]],
  [3.0, 9.0, 3.0, D, I, [[0.8, 0.75, "door"]]],
  [3.0, 3.0, 3.0, 9.0, I, [[1.5, 0.9, "door"], [4.6, 0.75, "door"]]],
  [0, 7.2, 3.0, 7.2, I, []],
 ],
 "parapets": [
  [PX0, PY0, 3.8, PY0, CW, CH], [6.2, PY0, PX1, PY0, CW, CH],
  [PX1, PY0, PX1, PY1, CW, CH], [PX1, PY1, PX0, PY1, CW, CH], [PX0, PY1, PX0, PY0, CW, CH],
 ],
 "rooms": [
  {"name": "LIVING", "label": "7.5 x 3.0 m", "x0": 0, "y0": 0, "x1": 7.5, "y1": 3.0},
  {"name": "BEDROOM", "label": "4.5 x 3.0 m", "x0": 7.5, "y0": 0, "x1": W, "y1": 3.0},
  {"name": "TOILET", "label": "3.0 x 2.4", "x0": 9.0, "y0": 3.0, "x1": W, "y1": 5.4, "wet": True},
  {"name": "BEDROOM 2", "label": "3.0 x 3.6 m", "x0": 9.0, "y0": 5.4, "x1": W, "y1": 9.0},
  {"name": "KITCHEN", "label": "3.0 x 3.0 m", "x0": 9.0, "y0": 9.0, "x1": W, "y1": D},
  {"name": "DINING", "label": "6.0 x 3.0 m", "x0": 3.0, "y0": 9.0, "x1": 9.0, "y1": D},
  {"name": "STORE", "label": "3.0 x 3.0", "x0": 0, "y0": 9.0, "x1": 3.0, "y1": D},
  {"name": "BEDROOM 3", "label": "3.0 x 4.2 m", "x0": 0, "y0": 3.0, "x1": 3.0, "y1": 7.2},
  {"name": "TOILET 2", "label": "3.0 x 1.8", "x0": 0, "y0": 7.2, "x1": 3.0, "y1": 9.0, "wet": True},
  {"name": "AANGAN", "label": "3.6 x 3.6 m", "x0": 4.2, "y0": 4.2, "x1": 7.8, "y1": 7.8, "wet": True},
 ],
 "furniture": [
  [0.6, 1.5, 0, 0.8, 2.0, 0.8, TEAL], [1.8, 1.5, 0, 0.6, 1.0, 0.4, WOOD], [7.2, 1.5, 0, 0.45, 1.6, 0.6, WOOD],    # sofa, table, TV unit
  [10.9, 1.5, 0, 2.0, 1.8, 0.5, CREAM], [10.9, 7.2, 0, 2.0, 1.8, 0.5, CREAM], [1.1, 5.1, 0, 2.0, 1.8, 0.5, CREAM],  # 3 beds
  [11.58, 10.5, 0, 0.6, 2.6, 0.85, GREY], [10.3, 11.58, 0, 2.0, 0.6, 0.85, GREY],                              # kitchen L
  [6.0, 10.5, 0, 1.6, 0.9, 0.75, WOOD],                                                                         # dining
  [11.6, 3.5, 0, 0.45, 0.6, 0.4, WHITE], [10.3, 5.1, 0, 0.5, 0.45, 0.85, WHITE],                                # toilet
  [0.4, 8.2, 0, 0.6, 0.45, 0.4, WHITE], [1.8, 7.45, 0, 0.5, 0.4, 0.85, WHITE],                                  # toilet 2
  [6.0, 6.0, 0, 3.4, 3.4, 0.04, STONE], [6.0, 6.0, 0, 0.7, 0.7, 0.9, GREEN],                                    # aangan floor + tulsi
 ] + posts,
 "cam": [[0.0, [6.0, 6.0, 34.0], [6.0, 6.0, 0], 35], [5.6, [6.0, 6.0, 34.0], [6.0, 6.0, 0], 35],
         [8.6, [-7.0, -10.0, 21.0], [6.0, 5.8, 0.5], 28], [12.0, [-1.0, -11.0, 19.0], [6.0, 6.0, 0.0], 28],
         [14.0, [6.0, -1.5, 13.0], [6.0, 6.0, 0.3], 26], [16.6, [6.5, -0.5, 11.0], [6.0, 6.2, 0.3], 26],
         [18.6, [13.0, -4.0, 14.0], [7.5, 6.0, 0.3], 27], [21.0, [4.0, -9.0, 22.0], [6.0, 6.0, 0.0], 28],
         [26.0, [6.0, -8.0, 33.0], [6.0, 6.0, 0.0], 30]],
 "facts": [
  {"t": 10.0, "big": "NALUKETTU", "line": "Nalu = 4, kettu = bani hui side: 4 block, beech ke aangan ke chaaron taraf", "src": "Kerala Tourism · Brick&Bolt (Nalukettu)"},
  {"t": 13.6, "big": "3.6 x 3.6", "line": "Khula aangan: roshni + cross ventilation. Rule: andar ka courtyard min 3.0 x 3.0 m", "src": "Model Building Bye-Laws 2016, cl 4.10.1"},
  {"t": 17.2, "big": "3 BED", "line": "Har kamra verandah se aangan pe khulta hai. Teeno bedroom 9.5 m² se bade", "src": "MBBL 2016, Table 4.2 · The Arch Studio plan"},
  {"t": 20.8, "big": "144 m²", "line": "12 x 12 m ≈ 1550 sq ft: 3 bedroom, kitchen, dining, store + aangan", "src": "The Arch Studio plan (centre-line sizes)"},
 ],
 "next": "Agla: 4BHK villa",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d08.json"), "w"), indent=1, ensure_ascii=False)
def carpet(r):
    x0, y0, x1, y1 = r
    tl = E/2 if x0 == 0 else I/2; tr = E/2 if x1 == W else I/2
    tb = E/2 if y0 == 0 else I/2; tt = E/2 if y1 == D else I/2
    return (x1-x0-tl-tr), (y1-y0-tb-tt)
for r in S["rooms"]:
    w, d = carpet((r["x0"], r["y0"], r["x1"], r["y1"])); print(r["name"], round(w,3), round(d,3), round(w*d,2))
print("built", round(W*D,2), round(W*D*10.764))
