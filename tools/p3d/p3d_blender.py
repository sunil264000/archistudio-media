"""Plan to 3D (p3d): Blender stage. A floor plan draws itself (walls as ink lines seen from above), the walls extrude
to 3D (doors/windows with lintels and sills), furniture pops in, then the camera flies down and walks in.
Usage: python3 tools/p3d/p3d_blender.py <spec.json> <outdir> [fps=24] [scale=0.75]
Env: P3D_ONLY=1,100  P3D_FROM=n  P3D_TO=n
Spec: walls [[x0,y0,x1,y1,thick,[[pos,width,type],...]]] (type door|window|vent|open|glass), lift (m, house on stilts), parapets [[x0,y0,x1,y1,t,h]],
rooms [{name,label,x0,y0,x1,y1}], furniture [[x,y,z,sx,sy,sz,colour]], cam [[t,[x,y,z],[tx,ty,tz],lens]],
times {draw0, draw1, ext0, ext1, furn}, dur. Writes f_####.png (transparent sky) + anchors.json (room label anchors)."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "r3d"))
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import lib as L

spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
FPS = int(sys.argv[3]) if len(sys.argv) > 3 else 24; SCALE = float(sys.argv[4]) if len(sys.argv) > 4 else 0.75
DUR = float(spec.get("dur", 22)); NF = int(DUR * FPS); T = spec["times"]; HW = float(spec.get("wall_h", 3.0))
sc = L.reset()
def wm(name, col):
    m = bpy.data.materials.new(name); m.diffuse_color = (*col, 1.0); return m
INK, WALL = (0.06, 0.08, 0.12), tuple(spec.get("wall_col", (0.93, 0.91, 0.87)))
paper = wm("paper", (0.90, 0.90, 0.87)); floor = wm("floor", tuple(spec.get("floor_col", (0.74, 0.66, 0.55))))
wetfloor = wm("wet", (0.62, 0.70, 0.74)); glass = wm("glass", (0.35, 0.55, 0.65)); grass = wm("grass", (0.36, 0.48, 0.24))
if "glass_alpha" in spec:                     # see-through glazing (glass box houses)
    glass.diffuse_color = (0.55, 0.75, 0.85, float(spec["glass_alpha"])); glass.surface_render_method = "BLENDED"
gp = L.plane(400, 400, grass, z=-0.02)
pp = L.plane(spec["W"] + 40, spec["D"] + 40, paper, z=-0.01, x=spec["W"] / 2, y=spec["D"] / 2)
def fr(t): return max(1, int(round(t * FPS)))
wallmats = []
def wallmat(i):
    m = wm(f"wall{i}", INK)
    m.keyframe_insert("diffuse_color", frame=fr(T["ext0"]))
    m.diffuse_color = (*WALL, 1.0); m.keyframe_insert("diffuse_color", frame=fr(T["ext0"] + 0.9)); return m
def seg_boxes(length, t, parts):
    """parts: list of (s0, s1, z0, z1) along the wall's local x"""
    return [(s0, s1, z0, z1) for (s0, s1, z0, z1) in parts if s1 - s0 > 1e-3 and z1 - z0 > 1e-3]
def make_wall(i, x0, y0, x1, y1, t, ops, h=HW, kind="wall"):
    length = math.hypot(x1 - x0, y1 - y0); ang = math.atan2(y1 - y0, x1 - x0)
    parts, s = [], 0.0
    for (pos, w, ty) in sorted(ops or [], key=lambda o: o[0]):
        parts.append((s, pos, 0, h))
        if ty == "door": parts.append((pos, pos + w, 2.1, h))
        elif ty == "window": parts += [(pos, pos + w, 0, 0.9), (pos, pos + w, 2.1, h)]
        elif ty == "vent": parts += [(pos, pos + w, 0, 1.8), (pos, pos + w, 2.4, h)]
        # "glass": full-height glazing, no wall above or below (glass box houses)
        s = pos + w
    parts.append((s, length, 0, h))
    # extend each end by t/2 so corners close
    objs = []
    m = wallmat(i)
    for (s0, s1, z0, z1) in seg_boxes(length, t, parts):
        a = s0 - (t / 2 if s0 == 0 else 0); b = s1 + (t / 2 if abs(s1 - length) < 1e-6 else 0)
        bpy.ops.mesh.primitive_cube_add(size=1, location=((a + b) / 2, 0, (z0 + z1) / 2)); o = bpy.context.active_object
        o.scale = (b - a, t, z1 - z0); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); objs.append(o)
    for (pos, w, ty) in ops or []:
        if ty == "window":
            bpy.ops.mesh.primitive_cube_add(size=1, location=(pos + w / 2, 0, 1.5)); g = bpy.context.active_object
            g.scale = (w, 0.03, 1.2); bpy.ops.object.transform_apply(scale=True); g.data.materials.append(glass); objs.append(g)
        elif ty == "glass":
            bpy.ops.mesh.primitive_cube_add(size=1, location=(pos + w / 2, 0, h / 2)); g = bpy.context.active_object
            g.scale = (w, max(0.03, t * 0.6), h); bpy.ops.object.transform_apply(scale=True); g.data.materials.append(glass); objs.append(g)
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); o = bpy.context.active_object
    o.location = (x0, y0, 0); o.rotation_euler[2] = ang
    return o, length
walls = spec["walls"] + [w[:5] + [[]] for w in []]
allw = [(w, "wall") for w in spec["walls"]] + [(p, "parapet") for p in spec.get("parapets", [])]
nW = len(allw); D0, D1, E0, E1 = T["draw0"], T["draw1"], T["ext0"], T["ext1"]
for i, (w, kind) in enumerate(allw):
    if kind == "wall": x0, y0, x1, y1, t, ops = w; h = HW
    else: x0, y0, x1, y1, t, h = w; ops = []
    o, length = make_wall(i, x0, y0, x1, y1, t, ops, h=h, kind=kind)
    td = D0 + (D1 - D0 - 0.45) * i / max(1, nW - 1)          # draw-on: grows along its length
    te = E0 + (E1 - E0 - 1.0) * i / max(1, nW - 1)           # extrude: rises from a flat line
    flat = 0.02 / h
    o.scale = (0.001, 1, flat); o.keyframe_insert("scale", frame=fr(td))
    o.scale = (1, 1, flat); o.keyframe_insert("scale", frame=fr(td + 0.45))
    o.keyframe_insert("scale", frame=fr(te))
    o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=fr(te + 1.0))
    o.hide_render = True; o.keyframe_insert("hide_render", frame=1); o.hide_render = False; o.keyframe_insert("hide_render", frame=max(2, fr(td)))
# room floors appear with the extrusion
for r in spec["rooms"]:
    m = wetfloor if r.get("wet") else floor
    o = L.plane(r["x1"] - r["x0"], r["y1"] - r["y0"], m, z=0.0, x=(r["x0"] + r["x1"]) / 2, y=(r["y0"] + r["y1"]) / 2)
    o.hide_render = True; o.keyframe_insert("hide_render", frame=1); o.hide_render = False; o.keyframe_insert("hide_render", frame=fr(E0 + 0.6))
# furniture pops in
for k, f in enumerate(spec.get("furniture", [])):
    x, y, z, sx, sy, sz, col = f
    o = L.box(x, y, z, sx, sy, sz, wm(f"furn{k}", tuple(col)), name=f"furn{k}")
    sc.cursor.location = (x, y, z); bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR"); o.select_set(False)
    tf = T["furn"] + 0.06 * k
    o.scale = (1, 1, 0.001); o.keyframe_insert("scale", frame=fr(tf)); o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=fr(tf + 0.35))
    o.hide_render = True; o.keyframe_insert("hide_render", frame=1); o.hide_render = False; o.keyframe_insert("hide_render", frame=fr(tf))
# lift: the whole house stands on stilts this high above the ground (furniture z < 0 reaches the ground)
LIFT = float(spec.get("lift", 0.0))
if LIFT:
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o not in (gp, pp): o.location.z += LIFT
# camera path
cam = L.camera((0, -10, 30), (4, 4, 0), 30)
cam.data.clip_start = 0.05; cam.data.clip_end = 2000
for (t, loc, tgt, lens) in spec["cam"]:
    cam.location = loc; cam.data.lens = lens
    if abs(loc[0] - tgt[0]) < 1e-3 and abs(loc[1] - tgt[1]) < 1e-3: cam.rotation_euler = (0, 0, 0)   # straight down, north up
    else: cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=fr(t)); cam.keyframe_insert("rotation_euler", frame=fr(t)); cam.data.keyframe_insert("lens", frame=fr(t))
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
sc.render.resolution_x, sc.render.resolution_y = int(1080 * SCALE), int(1920 * SCALE)
sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading
sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_shadows = True; sh.shadow_intensity = 0.5
sh.show_cavity = True; sh.cavity_type = "BOTH"; sh.show_object_outline = True; sh.object_outline_color = (0.05, 0.05, 0.06)
sc.display.light_direction = (0.5, -0.4, 0.75); sc.display.render_aa = os.environ.get("P3D_AA", "5")
sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = float(spec.get("exposure", 0.55))
sc.render.film_transparent = True; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
only = {int(x) for x in os.environ.get("P3D_ONLY", "").split(",") if x}
a0 = int(os.environ.get("P3D_FROM", "1")); a1 = int(os.environ.get("P3D_TO", str(NF))); anchors = {}
for f in range(1, NF + 1):
    sc.frame_set(f); row = {}
    for r in spec["rooms"]:
        if not r.get("label"): continue
        c = world_to_camera_view(sc, cam, Vector(((r["x0"] + r["x1"]) / 2, (r["y0"] + r["y1"]) / 2, 0.05 + LIFT)))
        row[r["name"]] = [round(c.x, 4), round(1 - c.y, 4), round(c.z, 2)]
    anchors[f] = row
    if (only and f not in only) or f < a0 or f > a1: continue
    p = f"{out}/f_{f:04d}.png"
    if os.path.exists(p): continue
    sc.render.filepath = p; bpy.ops.render.render(write_still=True)
json.dump({"fps": FPS, "nf": NF, "anchors": anchors}, open(f"{out}/anchors.json", "w"))
print("DONE", NF)
