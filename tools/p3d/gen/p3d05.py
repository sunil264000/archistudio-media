"""p3d05 spec: 1RK studio 5.1 x 7.2 m (395 sq ft built-up), own plan. Run: python3 tools/p3d/gen/p3d05.py"""
import json, os
E, I = 0.23, 0.115
W, D = 5.1, 7.2
YR = 4.5                      # room / rear strip line
XK = 3.0                      # kitchen / toilet line
WOOD, TEAL, CREAM, GREY, WHITE = [0.5, 0.33, 0.2], [0.16, 0.42, 0.46], [0.88, 0.86, 0.8], [0.82, 0.8, 0.76], [0.95, 0.95, 0.95]
S = {
 "id": "p3d05", "ep": 5, "W": W, "D": D, "dur": 24.0, "min_dur": 24.0, "wall_h": 3.0, "label_hold": 0.4, "cold_src_t": 21.0, "cold_dy": 230,
 "name": "1RK studio · 395 sq ft",
 "hook": ["Sirf 395 sq ft.", "Poora ghar fit?"],
 "times": {"draw0": 0.4, "draw1": 5.0, "ext0": 5.6, "ext1": 8.6, "furn": 8.8},
 "walls": [
  [0, 0, W, 0, E, [[0.6, 1.0, "door"], [2.4, 1.8, "window"]]],
  [W, 0, W, D, E, [[0.6, 1.2, "window"], [5.6, 0.6, "vent"]]],
  [W, D, 0, D, E, [[1.0, 1.2, "window"]]],
  [0, 0, 0, D, E, [[1.6, 1.2, "window"], [5.4, 1.0, "window"]]],
  [0, YR, W, YR, I, [[0.9, 1.2, "open"], [3.6, 0.75, "door"]]],
  [XK, YR, XK, D, I, []],
 ],
 "parapets": [],
 "rooms": [
  {"name": "ROOM", "label": "5.1 x 4.5 m", "x0": 0, "y0": 0, "x1": W, "y1": YR},
  {"name": "KITCHEN", "label": "3.0 x 2.7 m", "x0": 0, "y0": YR, "x1": XK, "y1": D},
  {"name": "TOILET", "label": "2.1 x 2.7", "x0": XK, "y0": YR, "x1": W, "y1": D, "wet": True},
 ],
 "furniture": [
  [0.55, 2.6, 0, 0.95, 2.0, 0.45, TEAL],                 # sofa-cum-bed along the left wall
  [2.2, 2.7, 0, 0.9, 0.6, 0.4, WOOD],                    # low table
  [4.65, 3.0, 0, 0.6, 1.6, 2.1, WOOD],                   # wardrobe
  [3.9, 0.55, 0, 1.2, 0.55, 0.75, WOOD],                 # study table under the front window
  [1.5, 6.78, 0, 2.6, 0.6, 0.85, GREY], [0.42, 5.75, 0, 0.6, 1.6, 0.85, GREY],   # kitchen L platform
  [4.75, 6.6, 0, 0.45, 0.6, 0.4, WHITE], [3.4, 6.85, 0, 0.5, 0.4, 0.85, WHITE],  # WC, basin
 ],
 "cam": [[0.0, [2.55, 3.6, 15.0], [2.55, 3.6, 0], 35], [5.4, [2.55, 3.6, 15.0], [2.55, 3.6, 0], 35],
         [8.4, [-4.0, -6.5, 11.0], [2.55, 3.4, 0.5], 28], [11.5, [-2.0, -6.0, 9.5], [2.55, 3.6, 0.0], 28],
         [14.5, [1.0, -6.5, 11.0], [2.55, 3.6, 0.0], 27], [16.5, [4.0, 0.4, 7.5], [1.4, 5.6, 0.4], 26],
         [18.5, [4.3, 1.0, 7.5], [1.5, 5.9, 0.4], 26], [20.5, [1.0, -4.0, 12.0], [2.55, 3.6, 0.0], 28],
         [24.0, [2.55, -3.5, 16.0], [2.55, 3.6, 0.0], 30]],
 "facts": [
  {"t": 9.6, "big": "ROOM 21 m²", "line": "Carpet 4.87 x 4.33 m. Habitable room min 9.5 m², width 2.4 m: pass", "src": "Model Building Bye-Laws 2016 Table 4.2 · NBC 2016 via infralens.in"},
  {"t": 13.4, "big": "TOILET 4.9 m²", "line": "Bath + WC ek saath: min 2.8 m², width 1.2 m. Yahan 1.93 x 2.53 m", "src": "MBBL 2016 Table 4.2 · theconstructor.org"},
  {"t": 17.4, "big": "CARPET 33 m²", "line": "Room 21 + kitchen 7.2 + toilet 4.9. PMAY-U 2.0 ghar: kam se kam 30 m² carpet", "src": "pmaymis.gov.in (PMAY-U 2.0 FAQ) · The Arch Studio plan"},
 ],
 "next": "Agla: Row house 20x50",
}
json.dump(S, open(os.path.join(os.path.dirname(__file__), "..", "specs", "p3d05.json"), "w"), indent=1, ensure_ascii=False)
def carpet(r):
    x0, y0, x1, y1 = r
    tl = E/2 if x0 == 0 else I/2; tr = E/2 if x1 == W else I/2
    tb = E/2 if y0 == 0 else I/2; tt = E/2 if y1 == D else I/2
    return (x1-x0-tl-tr), (y1-y0-tb-tt)
tot = 0
for r in S["rooms"]:
    w, d = carpet((r["x0"], r["y0"], r["x1"], r["y1"])); tot += w*d; print(r["name"], round(w,3), round(d,3), round(w*d,2))
print("carpet total", round(tot,2), "built", round(W*D,2), round(W*D*10.764))
