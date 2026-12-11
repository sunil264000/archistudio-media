"""Ek Plot, 4 Chehre (es) renderer: the engine house as a FULL-HEIGHT 3D model (walls to roof, roof slab, parapet)
with 3D elevation style kits (modern-glass / contemporary / classical / glass-box), compound wall, trees, car,
people. bpy 5.x Workbench, baked tones per object (top / left / right), multilayer EXR -> reel_post edge pass.
  python3 studio/engine/reel_es_blender.py <plan.json> <outdir> [styles=modern-glass,contemporary,classical,glass-box]
Writes <outdir>/<style>.exr (+ <style>_n.exr night for the first style) and cam.json."""
import sys, json, math, os
import bpy, bmesh, mathutils
from shapely.geometry import Polygon, box, Point, LineString
from shapely.ops import unary_union
sys.path.insert(0, os.path.dirname(__file__))
from reel_blender import tri_mesh, hx, M, cam_affine

RX, RY, SS = 1080, 1920, float(os.environ.get("REEL_SS", "1.15"))
STYLES = ["modern-glass", "contemporary", "classical", "glass-box"]
# per-style material colours (sRGB hex)
KIT = {
    "modern-glass": dict(wall="#F7F4EF", trim="#D9D3C9", glass="#9DB8C0", frame="#3A3F45", accent="#B98B62", parapet="#F7F4EF"),
    "contemporary": dict(wall="#E9E3D9", trim="#4A4F55", glass="#93ABB2", frame="#2E3236", accent="#B5674D", parapet="#B5674D"),
    "classical":    dict(wall="#EFE2C6", trim="#FFF8EA", glass="#A9BFC3", frame="#6B4F3A", accent="#C9B48F", parapet="#EFE2C6"),
    "glass-box":    dict(wall="#FAFAF8", trim="#FFFFFF", glass="#5E7783", frame="#22262A", accent="#B98B62", parapet="#FAFAF8"),
}
NIGHT = dict(wall="#2A313A", trim="#323A44", glass="#F4B860", frame="#15191E", accent="#5B4A3C", parapet="#2A313A")
SITE = {0: dict(ground="#EAE4D9", road="#DDD6CA", bg="#F1ECE3", plinth="#E0D8CB", tree="#9DAF8A", trunk="#8C6A4F", people="#BDB6AA",
                car="#C8553D", cwall="#E6E0D6", lawn="#DCE0CC"),
        1: dict(ground="#151A21", road="#1A2028", bg="#10151B", plinth="#20262D", tree="#33402F", trunk="#2A221C", people="#3A414B",
                car="#9C4A38", cwall="#20252C", lawn="#1A211C")}


def shade(hexc, n):
    r, g, b, a = hx(hexc)
    if n.z > 0.5: f = 1.0
    elif n.z < -0.5: f = 0.70
    else: f = 0.90 if (n.x - n.y) < 0 else 0.80
    return (r * f, g * f, b * f, 1)


def obj(sc, name, bm, col, glass=False):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    ca = me.color_attributes.new("Col", 'FLOAT_COLOR', 'CORNER')
    for p in me.polygons:
        c = shade(col, p.normal) if not glass else hx(col)
        for li in p.loop_indices: ca.data[li].color = c
    me.color_attributes.active_color = ca
    return ob


def prism(bm, P, z0, z1): tri_mesh(bm, P, z0, z1, bottom=True)


def circ(cx, cy, r, n=16): return Polygon([(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)])


def build(J, sc, style, night):
    K = dict(KIT[style]); S = SITE[night]
    if night: K.update({k: v for k, v in NIGHT.items() if k != "accent"}); K["accent"] = NIGHT["accent"] if style != "contemporary" else "#5A3A30"
    W, D = J["plot"]["W"], J["plot"]["D"]; Pl = J["plinth"]
    ftf = J["ftf"]; RS = 150; roof0 = Pl + J.get("roof_z", 3000); roof1 = roof0 + RS; par = J["parapet"]
    fp = Polygon(J["slab"][0]["ext"]); fx0, fy0, fx1, fy1 = fp.bounds          # outer faces of walls
    top_band = unary_union([Polygon(p["ext"], p["holes"]).buffer(0) for p in J["wall_bands"][-1]["polys"]])
    add = lambda name, P, z0, z1, col, glass=False: (lambda bm: (prism(bm, P, z0, z1), obj(sc, name, bm, col, glass)))(bmesh.new())
    # --- site
    add("ground", box(-1500, -4600, W + 1500, D + 1500), -80, 0, S["ground"])
    add("road", box(-1500, -4300, W + 1500, -600), 0, 20, S["road"])
    EXJ = J["extras"]
    lawn = box(150, 150, W - 150, D - 150).difference(fp.buffer(600, join_style=2))
    if "ramp" in EXJ: lawn = lawn.difference(box(*EXJ["ramp"]["box"]).buffer(400))
    if "vgate" in EXJ: lawn = lawn.difference(box(EXJ["vgate"][0] - 200, 0, EXJ["vgate"][1] + 200, fy0 + 10))
    if "gate" in EXJ: lawn = lawn.difference(box(EXJ["gate"][0] - 100, 0, EXJ["gate"][1] + 100, fy0 + 10))
    for bk in EXJ.get("bikes", []): lawn = lawn.difference(box(*bk).buffer(200))
    if not lawn.is_empty: add("lawn", lawn, 0, 15, S["lawn"])
    # compound wall 1.2 m (front 0.9 m) with gate gaps
    g0, g1 = EXJ["gate"]; v0, v1 = EXJ.get("vgate", EXJ.get("bike_gate", (g0, g1)))
    cw = box(0, 0, W, D).difference(box(115, 115, W - 115, D - 115))
    front = cw.intersection(box(-10, -10, W + 10, 115)).difference(box(g0, -20, g1, 200)).difference(box(v0, -20, v1, 200))
    add("cwall_f", front, 0, 900, S["cwall"])
    add("cwall", cw.difference(box(-10, -10, W + 10, 115)).difference(fp.buffer(5)), 0, 1500, S["cwall"])
    # --- plinth + ramp (or entry steps)
    add("plinth", fp.buffer(60, join_style=2), 0, Pl, S["plinth"] if style != "classical" else ("#C9B48F" if not night else S["plinth"]))
    if "ramp" in EXJ:
        x0, y0, x1, y1 = EXJ["ramp"]["box"]
        bm = bmesh.new(); v = [bm.verts.new((x * M, y * M, z * M)) for x, y, z in [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0), (x1, y1, Pl), (x0, y1, Pl)]]
        for f_ in [(0, 1, 4, 5), (0, 5, 3), (1, 2, 4), (2, 3, 5, 4)]: bm.faces.new([v[i] for i in f_])
        obj(sc, "ramp", bm, S["plinth"])
    else:
        md = EXJ.get("main_door", (g0, g1)); ns = max(1, round(Pl / 150))
        for i in range(ns):
            add(f"step{i}", box(md[0] - 150, fy0 - 300 * (ns - i), md[1] + 150, fy0), 0, Pl * (i + 1) / ns, S["plinth"])
    for bk in EXJ.get("bikes", []):
        x0, y0, x1, y1 = bk
        add("bike", box(x0 + 200, y0 + 200, x1 - 200, y1 - 200), 250, 900, S["car"])
    # --- walls full height (all bands) + lintel band to roof
    bm = bmesh.new()
    for band in J["wall_bands"]:
        U = unary_union([Polygon(p["ext"], p["holes"]).buffer(0) for p in band["polys"]])
        tri_mesh(bm, U, Pl + band["z0"], Pl + band["z1"])
    tri_mesh(bm, top_band, roof0 - 1, roof0)
    obj(sc, "walls", bm, K["wall"])
    # glass + frames
    for o in J["openings"]:
        if o["kind"] not in ("window", "vent"): continue
        (xa, ya), (xb, yb) = o["a"], o["b"]; vert = xa == xb; t = 30
        g = box(xa - t, min(ya, yb), xa + t, max(ya, yb)) if vert else box(min(xa, xb), ya - t, max(xa, xb), ya + t)
        add("glass", g, Pl + o["sill"], Pl + o["head"], K["glass"] if not night else "#F4B860", glass=True)
        # mullion + sill frame
        L = abs(yb - ya) if vert else abs(xb - xa); n = max(1, int(round(L / 700)))
        fr = []
        for k in range(n + 1):
            c = (min(ya, yb) if vert else min(xa, xb)) + L * k / n
            fr.append(box(xa - 45, c - 25, xa + 45, c + 25) if vert else box(c - 25, ya - 45, c + 25, ya + 45))
        add("frame", unary_union(fr), Pl + o["sill"], Pl + o["head"], K["frame"])
        add("sill", (box(xa - 160, min(ya, yb) - 60, xa + 160, max(ya, yb) + 60) if vert else box(min(xa, xb) - 60, ya - 160, max(xa, xb) + 60, ya + 160)),
            Pl + o["sill"] - 40, Pl + o["sill"], K["trim"])
    # free-standing columns (porches)
    cols = [c for c in J["columns"] if not top_band.buffer(-20).contains(Point(c[0], c[1])) and fp.buffer(10).contains(Point(c[0], c[1]))]
    for (cx, cy, cw_, ch_) in cols:
        if style == "classical":
            add("pillar", circ(cx, cy, 150), Pl + 150, roof0 - 200, K["trim"])
            add("base", box(cx - 220, cy - 220, cx + 220, cy + 220), Pl, Pl + 150, K["trim"])
            add("capital", box(cx - 230, cy - 230, cx + 230, cy + 230), roof0 - 200, roof0, K["trim"])
        else:
            add("col", box(cx - 115, cy - 115, cx + 115, cy + 115), Pl, roof0, K["wall"] if style != "contemporary" else K["trim"])
    # --- roof slab (overhang by style) + parapet
    oh = {"modern-glass": 450, "contemporary": 150, "classical": 0, "glass-box": 0}[style]
    roof = fp.buffer(oh, join_style=2)
    add("roof", roof, roof0, roof1 + (60 if style == "modern-glass" else 0), K["wall"] if style != "glass-box" else K["trim"])
    ring = fp.difference(fp.buffer(-115, join_style=2))
    if style == "glass-box":
        add("parapet", ring, roof1, roof1 + 300, K["parapet"])
        add("rail", fp.buffer(-40, join_style=2).difference(fp.buffer(-70, join_style=2)), roof1 + 300, roof1 + par, "#C9DDE2" if not night else "#2B3A44", glass=True)
    elif style == "classical":
        add("parapet_base", ring, roof1, roof1 + 250, K["parapet"])
        # balusters along front + right edge, solid elsewhere
        bal = []
        for x in range(int(fx0 + 300), int(fx1 - 200), 260): bal.append(circ(x, fy0 + 57, 45, 8))
        for y in range(int(fy0 + 300), int(fy1 - 200), 260): bal.append(circ(fx1 - 57, y, 45, 8))
        add("baluster", unary_union(bal), roof1 + 250, roof1 + par - 120, K["trim"])
        solid = ring.difference(box(fx0 + 150, fy0 - 10, fx1 - 150, fy0 + 130)).difference(box(fx1 - 130, fy0 + 150, fx1 + 10, fy1 - 150))
        add("parapet_solid", solid, roof1 + 250, roof1 + par - 120, K["parapet"])
        add("rail", ring.buffer(30, join_style=2), roof1 + par - 120, roof1 + par, K["trim"])
        # stepped cornice
        add("cornice1", fp.buffer(120, join_style=2).difference(fp.buffer(-5, join_style=2)), roof0 - 160, roof0, K["trim"])
        add("cornice2", fp.buffer(260, join_style=2).difference(fp.buffer(-5, join_style=2)), roof0, roof0 + 90, K["trim"])
        add("cornice3", fp.buffer(180, join_style=2).difference(fp.buffer(-5, join_style=2)), roof0 + 90, roof1, K["trim"])
    else:
        add("parapet", ring, roof1, roof1 + par, K["parapet"])
        add("coping", ring.buffer(25, join_style=2), roof1 + par, roof1 + par + 50, K["trim"] if style != "contemporary" else "#4A4F55")
    # --- style kits on the front (y = fy0) and right (x = fx1) faces
    wins = [o for o in J["openings"] if o["kind"] == "window"]
    frontw = [o for o in wins if o["a"][1] == o["b"][1] and o["a"][1] < fy0 + 300]
    rightw = [o for o in wins if o["a"][0] == o["b"][0] and o["a"][0] > fx1 - 300]
    if style == "modern-glass":
        # continuous horizontal fin/chajja band at lintel level + wood HPL strip
        for o in frontw: add("fin", box(min(o["a"][0], o["b"][0]) - 300, fy0 - 600, max(o["a"][0], o["b"][0]) + 300, fy0), Pl + o["head"] + 100, Pl + o["head"] + 180, K["trim"])
        for o in rightw: add("fin", box(fx1, min(o["a"][1], o["b"][1]) - 300, fx1 + 600, max(o["a"][1], o["b"][1]) + 300), Pl + o["head"] + 100, Pl + o["head"] + 180, K["trim"])
        add("wood", box(7400, fy0 - 80, 8000, fy0), Pl, roof1 + par, K["accent"])
        add("wood2", box(fx1, 7100, fx1 + 80, 7900), Pl, roof1 + par, K["accent"])
        for o in frontw[:1]:   # louvred fins in front of W1
            xa, xb = sorted([o["a"][0], o["b"][0]])
            add("louvre", unary_union([box(xa, fy0 - 380 + 0, xb, fy0 - 340) for _ in [0]]), Pl + o["sill"], Pl + o["sill"] + 40, K["frame"])
    elif style == "contemporary":
        # exposed brick skin: parapet band (already brick) + piers between front openings, vertical fins in front of windows, jaali at entry
        strip = top_band.intersection(box(fx0 - 1, fy0 - 1, fx1 + 1, fy0 + 60))
        for o in frontw: strip = strip.difference(box(min(o["a"][0], o["b"][0]) - 100, fy0 - 10, max(o["a"][0], o["b"][0]) + 100, fy0 + 100))
        parts = [g for g in (strip.geoms if strip.geom_type == "MultiPolygon" else [strip]) if not g.is_empty and g.bounds[2] - g.bounds[0] > 150]
        if parts: add("brick_f", unary_union([box(g.bounds[0], fy0 - 40, g.bounds[2], fy0) for g in parts]), Pl, roof0, K["accent"])
        for o in frontw:
            xa, xb = sorted([o["a"][0], o["b"][0]])
            fins = [box(x - 30, fy0 - 420, x + 30, fy0 - 40) for x in range(int(xa), int(xb) + 1, 230)]
            add("vfin", unary_union(fins), Pl + o["sill"] - 150, roof0, K["trim"])
        for o in rightw:
            ya, yb = sorted([o["a"][1], o["b"][1]])
            fins = [box(fx1 + 40, y - 30, fx1 + 420, y + 30) for y in range(int(ya), int(yb) + 1, 230)]
            add("vfin", unary_union(fins), Pl + o["sill"] - 150, roof0, K["trim"])
        # jaali screen on the entry porch front (left part, entry stays clear)
        gx0, gx1 = 5844 + 115, 5844 + 115 + 700
        sl = [box(x - 20, fy0 - 30, x + 20, fy0 + 10) for x in range(gx0, gx1 + 1, 140)]
        add("jaali_v", unary_union(sl), Pl + 300, roof0, "#B5674D" if not night else "#5A3A30")
        for z in range(Pl + 300, roof0, 280): add("jaali_h", box(gx0, fy0 - 30, gx1, fy0 + 10), z, z + 40, "#B5674D" if not night else "#5A3A30")
    elif style == "classical":
        for o in frontw:
            xa, xb = sorted([o["a"][0], o["b"][0]])
            add("chajja", box(xa - 250, fy0 - 600, xb + 250, fy0), Pl + o["head"] + 150, Pl + o["head"] + 230, K["trim"])
            add("surround", box(xa - 120, fy0 - 40, xb + 120, fy0).difference(box(xa, fy0 - 50, xb, fy0 + 10)), Pl + o["sill"] - 120, Pl + o["head"] + 120, K["trim"])
        for o in rightw:
            ya, yb = sorted([o["a"][1], o["b"][1]])
            add("chajja", box(fx1, ya - 250, fx1 + 600, yb + 250), Pl + o["head"] + 150, Pl + o["head"] + 230, K["trim"])
            add("surround", box(fx1, ya - 120, fx1 + 40, yb + 120).difference(box(fx1 - 10, ya, fx1 + 50, yb)), Pl + o["sill"] - 120, Pl + o["head"] + 120, K["trim"])
        add("band", fp.buffer(40, join_style=2).difference(fp.buffer(-10, join_style=2)), Pl + 2250, Pl + 2350, K["trim"])
    elif style == "glass-box":
        # projecting white frame around the front block + full-height curtain glass inside it
        bx0, bx1 = 3514, fx1 + 300
        frame = box(bx0 - 300, fy0 - 900, bx1, fy0).difference(box(bx0, fy0 - 1000, bx1 - 300, fy0 + 10))
        add("gframe_sides", frame, Pl, roof1 + 450, K["trim"])
        add("gframe_top", box(bx0 - 300, fy0 - 900, bx1, fy0), roof1, roof1 + 450, K["trim"])
        add("gframe_lining", box(bx0, fy0 - 900, bx0 + 60, fy0).union(box(bx1 - 360, fy0 - 900, bx1 - 300, fy0)), Pl, roof1, K["accent"])
        add("curtain", box(bx0, fy0 - 60, bx1 - 300, fy0 - 30), Pl, roof0, K["glass"] if not night else "#F4B860", glass=True)
        mul = [box(x - 25, fy0 - 90, x + 25, fy0 - 20) for x in range(bx0, int(bx1 - 300) + 1, 1100)]
        add("cmull", unary_union(mul), Pl, roof0, K["frame"])
        add("ctransom", box(bx0, fy0 - 90, bx1 - 300, fy0 - 20), Pl + 2100, Pl + 2160, K["frame"])
        for o in rightw: add("rbox", box(fx1, min(o["a"][1], o["b"][1]) - 150, fx1 + 300, max(o["a"][1], o["b"][1]) + 150).difference(
            box(fx1 - 10, min(o["a"][1], o["b"][1]), fx1 + 310, max(o["a"][1], o["b"][1]))), Pl + o["sill"] - 150, Pl + o["head"] + 150, K["frame"])
    # --- roof services: overhead tank + solar array (engine extras)
    oht = J["extras"].get("oht")
    if oht:
        add("oht_stand", box(oht[0] + 100, oht[1] + 100, oht[2] - 100, oht[3] - 100), roof1, roof1 + 450, K["wall"])
        add("oht", box(*oht), roof1 + 450, roof1 + 1650, "#E8E4DC" if not night else "#2C333C")
    sol = J["extras"].get("solar")
    if sol:
        x0s, y0s, x1s, y1s = sol; rows = []
        y = y0s
        while y + 1100 <= y1s:
            rows.append(box(x0s, y, x1s, y + 1000)); y += 1700
        for r_ in rows: add("solar", r_, roof1 + 500, roof1 + 560, "#3B5368" if not night else "#1E2A36")
        for r_ in rows: add("solar_leg", unary_union([box(x, r_.bounds[1] + 100, x + 60, r_.bounds[1] + 160) for x in range(int(x0s) + 200, int(x1s), 1500)]), roof1, roof1 + 500, K["frame"])
    # --- car, trees, people
    for car in [J["extras"].get(k) for k in ("car", "car2") if J["extras"].get(k)]:
        x0, y0, x1, y1 = car; x0 += 140; x1 -= 140; y0 += 150; y1 -= 150      # gap between parked cars
        along_y = (y1 - y0) >= (x1 - x0)
        if along_y:
            body = box(x0, y0, x1, y1); cab = box(x0 + 120, y0 + 1300, x1 - 120, y1 - 1050)
            wsh = box(x0 + 130, y0 + 1260, x1 - 130, y0 + 1310)
            wheels = [box(x0 - 20, y, x0 + 220, y + 620) for y in (y0 + 500, y1 - 1120)] + [box(x1 - 220, y, x1 + 20, y + 620) for y in (y0 + 500, y1 - 1120)]
        else:
            body = box(x0, y0, x1, y1); cab = box(x0 + 1300, y0 + 120, x1 - 1050, y1 - 120)
            wsh = box(x0 + 1260, y0 + 130, x0 + 1310, y1 - 130)
            wheels = [box(x, y0 - 20, x + 620, y0 + 220) for x in (x0 + 500, x1 - 1120)] + [box(x, y1 - 220, x + 620, y1 + 20) for x in (x0 + 500, x1 - 1120)]
        add("car_wheels", unary_union(wheels), 0, 380, "#2A2C2F" if not night else "#0C0E10")
        add("car", body, 250, 820, S["car"]); add("car_top", cab, 820, 1380, S["car"])
        add("car_glass", wsh, 840, 1340, "#2B3A44" if not night else "#F4B860", glass=True)
    for (tx, ty, r) in [(W - 700, D - 900, 650), (500, D - 1200, 550), (W - 600, 2300, 480)]:
        if fp.buffer(200).contains(Point(tx, ty)): continue
        add("trunk", circ(tx, ty, 90, 8), 0, 1800, S["trunk"])
        add("canopy", circ(tx, ty, r, 14), 1600, 3600, S["tree"]); add("canopy2", circ(tx, ty, r * 0.7, 14), 3600, 4300, S["tree"])
    for (px, py) in [(J["extras"]["gate"][0] + 300, -300), (J["extras"]["gate"][0] + 750, 300)]:
        add("person", circ(px, py, 170, 12), 20, 1450, S["people"]); add("head", circ(px, py, 105, 12), 1500, 1720, S["people"])


def main():
    J = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    styles = sys.argv[3].split(",") if len(sys.argv) > 3 else STYLES
    jobs = [(s, 0) for s in styles] + ([(styles[0], 1)] if os.environ.get("ES_NIGHT", "1") == "1" else [])
    for style, night in jobs:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sc = bpy.context.scene
        build(J, sc, style, night)
        W, D = J["plot"]["W"], J["plot"]["D"]
        cd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
        cd.type = 'ORTHO'; cd.ortho_scale = float(os.environ.get("ES_ORTHO", "27.5")); cd.clip_start = 1; cd.clip_end = 300
        cd.shift_y = float(os.environ.get("ES_SHIFTY", "-0.15"))
        cd.shift_x = float(os.environ.get("ES_SHIFTX", "0.06"))
        yaw = float(os.environ.get("ES_YAW", "-135"))
        cam.rotation_euler = (math.radians(float(os.environ.get("ES_PITCH", "64"))), 0, math.radians(yaw + 180))
        tgt = mathutils.Vector((W / 2 * M, D / 2 * M - 1.0, 1.8)); d = mathutils.Vector((0, 0, 1)); d.rotate(cam.rotation_euler)
        cam.location = tgt + d * 80
        if os.environ.get("ES_FIT") == "1":   # auto-fit: house + site (not ground/road) into the band above the caption scrim
            bpy.context.view_layer.update()
            inv = cam.matrix_world.inverted(); xs, ys = [], []
            for ob in sc.objects:
                if ob.type != 'MESH' or ob.name in ("ground", "road"): continue
                for v in ob.data.vertices:
                    p = inv @ (ob.matrix_world @ v.co); xs.append(p.x); ys.append(p.y)
            wx, hy = max(xs) - min(xs), max(ys) - min(ys); cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
            band = float(os.environ.get("ES_BAND", "0.44")); up = float(os.environ.get("ES_UP", "0.19"))
            osc = max(hy / band, wx / (0.92 * RX / RY))
            cd.ortho_scale = osc; cd.shift_x = cx / osc; cd.shift_y = cy / osc - up
            print("fit ortho %.2f shift %.3f %.3f" % (osc, cd.shift_x, cd.shift_y), flush=True)
        sc.render.engine = 'BLENDER_WORKBENCH'
        sh = sc.display.shading; sh.light = 'FLAT'; sh.color_type = 'VERTEX'
        sh.show_cavity = False; sh.show_object_outline = False; sh.show_shadows = False
        sc.view_settings.view_transform = 'Standard'; sc.display.render_aa = "16"
        sc.render.resolution_x, sc.render.resolution_y = int(RX * SS), int(RY * SS)
        sc.world = bpy.data.worlds.new("w"); sh.background_type = 'WORLD'; sc.world.color = hx(SITE[night]["bg"])[:3]
        sc.view_layers[0].use_pass_z = True
        sc.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'
        sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth = '16'
        json.dump(cam_affine(sc, cam), open(os.path.join(out, "cam.json"), "w"))
        sc.render.filepath = os.path.join(out, style + ("_n" if night else "") + ".exr")
        bpy.ops.render.render(write_still=True)
        print("rendered", style, night, flush=True)


if __name__ == "__main__":
    main()
