"""The Arch Studio - Plot to Plan engine, core geometry + checks.
Units: mm. Local frame: x runs along the road frontage (0 = left end when standing at the gate looking in),
y runs into the plot (0 = road edge). Sheets keep the road at the bottom, so the local frame IS the sheet frame.
Rooms are drawn on wall CENTRELINES; walls are generated from room edges (external 230, internal 115).
"""
from __future__ import annotations
import math
from dataclasses import dataclass, field
from shapely.geometry import Polygon, box, LineString, Point
from shapely.ops import unary_union

FT = 304.8
EXT, INT = 230, 115

# ---------------------------------------------------------------- facing -> compass
# unit compass vectors (world: E=+X, N=+Y) of the local +x (along road, to the right) and +y (into the plot)
FACING = {
    "E": {"ux": (0, 1), "uy": (-1, 0), "north_deg": 0},     # +x = N, +y = W  -> north arrow points right
    "N": {"ux": (-1, 0), "uy": (0, -1), "north_deg": 270},  # +x = W, +y = S  -> north arrow points down
    "W": {"ux": (0, -1), "uy": (1, 0), "north_deg": 180},   # +x = S, +y = E  -> north arrow points left
    "S": {"ux": (1, 0), "uy": (0, 1), "north_deg": 90},     # +x = E, +y = N  -> north arrow points up
}
# north_deg = angle on the sheet (0 = pointing right, 90 = up) of the north arrow
PADAS = {  # 8 padas along the front, counted from the front-RIGHT corner (NE for E, NW for N, SW for W, SE for S)
    "E": (["Shikhi", "Parjanya", "Jayant", "Mahendra", "Surya", "Satya", "Bhrisha", "Antariksha"], {3, 4}),
    "N": (["Roga", "Naga", "Mukhya", "Bhallat", "Soma", "Bhujag", "Aditi", "Diti"], {3, 4, 5}),
    "W": (["Pitru", "Dauvarik", "Sugriva", "Pushpadanta", "Varuna", "Asura", "Shosha", "Papyakshma"], {3, 4}),
    "S": (["Anil", "Pusha", "Vitatha", "Grihakshat", "Yama", "Gandharva", "Bhringraj", "Mriga"], {3, 4}),
}
ZONE_NAME = {(1, 1): "NE", (0, 1): "N", (-1, 1): "NW", (1, 0): "E", (0, 0): "C", (-1, 0): "W",
             (1, -1): "SE", (0, -1): "S", (-1, -1): "SW"}


@dataclass
class Plot:
    w_ft: float
    d_ft: float
    facing: str
    setbacks_ft: tuple  # front, rear, left, right (left/right as seen from the gate)

    @property
    def W(self): return round(self.w_ft * FT)
    @property
    def D(self): return round(self.d_ft * FT)
    @property
    def sb(self): return tuple(round(s * FT) for s in self.setbacks_ft)
    def buildable(self):
        f, r, l, rt = self.sb
        return box(l, f, self.W - rt, self.D - r)
    def outline(self): return box(0, 0, self.W, self.D)

    def compass(self, x, y):
        """World compass vector (east, north) of a local point relative to the plot centre, normalised to [-1,1]."""
        fx = (x - self.W / 2) / (self.W / 2); fy = (y - self.D / 2) / (self.D / 2)
        ux, uy = FACING[self.facing]["ux"], FACING[self.facing]["uy"]
        return (fx * ux[0] + fy * uy[0], fx * ux[1] + fy * uy[1])

    def zone(self, x, y):
        e, n = self.compass(x, y)
        q = lambda v: 1 if v > 1 / 3 else (-1 if v < -1 / 3 else 0)
        return ZONE_NAME[(q(e), q(n))]

    def zone_cells(self):
        """3x3 cells in local coords with their compass label."""
        out = []
        for i in range(3):
            for j in range(3):
                x0, x1 = self.W * i / 3, self.W * (i + 1) / 3
                y0, y1 = self.D * j / 3, self.D * (j + 1) / 3
                out.append(((x0, y0, x1, y1), self.zone((x0 + x1) / 2, (y0 + y1) / 2)))
        return out

    def pada(self, x):
        """1-based pada index of a point on the front edge, counted from the front-right corner."""
        k = int((self.W - x) / (self.W / 8)) + 1
        return max(1, min(8, k))

    def pada_name(self, x):
        names, good = PADAS[self.facing]
        k = self.pada(x)
        return k, names[k - 1], k in good


@dataclass
class Room:
    key: str
    name: str
    rects: list               # [(x0,y0,x1,y1)] centreline rectangles, unioned
    kind: str = "hab"         # hab | kitchen | bath | pooja | store | circ | open | porch
    cut: list = field(default_factory=list)   # rect keys of other rooms to subtract
    vastu: str = ""           # role for the Vastu checker: pooja|kitchen|master|toilet
    level: int = 0
    poly: Polygon = None


@dataclass
class Opening:
    kind: str          # door | window | vent | opening
    a: tuple           # centreline point 1 (on the wall)
    b: tuple           # centreline point 2
    tag: str = ""      # D1, W1...
    sill: int = 0
    head: int = 2100
    swing: str = "in"  # door swing side hint: "+" / "-" normal side
    hinge: str = "a"


@dataclass
class Building:
    plot: Plot
    rooms: list
    openings: list
    open_edges: list = field(default_factory=list)   # [(a,b)] centreline segments with NO wall
    plinth: int = 450
    ftf: int = 3150
    slab: int = 150
    parapet: int = 1000
    levels: int = 1
    title: str = ""
    household: str = ""
    style: str = ""
    extras: dict = field(default_factory=dict)       # ramp, sump, septic, oht, car, gate, stair_future...
    upper: "Building" = None                         # first floor (G+1): a Building on the same plot, FFL = plinth + ftf

    def __post_init__(self):
        byk = {}
        for r in self.rooms:
            p = unary_union([box(*rc) for rc in r.rects])
            byk[r.key] = p
        for r in self.rooms:
            p = byk[r.key]
            for c in r.cut: p = p.difference(byk[c])
            r.poly = p
        self._walls = None

    def room(self, key): return next(r for r in self.rooms if r.key == key)
    def stack(self):
        """[(level_index, Building)] ground first."""
        out, b, i = [], self, 0
        while b is not None:
            out.append((i, b)); b = b.upper; i += 1
        return out
    def n_levels(self): return len(self.stack())
    def all_rooms(self):
        return [r for _, b in self.stack() for r in b.rooms]
    def enclosed(self): return [r for r in self.rooms if r.kind not in ("open", "porch")]
    def footprint(self):
        return unary_union([r.poly for r in self.rooms])
    def enclosed_poly(self):
        return unary_union([r.poly for r in self.enclosed()])

    # -------------------------------------------------------------- walls
    def wall_segments(self):
        """Centreline wall segments [(LineString, thickness)] from enclosed room edges, minus open edges."""
        if self._walls is not None: return self._walls
        encl = self.enclosed_poly()
        edges = []
        for r in self.enclosed():
            polys = [r.poly] if r.poly.geom_type == "Polygon" else list(r.poly.geoms)
            for p in polys:
                c = list(p.exterior.coords)
                for i in range(len(c) - 1):
                    edges.append(LineString([c[i], c[i + 1]]))
        lines = unary_union(edges)  # nodes + dedupes shared edges
        opens = unary_union([LineString(e).buffer(5) for e in self.open_edges]) if self.open_edges else None
        segs = []
        geoms = [lines] if lines.geom_type == "LineString" else list(lines.geoms)
        for g in geoms:
            if opens is not None:
                g = g.difference(opens)
                if g.is_empty: continue
            parts = [g] if g.geom_type == "LineString" else list(getattr(g, "geoms", []))
            for s in parts:
                if s.length < 10: continue
                mid = s.interpolate(0.5, normalized=True)
                on_perim = encl.exterior.distance(mid) < 5 if encl.geom_type == "Polygon" else encl.boundary.distance(mid) < 5
                # a wall between an enclosed room and the porch/open is external too
                t = EXT if on_perim else INT
                segs.append((s, t))
        self._walls = segs
        return segs

    def wall_solid(self, z0=0, z1=None, kinds_cut=("door", "window", "vent", "opening")):
        """Plan polygon of walls with openings cut, for a height band [z0,z1] above FFL (for Blender height bands)."""
        z1 = z1 if z1 is not None else self.ftf - self.slab
        bands = []
        for s, t in self.wall_segments():
            bands.append(s.buffer(t / 2, cap_style=2, join_style=2))
        solid = unary_union(bands)
        cuts = []
        for o in self.openings:
            if o.kind not in kinds_cut: continue
            if o.sill < z1 and o.head > z0:
                ln = LineString([o.a, o.b])
                cuts.append(ln.buffer(EXT / 2 + 5, cap_style=2))
        if cuts: solid = solid.difference(unary_union(cuts))
        return solid

    # -------------------------------------------------------------- columns (indicative frame)
    def columns(self, max_span=4500):
        """Columns 230x380 at wall corners/junctions, intermediates where a wall run exceeds max_span."""
        pts = {}
        segs = self.wall_segments()
        inc = {}
        for s, t in segs:
            for c, o in ((s.coords[0], s.coords[-1]), (s.coords[-1], s.coords[0])):
                k = (round(c[0]), round(c[1]))
                inc.setdefault(k, []).append(((o[0] - c[0]) / s.length, (o[1] - c[1]) / s.length, t, s.length))
        for k, ds in inc.items():
            # a frame column only where MAJOR walls (external, or internal >= 1500) meet at an angle / tee;
            # short partitions (pooja niche, shelves) get none
            major = [d for d in ds if d[2] == EXT or d[3] >= 1500]
            angled = any(abs(a[0] * b_[1] - a[1] * b_[0]) > 0.5 for i, a in enumerate(major) for b_ in major[i + 1:])
            if angled or len(major) >= 3 or len(ds) == 1:
                pts[k] = 1
        # porch outer corners carry the roof slab too
        for r in self.rooms:
            if r.kind == "porch":
                x0, y0, x1, y1 = r.poly.bounds
                for c in ((x0, y0), (x1, y0)): pts[(round(c[0]), round(c[1]))] = 1
        # drop T-junction-free mid points only if they are collinear continuations (keep simple: keep all nodes)
        cols = set(pts)
        # merge nodes closer than 600
        merged = []
        for p in sorted(cols):
            if all(math.dist(p, q) > 600 for q in merged): merged.append(p)
        cols = merged
        # intermediates along long straight runs (group collinear segments)
        runs = {}
        for s, t in segs:
            (x0, y0), (x1, y1) = s.coords[0], s.coords[-1]
            if abs(y0 - y1) < 1: runs.setdefault(("h", round(y0)), []).extend([x0, x1])
            elif abs(x0 - x1) < 1: runs.setdefault(("v", round(x0)), []).extend([y0, y1])
        added = []
        for (o, k), vals in runs.items():
            on = sorted(set(round(v) for v in vals))
            line_cols = sorted([c[0] if o == "h" else c[1] for c in cols if (abs(c[1] - k) < 5 if o == "h" else abs(c[0] - k) < 5)])
            for a, b in zip(line_cols, line_cols[1:]):
                # only if a wall actually runs between a and b
                if b - a > max_span:
                    n = math.ceil((b - a) / max_span)
                    for i in range(1, n):
                        v = a + (b - a) * i / n
                        added.append((round(v), k) if o == "h" else (k, round(v)))
        out = []
        for c in cols + added:
            # orientation: long side along the wall it sits on (pick the longer wall touching it)
            horiz = any(abs(s.coords[0][1] - s.coords[-1][1]) < 1 and Point(c).distance(s) < 5 for s, t in segs)
            out.append((c[0], c[1], 380 if horiz else 230, 230 if horiz else 380))
        return out

    # -------------------------------------------------------------- areas + checks
    def carpet(self, r):
        """Approximate clear (carpet) area: centreline polygon shrunk by half wall thickness on walled edges."""
        return max(0.0, r.poly.buffer(-INT / 2, join_style=2).area) / 1e6

    def clear_dims(self, r):
        x0, y0, x1, y1 = r.poly.bounds
        return (x1 - x0 - INT) / 1000, (y1 - y0 - INT) / 1000

    def checks(self):
        """Light/vent/coverage/NBC size checks over all levels. Returns list of (item, ok, detail)."""
        out = self._checks(ground=True)
        if self.upper is not None:
            out += [("FF " + a, ok, d) for a, ok, d in self.upper._checks(ground=False)]
        st = self.extras.get("stair")
        if st and not st.get("future") and "risers" in st:
            ok = st["riser"] <= 190 and st["tread"] >= 250 and st["width"] >= 900
            out.append(("Stair (NBC residential)", ok, f"{st['risers']} risers x {st['riser']:.0f}, tread {st['tread']}, width {st['width']} (max riser 190, min tread 250, min width 900)"))
        return out

    def _checks(self, ground=True):
        P = self.plot; out = []
        if not ground:
            return self._room_checks(out)
        fp = self.footprint()
        # coverage from the outer face of walls
        outer = fp.buffer(EXT / 2, join_style=2)
        cov = outer.area / P.outline().area * 100
        cap = 75 if P.outline().area <= 100e6 else 65   # small plots (<= 100 m2) usually get a higher cap
        out.append(("Ground coverage", cov <= cap, f"{cov:.0f}% of plot (generic cap {cap}%{' for plots <= 100 m2' if cap == 75 else ''}, check local bye-laws)"))
        bb = P.buildable()
        breach = outer.difference(bb.buffer(1)).area
        out.append(("Setbacks respected", breach < 1e4, "built mass inside setback lines" if breach < 1e4 else f"{breach/1e6:.2f} m2 over setback"))
        return self._room_checks(out)

    def _room_checks(self, out):
        win = {}
        for o in self.openings:
            if o.kind in ("window", "vent"):
                mid = Point((o.a[0] + o.b[0]) / 2, (o.a[1] + o.b[1]) / 2)
                ln = math.dist(o.a, o.b)
                for r in self.enclosed():
                    if r.poly.exterior.distance(mid) < 5 if r.poly.geom_type == "Polygon" else r.poly.boundary.distance(mid) < 5:
                        win[r.key] = win.get(r.key, 0) + ln * (o.head - o.sill) / 1e6
        nbc = {"hab": (9.5, 2.4), "kitchen": (5.0, 1.8), "bath": (1.8, 1.2), "pooja": (0, 0)}
        first_hab = True
        for r in self.enclosed():
            a = self.carpet(r); w, d = self.clear_dims(r); mn = min(w, d)
            if r.kind == "hab":
                need_a = 9.5 if first_hab and r.vastu == "master" else 7.5
                if r.vastu == "master": first_hab = False
                if r.key.startswith("LIV"): need_a = 9.5
                out.append((f"{r.name} size", a >= need_a and mn >= 2.4, f"{a:.1f} m2, {w:.2f} x {d:.2f} m clear (NBC min {need_a} m2, width 2.4 m)"))
            elif r.kind == "kitchen":
                out.append((f"{r.name} size", a >= 5.0 and mn >= 1.8, f"{a:.1f} m2, width {mn:.2f} m (NBC min 5.0 m2, 1.8 m)"))
            elif r.kind == "bath":
                out.append((f"{r.name} size", a >= 1.8 and mn >= 1.2, f"{a:.1f} m2, {w:.2f} x {d:.2f} m"))
            if r.kind in ("hab", "kitchen"):
                wa = win.get(r.key, 0); need = a / 10
                # rooms open to a neighbour (living+lobby) share light: count neighbour windows only if open edge
                out.append((f"{r.name} daylight", wa >= need, f"openings {wa:.2f} m2 vs 1/10 floor = {need:.2f} m2"))
            if r.kind == "bath":
                out.append((f"{r.name} vent", win.get(r.key, 0) > 0.2, "window/vent on an outside wall" if win.get(r.key, 0) > 0.2 else "needs a vent/shaft"))
        return out

    # -------------------------------------------------------------- Vastu checker (honest score)
    def vastu(self):
        P = self.plot; rows = []
        def c(r):
            p = r.poly.centroid; return p.x, p.y
        ex = self.extras
        md = ex["main_door"]; k, nm, good = P.pada_name((md[0] + md[1]) / 2)
        rows.append(("Main door in a good pada", good, f"{P.facing}{k} {nm}"))
        if "gate" in ex:
            g = ex["gate"]; k, nm, good = P.pada_name((g[0] + g[1]) / 2)
            rows.append(("Pedestrian gate in a good pada", good, f"{P.facing}{k} {nm}"))
        roles = {}
        for r in self.all_rooms():
            if r.vastu: roles.setdefault(r.vastu, []).append(r)
        if "pooja" in roles:
            z = P.zone(*c(roles["pooja"][0])); rows.append(("Pooja in NE", z == "NE", f"pooja zone {z}"))
        if "kitchen" in roles:
            z = P.zone(*c(roles["kitchen"][0]))
            rows.append(("Kitchen in SE (alt. NW)", z in ("SE", "NW"), f"kitchen zone {z}" + (" (allowed alternate)" if z == "NW" else "")))
        if "master" in roles:
            z = P.zone(*c(roles["master"][0])); rows.append(("Master bedroom in SW", z == "SW", f"master zone {z}"))
        if "toilet" in roles:
            zs = [P.zone(*c(r)) for r in roles["toilet"]]
            rows.append(("No toilet in NE or centre", not any(z in ("NE", "C") for z in zs), "toilet zones " + ", ".join(zs)))
        # Brahmasthan: centre cell free of toilets/stairs/columns
        cx0, cy0, cx1, cy1 = P.W / 3, P.D / 3, 2 * P.W / 3, 2 * P.D / 3
        cell = box(cx0, cy0, cx1, cy1)
        bad = [r.name for r in self.all_rooms() if r.vastu in ("toilet",) and r.poly.intersection(cell).area > 0.05 * cell.area]
        if "stair" in ex and not ex["stair"].get("future") and box(*ex["stair"]["box"]).intersection(cell).area > 0.05 * cell.area: bad.append("stair")
        bad += ["column" for (x, y, a, b) in self.columns() if cell.contains(Point(x, y))][:1]
        rows.append(("Centre (Brahmasthan) kept free", not bad, "open: " + ("no toilet/stair/column" if not bad else ", ".join(bad) + " inside")))
        if "stair" in ex:
            z = P.zone(*ex["stair"]["c"]); rows.append(("Stair in S / SW / W", z in ("S", "SW", "W"), f"stair zone {z}" + (" (future)" if ex["stair"].get("future") else "")))
        for key, want, label in (("sump", ("NE", "N", "E"), "UG sump in NE"), ("septic", ("NW", "W"), "Septic in NW (never NE/SW)"), ("oht", ("SW", "S", "W"), "Overhead tank in SW")):
            if key in ex:
                x0, y0, x1, y1 = ex[key]; z = P.zone((x0 + x1) / 2, (y0 + y1) / 2)
                ok = z == want[0] or (key != "oht" and z in want and z not in ("NE", "SW", "C") if key == "septic" else z == want[0])
                if key == "sump": ok = z in ("NE",) or (z in ("N", "E"))
                if key == "septic": ok = z in ("NW", "W", "N") and z not in ("NE", "SW", "C")
                if key == "oht": ok = z in ("SW", "S", "W")
                rows.append((label, ok, f"{key} zone {z}"))
        met = sum(1 for r in rows if r[1])
        return rows, met, len(rows)

    def area_statement(self):
        fp = self.footprint().buffer(EXT / 2, join_style=2)
        P = self.plot
        lv = []
        for i, b in self.stack():
            encl = b.enclosed_poly().buffer(EXT / 2, join_style=2)
            lv.append({"level": i, "builtup_sqft": round(encl.area / 1e6 * 10.7639),
                       "carpet_sqft": round(sum(b.carpet(r) for r in b.enclosed()) * 10.7639)})
        return {
            "plot_sqft": round(P.w_ft * P.d_ft),
            "covered_sqft": round(fp.area / 1e6 * 10.7639),
            "builtup_enclosed_sqft": sum(l["builtup_sqft"] for l in lv),
            "carpet_sqft": sum(l["carpet_sqft"] for l in lv),
            "coverage_pct": round(fp.area / P.outline().area * 100, 1),
            "levels": lv,
            "far": round(sum(l["builtup_sqft"] for l in lv) / (P.w_ft * P.d_ft), 2),
        }


# -------------------------------------------------------------------- stair generator
def stair(kind, origin, ftf=3150, riser_max=175, tread=250, width=900, landing=None, direction=0):
    """Returns dict with risers, riser height, plan treads [(x0,y0,x1,y1)] and the box.
    kind: 'dogleg' | 'straight'. origin = lower-left of the stair box; direction 0 = going +y first."""
    n = math.ceil(ftf / riser_max); r = ftf / n
    x, y = origin
    landing = landing or width
    treads = []
    if kind == "straight":
        for i in range(n - 1): treads.append((x, y + i * tread, x + width, y + (i + 1) * tread))
        bx = (x, y, x + width, y + (n - 1) * tread)
    else:
        f1 = n // 2; f2 = n - f1
        for i in range(f1 - 1): treads.append((x, y + i * tread, x + width, y + (i + 1) * tread))
        ly = y + (f1 - 1) * tread
        treads.append((x, ly, x + 2 * width + 100, ly + landing))  # mid landing
        for i in range(f2 - 1):
            treads.append((x + width + 100, ly - (i + 1) * tread, x + 2 * width + 100, ly - i * tread))
        bx = (x, y, x + 2 * width + 100, ly + landing)
    return {"kind": kind, "risers": n, "riser": round(r, 1), "tread": tread, "width": width, "treads": treads, "box": bx}
