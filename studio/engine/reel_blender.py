"""Blender (bpy 5.x, Workbench) isometric reel renderer for engine JSON plans.
Builds one scene (merged walls via constrained triangulation, baked face tones by normal, glass, furniture,
people silhouettes) and renders a list of frame STATES to multilayer EXR (Combined + Depth); post.py adds the
Sobel edge pass + palette.  Usage:
  python3 studio/engine/reel_blender.py <plan.json> <states.json> <outdir>
states.json = [{"name": "f0001", "walls": 1.0 | [per-strip 0..1], "furn": 0..1, "people": 0/1, "night": 0/1,
                "lit": 0/1, "floors": 0/1, "slab": 0/1, "scale": 1.0}, ...]
Also writes <outdir>/cam.json (world->pixel affine) so 2D overlays (plot lines, Vastu grid, tags) can be drawn exactly."""
import sys, json, math, os
import bpy, bmesh, mathutils
from shapely.geometry import Polygon, box, MultiPolygon
from shapely.ops import unary_union
import shapely

M = 0.001
RX, RY = 1080, 1920
WALLTOP = float(os.environ.get("REEL_WALLTOP", "2100"))   # cutaway height so rooms read
SS = float(os.environ.get("REEL_SS", "1.15"))     # oversample for push-in headroom
hx = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
PAL = {
    0: dict(top="#FBF9F5", left="#E6E0D6", right="#D3CBBE", ground="#EAE4D9", bg="#F1ECE3", glass="#BFD6DA", people="#BDB6AA",
            accent="#C8553D", road="#DDD6CA", plinth="#E3DCD0"),
    1: dict(top="#2A313A", left="#232930", right="#1D2228", ground="#151A21", bg="#10151B", glass="#2B3A44", people="#3A414B",
            accent="#E07A5F", road="#1A2028", plinth="#20262D"),
}
FLOOR = {0: {"hab": "#EEE7DA", "kitchen": "#E8E0D2", "bath": "#DDE3E3", "circ": "#F4F0E9", "pooja": "#E9B9A9", "open": "#F4F0E9",
             "porch": "#E2DBCF", "store": "#ECE5D9"},
         1: {"hab": "#2C333C", "kitchen": "#2C333C", "bath": "#28313A", "circ": "#2E353E", "pooja": "#5A3A33", "open": "#2E353E",
             "porch": "#262C34", "store": "#2A3038"}}
GLOW = "#F4B860"


def tri_mesh(bm, P, z0, z1, side=True, bottom=False):
    """Extrude shapely Polygon P (with holes) from z0 to z1 into bmesh bm (mm)."""
    P = P.buffer(0)
    polys = [P] if P.geom_type == "Polygon" else list(P.geoms)
    for g in polys:
        if g.area < 1: continue
        tris = shapely.constrained_delaunay_triangles(g)
        cache = {}
        def V(x, y, z):
            k = (round(x, 1), round(y, 1), z)
            if k not in cache: cache[k] = bm.verts.new((x * M, y * M, z * M))
            return cache[k]
        for t in tris.geoms:
            c = list(t.exterior.coords)[:3]
            # orient CCW
            a = (c[1][0] - c[0][0]) * (c[2][1] - c[0][1]) - (c[1][1] - c[0][1]) * (c[2][0] - c[0][0])
            if a < 0: c = c[::-1]
            try:
                bm.faces.new([V(x, y, z1) for x, y in c])
                if bottom: bm.faces.new([V(x, y, z0) for x, y in c[::-1]])
            except ValueError: pass
        if side:
            for ring, ccw_out in [(g.exterior, True)] + [(h, False) for h in g.interiors]:
                pts = list(ring.coords)[:-1]
                if ring.is_ccw != ccw_out: pts = pts[::-1]
                for i in range(len(pts)):
                    (xa, ya), (xb, yb) = pts[i], pts[(i + 1) % len(pts)]
                    try: bm.faces.new([V(xa, ya, z0), V(xb, yb, z0), V(xb, yb, z1), V(xa, ya, z1)])
                    except ValueError: pass


def mkobj(name, bm, sc, top_col=None, night=0, kind="solid"):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    ob["kind"] = kind; ob["topcol"] = top_col or ""
    paint(ob, night)
    return ob


def paint(ob, night):
    me = ob.data; P = PAL[night]
    ca = me.color_attributes.get("Col") or me.color_attributes.new("Col", 'FLOAT_COLOR', 'CORNER')
    tc = ob.get("topcol", "")
    if isinstance(tc, str) and tc.startswith("{"):
        tc = json.loads(tc)[str(night)]
    for p in me.polygons:
        n = p.normal
        if n.z > 0.5: c = hx(tc) if tc else hx(P["top"])
        elif n.z < -0.5: c = hx(P["right"])
        else: c = hx(P["left"]) if (n.x - n.y) < 0 else hx(P["right"])
        if ob["kind"] == "glass": c = hx(P["glass"]) if not ob.get("lit") else hx(GLOW)
        if ob["kind"] == "people": c = hx(P["people"])
        if ob["kind"] == "accent": c = hx(P["accent"]) if n.z > 0.5 else (hx("#A9432F") if night == 0 else hx("#9C4A38"))
        for li in p.loop_indices: ca.data[li].color = c
    me.color_attributes.active_color = ca


def build(J, sc):
    W, D = J["plot"]["W"], J["plot"]["D"]
    Pl = J["plinth"]
    objs = {"walls": [], "floors": [], "furn": [], "glass": [], "people": [], "slab": [], "site": [], "stair": [],
            "ffwalls": [], "ffglass": [], "fffloor": [], "fffurn": [], "ffpeople": []}
    FTF = J.get("ftf", 3150); NL = J.get("levels", 1)
    # ground + road strip (road along y<0 = front)
    bm = bmesh.new(); tri_mesh(bm, box(-1500, -4600, W + 1500, D + 1500), -80, 0)
    objs["site"].append(mkobj("ground", bm, sc, json.dumps({"0": PAL[0]["ground"], "1": PAL[1]["ground"]})))
    bm = bmesh.new(); tri_mesh(bm, box(-1500, -4300, W + 1500, -600), 0, 20)
    objs["site"].append(mkobj("road", bm, sc, json.dumps({"0": PAL[0]["road"], "1": PAL[1]["road"]})))
    # plinth slab
    for pg in J["slab"]:
        bm = bmesh.new(); tri_mesh(bm, Polygon(pg["ext"], pg["holes"]), 0, Pl)
        objs["slab"].append(mkobj("plinth", bm, sc, json.dumps({"0": PAL[0]["plinth"], "1": PAL[1]["plinth"]})))
    # floors per room
    for r in J["rooms"]:
        lv = r.get("level", 0); z = Pl + lv * FTF
        for pg in r["poly"]:
            bm = bmesh.new(); tri_mesh(bm, Polygon(pg["ext"], pg["holes"]), z, z + 8, side=False)
            ob = mkobj("floor_" + r["key"], bm, sc, json.dumps({"0": FLOOR[0].get(r["kind"], "#F3EFE8"), "1": FLOOR[1].get(r["kind"], "#2E353E")}))
            ob["z0"] = z
            objs["floors" if lv == 0 else "fffloor"].append(ob)
    for fs in J.get("floor_slabs", []):   # FF slab with stair void (sits under the FF floors)
        for pg in fs["polys"]:
            bm = bmesh.new(); tri_mesh(bm, Polygon(pg["ext"], pg["holes"]), Pl + fs["z"], Pl + fs["z"] + fs["t"] - 2, bottom=True)
            ob = mkobj("ffslab", bm, sc, json.dumps({"0": PAL[0]["plinth"], "1": PAL[1]["plinth"]})); ob["z0"] = Pl + fs["z"]
            objs["fffloor"].append(ob)
    st = J["extras"].get("stair")
    if NL > 1 and st and st.get("treads") and not st.get("future"):
        R = st["riser"]
        for i, t_ in enumerate(st["treads"]):
            bm = bmesh.new(); tri_mesh(bm, box(t_[0] + 4, t_[1] + 2, t_[2] - 4, t_[3] - 2), Pl, Pl + (i + 1) * R, bottom=False)
            ob = mkobj("step%02d" % i, bm, sc, json.dumps({"0": "#F7F3EC", "1": "#323942"})); ob["i"] = i
            objs["stair"].append(ob)
    # walls: strips along y (front -> back) so they can rise in a wave
    NS = 6; edges = [D * i / NS for i in range(NS + 1)]
    for si in range(NS):
        bm = bmesh.new(); any_ = False
        cut = box(-1e5, edges[si], 1e5, edges[si + 1])
        for band in J["wall_bands"]:
            if band.get("level", 0) != 0 or band["z0"] >= WALLTOP: continue
            U = unary_union([Polygon(p["ext"], p["holes"]).buffer(0) for p in band["polys"]]).intersection(cut)
            if U.is_empty: continue
            tri_mesh(bm, U, Pl + band["z0"], Pl + min(band["z1"], WALLTOP)); any_ = True
        if any_:
            ob = mkobj("walls_%d" % si, bm, sc); ob["strip"] = si; objs["walls"].append(ob)
        # first-floor walls (same strips, cut at FFL + WALLTOP)
        bm = bmesh.new(); any_ = False
        for band in J["wall_bands"]:
            if band.get("level", 0) != 1 or band["z0"] >= FTF + WALLTOP: continue
            U = unary_union([Polygon(p["ext"], p["holes"]).buffer(0) for p in band["polys"]]).intersection(cut)
            if U.is_empty: continue
            tri_mesh(bm, U, Pl + band["z0"], Pl + min(band["z1"], FTF + WALLTOP)); any_ = True
        if any_:
            ob = mkobj("ffwalls_%d" % si, bm, sc); ob["strip"] = si; ob["z0"] = Pl + FTF; objs["ffwalls"].append(ob)
    # glass panes in windows (thin, centred in wall)
    for o in J["openings"]:
        if o["kind"] != "window": continue
        (xa, ya), (xb, yb) = o["a"], o["b"]
        t = 40; lv = o.get("level", 0); zb = Pl; ztop = lv * FTF + WALLTOP   # opening sill/head are absolute (above plinth)
        if o["sill"] >= ztop: continue
        g = box(min(xa, xb) - (t if xa == xb else 0), min(ya, yb) - (t if ya == yb else 0), max(xa, xb) + (t if xa == xb else 0), max(ya, yb) + (t if ya == yb else 0))
        bm = bmesh.new(); tri_mesh(bm, g, zb + o["sill"], zb + min(o["head"], ztop), bottom=True)
        ob = mkobj("glass_" + o["tag"], bm, sc, kind="glass"); ob["strip"] = min(5, int(min(ya, yb) / D * 6)); ob["z0"] = Pl + lv * FTF
        objs["glass" if lv == 0 else "ffglass"].append(ob)
    # furniture
    for f, lv in [(f, 0) for f in J["furniture"]] + [(f, 1) for f in J.get("furniture_ff", [])]:
        it = f[1]
        if it[0] != "rect": continue
        zf = Pl + lv * FTF
        x0, y0, x1, y1 = it[1]; lab = str(it[2]) if len(it) > 2 else ""
        h = 550 if ("BED" in lab or "DOUBLE" in lab or "QUEEN" in lab) else 2100 if "WARDROBE" in lab else 850 if "COUNTER" in lab else 750 if ("TABLE" in lab or "DINING" in lab or "STUDY" in lab) else 420 if "SOFA" in lab else 500 if "TV" in lab else 400 if "WC" in lab else 850 if "BASIN" in lab else 30 if "SHOWER" in lab else 1800 if "SHELF" in lab else 550
        bm = bmesh.new(); tri_mesh(bm, box(x0 + 30, y0 + 30, x1 - 30, y1 - 30), zf + 8, zf + 8 + h, bottom=True)
        tc = {"0": "#C9A27E", "1": "#5B4A3C"} if ("BED" in lab or "DOUBLE" in lab or "SOFA" in lab or "QUEEN" in lab) else {"0": "#9DAF8A", "1": "#4A5644"} if ("WARDROBE" in lab or "TV" in lab) else {"0": "#FFFFFF", "1": "#3A424C"}
        ob = mkobj("furn", bm, sc, json.dumps(tc), kind="furn"); ob["h"] = h; objs["furn" if lv == 0 else "fffurn"].append(ob)
    # car (accent)
    for car in [J["extras"].get(k) for k in ("car", "car2") if J["extras"].get(k)]:
        x0, y0, x1, y1 = car
        bm = bmesh.new(); tri_mesh(bm, box(x0, y0, x1, y1), 150, 800, bottom=True); tri_mesh(bm, box(x0 + 150, y0 + 900, x1 - 150, y1 - 900), 800, 1350)
        ob = mkobj("car", bm, sc, kind="accent"); objs["furn"].append(ob); ob["h"] = 0
    for bk in J["extras"].get("bikes", []):
        x0, y0, x1, y1 = bk
        bm = bmesh.new(); tri_mesh(bm, box(x0 + 250, y0 + 200, x1 - 250, y1 - 200), 250, 900, bottom=True)
        ob = mkobj("bike", bm, sc, kind="accent"); objs["furn"].append(ob); ob["h"] = 0
    ramp = J["extras"].get("ramp")
    if ramp:
        x0, y0, x1, y1 = ramp["box"]
        bm = bmesh.new(); v = [bm.verts.new((x * M, y * M, z * M)) for x, y, z in [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0), (x1, y1, Pl), (x0, y1, Pl)]]
        for f_ in [(0, 1, 4, 5), (0, 5, 3), (1, 2, 4), (2, 3, 5, 4)]:
            bm.faces.new([v[i] for i in f_])
        objs["slab"].append(mkobj("ramp", bm, sc, json.dumps({"0": PAL[0]["plinth"], "1": PAL[1]["plinth"]})))
    # people: 5 silhouettes (capsule-ish prisms) in open areas
    spots = []
    for r in J["rooms"]:
        if r["kind"] in ("hab", "open", "circ", "kitchen") and len([s_ for s_ in spots if s_[2] == r.get("level", 0)]) < 4:
            c = Polygon(r["poly"][0]["ext"], r["poly"][0]["holes"]).representative_point(); spots.append((c.x, c.y, r.get("level", 0)))
    for i, (cx, cy, lv) in enumerate(spots[:8]):
        bm = bmesh.new(); zp = Pl + lv * FTF
        tri_mesh(bm, Polygon([(cx + 180 * math.cos(a), cy + 180 * math.sin(a)) for a in [k * math.pi / 6 for k in range(12)]]), zp + 8, zp + 1450, bottom=True)
        tri_mesh(bm, Polygon([(cx + 110 * math.cos(a), cy + 110 * math.sin(a)) for a in [k * math.pi / 6 for k in range(12)]]), zp + 1500, zp + 1720, bottom=True)
        ob = mkobj("person", bm, sc, kind="people"); ob["z0"] = zp
        objs["people" if lv == 0 else "ffpeople"].append(ob)
    return objs


def setup_cam(J, sc, scale):
    W, D = J["plot"]["W"], J["plot"]["D"]
    cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
    cam_d.type = 'ORTHO'; cam_d.ortho_scale = scale; cam_d.clip_start = 1; cam_d.clip_end = 200
    cam_d.shift_y = float(os.environ.get("REEL_SHIFTY", "-0.10"))
    cam.rotation_euler = (math.radians(55), 0, math.radians(-135 + 180))
    tgt = mathutils.Vector((W / 2 * M, D / 2 * M, float(os.environ.get("REEL_TZ", "1.0")))); d = mathutils.Vector((0, 0, 1)); d.rotate(cam.rotation_euler)
    cam.location = tgt + d * 60
    return cam


def cam_affine(sc, cam):
    from bpy_extras.object_utils import world_to_camera_view
    bpy.context.view_layer.update()
    rx, ry = sc.render.resolution_x, sc.render.resolution_y
    pts = [(0, 0, 0), (10, 0, 0), (0, 10, 0), (0, 0, 10)]
    out = []
    for p in pts:
        v = world_to_camera_view(sc, cam, mathutils.Vector(p)); out.append((v.x * rx, (1 - v.y) * ry))
    o = out[0]
    ax = [(out[1][0] - o[0]) / 10000, (out[1][1] - o[1]) / 10000]
    ay = [(out[2][0] - o[0]) / 10000, (out[2][1] - o[1]) / 10000]
    az = [(out[3][0] - o[0]) / 10000, (out[3][1] - o[1]) / 10000]
    return {"o": o, "ax": ax, "ay": ay, "az": az, "res": [rx, ry], "note": "pixel = o + x_mm*ax + y_mm*ay + z_mm*az"}


def main():
    J = json.load(open(sys.argv[1])); states = json.load(open(sys.argv[2])); out = sys.argv[3]
    os.makedirs(out, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    objs = build(J, sc)
    W, D = J["plot"]["W"], J["plot"]["D"]
    cam = setup_cam(J, sc, float(os.environ.get("REEL_ORTHO", "33")))
    sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading; sh.light = 'FLAT'; sh.color_type = 'VERTEX'
    sh.show_cavity = False; sh.show_object_outline = False; sh.show_shadows = False
    sc.view_settings.view_transform = 'Standard'
    sc.display.render_aa = os.environ.get("REEL_AA", "8")
    sc.render.resolution_x, sc.render.resolution_y = int(RX * SS), int(RY * SS)
    sc.world = bpy.data.worlds.new("w"); sh.background_type = 'WORLD'
    vl = sc.view_layers[0]; vl.use_pass_z = True
    sc.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'
    sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'
    sc.render.image_settings.color_depth = '16'
    json.dump(cam_affine(sc, cam), open(os.path.join(out, "cam.json"), "w"))
    base_h = {}
    last_night = None
    for st in states:
        night = int(st.get("night", 0))
        if night != last_night or st.get("lit", 0) != getattr(main, "_lit", None):
            for k, L in objs.items():
                for ob in L:
                    if ob["kind"] == "glass": ob["lit"] = int(st.get("lit", 0))
                    paint(ob, night)
            sc.world.color = hx(PAL[night]["bg"])[:3]
            last_night = night; main._lit = st.get("lit", 0)
        wt = st.get("walls", 1.0)
        for ob in objs["walls"] + objs["glass"]:
            f = wt if isinstance(wt, (int, float)) else wt[min(ob["strip"], len(wt) - 1)]
            f = max(0.0, min(1.0, f))
            ob.hide_render = f <= 0.001
            ob.scale.z = max(f, 0.001)
            ob.location.z = J["plinth"] * M * (1 - max(f, 0.001))  # scale around plinth level
        ft = st.get("furn", 1.0)
        for i, ob in enumerate(objs["furn"]):
            loc = max(0.0, min(1.0, ft * 1.6 - i * 0.6 / max(1, len(objs["furn"]))))
            ob.hide_render = loc <= 0.001
            ob.location.z = (1 - loc) ** 3 * 0.9
        for ob in objs["people"]: ob.hide_render = not st.get("people", 0)
        # stair: steps appear with the walls (stair = fraction of steps shown)
        sf = st.get("stair", 1.0 if st.get("walls", 1.0) not in (0, 0.0) else 0.0)
        for ob in objs["stair"]: ob.hide_render = ob["i"] >= sf * len(objs["stair"]) - 1e-6
        # first floor: "ff" = 0 hidden / 1 shown, "ffoff" = extra lift (mm) for the exploded view, "ffwalls" = wall rise 0..1
        ffon = st.get("ff", 0); off = st.get("ffoff", 0) * M
        fw = st.get("ffwalls", 1.0)
        for ob in objs["fffloor"]:
            ob.hide_render = not ffon; ob.location.z = off
        for ob in objs["ffwalls"] + objs["ffglass"]:
            f = fw if isinstance(fw, (int, float)) else fw[min(ob["strip"], len(fw) - 1)]
            f = max(0.001, min(1.0, f)); ob.hide_render = (not ffon) or f <= 0.0011
            ob.scale.z = f; ob.location.z = ob["z0"] * M * (1 - f) + off
        fft = st.get("fffurn", 0)
        for i, ob in enumerate(objs["fffurn"]):
            loc = max(0.0, min(1.0, fft * 1.6 - i * 0.6 / max(1, len(objs["fffurn"]))))
            ob.hide_render = (not ffon) or loc <= 0.001
            ob.location.z = (1 - loc) ** 3 * 0.9 + off
        for ob in objs["ffpeople"]:
            ob.hide_render = not (ffon and st.get("people", 0)); ob.location.z = off
        for ob in objs["floors"]: ob.hide_render = not st.get("floors", 1)
        for ob in objs["slab"]: ob.hide_render = not st.get("slab", 1)
        cam.data.ortho_scale = float(os.environ.get("REEL_ORTHO", "33")) / st.get("scale", 1.0)
        sc.render.filepath = os.path.join(out, st["name"] + ".exr")
        bpy.ops.render.render(write_still=True)
    print("rendered", len(states))


if __name__ == "__main__":
    main()
