"""Detail Decoded: Blender stage. Builds a cut-away construction detail from a spec and renders an assembly animation.
Usage: python3 tools/dd/dd_blender.py <spec.json> <outdir> [fps=24] [samples=12] [scale=0.5]
Writes outdir/f_####.png and outdir/anchors.json (per frame screen position of each layer's label anchor)."""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import lib as L

spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
FPS = int(sys.argv[3]) if len(sys.argv) > 3 else 24; SAMPLES = int(sys.argv[4]) if len(sys.argv) > 4 else 12
SCALE = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
T0, STEP, DROP, HOLD = 1.6, 1.25, 0.55, 3.2
n = len(spec["layers"]); DUR = T0 + n * STEP + HOLD
NF = int(DUR * FPS)

sc = L.reset()
WB = os.environ.get("DD_ENGINE", "workbench") == "workbench"
TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tex")
if WB:
    w = bpy.data.worlds.new("W"); sc.world = w; w.color = (0.012, 0.014, 0.02)
else: L.world_sky(sun_elev=38, sun_rot=200, strength=0.55)
M = L.materials()
def texmat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(TEX, name + ".png"))
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.85
    nt.nodes.active = t; return m
def brickmat():
    m = bpy.data.materials.new("brickpat"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexBrick"); t.inputs["Color1"].default_value = (0.62, 0.27, 0.16, 1); t.inputs["Color2"].default_value = (0.52, 0.21, 0.12, 1)
    t.inputs["Mortar"].default_value = (0.80, 0.77, 0.72, 1); t.inputs["Scale"].default_value = 1.0; t.inputs["Mortar Size"].default_value = 0.012
    t.inputs["Brick Width"].default_value = 0.24; t.inputs["Row Height"].default_value = 0.085
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], t.inputs["Vector"])
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.9
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.35; bump.invert = True
    nt.links.new(t.outputs["Fac"], bump.inputs["Height"]); nt.links.new(bump.outputs[0], b.inputs["Normal"])
    return m
if WB:
    for k in ("brick", "concrete", "concrete_dark", "concrete_light", "floor", "dpc", "soil", "glass", "steel", "rebar", "brick_plain", "tile_white", "granite", "wood", "chem", "pvc"): M[k] = texmat(k)
else:
    M["brick"] = brickmat()
    M["dpc"] = L.mat("dpc", (0.08, 0.10, 0.14), 0.35, noise=0.2, scale=40, emit=((1.0, 0.62, 0.10), 0.0))
    M["floor"] = L.mat("floor", (0.78, 0.74, 0.66), 0.4, noise=0.15, scale=20)
    M["tile_white"] = L.mat("tile_white", (0.50, 0.74, 0.92), 0.18, noise=0.04, scale=20)   # glazed wall tile (dd13)
    M["granite"] = L.mat("granite", (0.66, 0.44, 0.26), 0.25, noise=0.35, scale=60)        # dark skirting (dd13)
    M["wood"] = L.mat("wood", (0.50, 0.30, 0.15), 0.5, noise=0.3, scale=30)                 # timber frame (dd16)
    M["chem"] = L.mat("chem", (0.10, 0.62, 0.48), 0.45, noise=0.25, scale=40)               # chemically treated soil barrier (dd17)
    L.plane(40, 40, L.mat("bg", (0.035, 0.04, 0.05), 0.9), z=-1.01)
# ground line: thin translucent-looking strip at ground level behind the section


lx = spec["len_x"]; objs = []; base_zs = {}
for i, ly in enumerate(spec["layers"]):
    y0, y1 = ly["y"]; z0, z1 = ly["z"]
    xa, xb = ly.get("x", [-lx / 2, lx / 2])
    if ly.get("parts"):
        ps = []
        for (px0, px1, py0, py1, pz0, pz1) in ly["parts"]:
            ps.append(L.box((px0 + px1) / 2, (py0 + py1) / 2, pz0, px1 - px0, py1 - py0, pz1 - pz0, M.get(ly["mat"], M["concrete"]), name=ly["name"]))
        bpy.ops.object.select_all(action="DESELECT")
        for q in ps: q.select_set(True)
        bpy.context.view_layer.objects.active = ps[0]; bpy.ops.object.join(); o = ps[0]; o.name = ly["name"]
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS"); o.select_set(False)
    else:
        o = L.box((xa + xb) / 2, (y0 + y1) / 2, z0, xb - xa, y1 - y0, z1 - z0, M.get(ly["mat"], M["concrete"]), name=ly["name"])
    if ly.get("rot_y") is not None:  # tilted layer (e.g. stair waist slab): rotate about a shared pivot [x, z]
        px, pz = ly.get("pivot", [0.0, 0.0]); sc.cursor.location = (px, 0.0, pz)
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.origin_set(type="ORIGIN_CURSOR"); o.select_set(False)
        o.rotation_euler[1] = math.radians(float(ly["rot_y"]))
    base_z = o.location.z
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=1.0, scale_to_bounds=False, correct_aspect=False); bpy.ops.object.mode_set(mode="OBJECT"); o.select_set(False)
    tl = T0 + i * STEP; f_land = int((tl + DROP) * FPS); f_start = int(tl * FPS)
    o.location.z += 2.6; o.keyframe_insert("location", frame=max(1, f_start))
    o.location.z -= 2.6; o.keyframe_insert("location", frame=f_land)
    for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, "fcurves") else []:
        for kp in fc.keyframe_points: kp.interpolation = "BACK"; kp.easing = "EASE_OUT"
    o.hide_render = True; o.keyframe_insert("hide_render", frame=1)
    o.hide_render = False; o.keyframe_insert("hide_render", frame=max(2, f_start))
    if ly.get("key") and not WB:
        b = o.active_material.node_tree.nodes["Principled BSDF"]; s = b.inputs["Emission Strength"]
        s.default_value = 0.0; s.keyframe_insert("default_value", frame=f_land)
        s.default_value = 2.5; s.keyframe_insert("default_value", frame=f_land + int(0.3 * FPS))
        s.default_value = 0.6; s.keyframe_insert("default_value", frame=f_land + int(1.2 * FPS))
    objs.append((o, ly, f_land)); base_zs[ly['name']] = base_z

cam = L.camera((3.2, -3.6, 1.6), (0, 0, 0.15), float(spec.get("lens", 34)), shift_y=float(spec.get("shift_y", -0.02)))
cam.data.shift_x = float(spec.get("shift_x", 0.16))
tgt = Vector((0.1, 0, float(spec.get("cam_z", 0.35)))); R = float(spec.get("cam_r", 5.0))
for f in range(1, NF + 1, 6):
    A0, A1 = spec.get("cam_a", [-58, -24]); H0, H1 = spec.get("cam_h", [1.2, 2.1])
    u = f / NF; a = math.radians(A0 + (A1 - A0) * u); h = H0 + (H1 - H0) * u
    cam.location = (R * math.cos(a) + tgt.x, R * math.sin(a), h)
    cam.rotation_euler = (tgt - Vector(cam.location)).to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)

sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
sc.render.resolution_x, sc.render.resolution_y = int(1080 * SCALE), int(1920 * SCALE)
sc.cycles.samples = SAMPLES; sc.cycles.time_limit = 0
if WB:
    sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading
    sh.light = "STUDIO"; sh.color_type = "TEXTURE"; sh.show_shadows = True; sh.shadow_intensity = 0.55
    sh.show_cavity = True; sh.cavity_type = "BOTH"; sh.cavity_ridge_factor = 1.2; sh.cavity_valley_factor = 1.0
    sh.show_object_outline = True; sh.object_outline_color = (0.02, 0.02, 0.03)
    sc.display.light_direction = (0.45, -0.35, 0.82); sc.display.shadow_shift = 0.1
    sc.display.render_aa = os.environ.get("DD_AA", "8")
    sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0.0
sc.render.image_settings.file_format = "PNG"
anchors = {}
start = int(os.environ.get("DD_FROM", "1")); only = {int(x) for x in os.environ.get("DD_ONLY", "").split(",") if x}
for f in range(1, NF + 1):
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    row = {}
    for o, ly, fl in objs:
        if not ly.get("label"): continue
        y0, y1 = ly["y"]; z0, z1 = ly["z"]
        xa, xb = ly.get("x", [-lx / 2, lx / 2]); ax = ly.get("ax", xb)
        p = Vector((ax, ly.get("ay", (y0 + y1) / 2), ly.get("az", (z0 + z1) / 2))); p.z += o.location.z - base_zs[ly['name']]
        c = world_to_camera_view(sc, cam, p); row[ly["name"]] = [round(c.x, 4), round(1 - c.y, 4)]
    anchors[f] = row
    if (not only or f in only) and f >= start and not os.path.exists(f"{out}/f_{f:04d}.png"):
        sc.render.filepath = f"{out}/f_{f:04d}.png"; bpy.ops.render.render(write_still=True)
json.dump({"fps": FPS, "nf": NF, "t0": T0, "step": STEP, "drop": DROP, "anchors": anchors}, open(f"{out}/anchors.json", "w"))
print("DONE", NF)
