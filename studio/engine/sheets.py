"""PP-01..PP-08 sheet generators, cover, Blender JSON export and the one-call build()."""
import math, json, os
from shapely.geometry import Polygon, box, LineString, Point, MultiPolygon
from shapely.ops import unary_union
from core import EXT, INT, FT, FACING
from draw import Sheet, to_dxf, to_pdf, sheet_png, LAYERS

INK = "#2B2824"; WALLFILL = "#3A3632"; TERRA = "#C8553D"; PAPER = "#F1ECE3"


def polys(g):
    if g.is_empty: return []
    return [g] if g.geom_type == "Polygon" else [p for p in getattr(g, "geoms", []) if p.geom_type == "Polygon"]


def table(sh, x, y, rows, colw, h=2.4, head=True, L="A-ANNO-TEXT", color_col=None):
    s = sh.ph; rh = s(h * 2.0)
    for i, r in enumerate(rows):
        yy = y - i * rh
        cx = x
        for j, c in enumerate(r):
            col = None
            if color_col is not None and j == color_col and i > 0:
                col = "#3F7D4E" if str(c).startswith("MET") else (TERRA if str(c).startswith("NOT") else None)
            sh.text(cx + s(1), yy - rh + s(h * 0.55), str(c), s(h), L, bold=(head and i == 0), color=col)
            cx += s(colw[j])
        sh.line((x, yy - rh), (x + s(sum(colw)), yy - rh), L)
    sh.line((x, y), (x + s(sum(colw)), y), L)
    return y - len(rows) * rh


def notes(sh, x, y, title, lines, h=2.5, width_chars=70):
    s = sh.ph
    sh.text(x, y, title, s(3.4), bold=True); y -= s(6)
    for ln in lines:
        words = ln.split(); cur = ""; first = True
        for w in words:
            if len(cur) + len(w) + 1 > width_chars:
                sh.text(x + (0 if first else s(3)), y, ("- " if first else "") + cur, s(h)); y -= s(h * 1.6); cur = w; first = False
            else: cur = (cur + " " + w).strip()
        sh.text(x + (0 if first else s(3)), y, ("- " if first else "") + cur, s(h)); y -= s(h * 1.9)
    return y


# ============================================================= plan drawing helpers (T = transform, k = scale)
def draw_walls(sh, b, T, k=1.0, fill=WALLFILL):
    solid = b.wall_solid()
    pieces = []
    for s_, t in b.wall_segments():
        pc = s_.buffer(t / 2, cap_style=2, join_style=2)
        for o in b.openings:
            ln = LineString([o.a, o.b])
            if ln.length > 0 and ln.distance(s_) < 5:
                pc = pc.difference(ln.buffer(t / 2 + 5, cap_style=2))
        pieces += polys(pc)
    for p in pieces:
        sh.poly([T(c) for c in p.exterior.coords[:-1]], "A-WALL-PATT", fill=fill)
    for p in polys(solid):
        sh.poly([T(c) for c in p.exterior.coords[:-1]], "A-WALL")
        for hole in p.interiors: sh.poly([T(c) for c in hole.coords[:-1]], "A-WALL")


def _side_room(b, o, sign):
    ax, ay = o.a; bx, by = o.b
    L = math.dist(o.a, o.b); nx, ny = -(by - ay) / L, (bx - ax) / L
    p = Point((ax + bx) / 2 + nx * sign * 400, (ay + by) / 2 + ny * sign * 400)
    for r in b.rooms:
        if r.poly.contains(p): return r
    return None


def draw_openings(sh, b, T, k=1.0, tags=True):
    s = sh.ph
    for o in b.openings:
        ax, ay = o.a; bx, by = o.b; L = math.dist(o.a, o.b)
        if L == 0: continue
        ux, uy = (bx - ax) / L, (by - ay) / L; nx, ny = -uy, ux
        t = EXT
        for s_, tt in b.wall_segments():
            if LineString([o.a, o.b]).distance(s_) < 5: t = tt
        h = t / 2
        if o.kind == "window":
            for f in (-h, -h / 3, h / 3, h):
                sh.line(T((ax + nx * f, ay + ny * f)), T((bx + nx * f, by + ny * f)), "A-GLAZ")
        elif o.kind == "vent":
            for f in (-h, h): sh.line(T((ax + nx * f, ay + ny * f)), T((bx + nx * f, by + ny * f)), "A-GLAZ")
            sh.line(T((ax, ay)), T((bx, by)), "A-GLAZ")
        elif o.kind == "door":
            ra, rb = _side_room(b, o, 1), _side_room(b, o, -1)
            pref = lambda r: 0 if r is None else {"hab": 3, "bath": 3, "store": 3, "kitchen": 2, "circ": 1, "open": 0, "porch": 0}.get(r.kind, 1)
            sign = 1 if pref(ra) >= pref(rb) else -1
            sliding = ra is not None and rb is not None and "bath" in (ra.kind, rb.kind)
            if sliding:   # sliding pocket-style for the accessible bath
                off = sign * (h + 60)
                sh.line(T((ax + nx * off, ay + ny * off)), T((bx + nx * off, by + ny * off)), "A-DOOR")
                sh.line(T((ax + nx * (off + sign * 40) + ux * L * 0.9, ay + ny * (off + sign * 40) + uy * L * 0.9)),
                        T((ax + nx * (off + sign * 40) + ux * L * 1.9, ay + ny * (off + sign * 40) + uy * L * 1.9)), "A-DOOR")
            else:
                hx, hy = ax + nx * sign * h, ay + ny * sign * h
                tip = (hx + nx * sign * L, hy + ny * sign * L)
                sh.line(T((hx, hy)), T(tip), "A-DOOR")
                a0 = math.degrees(math.atan2(uy, ux)); a1 = math.degrees(math.atan2(ny * sign, nx * sign))
                lo, hi = (a0, a1) if (a1 - a0) % 360 < 180 else (a1, a0)
                c = T((hx, hy)); sh.arc(c, L * k, lo, hi, "A-DOOR")
        # jambs
        for (px, py) in (o.a, o.b):
            sh.line(T((px + nx * h, py + ny * h)), T((px - nx * h, py - ny * h)), "A-WALL")
        if tags and o.tag and o.tag != "-":
            off = (h + 380) * (1 if o.kind != "door" else -1)
            mx, my = (ax + bx) / 2, (ay + by) / 2
            # put tag on the outside for windows on the perimeter
            sh.text(*T((mx + nx * off, my + ny * off)), o.tag, s(2.2) * (1 if k == 1 else 0.8), align="MC", color="#5E5850")


def draw_rooms_text(sh, b, T, k=1.0, area=True):
    s = sh.ph
    for r in b.rooms:
        if r.kind == "pooja": nm = "POOJA"
        elif r.kind == "stair" and b.extras.get("stair", {}).get("treads"): continue
        else: nm = r.name
        lp = b.extras.get("label_pos", {}).get(r.key)
        c = Point(*lp) if lp else (r.poly.representative_point() if r.key != "LIV" else Point(r.poly.bounds[0] + 1700, r.poly.bounds[1] + 1500))
        sh.text(*T((c.x, c.y + 150)), nm, s(2.8 if r.kind not in ("pooja", "store") else 1.9) * (1 if k == 1 else 0.75), align="BC", bold=True)
        if area and r.kind not in ("pooja", "stair") and not (r.kind == "circ" and b.carpet(r) < 2.5):
            w, d = b.clear_dims(r); a = b.carpet(r)
            sub = f"{w:.2f} x {d:.2f} m · {a:.1f} m²" if r.kind not in ("open", "porch", "store") else f"{w:.2f} x {d:.2f} m"
            if w < 1.9 and "·" in sub: sub = sub.replace(" · ", "\n")
            sh.text(*T((c.x, c.y - 150)), sub, s(2.0) * (1 if k == 1 else 0.75), align="TC", color="#5E5850")


def draw_columns(sh, b, T, k=1.0):
    for (x, y, cw, ch) in b.columns():
        sh.rect(*T((x - cw / 2, y - ch / 2)), *T((x + cw / 2, y + ch / 2)), "S-COLS", fill="#B5523B")


def draw_plot_base(sh, b, T, k=1.0, road=True):
    P = b.plot; s = sh.ph
    sh.rect(*T((0, 0)), *T((P.W, P.D)), "L-SITE")
    sh.rect(*T((0, 0)), *T((P.W, P.D)), "L-CWAL")
    sh.rect(*T((115, 115)), *T((P.W - 115, P.D - 115)), "L-CWAL")
    f, r, l, rt = P.sb
    sh.rect(*T((l, f)), *T((P.W - rt, P.D - r)), "L-SETB")
    if road:
        sh.rect(*T((-1500, -5000)), *T((P.W + 1500, -600)), "L-ROAD")
        side = {"E": "EAST", "N": "NORTH", "W": "WEST", "S": "SOUTH"}[P.facing]
        sh.text(*T((P.W / 2, -2800)), f"ROAD ({side}) · width as per site", s(3.2), "L-ROAD", align="MC", color="#8C857A")


def draw_extras(sh, b, T, k=1.0, labels=True):
    s = sh.ph; ex = b.extras; f = 1 if k == 1 else 0.8
    for ck in ("car", "car2"):
        if ck not in ex: continue
        x0, y0, x1, y1 = ex[ck]; sh.rect(*T((x0, y0)), *T((x1, y1)), "A-PARK")
        sh.rect(*T((x0 + 150, y0 + 900)), *T((x1 - 150, y0 + 1900)), "A-PARK")
        if labels: sh.text(*T(((x0 + x1) / 2, y0 + 450)), ex.get("car_label", "CAR ≤4.4 m"), s(1.9) * f, "A-PARK", align="MC")
    if "ramp" in ex:
        x0, y0, x1, y1 = ex["ramp"]["box"]; sh.rect(*T((x0, y0)), *T((x1, y1)), "A-RAMP")
        n = 8
        for i in range(1, n): sh.line(T((x0, y0 + (y1 - y0) * i / n)), T((x1, y0 + (y1 - y0) * i / n)), "A-RAMP")
        mx = (x0 + x1) / 2
        sh.line(T((mx, y0 + 150)), T((mx, y1 - 150)), "A-RAMP")
        sh.poly([T((mx - 150, y1 - 450)), T((mx, y1 - 150)), T((mx + 150, y1 - 450))], "A-RAMP", closed=False)
        if labels: sh.text(*T((x1 + 150, (y0 + y1) / 2)), f"RAMP {ex['ramp']['slope']}\nUP +{ex['ramp']['rise']}", s(2.0) * f, "A-RAMP", align="ML")
    for key, L, lab in (("sump", "P-SUMP", "UG SUMP"), ("septic", "P-SEPT", "SEPTIC")):
        if key in ex:
            x0, y0, x1, y1 = ex[key]; lab += f"\n({b.plot.zone((x0 + x1) / 2, (y0 + y1) / 2)})"; sh.rect(*T((x0, y0)), *T((x1, y1)), L)
            sh.line(T((x0, y0)), T((x1, y1)), L); sh.line(T((x0, y1)), T((x1, y0)), L)
            if labels:
                if x1 + 1300 > b.plot.W: sh.text(*T(((x0 + x1) / 2, y1 + 120)), lab.replace("\n", " "), s(1.7) * f, L, align="BC")
                else: sh.text(*T((x1 + 200, (y0 + y1) / 2)), lab, s(1.9) * f, L, align="ML")
    if "gate" in ex:
        g0, g1 = ex["gate"]; sh.line(T((g0, 0)), T((g1, 0)), "A-DOOR"); sh.arc(T((g0, 0)), (g1 - g0) * k, 0, 90, "A-DOOR")
        if labels: sh.text(*T(((g0 + g1) / 2, -350)), "GATE", s(1.9) * f, align="TC")
    if "vgate" in ex:
        g0, g1 = ex["vgate"]; sh.line(T((g0, -100)), T((g1, -100)), "A-DOOR"); sh.line(T((g0, 100)), T((g1, 100)), "A-DOOR")
        if labels: sh.text(*T(((g0 + g1) / 2, -350)), "SLIDING GATE", s(1.9) * f, align="TC")
    for bk in ex.get("bikes", []):
        x0, y0, x1, y1 = bk; sh.rect(*T((x0, y0)), *T((x1, y1)), "A-PARK")
        sh.circle(T((x0 + 330, (y0 + y1) / 2)), 300 * k, "A-PARK"); sh.circle(T((x1 - 330, (y0 + y1) / 2)), 300 * k, "A-PARK")
        if labels: sh.text(*T(((x0 + x1) / 2, (y0 + y1) / 2)), "BIKE", s(1.7) * f, "A-PARK", align="MC")
    if "stair" in ex and ex["stair"].get("future"):
        x0, y0, x1, y1 = ex["stair"]["box"]; sh.rect(*T((x0, y0)), *T((x1, y1)), "A-OVHD")
        n = 17
        for i in range(1, n): sh.line(T((x0 + (x1 - x0) * i / n, y0)), T((x0 + (x1 - x0) * i / n, y1)), "A-OVHD")
        if labels: sh.text(*T(((x0 + x1) / 2, y1 + 120)), "FUTURE EXTERNAL STAIR (18R x 175, 900 w)", s(1.9) * f, "A-OVHD", align="BC")


def draw_stair(sh, b, T, level=0, k=1.0):
    """Dog-leg / straight stair in plan: treads, walking line with arrow, UP/DN note. Level 0 = going up."""
    st = b.extras.get("stair")
    if not st or st.get("future") or "treads" not in st: return
    s = sh.ph; tr = st["treads"]
    for t in tr: sh.rect(*T(t[:2]), *T(t[2:]), "A-STAIR")
    if st["kind"] == "dogleg":
        f1 = st["risers"] // 2 - 1
        a = tr[0]; L = tr[f1]; b2 = tr[-1]
        xa = (a[0] + a[2]) / 2; xb = (b2[0] + b2[2]) / 2; yl = (L[1] + L[3]) / 2
        pts = [(xa, a[1] + 120), (xa, yl), (xb, yl), (xb, b2[1] + 60)]
        sh.poly([T(p) for p in pts], "A-STAIR", closed=False)
        tip = pts[-1]; sh.poly([T((tip[0] - 120, tip[1] + 220)), T(tip), T((tip[0] + 120, tip[1] + 220))], "A-STAIR", closed=False)
        sh.circle(T(pts[0]), 60 * k, "A-STAIR")
        lab = f"UP {st['risers']}R x {st['riser']:.0f}" if level == 0 else "DN"
        sh.text(*T((xa, a[1] - 60)), lab, s(1.8), "A-STAIR", align="TC", bold=True)
        if level == 0:   # cut line at 1200 on flight 2 (drawn as a break line)
            yc = b2[1] + 1300
            sh.line(T((b2[0] - 50, yc)), T((b2[2] + 50, yc + 250)), "A-STAIR")
        else:
            sh.text(*T(((L[0] + L[2]) / 2, L[1] + 80)), "MID LANDING +1575", s(1.6), "A-STAIR", align="BC", color="#5E5850")
            sh.text(*T((xb, b2[1] - 60)), "SAFETY GATE", s(1.6), "A-STAIR", align="TC", color="#C8553D")


def plan_dims(sh, b, T, k=1.0):
    """Outer dimension chains: bottom (x) and left (y), from wall centrelines."""
    xs, ys = set(), set()
    for s_, t in b.wall_segments():
        (x0, y0), (x1, y1) = s_.coords[0], s_.coords[-1]
        if abs(x0 - x1) < 1: xs.add(round(x0))
        if abs(y0 - y1) < 1: ys.add(round(y0))
    xs, ys = sorted(xs), sorted(ys)
    # merge very close lines (< 300)
    def merge(v):
        out = []
        for a in v:
            if not out or a - out[-1] > 300: out.append(a)
        return out
    xs, ys = merge(xs), merge(ys)
    fx0, fy0, fx1, fy1 = b.footprint().bounds
    # x chain goes above the plot (rear side) so it never sits on the parking / sump in the front setback
    yb = b.plot.D + 700
    for a, c in zip(xs, xs[1:]): sh.dim(T((a, yb)), T((c, yb)), 0)
    sh.dim(T((fx0 - EXT / 2, yb + 700)), T((fx1 + EXT / 2, yb + 700)), 0, txt=f"{fx1 - fx0 + EXT:.0f} (outer)")
    xl = fx1 + 1500
    for a, c in zip(ys, ys[1:]): sh.dim(T((xl, a)), T((xl, c)), 0)
    sh.dim(T((xl + 700, fy0 - EXT / 2)), T((xl + 700, fy1 + EXT / 2)), 0, txt=f"{fy1 - fy0 + EXT:.0f} (outer)")


def vastu_overlay(sh, b, T, k=1.0):
    P = b.plot; s = sh.ph
    for (x0, y0, x1, y1), z in P.zone_cells():
        sh.rect(*T((x0, y0)), *T((x1, y1)), "A-VAST")
        sh.text(*T((x0 + 250, y1 - 250)), z if z != "C" else "BRAHMASTHAN", s(2.6) * (1 if k == 1 else 0.8), "A-VAST-TEXT", align="TL", bold=True)
    pw = P.W / 8
    for i in range(8):
        x1 = P.W - i * pw; x0 = x1 - pw
        k_, nm, good = P.pada_name((x0 + x1) / 2)
        sh.rect(*T((x0, -500)), *T((x1, -100)), "A-VAST", fill="#E8B4A6" if good else None)
        sh.text(*T(((x0 + x1) / 2, -300)), f"{P.facing}{k_}", s(1.7) * (1 if k == 1 else 0.8), "A-VAST-TEXT", align="MC")


# ============================================================= sections + elevations
def section_x(sh, b, c, T, k=1.0, stair_cut=True, footnote=True):
    """Section cut along local y at x = c (looking towards +x), all levels. Horizontal = y, vertical = z (GL 0)."""
    s = sh.ph; Pl = b.plinth; lv = b.stack(); n = len(lv); top = Pl + n * b.ftf
    fy0, fy1 = b.footprint().bounds[1], b.footprint().bounds[3]
    sh.line(T((-1000, 0)), T((b.plot.D + 300, 0)), "A-SECT")
    sh.text(*T((-900, 120)), "GL ±0", s(2.0), align="BL")
    encl = b.footprint()
    cutln = LineString([(c, -1), (c, b.plot.D + 1)]).intersection(encl)
    y_lo, y_hi = (cutln.bounds[1] + EXT / 2, cutln.bounds[3] - EXT / 2) if not cutln.is_empty else (fy0, fy1)
    sh.rect(*T((y_lo - EXT / 2, 0)), *T((y_hi + EXT / 2, Pl)), "A-SECT-PATT", fill="#D3CBBE")
    sh.rect(*T((y_lo - EXT / 2, 0)), *T((y_hi + EXT / 2, Pl)), "A-SECT")
    st = b.extras.get("stair") if stair_cut else None
    if st and (st.get("future") or "treads" not in st): st = None
    col = None
    if st:
        tr = st["treads"]; f1 = st["risers"] // 2
        c1 = (tr[0][0], tr[0][2]); c2 = (tr[-1][0], tr[-1][2])
        col = 1 if c1[0] <= c <= c1[1] else (2 if c2[0] <= c <= c2[1] else None)
        Y0 = tr[0][1]; Ly0, Ly1 = tr[f1 - 1][1], tr[f1 - 1][3]
    gf_walls = []
    for i, bl in lv:
        zb = Pl + i * b.ftf; zt = zb + b.ftf
        walls = [(s_, t) for s_, t in bl.wall_segments() if abs(s_.coords[0][1] - s_.coords[-1][1]) < 1
                 and min(s_.coords[0][0], s_.coords[-1][0]) - 1 <= c <= max(s_.coords[0][0], s_.coords[-1][0]) + 1]
        if i == 0: gf_walls = walls
        # slab over this level (roof on the top level), with the stairwell void cut on intermediate floors
        ov = 300 if i == n - 1 else 0
        spans = [(y_lo - EXT / 2 - ov, y_hi + EXT / 2 + ov)]
        if col and i < n - 1:
            v0 = Y0 + 1000 if col == 1 else Y0
            spans = [(a, min(e, v0)) for a, e in spans] + [(max(a, Ly1), e) for a, e in spans]
            spans = [(a, e) for a, e in spans if e - a > 10]
        for a, e in spans: sh.rect(*T((a, zt - b.slab)), *T((e, zt)), "A-SECT", fill=WALLFILL)
        for s_, t in walls:
            y = s_.coords[0][1]
            cut_ops = [o for o in bl.openings if abs(o.a[1] - y) < 2 and abs(o.b[1] - y) < 2 and min(o.a[0], o.b[0]) <= c <= max(o.a[0], o.b[0])]
            z_spans = [(zb, zt - b.slab)]
            for o in cut_ops:
                nz = []
                for z0, z1 in z_spans:
                    a, bb = zb + o.sill, zb + o.head
                    if bb <= z0 or a >= z1: nz.append((z0, z1)); continue
                    if a > z0: nz.append((z0, a))
                    if bb < z1: nz.append((bb, z1))
                z_spans = nz
                if o.kind in ("window", "vent"): sh.line(T((y, zb + o.sill)), T((y, zb + o.head)), "A-GLAZ")
            for z0, z1 in z_spans:
                sh.rect(*T((y - t / 2, z0)), *T((y + t / 2, z1)), "A-SECT", fill=WALLFILL)
        for r in bl.rooms:
            if r.kind == "stair" and col: continue
            seg = LineString([(c, -1), (c, b.plot.D + 1)]).intersection(r.poly)
            if seg.is_empty or seg.length < 900: continue
            m = seg.interpolate(0.5, normalized=True)
            sh.text(*T((m.y, zb + 1100)), r.name, s(2.2), align="MC")
        # stair profile (cut flight solid, the flight beyond dashed)
        if col and i < n - 1:
            r = st["riser"]; tw = st["tread"]; zl = zb + f1 * r
            p1 = [(Y0, zb)]
            for j in range(f1):
                y = Y0 + j * tw; p1 += [(y, zb + (j + 1) * r), (min(y + tw, Ly0) if j < f1 - 1 else Ly0, zb + (j + 1) * r)]
            p2 = [(Ly0, zl)]
            for j in range(1, st["risers"] - f1 + 1):
                y = Ly0 - (j - 1) * tw; p2 += [(y, zl + j * r), (y - tw, zl + j * r)]
            p2[-1] = (Y0 - 100, zb + b.ftf)
            for pts, mine in ((p1, col == 1), (p2, col == 2)):
                sh.poly([T(p) for p in pts], "A-STAIR" if mine else "A-OVHD", closed=False)
            sh.rect(*T((Ly0, zl - 150)), *T((Ly1, zl)), "A-SECT", fill=WALLFILL)
            sh.line(T((Y0 + 150, zb)), T((Ly0, zl - 150)), "A-STAIR" if col == 1 else "A-OVHD")
            sh.text(*T(((Y0 + Ly0) / 2 + 600, zb + 2500)), f"STAIR {st['risers']}R x {st['riser']:.0f}, T {st['tread']}", s(1.9), "A-STAIR", align="TC")
    for yy in (y_lo, y_hi):
        sh.rect(*T((yy - EXT / 2, top)), *T((yy + EXT / 2, top + b.parapet)), "A-SECT", fill=WALLFILL)
    if "mumty" in b.extras and st:
        x0, my0, x1, my1 = b.extras["mumty"]
        if x0 <= c <= x1:
            sh.rect(*T((my0 - EXT / 2, top)), *T((my0 + EXT / 2, top + 2400)), "A-SECT", fill=WALLFILL)
            sh.rect(*T((my1 - EXT / 2, top)), *T((my1 + EXT / 2, top + 2400)), "A-SECT", fill=WALLFILL)
            sh.rect(*T((my0 - EXT / 2 - 300, top + 2400)), *T((my1 + EXT / 2 + 300, top + 2550)), "A-SECT", fill=WALLFILL)
            sh.text(*T(((my0 + my1) / 2, top + 1200)), "STAIR HEAD ROOM", s(2.0), align="MC")
            if "oht" in b.extras:
                sh.rect(*T((my0 + 700, top + 2550)), *T((my1 - 300, top + 3750)), "P-OHT", fill="#DCE8F7")
                sh.text(*T(((my0 + my1) / 2 + 200, top + 3150)), "OHT", s(1.9), "P-OHT", align="MC")
    for s_, t in gf_walls:
        y = s_.coords[0][1]
        sh.rect(*T((y - 600, -1500)), *T((y + 600, -1200)), "S-FOOT")
        sh.line(T((y - 115, -1200)), T((y - 115, 0)), "S-FOOT"); sh.line(T((y + 115, -1200)), T((y + 115, 0)), "S-FOOT")
    marks = [(Pl, f"FFL +{Pl}")] + [(Pl + i * b.ftf, f"FF{i} +{Pl + i * b.ftf}" if n > 2 else f"FF +{Pl + i * b.ftf}") for i in range(1, n)]
    marks += [(top, f"ROOF +{top}"), (top + b.parapet, f"PARAPET +{top + b.parapet}")]
    for z, lab in marks:
        sh.line(T((y_hi + 900, z)), T((y_hi + 2200, z)), "A-ANNO-DIMS")
        sh.text(*T((y_hi + 2300, z)), lab, s(2.0), align="ML")
    if footnote: sh.text(*T((y_lo, -1900)), "Footings shown dashed are INDICATIVE only - design & stamp by our licensed structural engineer.", s(1.9), "S-FOOT", align="TL")


def elevation(sh, b, T, face="front", style="modern-glass", k=1.0):
    """Front (road side, horizontal = x) or side (right side, horizontal = y) elevation in a style kit."""
    s = sh.ph; Pl = b.plinth; nl = b.n_levels(); top = Pl + nl * b.ftf; par = top + b.parapet; gtop = Pl + b.ftf
    fp = b.footprint().buffer(EXT / 2, join_style=2); x0, y0, x1, y1 = fp.bounds
    if face == "front": h0, h1 = x0, x1
    else: h0, h1 = y0, y1
    sh.line(T((h0 - 2500, 0)), T((h1 + 2500, 0)), "A-ELEV")
    sh.rect(*T((h0, 0)), *T((h1, Pl)), "A-ELEV", fill="#D3CBBE")
    # wall field
    sh.rect(*T((h0, Pl)), *T((h1, par)), "A-ELEV", fill="#FBF9F5")
    # windows on this face
    wins = []
    for lvl, bl in b.stack():
        zo = lvl * b.ftf
        for o in bl.openings:
            if face == "front" and abs(o.a[1] - o.b[1]) < 2 and abs(o.a[1] - (y0 + EXT / 2)) < 50: wins.append((min(o.a[0], o.b[0]), max(o.a[0], o.b[0]), o, zo))
            if face == "side" and abs(o.a[0] - o.b[0]) < 2 and abs(o.a[0] - (x1 - EXT / 2)) < 50: wins.append((min(o.a[1], o.b[1]), max(o.a[1], o.b[1]), o, zo))
    # floor bands between storeys
    for lvl in range(1, nl):
        zf = Pl + lvl * b.ftf
        sh.rect(*T((h0 - 60, zf - b.slab)), *T((h1 + 60, zf)), "A-ELEV", fill="#E6E0D6")
    # glass-box: a white frame around any glass bay that runs through 2+ storeys
    if style == "glass-box" and nl > 1:
        gl = sorted([(a, c) for a, c, o, zo in wins if o.kind == "window"])
        bays = []
        for a, c in gl:
            ov = (min(c, bays[-1][1]) - max(a, bays[-1][0])) if bays else 0
            if bays and ov > 0.7 * max(c - a, bays[-1][1] - bays[-1][0]): bays[-1] = [min(a, bays[-1][0]), max(c, bays[-1][1]), bays[-1][2] + 1]
            else: bays.append([a, c, 1])
        for a, c, cnt in bays:
            if cnt < 2: continue
            sh.rect(*T((a - 350, Pl)), *T((c + 350, top + 100)), "A-ELEV", fill="#FBF9F5")
            sh.rect(*T((a - 60, Pl + 150)), *T((c + 60, top - b.slab - 100)), "A-ELEV-GLAS", fill="#BFD6DA")
            sh.rect(*T((a - 60, Pl + 150)), *T((c + 60, top - b.slab - 100)), "A-ELEV")
            m = max(2, round((c - a) / 600))
            for i_ in range(1, m): sh.line(T((a - 60 + (c - a + 120) * i_ / m, Pl + 150)), T((a - 60 + (c - a + 120) * i_ / m, top - b.slab - 100)), "A-ELEV")
            for lvl in range(1, nl):
                zf = Pl + lvl * b.ftf
                sh.rect(*T((a - 60, zf - b.slab - 100)), *T((c + 60, zf + 100)), "A-ELEV-CLAD", fill="#2B2824")
        wins = [w for w in wins if not any(w[0] >= a - 1 and w[1] <= c + 1 and cnt >= 2 for a, c, cnt in bays)]
    porch = next((r for r in b.rooms if r.kind == "porch"), None)
    ent = next((r for r in b.rooms if r.key == "ENT"), None)
    if face == "front":
        if porch is not None:
            px0, _, px1, _ = porch.poly.bounds
            sh.rect(*T((px0 - EXT / 2, Pl)), *T((px1, gtop - b.slab)), "A-ELEV", fill="#E6E0D6")
            for cx in (px0, px1 - 230): sh.rect(*T((cx - 115 if cx == px0 else cx, 0)), *T((cx + 115 if cx == px0 else cx + 230, gtop - b.slab)), "A-ELEV", fill="#FBF9F5")
            sh.text(*T(((px0 + px1) / 2, Pl + 600)), "CAR PORCH", s(2.0), align="MC", color="#8C857A")
        if ent is not None:
            ex0, _, ex1, _ = ent.poly.bounds
            sh.rect(*T((ex0, Pl)), *T((ex1, Pl + 2400)), "A-ELEV", fill="#B9B0A3")
            sh.rect(*T((ex0 + 250, Pl)), *T((ex1 - 250, Pl + 2100)), "A-ELEV", fill="#8F6E52")
            sh.text(*T(((ex0 + ex1) / 2, Pl + 2600)), "ENTRY", s(2.0), align="MC", color="#5E5850")
    for a, c, o, zo in wins:
        if o.kind == "door" and ent is None and face == "front":
            sh.rect(*T((a, Pl + zo)), *T((c, Pl + zo + o.head)), "A-ELEV", fill="#8F6E52")
            sh.rect(*T((a - 150, Pl + zo + o.head)), *T((c + 150, Pl + zo + o.head + 150)), "A-ELEV", fill="#2B2824")
            continue
        if o.kind not in ("window", "vent"): continue
        z0, z1 = Pl + zo + o.sill, Pl + zo + o.head
        if style == "glass-box" and o.kind == "window": z0, z1 = Pl + zo + 150, Pl + zo + b.ftf - b.slab - 100
        sh.rect(*T((a, z0)), *T((c, z1)), "A-ELEV-GLAS", fill="#BFD6DA")
        sh.rect(*T((a, z0)), *T((c, z1)), "A-ELEV")
        n = max(1, round((c - a) / 700))
        for i in range(1, n): sh.line(T((a + (c - a) * i / n, z0)), T((a + (c - a) * i / n, z1)), "A-ELEV")
        if style == "modern-glass":
            for j in range(3): sh.rect(*T((a - 150, z1 + 120 + j * 160)), *T((c + 150, z1 + 170 + j * 160)), "A-ELEV-FINS", fill="#2B2824")
        elif style == "contemporary":
            m = max(3, round((c - a) / 250))
            for i in range(m + 1): sh.rect(*T((a + (c - a) * i / m - 30, z0 - 100)), *T((a + (c - a) * i / m + 30, z1 + 100)), "A-ELEV-FINS", fill="#2B2824")
        elif style == "classical":
            sh.rect(*T((a - 300, z1 + 50)), *T((c + 300, z1 + 150)), "A-ELEV", fill="#E6E0D6")
            sh.rect(*T((a - 80, z0 - 120)), *T((c + 80, z0)), "A-ELEV", fill="#E6E0D6")
    # style signatures
    if style == "modern-glass":
        # slim fascia + wood cladding strip next to the entry / at the end bay
        sh.rect(*T((h0 - 150, top - b.slab - 50)), *T((h1 + 150, top + 100)), "A-ELEV", fill="#FBF9F5")
        cx = (ent.poly.bounds[2] if (ent is not None and face == "front") else h1 - 900)
        cx = min(cx, h1 - 700)
        sh.rect(*T((cx, Pl)), *T((cx + 600, par)), "A-ELEV-CLAD", fill="#C9A27E")
        for i in range(1, 6): sh.line(T((cx + i * 100, Pl)), T((cx + i * 100, par)), "A-ELEV-CLAD")
        sh.text(*T(((h0 + h1) / 2, par + 450)), "STYLE: MODERN GLASS · plaster + aluminium glazing + wood/HPL strip + horizontal fins", s(2.1), align="BC")
    elif style == "glass-box":
        sh.rect(*T((h0 - 300, top - b.slab - 200)), *T((h1 + 300, par)), "A-ELEV", fill="#FBF9F5")
        sh.rect(*T((h0 - 300, top - b.slab - 200)), *T((h1 + 300, top - b.slab)), "A-ELEV-CLAD", fill="#C9A27E")
        sh.text(*T(((h0 + h1) / 2, par + 450)), "STYLE: LUXURY GLASS BOX · frameless glass + white box + wood soffit", s(2.1), align="BC")
    elif style == "contemporary":
        sh.rect(*T((h0, Pl)), *T((h0 + 1200, par)), "A-ELEV-CLAD", fill="#B5674A")
        for z in range(Pl + 75, par, 150): sh.line(T((h0, z)), T((h0 + 1200, z)), "A-ELEV")
        sh.text(*T(((h0 + h1) / 2, par + 450)), "STYLE: CONTEMPORARY · exposed brick + vertical fins + jaali", s(2.1), align="BC")
    elif style == "classical":
        for j in range(3): sh.rect(*T((h0 - 150 - j * 60, par - 150 - j * 120)), *T((h1 + 150 + j * 60, par - 50 - j * 120)), "A-ELEV", fill="#E6E0D6")
        sh.text(*T(((h0 + h1) / 2, par + 450)), "STYLE: CLASSICAL · moulded cornice + chajjas + pillared porch", s(2.1), align="BC")
    if face == "front" and "ramp" in b.extras:
        r0, _, r1, _ = b.extras["ramp"]["box"]
        sh.line(T((r0, Pl + 900)), T((r1, Pl + 900)), "A-ELEV"); sh.line(T((r0, Pl + 700)), T((r1, Pl + 700)), "A-ELEV")
    if face == "front" and "gate" in b.extras:
        g0, g1 = b.extras["gate"]
        sh.rect(*T((h0 - 1500, 0)), *T((g0, 1200)), "L-CWAL", fill="#E6E0D6"); sh.rect(*T((g1, 0)), *T((h1 + 1500, 1200)), "L-CWAL", fill="#E6E0D6")
        sh.text(*T(((g0 + g1) / 2, 1350)), "GATE", s(1.8), align="BC", color="#8C857A")
    marks = [(0, "GL ±0"), (Pl, f"FFL +{Pl}")] + [(Pl + i * b.ftf, f"FF +{Pl + i * b.ftf}") for i in range(1, nl)] + [(top, f"ROOF +{top}"), (par, f"TOP +{par}")]
    for z, lab in marks:
        sh.line(T((h1 + 400, z)), T((h1 + 1600, z)), "A-ANNO-DIMS"); sh.text(*T((h1 + 1700, z)), lab, s(2.0), align="ML")


# ============================================================= the 8 sheets
def build_sheets(b, meta):
    P = b.plot; code = b.title
    sub = f"{P.w_ft:g}x{P.d_ft:g} ft · {P.facing}-facing · {meta['program']}"
    sheets = []
    OX, OY = 3500, 6800
    T = lambda p: (OX + p[0], OY + p[1])
    # big plots (D > 13 m or W > 11 m) go to A1 at 1:50 (ARCHITECT.md); notes column moves right of the plan
    A1 = P.D > 13000 or P.W > 11000
    PAPER_ = (841, 594) if A1 else (594, 420)
    NX = max(17500, OX + P.W + 6200) if A1 else 17500
    NY = 594 * 50 - 2200 if A1 else 18800
    north = FACING[P.facing]["north_deg"]

    def base(code2, title):
        sh = Sheet(f"{code}/{code2}", title, paper=PAPER_); sheets.append(sh); return sh

    # PP-01 site plan + Vastu overlay
    sh = base("PP-01", "SITE PLAN + SETBACKS + VASTU OVERLAY")
    draw_plot_base(sh, b, T)
    fp = b.footprint().buffer(EXT / 2, join_style=2)
    for p in polys(fp): sh.poly([T(c) for c in p.exterior.coords[:-1]], "A-ROOF", fill="#E6E0D6")
    draw_rooms_text(sh, b, T, area=False)
    draw_extras(sh, b, T)
    vastu_overlay(sh, b, T)
    f, r_, l, rt = P.sb
    sh.dim(T((0, P.D + 900)), T((P.W, P.D + 900)), 0, txt=f"{P.W} ({P.w_ft:g}'-0\")")
    sh.dim(T((-900, 0)), T((-900, P.D)), 0, txt=f"{P.D} ({P.d_ft:g}'-0\")")
    sh.dim(T((P.W + 900, 0)), T((P.W + 900, f)), 0, txt=f"{f} F")
    sh.dim(T((P.W + 900, P.D - r_)), T((P.W + 900, P.D)), 0, txt=f"{r_} R")
    sh.dim(T((0, P.D + 300)), T((l, P.D + 300)), 0, txt=f"{l}"); sh.dim(T((P.W - rt, P.D + 300)), T((P.W, P.D + 300)), 0, txt=f"{rt}")
    sh.north(OX + P.W + 2700, OY + P.D + 600, north)
    sh.scalebar(OX, OY - 6200)
    st = meta["area"]
    y = notes(sh, NX, NY, "SITE DATA", [
        f"Plot {P.w_ft:g} x {P.d_ft:g} ft = {st['plot_sqft']} sq ft, road on the {P.facing}.",
        f"Setbacks assumed F/R/L/R = {'/'.join(f'{v:g}' for v in P.setbacks_ft)} ft (generic - check local bye-laws).",
        f"Covered {st['covered_sqft']} sq ft = {st['coverage_pct']}% ground coverage.",
        "Hatched padas = recommended entry padas (32-pada system, 8 per side counted from the front-right corner).",
        "Terracotta 3x3 grid = Vastu zones; centre = Brahmasthan.",
    ] + meta.get("site_notes", []), width_chars=62)
    sheets_vastu_card(sh, b, NX, y - 800)
    sh.frame(sub)

    # PP-02 GF working plan
    sh = base("PP-02", "GROUND FLOOR WORKING PLAN")
    draw_plot_base(sh, b, T, road=True)
    draw_walls(sh, b, T); draw_openings(sh, b, T); draw_columns(sh, b, T); draw_rooms_text(sh, b, T); draw_extras(sh, b, T, labels=True)
    draw_stair(sh, b, T, 0)
    plan_dims(sh, b, T)
    for (a, c, lab) in meta.get("sections", []):
        sh.line(T(a), T(c), "A-SECT"); sh.text(*T(a), lab, sh.ph(3.2), align="MC", bold=True); sh.text(*T(c), lab, sh.ph(3.2), align="MC", bold=True)
    sh.north(OX + P.W + 2700, OY + P.D + 600, north); sh.scalebar(OX, OY - 6200)
    notes(sh, NX, NY, "PLAN NOTES", meta["plan_notes"], width_chars=62)
    sh.frame(sub)

    # PP-03 first floor / future provision
    sh = base("PP-03", "FIRST FLOOR WORKING PLAN" if b.upper is not None else "FUTURE FIRST FLOOR PROVISION (G+1 READY)")
    draw_plot_base(sh, b, T)
    fp_ = b.footprint().buffer(EXT / 2, join_style=2)
    if b.upper is not None:
        u = b.upper
        for p in polys(fp_): sh.poly([T(c) for c in p.exterior.coords[:-1]], "A-OVHD")
        draw_walls(sh, u, T); draw_openings(sh, u, T); draw_columns(sh, b, T); draw_rooms_text(sh, u, T)
        draw_stair(sh, u, T, 1)
        plan_dims(sh, u, T)
        for (a, c, lab) in meta.get("sections", []):
            sh.line(T(a), T(c), "A-SECT"); sh.text(*T(a), lab, sh.ph(3.2), align="MC", bold=True); sh.text(*T(c), lab, sh.ph(3.2), align="MC", bold=True)
        sh.north(OX + P.W + 2700, OY + P.D + 600, north); sh.scalebar(OX, OY - 6200)
        notes(sh, NX, NY, "FIRST FLOOR NOTES  (FFL +%d)" % (b.plinth + b.ftf), meta["ff_notes"], width_chars=62)
        sh.frame(sub)
    else:
        for p in polys(fp_): sh.poly([T(c) for c in p.exterior.coords[:-1]], "A-OVHD")
        draw_columns(sh, b, T); draw_extras(sh, b, T)
        cols = b.columns()
        for x in sorted(set(round(c[0]) for c in cols)): sh.line(T((x, -300)), T((x, P.D + 300)), "A-GRID")
        for y_ in sorted(set(round(c[1]) for c in cols)): sh.line(T((-300, y_)), T((P.W + 300, y_)), "A-GRID")
        sh.north(OX + P.W + 2700, OY + P.D + 600, north)
        notes(sh, NX, NY, "FIRST FLOOR PROVISION", meta["ff_notes"], width_chars=62)
        sh.frame(sub)

    # PP-04 terrace
    sh = base("PP-04", "TERRACE PLAN")
    draw_plot_base(sh, b, T)
    for p in polys(fp_):
        sh.poly([T(c) for c in p.exterior.coords[:-1]], "A-ROOF")
        inner = p.buffer(-EXT, join_style=2)
        for q in polys(inner): sh.poly([T(c) for c in q.exterior.coords[:-1]], "A-ROOF")
    ex = b.extras
    if "mumty" in ex:
        x0, y0, x1, y1 = ex["mumty"]
        ob_, ib_ = box(x0, y0, x1, y1).buffer(EXT / 2, join_style=2), box(x0, y0, x1, y1).buffer(-EXT / 2, join_style=2)
        sh.poly([T(c_) for c_ in ob_.exterior.coords[:-1]], "A-WALL", fill=WALLFILL)
        sh.poly([T(c_) for c_ in ib_.exterior.coords[:-1]], "A-WALL", fill="#FFFFFF")
        sh.text(*T(((x0 + x1) / 2, y0 + 500)), "STAIR HEAD ROOM", sh.ph(2.0), align="MC", bold=True)
        sh.line(T((x0 + 300, y0)), T((x0 + 1200, y0)), "A-DOOR")
        sh.text(*T((x0 + 750, y0 - 250)), "DOOR TO TERRACE", sh.ph(1.7), align="TC")
    if "oht" in ex:
        x0, y0, x1, y1 = ex["oht"]; sh.rect(*T((x0, y0)), *T((x1, y1)), "P-OHT", fill="#DCE8F7")
        lab = "OHT 1000 L\n(SW, on head room)" if "mumty" in ex else "OHT 1000 L\n(SW, on columns)"
        sh.text(*T(((x0 + x1) / 2, (y0 + y1) / 2)), lab, sh.ph(1.6 if "mumty" in ex else 2.0), "P-OHT", align="MC")
    if "solar" in ex:
        x0, y0, x1, y1 = ex["solar"]; n = 6
        for i in range(n):
            a = x0 + (x1 - x0) * i / n
            sh.rect(*T((a + 60, y0 + 200)), *T((a + (x1 - x0) / n - 60, y1 - 200)), "A-SOLR")
        sh.text(*T(((x0 + x1) / 2, y0 - 250)), "SOLAR PV / WATER HEATER ZONE (south tilt)", sh.ph(2.0), align="TC")
    fx0, fy0, fx1, fy1 = fp_.bounds
    for (x, y) in ((fx0 + 500, fy0 + 500), (fx1 - 500, fy0 + 500), (fx0 + 500, fy1 - 500), (fx1 - 500, fy1 - 500)):
        sh.circle(T((x, y)), 90, "A-ROOF"); sh.text(*T((x, y + 250)), "RWP", sh.ph(1.8), align="BC")
    rx = (fx0 + ex["mumty"][0]) / 2 if "mumty" in ex else (fx0 + fx1) / 2
    sh.text(*T((rx, (fy0 + fy1) / 2 + 800)), "ROOF SLAB · slope 1:100 to RWPs\nwaterproofing + heat-reflective tiles", sh.ph(2.0), align="MC")
    sh.north(OX + P.W + 2700, OY + P.D + 600, north)
    notes(sh, NX, NY, "TERRACE NOTES", meta["terrace_notes"], width_chars=62)
    sh.frame(sub)

    # PP-05 furniture + area statement
    sh = base("PP-05", "FURNITURE LAYOUT + AREA STATEMENT")
    two = b.upper is not None and (P.W <= 7000 or A1)
    plans = [(b, T, meta["furniture"])]
    if two:
        x1_ = 1500 + P.W + 2500 if A1 else 9300
        T0 = lambda p: (1500 + p[0], OY + p[1]); T1 = lambda p: (x1_ + p[0], OY + p[1])
        plans = [(b, T0, meta["furniture"]), (b.upper, T1, meta.get("furniture_ff", []))]
    for bl, TT, furn in plans:
        draw_plot_base(sh, b, TT, road=False)
        draw_walls(sh, bl, TT); draw_openings(sh, bl, TT, tags=False); draw_rooms_text(sh, bl, TT, area=False)
        draw_stair(sh, bl, TT, 0 if bl is b else 1)
        for (L, item) in furn:
            if item[0] == "rect":
                sh.rect(*TT(item[1][:2]), *TT(item[1][2:]), "A-FURN")
                if len(item) > 2: sh.text(*TT(((item[1][0] + item[1][2]) / 2, (item[1][1] + item[1][3]) / 2)), item[2], sh.ph(1.7), "A-FURN", align="MC")
            elif item[0] == "circle":
                sh.circle(TT(item[1]), item[2], "A-FURN")
                if len(item) > 3: sh.text(*TT(item[1]), item[3], sh.ph(1.6), "A-FURN", align="MC")
        if two: sh.text(*TT((P.W / 2, -900)), "GROUND FLOOR" if bl is b else "FIRST FLOOR", sh.ph(3.2), align="TC", bold=True)
    rows = [("ROOM", "CLEAR SIZE (m)", "CARPET m²", "sq ft")]
    tot = 0
    for lvl, bl in b.stack():
        for r in bl.rooms:
            if r.kind in ("open", "porch"): continue
            w, d = bl.clear_dims(r); a = bl.carpet(r); tot += a
            rows.append(((("FF " if lvl == 1 else f"L{lvl} ") if lvl else "") + r.name, f"{w:.2f} x {d:.2f}", f"{a:.1f}", f"{a * 10.764:.0f}"))
    rows.append(("TOTAL CARPET", "", f"{tot:.1f}", f"{tot * 10.764:.0f}"))
    NX5 = (1500 + 2 * P.W + 2500 + 2000) if (A1 and b.upper is not None) else NX
    y = table(sh, NX5, NY, rows, [48, 34, 22, 18], h=2.4)
    st = meta["area"]
    rows2 = [("AREA STATEMENT", "sq ft"), ("Plot", st["plot_sqft"]), ("Ground coverage (outer face)", f"{st['covered_sqft']} ({st['coverage_pct']}%)")]
    if len(st.get("levels", [])) > 1:
        for l in st["levels"]: rows2.append((("Ground floor" if l["level"] == 0 else "First floor" if l["level"] == 1 else f"Level {l['level']}") + " built-up", l["builtup_sqft"]))
        rows2.append(("FAR (generic, check bye-laws)", st["far"]))
    rows2 += [("Built-up, enclosed (total)", st["builtup_enclosed_sqft"]), ("Carpet (approx.)", st["carpet_sqft"])]
    table(sh, NX5, y - sh.ph(8), rows2, [70, 52], h=2.4)
    if two: sh.north((x1_ if A1 else 9300) + P.W / 2, OY + P.D + 2200, north)
    else: sh.north(OX + P.W + 2700, OY + P.D + 600, north)
    sh.frame(sub)

    # PP-06 sections
    sh = base("PP-06", "SECTIONS A-A AND B-B")
    multi = b.n_levels() > 1
    TA = (lambda p: (2500 + p[0], 5500 + p[1])) if multi else (lambda p: (2500 + p[0], 12500 + p[1]))
    section_x(sh, b, meta["section_x"], TA)
    sh.text(2500, 19000 if multi else 18500, "SECTION A-A (" + meta.get("section_a_label", f"cut at x = {meta['section_x']} through entry, living, lobby, bed 2") + ")", sh.ph(3.2), bold=True)
    # B-B: reuse the x-section engine on a transposed building view
    bt = _transposed(b)
    bx0 = max(17000, 2500 + P.D + 5500)
    TB = (lambda p: (bx0 + p[0], 5500 + p[1])) if multi else (lambda p: (2500 + p[0], 3600 + p[1]))
    section_x(sh, bt, meta["section_y"], TB, stair_cut=False, footnote=not multi)
    sh.text(bx0 if multi else 2500, 17800 if multi else 9300, "SECTION B-B (" + meta.get("section_b_label", f"cut at y = {meta['section_y']} through master bed + bed 2") + ")", sh.ph(3.2) * (0.8 if multi else 1), bold=True)
    sh.frame(sub)

    # PP-07 elevations
    sh = base("PP-07", "FRONT + SIDE ELEVATION")
    if b.n_levels() > 1:
        TF = lambda p: (2500 + p[0], 5500 + p[1])
        elevation(sh, b, TF, "front", meta["style"])
        sh.text(2500, 16500, "FRONT ELEVATION (road side)", sh.ph(3.2), bold=True)
        sx = 2500 + P.W + 6500
        TS = lambda p: (sx + p[0] - b.footprint().bounds[1], 5500 + p[1])
        elevation(sh, b, TS, "side", meta["style"])
        sh.text(sx - 1500, 16500, "SIDE ELEVATION (right side, party wall)", sh.ph(3.2), bold=True)
    else:
        TF = lambda p: (2000 + p[0], 12000 + p[1])
        elevation(sh, b, TF, "front", meta["style"])
        sh.text(2000, 19000, "FRONT ELEVATION (road side)", sh.ph(3.2), bold=True)
        TS = lambda p: (2000 + p[0] - 1500, 3500 + p[1])
        elevation(sh, b, TS, "side", meta["style"])
        sh.text(2000, 10200, "SIDE ELEVATION (right side, seen from the side setback)", sh.ph(3.2), bold=True)
    notes(sh, NX, NY, "ELEVATION NOTES", meta["elev_notes"], width_chars=62)
    sh.frame(sub)

    # PP-08 schedules + notes + Vastu card + checks
    sh = base("PP-08", "SCHEDULES · NOTES · VASTU CARD")
    agg = {}
    for o in [o for _, bl in b.stack() for o in bl.openings]:
        if not o.tag or o.tag == "-": continue
        w = round(math.dist(o.a, o.b))
        k_ = (o.tag, o.kind, w, o.sill, o.head)
        agg[k_] = agg.get(k_, 0) + 1
    rows = [("TAG", "TYPE", "WIDTH", "SILL", "HEAD", "NOS", "REMARKS")]
    rem = meta.get("dw_remarks", {})
    for (tag, kind, w, sill, head), n in sorted(agg.items()):
        rows.append((tag, kind.upper(), w, sill, head, n, rem.get(tag, "")))
    y = table(sh, 1500, NY + 200, rows, [12, 20, 16, 13, 13, 10, 78], h=2.3)
    y = notes(sh, 1500, y - sh.ph(8), "GENERAL NOTES", meta["general_notes"], h=2.3, width_chars=95)
    rows = [("CHECK (health + function)", "RESULT", "DETAIL")]
    for item, ok, det in b.checks(): rows.append((item, "MET" if ok else "NOT MET", det))
    table(sh, 1500, y - sh.ph(4), rows, [46, 18, 98], h=2.1, color_col=1)
    sheets_vastu_card(sh, b, max(17500, NX), NY + 200, big=True)
    sh.frame(sub)
    n = len(sheets)
    for i, s_ in enumerate(sheets, 1):
        for j, it in enumerate(s_.items):
            if it[0] == "text" and isinstance(it[4], str) and it[4].startswith("SHEET /"):
                s_.items[j] = it[:4] + (f"SHEET {i}/{n}",) + it[5:]
    return sheets


def sheets_vastu_card(sh, b, x, y, big=False):
    rows, met, n = b.vastu()
    s = sh.ph
    sh.text(x, y, f"VASTU SCORE CARD · {met}/{n} RULES MET", s(4 if big else 3.4), "A-VAST-TEXT", bold=True)
    tr = [("RULE", "RESULT", "WHERE")] + [(r[0], "MET" if r[1] else "NOT MET", r[2]) for r in rows]
    yy = table(sh, x, y - s(3), tr, [52, 18, 46], h=2.2, color_col=1)
    why = b.extras.get("vastu_why", [])
    yy = notes(sh, x, yy - s(10), "WHY (honest trade-offs)", why + ["Priority when rules clash: (1) structure, bye-laws, fire exit (2) health: light + cross-ventilation (3) climate + function (4) Vastu. Vastu is a client preference, not science."], h=2.1, width_chars=64)
    return yy


def _transposed(b):
    """Swap x<->y so section_x can cut along x (used for section B-B)."""
    import copy
    from core import Building, Room, Opening, Plot
    P = b.plot
    P2 = Plot(P.d_ft, P.w_ft, P.facing, P.setbacks_ft)
    sw = lambda r: (r[1], r[0], r[3], r[2])
    rooms = [Room(r.key, r.name, [sw(rc) for rc in r.rects], r.kind, r.cut, r.vastu) for r in b.rooms]
    ops = [Opening(o.kind, (o.a[1], o.a[0]), (o.b[1], o.b[0]), o.tag, o.sill, o.head) for o in b.openings]
    oe = [((a[1], a[0]), (c[1], c[0])) for a, c in b.open_edges]
    up = _transposed(b.upper) if b.upper is not None else None
    return Building(P2, rooms, ops, oe, b.plinth, b.ftf, b.slab, b.parapet, b.levels, b.title, upper=up)


# ============================================================= cover page (PDF only)
def cover_fn(b, meta, still=None):
    import matplotlib.pyplot as plt
    def cover(pdf):
        fig = plt.figure(figsize=(594 / 25.4, 420 / 25.4)); fig.patch.set_facecolor(PAPER)
        ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 594); ax.set_ylim(0, 420); ax.axis("off")
        F = "Inter"
        ax.text(30, 385, "THE ARCH STUDIO", fontsize=30, family=F, fontweight="semibold", color=INK)
        ax.text(30, 370, "PLOT TO PLAN · CONCEPT HOUSE PLAN", fontsize=14, family=F, color="#8C857A")
        ax.text(30, 330, b.title, fontsize=54, family=F, fontweight="semibold", color=INK)
        ax.text(30, 312, meta["headline"], fontsize=17, family=F, color=TERRA)
        y = 285
        for ln in meta["cover_lines"]:
            ax.text(30, y, ln, fontsize=13, family=F, color=INK); y -= 13
        rows, met, n = b.vastu(); st = meta["area"]
        ax.text(30, 120, f"{st['plot_sqft']} sq ft plot · {st['builtup_enclosed_sqft']} sq ft built-up · {st['coverage_pct']}% coverage", fontsize=13, family=F, color=INK)
        ax.text(30, 104, f"Vastu score {met}/{n} (honest - see PP-08) · NBC room sizes + daylight checked", fontsize=13, family=F, color=INK)
        ax.text(30, 80, "Sheets: PP-01 site + Vastu · PP-02 GF working plan · " + ("PP-03 FF working plan" if b.upper is not None else "PP-03 future floor") + " · PP-04 terrace\nPP-05 furniture + areas · PP-06 sections · PP-07 elevations · PP-08 schedules + Vastu card", fontsize=11, family=F, color="#5E5850", linespacing=1.5)
        ax.text(30, 40, "CONCEPT – NOT FOR CONSTRUCTION OR SANCTION. Structure, sanction drawings and site-specific bye-laws need our licensed partners.", fontsize=10.5, family=F, color=TERRA)
        ax.text(30, 26, "Custom naksha for your plot, details + price: DM @the.arch_studio_ on Instagram", fontsize=11, family=F, color=INK)
        if still and os.path.exists(still):
            img = plt.imread(still); ia = fig.add_axes([0.52, 0.08, 0.45, 0.84]); ia.imshow(img); ia.axis("off")
        else:
            # mini plan
            ia = fig.add_axes([0.55, 0.12, 0.40, 0.76]); ia.set_aspect("equal"); ia.axis("off")
            for p in polys(b.wall_solid()):
                ia.fill(*p.exterior.xy, color=INK)
                for h in p.interiors: ia.fill(*h.xy, color=PAPER)
            for r in b.rooms:
                c = r.poly.representative_point(); ia.text(c.x, c.y, r.name, fontsize=7, ha="center", family=F, color="#5E5850")
            ia.set_facecolor(PAPER)
        ax.text(297, 210, "CONCEPT – NOT FOR CONSTRUCTION OR SANCTION", fontsize=40, family=F, color=TERRA, alpha=0.10, ha="center", va="center", rotation=25)
        pdf.savefig(fig); plt.close(fig)
    return cover


# ============================================================= Blender JSON export
def export_json(b, path, meta):
    def pl(g): return [{"ext": [list(map(round, c)) for c in p.exterior.coords[:-1]], "holes": [[list(map(round, c)) for c in h.coords[:-1]] for h in p.interiors]} for p in polys(g)]
    wall_top = b.ftf - b.slab
    bands, rooms, ops, floor_slabs = [], [], [], []
    for lvl, bl in b.stack():
        zo = lvl * b.ftf
        zs = sorted(set([0, wall_top] + [o.sill for o in bl.openings if 0 < o.sill < wall_top] + [o.head for o in bl.openings if 0 < o.head < wall_top]))
        for z0, z1 in zip(zs, zs[1:]):
            bands.append({"z0": z0 + zo, "z1": z1 + zo, "level": lvl, "polys": pl(bl.wall_solid(z0, z1))})
        rooms += [{"key": r.key, "name": r.name, "kind": r.kind, "level": lvl, "poly": pl(r.poly), "zone": b.plot.zone(r.poly.centroid.x, r.poly.centroid.y)} for r in bl.rooms]
        ops += [{"kind": o.kind, "a": o.a, "b": o.b, "sill": o.sill + zo, "head": o.head + zo, "tag": o.tag, "level": lvl} for o in bl.openings]
        if lvl > 0:
            fl = bl.footprint().buffer(EXT / 2, join_style=2)
            st = b.extras.get("stair")
            if st and not st.get("future") and "treads" in st:
                tr = st["treads"]; f1 = st["risers"] // 2
                void = unary_union([box(tr[0][0], tr[0][1] + 1000, tr[0][2], tr[f1 - 1][3]), box(tr[-1][0], tr[-1][1], tr[-1][2], tr[f1 - 1][3])])
                fl = fl.difference(void)
            floor_slabs.append({"z": zo - b.slab, "t": b.slab, "level": lvl, "polys": pl(fl)})
    n = b.n_levels()
    data = {
        "id": b.title, "plot": {"W": b.plot.W, "D": b.plot.D, "facing": b.plot.facing, "setbacks": b.plot.sb, "north_deg": FACING[b.plot.facing]["north_deg"]},
        "plinth": b.plinth, "ftf": b.ftf, "slab": b.slab, "parapet": b.parapet, "levels": n, "style": meta["style"],
        "roof_z": n * b.ftf - b.slab,       # underside of the roof slab above the plinth top (z 0 = GF FFL)
        "wall_bands": bands,
        "floor_slabs": floor_slabs,
        "slab": pl(b.footprint().buffer(EXT / 2, join_style=2)),
        "enclosed": pl(b.enclosed_poly().buffer(EXT / 2, join_style=2)),
        "rooms": rooms,
        "openings": ops,
        "columns": b.columns(),
        "extras": {k: v for k, v in b.extras.items() if not isinstance(v, str)},
        "furniture": meta["furniture"],
        "furniture_ff": meta.get("furniture_ff", []),
        "vastu": {"rows": b.vastu()[0], "met": b.vastu()[1], "n": b.vastu()[2]},
        "area": meta["area"],
    }
    json.dump(data, open(path, "w"), indent=0, default=lambda o: list(o) if isinstance(o, tuple) else str(o))
    return path


def build(b, meta, outdir, still=None):
    os.makedirs(outdir, exist_ok=True)
    meta["area"] = b.area_statement()
    sheets = build_sheets(b, meta)
    dxf = to_dxf(sheets, f"{outdir}/{b.title}.dxf")
    pdf = to_pdf(sheets, f"{outdir}/{b.title}.pdf", cover=cover_fn(b, meta, still))
    js = export_json(b, f"{outdir}/{b.title}.json", meta)
    return sheets, dxf, pdf, js
