"""Shared primitives + defaults for Drawing Basics silent episodes (music-only, rendered by tools/mf/mf_compose.py)."""
LINE = [205, 220, 240]; GOLD = [255, 194, 61]; RED = [255, 95, 95]; DIM = [120, 140, 170]; WHITE = [240, 244, 250]; GREEN = [64, 222, 140]; BLUE = [120, 190, 255]
PAPER = [52, 60, 78]; ORANGE = [255, 150, 70]
def T(x, y, s, sz, c): return ["text", [x, y], s, round(sz * 1.15), c]
def L(pts, c, w): return ["line", pts, c, w]
def R(b, c, w, f=None): return ["rect", b, c, w, f]
def C(x, y, r, c, w): return ["circle", [x, y, r], c, w]
def A(p0, p1, c, w): return ["arrow", p0, p1, c, w]
def HATCH(b, c): return ["hatch", b, c]
DB = {"series": "DRAWING BASICS", "lab_myth": "GALTI", "lab_fact": "SAHI", "stamp": "GALAT!",
      "series_name": "Drawing Basics", "cap_series": "db", "cap_myth": "Galti", "cap_fact": "Sahi", "hue": [20, 40, 70]}
