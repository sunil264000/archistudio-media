"""p3d10 spec: Villa Savoye (Le Corbusier + Pierre Jeanneret, 1928-31), FIRST FLOOR, simplified teaching version.
Overall box drawn 21.5 x 19.0 m on the 4.75 m column grid (25 columns = 5 x 5); room layout simplified from published
plans (salon on the north side opening onto the big roofless terrace, ramp in the centre, bedrooms + baths on the east).
Room labels carry NO sizes (layout is simplified, not measured). Run: python3 tools/p3d/gen/p3d10.py"""
import json, os
E, I = 0.23, 0.115
W, D = 21.5, 19.0
WOOD, TEAL, CREAM, GREY, WHITE, GREEN = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95], [0.3, 0.5, 0.25]
cols = [[1.25 + 4.75 * i, 4.75 * j, 0, 0.3, 0.3, 3.0, GREY] for i in range(5) for j in range(5)]
cols = [[x, min(max(y, 0.2), D - 0.2), z, a, b, c, g] for x, y, z, a, b, c, g in cols]
ramp = [[10.95, 4.4 + k * 0.475, 0, 1.2, 0.5, 0.06 + k * 0.08, GREY] for k in range(20)]  # run rising on to the roof garden
S = {
 "id": "p3d10", "ep": 10, "W": W, "D": D, "dur": 26.0, "min_dur": 26.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "Villa Savoye · 1st floor (simplified)",
 "hook": ["Is ghar ke beech mein", "ramp kyun hai?"],
 "credit": "3D illustration (simplified plan): The Arch Studio",
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [0, 0, W, 0, E, [[0.4, 8.0, "window"], [9.1, 2.4, "window"], [12.2, 4.8, "window"], [17.6, 3.5, "window"]]],
  [W, 0, W, D, E, [[0.4, 4.2, "window"], [5.3, 2.6, "window"], [9.9, 3.8, "window"], [14.4, 4.2, "window"]]],
  [W, D, 0, D, E, [[0.4, 2.9, "window"], [3.9, 3.2, "window"], [7.9, 13.2, "window"]]],
  [0, 0, 0, D, E, [[0.4, 13.2, "window"], [14.4, 4.2, "window"]]],
  [0, 14.0, W, 14.0, I, [[0.5, 7.8, "door"], [9.3, 2.2, "open"]]],
  [8.8, 0, 8.8, 14.0, I, [[0.6, 1.6, "open"], [4.0, 5.5, "window"]]],
  [11.8, 0, 11.8, 14.0, I, [[0.7, 0.9, "door"], [8.5, 0.9, "door"], [10.6, 0.9, "door"]]],
  [8.8, 3.0, 11.8, 3.0, I, [[0.5, 2.0, "open"]]],
  [14.0, 14.0, 14.0, D, I, [[1.5, 0.9, "door"]]],
  [18.0, 14.0, 18.0, D, I, [[1.0, 0.8, "door"]]],
  [11.8, 9.5, W, 9.5, I, [[6.0, 0.9, "door"]]],
  [16.3, 9.5, 16.3, 14.0, I, []],
  [11.8, 8.3, W, 8.3, I, [[1.2, 0.75, "door"], [5.2, 0.9, "door"]]],
  [14.8, 5.0, 14.8, 8.3, I, []],
  [11.8, 5.0, W, 5.0, I, [[3.6, 0.9, "door"]]],
  [17.3, 0, 17.3, 5.0, I, [[2.0, 0.75, "door"]]],
 ],
 "parapets": [],
 "rooms": [
  {"name": "TERRACE", "label": "khula", "x0": 0, "y0": 0, "x1": 8.8, "y1": 14.0},
  {"name": "RAMP", "label": "beech mein", "x0": 8.8, "y0": 3.0, "x1": 11.8, "y1": 14.0},
  {"name": "SALON", "label": "living room", "x0": 0, "y0": 14.0, "x1": 14.0, "y1": D},
  {"name": "KITCHEN", "label": "", "x0": 14.0, "y0": 14.0, "x1": 18.0, "y1": D, "wet": True},
  {"name": "PANTRY", "label": "", "x0": 18.0, "y0": 14.0, "x1": W, "y1": D, "wet": True},
  {"name": "GUEST", "label": "bedroom", "x0": 11.8, "y0": 9.5, "x1": 16.3, "y1": 14.0},
  {"name": "SON", "label": "bedroom", "x0": 16.3, "y0": 9.5, "x1": W, "y1": 14.0},
  {"name": "PASSAGE", "label": "", "x0": 11.8, "y0": 8.3, "x1": W, "y1": 9.5},
  {"name": "BATH", "label": "", "x0": 11.8, "y0": 5.0, "x1": 14.8, "y1": 8.3, "wet": True},
  {"name": "BOUDOIR", "label": "", "x0": 14.8, "y0": 5.0, "x1": W, "y1": 8.3},
  {"name": "MASTER", "label": "bedroom", "x0": 11.8, "y0": 0, "x1": 17.3, "y1": 5.0},
  {"name": "M. BATH", "label": "", "x0": 17.3, "y0": 0, "x1": W, "y1": 5.0, "wet": True},
  {"name": "STAIR", "label": "", "x0": 8.8, "y0": 0, "x1": 11.8, "y1": 3.0},
 ],
 "furniture": cols + ramp + [
  [9.6, 8.6, 0, 1.2, 9.0, 0.06, GREY],                                                     # ramp landing run
  [10.3, 1.5, 0, 1.6, 1.6, 1.0, GREY],                                                     # spiral stair (block)
  [3.0, 16.5, 0, 3.0, 0.9, 0.8, TEAL], [3.0, 17.6, 0, 1.4, 0.8, 0.4, WOOD], [9.0, 16.5, 0, 1.0, 2.0, 0.75, WOOD],
  [16.0, 18.5, 0, 3.6, 0.6, 0.85, GREY], [14.6, 16.5, 0, 0.6, 3.0, 0.85, GREY],
  [14.0, 12.4, 0, 1.6, 2.0, 0.5, CREAM], [19.0, 12.4, 0, 1.6, 2.0, 0.5, CREAM], [14.5, 2.5, 0, 1.8, 2.0, 0.5, CREAM],
  [13.0, 6.2, 0, 0.75, 1.7, 0.55, WHITE], [19.5, 2.0, 0, 0.75, 1.7, 0.55, WHITE],
  [4.4, 7.0, 0, 1.4, 0.8, 0.75, WOOD], [1.0, 3.0, 0, 0.8, 4.0, 0.9, GREEN], [7.8, 12.0, 0, 0.8, 2.5, 0.9, GREEN],
 ],
 "cam": [[0.0, [10.75, 9.5, 58.0], [10.75, 9.5, 0], 35], [5.6, [10.75, 9.5, 58.0], [10.75, 9.5, 0], 35],
         [8.6, [-9.0, -16.0, 34.0], [10.75, 9.3, 0.5], 28], [12.0, [0.0, -18.0, 30.0], [10.0, 9.5, 0.0], 28],
         [14.0, [4.5, -4.0, 17.0], [5.0, 7.0, 0.3], 26], [16.6, [10.3, 0.0, 17.0], [10.3, 11.0, 0.3], 26],
         [18.6, [22.0, -6.0, 22.0], [14.0, 8.5, 0.3], 27], [21.0, [8.0, -15.0, 34.0], [10.75, 9.5, 0.0], 28],
         [26.0, [10.75, -14.0, 52.0], [10.75, 9.5, 0.0], 30]],
 "facts": [
  {"t": 10.0, "big": "RAMP", "line": "Beech ka ramp ghar mein lagbhag har jagah se dikhta: hall se chhat tak", "src": "ArchEyes · Wikipedia (Villa Savoye)"},
  {"t": 13.6, "big": "TERRACE", "line": "Salon aur khule terrace ke beech sliding glass: andar-bahar ek", "src": "ArchEyes · Inexhibit"},
  {"t": 17.2, "big": "25 COLUMN", "line": "4.75 m grid par 25 column: deewar load nahi uthati = free plan", "src": "Inexhibit · Wikipedia (5 to 4.75 m grid)"},
  {"t": 20.8, "big": "1931", "line": "1928 mein design, 1931 mein poora; 2016 se UNESCO World Heritage", "src": "Wikipedia · ArchEyes · UNESCO"},
 ],
 "next": "Agla: Farnsworth House",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d10.json"), "w"), indent=1, ensure_ascii=False)
print("ok", W * D)
