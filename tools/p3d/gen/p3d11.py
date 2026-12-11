"""p3d11 spec: Farnsworth House (Mies van der Rohe, 1945-51, Plano, Illinois), simplified teaching plan.
Floor slab 23.5 x 8.7 m (77 x 28.7 ft: Wikipedia + ArchEyes agree) raised 1.6 m (5 ft 3 in) on 8 steel columns
(4 per long side, ~6.7 m apart, slab cantilevers past the end columns). Glass box of ~16.8 m on the east, open porch on the
west, wooden core (~7.6 x 4.0 m: 2 baths at the ends, kitchen on its north face, fireplace on its south face).
Lower terrace (west, shifted south) drawn as a simple platform (size not sourced -> never on screen).
Room labels carry NO sizes. Run: python3 tools/p3d/gen/p3d11.py"""
import json, os
G = 0.10; I = 0.115; LIFT = 1.6; H = 2.9
W, D = 23.5, 8.7
X0 = 6.7                                    # west glass wall (porch to its west)
CX0, CX1, CY0, CY1 = 12.0, 19.6, 2.9, 6.9   # core
WOOD, TRAV, STEEL, CREAM, DARK, GREEN, TEAL = [0.55, 0.36, 0.2], [0.86, 0.82, 0.72], [0.96, 0.96, 0.96], [0.88, 0.86, 0.8], [0.2, 0.2, 0.22], [0.3, 0.5, 0.25], [0.16, 0.42, 0.46]
cols = []
for x in (1.7, 8.4, 15.1, 21.8):            # 4 columns each long side, welded to the slab edge
    for y in (-0.12, D + 0.12):
        cols.append([x, y, -LIFT, 0.22, 0.24, LIFT + H + 0.35, STEEL])
slab = [[W / 2, D / 2, -0.33, W, D, 0.32, STEEL], [W / 2, D / 2, H, W + 0.05, D + 0.05, 0.0, STEEL]][:1]
terrace = [[-3.2, 3.0, -LIFT, 7.0, 6.2, 0.8, TRAV]]          # lower terrace platform (simplified)
steps = [[-0.35 - 0.32 * k, 1.2, -LIFT, 0.32, 1.8, 0.2 * (k + 1), TRAV] for k in range(0)]
steps += [[-7.0 + 0.0, 1.0 + 0.3 * 0, -LIFT, 0.6, 1.6, 0.27, TRAV], [-6.4, 1.0, -LIFT, 0.6, 1.6, 0.54, TRAV]]   # ground -> terrace
steps += [[-0.9 + 0.3 * k, 6.0, -LIFT + 0.8, 0.3, 1.8, 0.16 * (k + 1), TRAV] for k in range(5)]                 # terrace -> porch
S = {
 "id": "p3d11", "ep": 11, "W": W, "D": D, "dur": 26.0, "min_dur": 26.0, "wall_h": H, "lift": LIFT, "glass_alpha": 0.28,
 "label_hold": 0.4, "cold_src_t": 22.0, "cold_dy": 230,
 "name": "Farnsworth House (simplified)",
 "step2": "STEP 2 · SHEESHE KI DEEWAREIN UTHI",
 "hook": ["Is ghar ki bahar wali", "har deewar sheesha hai."],
 "credit": "3D illustration (simplified plan): The Arch Studio",
 "times": {"draw0": 0.4, "draw1": 5.2, "ext0": 5.8, "ext1": 9.0, "furn": 9.2},
 "walls": [
  [X0, 0, W, 0, G, [[0.02, W - X0 - 0.04, "glass"]]],
  [W, 0, W, D, G, [[0.02, D - 0.04, "glass"]]],
  [W, D, X0, D, G, [[0.02, W - X0 - 0.04, "glass"]]],
  [X0, D, X0, 0, G, [[0.02, D - 0.04, "glass"]]],
  [CX0, CY0, CX1, CY0, I, []],
  [CX1, CY0, CX1, CY1, I, [[1.6, 0.8, "door"]]],
  [CX1, CY1, CX0, CY1, I, []],
  [CX0, CY1, CX0, CY0, I, [[1.6, 0.8, "door"]]],
  [13.9, CY0, 13.9, CY1, I, []],
  [17.7, CY0, 17.7, CY1, I, []],
 ],
 "parapets": [],
 "rooms": [
  {"name": "PORCH", "label": "khula", "x0": 0, "y0": 0, "x1": X0, "y1": D},
  {"name": "DINING", "label": "", "x0": X0, "y0": 0, "x1": CX0, "y1": D},
  {"name": "CORE", "label": "bath + services", "x0": CX0, "y0": CY0, "x1": CX1, "y1": CY1, "wet": True},
  {"name": "KITCHEN", "label": "", "x0": CX0, "y0": CY1, "x1": CX1, "y1": D},
  {"name": "LIVING", "label": "", "x0": CX0, "y0": 0, "x1": CX1, "y1": CY0},
  {"name": "SLEEP", "label": "", "x0": CX1, "y0": 0, "x1": W, "y1": D},
 ],
 "furniture": cols + slab + terrace + steps + [
  [15.8, 7.55, 0, 7.4, 0.6, 0.9, WOOD],                        # kitchen counter on the core's north face
  [15.8, 2.75, 0, 1.8, 0.3, 1.1, DARK],                        # fireplace on the core's south face
  [15.8, 1.2, 0, 2.6, 0.9, 0.45, CREAM], [14.0, 1.5, 0, 0.8, 0.8, 0.45, TEAL], [17.6, 1.5, 0, 0.8, 0.8, 0.45, TEAL],
  [9.3, 4.3, 0, 1.0, 2.2, 0.75, WOOD],                         # dining table
  [21.6, 5.4, 0, 1.6, 2.1, 0.5, CREAM], [22.0, 1.2, 0, 1.4, 0.6, 1.8, WOOD],   # bed + wardrobe
  [CX0 + 0.9, CY0 + 2.0, 0, 0.75, 1.6, 0.5, STEEL], [CX1 - 0.9, CY0 + 2.0, 0, 0.75, 1.6, 0.5, STEEL],  # baths
  [2.0, 2.0, 0, 0.6, 0.6, 0.45, TEAL], [3.2, 2.0, 0, 0.6, 0.6, 0.45, TEAL],
  [-8.0, 10.5, -LIFT, 3.0, 3.0, 6.0, GREEN], [27.0, -3.0, -LIFT, 3.0, 3.0, 7.0, GREEN],   # trees (blocks)
 ],
 "cam": [[0.0, [11.75, 4.35, 54.0], [11.75, 4.35, 0], 35], [5.6, [11.75, 4.35, 54.0], [11.75, 4.35, 0], 35],
         [8.6, [-6.0, -22.0, 22.0], [11.0, 4.35, 1.6], 28], [12.0, [3.0, -15.0, 12.0], [13.0, 4.4, 1.6], 26],
         [14.0, [8.0, -9.0, 1.2], [12.0, 4.35, 1.8], 24], [16.6, [3.5, 0.6, 3.6], [16.0, 4.5, 2.2], 24], [17.6, [16.5, -8.5, 6.5], [19.0, 4.5, 2.0], 25],
         [18.6, [27.0, -9.0, 8.0], [14.0, 4.3, 1.6], 26], [21.0, [10.0, -24.0, 20.0], [11.75, 4.35, 1.0], 28],
         [26.0, [11.75, -26.0, 40.0], [11.75, 4.35, 0.0], 30]],
 "facts": [
  {"t": 10.0, "big": "1951", "line": "Mies van der Rohe: 1945 mein idea, 1951 mein poora", "src": "Wikipedia · ArchEyes"},
  {"t": 13.6, "big": "1.6 m", "line": "Floor zameen se 1.6 m upar: Fox River ki baadh se bachne ko", "src": "Wikipedia · ArchEyes · NPS"},
  {"t": 17.2, "big": "8 COLUMN", "line": "Sirf 8 steel column poora ghar uthate; andar ek wooden core", "src": "Wikipedia · ArchEyes · NPS"},
  {"t": 20.8, "big": "1996", "line": "Phir bhi 1996 ki baadh: floor ke 1.5 m upar tak pani", "src": "Wikipedia · ArchEyes · NPS"},
 ],
 "next": "Agla: Chandigarh sarkari ghar",
 "end2": "history exam / jury mein kaam aayega",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d11.json"), "w"), indent=1, ensure_ascii=False)
print("ok", W * D)
