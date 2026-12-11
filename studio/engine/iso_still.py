"""Quick Blender (bpy, Workbench) isometric still from the engine JSON: merged wall height bands, baked face tones.
python3 studio/engine/iso_still.py /tmp/studio_out/PP-30x40-E.json out.png [night]"""
import sys, json, math, bpy, bmesh, mathutils
J = json.load(open(sys.argv[1])); out = sys.argv[2]; night = len(sys.argv) > 3
M = 0.001
hx = lambda h: tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
TOP, LEFT, RIGHT = (hx("#262C34"), hx("#20252C"), hx("#1B2026")) if night else (hx("#FBF9F5"), hx("#E6E0D6"), hx("#D3CBBE"))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def extrude(name, poly, z0, z1, col=None):
    bm = bmesh.new()
    def ring(pts):
        return [bm.verts.new((x * M, y * M, z0 * M)) for x, y in pts]
    vs = ring(poly["ext"])
    f = bm.faces.new(vs)
    if poly["holes"]:
        # bridge holes via triangulated polygon using shapely-free approach: fall back to separate faces + boolean-less fill
        pass
    bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in bm.verts:
        if abs(v.co.z - z0 * M) < 1e-6 and v not in vs: pass
    top = [v for v in bm.verts if v not in vs]
    for v in top: v.co.z = z1 * M
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    # bake tone by normal
    ca = me.color_attributes.new("Col", 'FLOAT_COLOR', 'CORNER')
    for poly_ in me.polygons:
        n = poly_.normal
        c = TOP if n.z > 0.5 else (LEFT if (n.x - n.y) < 0 else RIGHT)
        if col and n.z > 0.5: c = col
        for li in poly_.loop_indices: ca.data[li].color = c
    return ob
from shapely.geometry import Polygon
from shapely.ops import triangulate
def solid(name, pg, z0, z1, col=None):
    P = Polygon(pg["ext"], pg["holes"])
    # split polygons with holes into hole-free pieces along x
    if not P.interiors:
        return [extrude(name, {"ext": list(P.exterior.coords)[:-1], "holes": []}, z0, z1, col)]
    from shapely.geometry import box
    x0, y0, x1, y1 = P.bounds; xs = sorted(set([x0, x1] + [c[0] for h in P.interiors for c in h.coords]))
    obs = []
    for a, b in zip(xs, xs[1:]):
        piece = P.intersection(box(a, y0 - 1, b, y1 + 1))
        for g in ([piece] if piece.geom_type == "Polygon" else list(getattr(piece, "geoms", []))):
            if g.geom_type == "Polygon" and g.area > 1:
                obs.append(extrude(name, {"ext": list(g.exterior.coords)[:-1], "holes": []}, z0, z1, col))
    return obs
Pl = J["plinth"]; NL = J.get("levels", 1); FTF = J["ftf"]
W, D = J["plot"]["W"], J["plot"]["D"]
GAP = W + 2500
import os
CUT = float(os.environ.get("CUT", 1500 if NL > 1 else 99999))   # cutaway height (G+1 plans read better cut at 1.5 m)                      # G+1: floors shown side by side as cutaways (GF left, FF right)
def off(pg, lvl):
    dx = lvl * GAP
    return {"ext": [(x + dx, y) for x, y in pg["ext"]], "holes": [[(x + dx, y) for x, y in h] for h in pg.get("holes", [])]}
for lvl in range(NL):
    for pg in J["slab"]: solid("plinth", off(pg, lvl), 0, Pl)
for band in J["wall_bands"]:
    lvl = band.get("level", 0); dz = lvl * FTF
    z0, z1 = band["z0"] - dz, min(band["z1"] - dz, CUT)
    if z1 <= z0: continue
    for pg in band["polys"]: solid("wall", off(pg, lvl), Pl + z0, Pl + z1)
# roof: cutaway (no roof) so the plan reads; floor accent for rooms
FL = {"hab": "#EFE9DF", "kitchen": "#E9E2D6", "bath": "#E3E6E6", "circ": "#F3EFE8", "pooja": "#E8B4A6", "open": "#F3EFE8", "porch": "#E6E0D6", "store": "#EDE7DD", "stair": "#E6E0D6"}
for r in J["rooms"]:
    for pg in r["poly"]: solid("floor", off(pg, r.get("level", 0)), Pl, Pl + 10, hx(FL.get(r["kind"], "#F3EFE8")))
st = J["extras"].get("stair")
if st and not st.get("future") and st.get("treads"):
    tr = st["treads"]; f1 = st["risers"] // 2; R = st["riser"]
    for lvl in range(NL - 1):
        for i, t in enumerate(tr):
            z = (i + 1) * R if i < f1 else (f1 * R if i == f1 - 1 else (i + 1) * R)
            pg = off({"ext": [(t[0], t[1]), (t[2], t[1]), (t[2], t[3]), (t[0], t[3])], "holes": []}, lvl)
            extrude("step", pg, Pl, Pl + min(z, FTF - 200), hx("#D3CBBE"))
for key, lvl in (("furniture", 0), ("furniture_ff", 1)):
  for f in J.get(key, []):
    it = f[1]
    if it[0] == "rect":
        x0, y0, x1, y1 = it[1]; x0 += lvl * GAP; x1 += lvl * GAP
        h = 750 if "BED" in str(it[2:3]) or "DOUBLE" in str(it[2:3]) or "QUEEN" in str(it[2:3]) else (2100 if "WARDROBE" in str(it[2:3]) else 850 if "COUNTER" in str(it[2:3]) else 450)
        extrude("furn", {"ext": [(x0 + 30, y0 + 30), (x1 - 30, y0 + 30), (x1 - 30, y1 - 30), (x0 + 30, y1 - 30)], "holes": []}, Pl, Pl + h)
# plot ground
g = extrude("ground", {"ext": [(-400, -400), (W + 400 + (NL - 1) * GAP, -400), (W + 400 + (NL - 1) * GAP, D + 400), (-400, D + 400)], "holes": []}, -60, 0, hx("#E9E3D8") if not night else hx("#141920"))
ramp = J["extras"].get("ramp")
if ramp:
    x0, y0, x1, y1 = ramp["box"]; extrude("ramp", {"ext": [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "holes": []}, 0, 75)
for car in [J["extras"].get(k) for k in ("car", "car2") if J["extras"].get(k)]:
    x0, y0, x1, y1 = car; extrude("car", {"ext": [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "holes": []}, 0, 1100, hx("#C8553D"))
for bk in J["extras"].get("bikes", []):
    x0, y0, x1, y1 = bk; extrude("bike", {"ext": [(x0 + 200, y0 + 150), (x1 - 200, y0 + 150), (x1 - 200, y1 - 150), (x0 + 200, y1 - 150)], "holes": []}, 0, 900, hx("#C8553D"))
cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.type = 'ORTHO'; cam_d.ortho_scale = float(os.environ.get("ISO_ORTHO", 0)) or max(15.5 if NL == 1 else 17.0, 0.62 * (W + D + (NL - 1) * GAP) * M)
cam.rotation_euler = (math.radians(55), 0, math.radians(-135 + 180))
tgt = mathutils.Vector(((W + (NL - 1) * GAP) / 2 * M, D / 2 * M, 0.6)); d = mathutils.Vector((0, 0, 1)); d.rotate(cam.rotation_euler)
cam.location = tgt + d * 40
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading; sh.light = 'FLAT'; sh.color_type = 'VERTEX'
sh.show_cavity = True; sh.cavity_type = 'SCREEN'; sh.curvature_ridge_factor = 0.0; sh.curvature_valley_factor = 0.6
sh.show_object_outline = False
sc.view_settings.view_transform = 'Standard'
sc.display.render_aa = '8'
sc.render.resolution_x, sc.render.resolution_y = 1600, 1600
sc.world = bpy.data.worlds.new("w"); sh.background_type = 'WORLD'
sc.world.color = hx("#10151B")[:3] if night else hx("#F1ECE3")[:3]
sc.render.filepath = out; sc.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print("wrote", out)
