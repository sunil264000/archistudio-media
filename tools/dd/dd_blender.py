"""Detail Decoded: Blender stage. Builds a cut-away construction detail from a spec and renders an assembly animation.
Usage: python3 tools/dd/dd_blender.py <spec.json> <outdir> [fps=24] [samples=12] [scale=0.5]
Writes outdir/f_####.png and outdir/anchors.json (per frame screen position of each layer's label anchor).
Engines (env DD_ENGINE or spec "engine"): "studio" = Cycles, studio lights, RGBA frames for the designed backdrop in dd_compose.py
(default for new episodes from Ep 25; run with samples 8, scale 0.75: ~2.7 s a frame on 2 CPUs); "workbench" = the old fast look; "cycles" = first sky version."""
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
ENG = os.environ.get("DD_ENGINE") or spec.get("engine", "workbench"); WB = ENG == "workbench"; ST = ENG == "studio"
TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tex")
if WB:
    w = bpy.data.worlds.new("W"); sc.world = w; w.color = (0.012, 0.014, 0.02)
elif ST:
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; bgn = w.node_tree.nodes["Background"]
    bgn.inputs[0].default_value = (0.55, 0.65, 0.85, 1); bgn.inputs[1].default_value = 0.55
else: L.world_sky(sun_elev=38, sun_rot=200, strength=0.55)
M = {} if ST else L.materials()
def texmat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(TEX, name + ".png"))
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.85
    nt.nodes.active = t; return m
# studio engine: roughness, metallic, brightness gain per texture
PROP = {"steel": (0.35, 0.9, 1.3), "rebar": (0.55, 0.35, 1.25), "glass": (0.05, 0.0, 1.1), "water": (0.08, 0.0, 1.15), "tile_white": (0.18, 0.0, 1.1), "granite": (0.25, 0.0, 1.35),
        "pvc": (0.35, 0.0, 1.15), "wood": (0.55, 0.0, 1.3), "dpc": (0.45, 0.0, 1.5), "gravel": (0.8, 0.0, 1.25), "soil": (0.95, 0.0, 1.5), "soil_brown": (0.95, 0.0, 0.85), "sand": (0.95, 0.0, 1.0), "brick": (0.85, 0.0, 1.15)}
def studiomat(name, key=False):
    tag = name + ("_key" if key else "")
    if tag in M: return M[tag]
    f = os.path.join(TEX, name + ".png"); f = f if os.path.exists(f) else os.path.join(TEX, "concrete.png")
    m = bpy.data.materials.new(tag); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f, check_existing=True)
    r, me, gain = PROP.get(name, (0.85, 0.0, 1.2))
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Value"].default_value = gain; hs.inputs["Saturation"].default_value = 1.08
    nt.links.new(t.outputs["Color"], hs.inputs["Color"]); nt.links.new(hs.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = me
    bw = nt.nodes.new("ShaderNodeRGBToBW"); bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; bp.inputs["Distance"].default_value = 0.01
    nt.links.new(t.outputs["Color"], bw.inputs[0]); nt.links.new(bw.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    if key: nt.links.new(hs.outputs["Color"], b.inputs["Emission Color"])   # key layers glow in their own colour for a moment when they land
    M[tag] = m; return m
def stonemat(name, cols):
    """stones: every stone gets its own tone (random per mesh island)"""
    if name in M: return M[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    ge = nt.nodes.new("ShaderNodeNewGeometry"); cr = nt.nodes.new("ShaderNodeValToRGB"); el = cr.color_ramp.elements
    while len(el) < len(cols): el.new(0.5)
    for k, c in enumerate(cols): el[k].position = k / (len(cols) - 1); el[k].color = (*c, 1)
    nt.links.new(ge.outputs["Random Per Island"], cr.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 38; mx = nt.nodes.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 0.35
    nt.links.new(cr.outputs[0], mx.inputs[1]); nt.links.new(nz.outputs["Fac"], mx.inputs[2]); nt.links.new(mx.outputs[0], b.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.3; bp.inputs["Distance"].default_value = 0.01; nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = 0.88; M[name] = m; return m
STONE = {"boulder": [(0.30, 0.29, 0.28), (0.46, 0.43, 0.39), (0.36, 0.33, 0.29), (0.55, 0.52, 0.47)], "pebble": [(0.50, 0.45, 0.38), (0.66, 0.60, 0.50), (0.42, 0.40, 0.37), (0.74, 0.69, 0.60)],
         "rubble": [(0.42, 0.30, 0.22), (0.52, 0.40, 0.30), (0.36, 0.30, 0.26)]}
def cyl(c, mt, name):
    """round bar / pipe: [x0, y0, z0, x1, y1, z1, radius]"""
    p0, p1 = Vector(c[0:3]), Vector(c[3:6]); d = p1 - p0
    bpy.ops.mesh.primitive_cylinder_add(vertices=int(c[7]) if len(c) > 7 else 14, radius=c[6], depth=d.length, location=(p0 + p1) / 2)
    o = bpy.context.object; o.name = name; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    for f_ in o.data.polygons: f_.use_smooth = len(f_.vertices) == 4
    o.data.materials.append(mt); return o
def stones(cfg, mt, name):
    """packed stones inside a box: {"box": [x0, x1, y0, y1, z0, z1], "r": [rmin, rmax], "seed": n, "fill": tries}"""
    import random, bmesh
    rnd = random.Random(cfg.get("seed", 1)); x0, x1, y0, y1, z0, z1 = cfg["box"]; r0, r1 = cfg["r"]
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0); base = [v.co.copy() for v in bm.verts]; bm.verts.index_update(); faces = [[v.index for v in f_.verts] for f_ in bm.faces]; bm.free()
    pts = []; grid = {}; cs = 2 * r1
    for _ in range(int(cfg.get("fill", 9000))):
        r = rnd.uniform(r0, r1); c = Vector((rnd.uniform(x0 + r * 0.8, x1 - r * 0.8), rnd.uniform(y0 + r * 0.55, y1 - r * 0.8), rnd.uniform(z0 + r * 0.8, z1 - r * 0.7))); k = tuple(int(math.floor(v / cs)) for v in c)
        if any((c - q).length < 0.80 * (r + rq) for i_ in (-1, 0, 1) for j_ in (-1, 0, 1) for l_ in (-1, 0, 1) for q, rq in grid.get((k[0] + i_, k[1] + j_, k[2] + l_), [])): continue
        grid.setdefault(k, []).append((c, r)); pts.append((c, r))
    from mathutils import Euler
    V, Fc = [], []
    for c, r in pts:
        e = Euler((rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3))).to_matrix(); sx, sy_, sz = rnd.uniform(0.95, 1.2), rnd.uniform(0.85, 1.05), rnd.uniform(0.72, 0.95)
        ph = [rnd.uniform(0, 6.3) for _ in range(3)]; n0 = len(V)
        for v in base:
            k_ = 1 + 0.09 * math.sin(3.1 * v.x + ph[0]) + 0.08 * math.sin(3.7 * v.y + ph[1]) + 0.07 * math.sin(4.3 * v.z + ph[2])
            V.append(tuple(c + e @ Vector((v.x * sx, v.y * sy_, v.z * sz)) * (r * k_)))
        Fc += [[i_ + n0 for i_ in f_] for f_ in faces]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], Fc); me.update()
    for f_ in me.polygons: f_.use_smooth = True
    me.materials.append(mt); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); print("STONES", name, len(pts)); return o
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
    for k in ("brick", "concrete", "concrete_dark", "concrete_light", "floor", "dpc", "soil", "glass", "steel", "rebar", "brick_plain", "tile_white", "granite", "wood", "chem", "pvc", "gravel", "soil_brown", "water"): M[k] = texmat(k)
elif not ST:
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
    mt = (stonemat(ly["mat"], STONE[ly["mat"]]) if ly["mat"] in STONE else studiomat(ly["mat"], bool(ly.get("key")))) if ST else M.get(ly["mat"], M.get("concrete"))
    if ly.get("parts") or ly.get("cyls") or ly.get("stones"):
        ps = [cyl(c, mt, ly["name"]) for c in ly.get("cyls", [])] + ([stones(ly["stones"], mt, ly["name"])] if ly.get("stones") else [])
        for (px0, px1, py0, py1, pz0, pz1) in ly.get("parts", []):
            ps.append(L.box((px0 + px1) / 2, (py0 + py1) / 2, pz0, px1 - px0, py1 - py0, pz1 - pz0, mt, name=ly["name"]))
        bpy.ops.object.select_all(action="DESELECT")
        for q in ps: q.select_set(True)
        bpy.context.view_layer.objects.active = ps[0]
        if len(ps) > 1: bpy.ops.object.join()
        o = ps[0]; o.name = ly["name"]
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS"); o.select_set(False)
    else:
        o = L.box((xa + xb) / 2, (y0 + y1) / 2, z0, xb - xa, y1 - y0, z1 - z0, mt, name=ly["name"])
    if ly.get("rot_y") is not None:  # tilted layer (e.g. stair waist slab): rotate about a shared pivot [x, z]
        px, pz = ly.get("pivot", [0.0, 0.0]); sc.cursor.location = (px, 0.0, pz)
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.origin_set(type="ORIGIN_CURSOR"); o.select_set(False)
        o.rotation_euler[1] = math.radians(float(ly["rot_y"]))
    base_z = o.location.z
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=1.0, scale_to_bounds=False, correct_aspect=False); bpy.ops.object.mode_set(mode="OBJECT"); o.select_set(False)
    if ST and ly.get("parts") or ST and not (ly.get("cyls") or ly.get("stones")):
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = float(spec.get("bevel", 0.004)); bv.segments = 2; bv.limit_method = "ANGLE"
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
        s.default_value = 0.85 if ST else 2.5; s.keyframe_insert("default_value", frame=f_land + int(0.3 * FPS))
        s.default_value = 0.12 if ST else 0.6; s.keyframe_insert("default_value", frame=f_land + int(1.2 * FPS))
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
if ST:
    A0, A1 = spec.get("cam_a", [-58, -24]); am = math.radians((A0 + A1) / 2)
    lo = min(min(p[4] for p in ly["parts"]) if ly.get("parts") else ly["z"][0] for ly in spec["layers"])
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, lo - 0.002)); bpy.context.object.is_shadow_catcher = True
    def area(da, r, z, size, power, col):
        d = bpy.data.lights.new("a", "AREA"); d.size = size; d.energy = power * (R / 3.8) ** 2; d.color = col; o = bpy.data.objects.new("a", d); sc.collection.objects.link(o)
        q = r * R / 3.8; o.location = (q * math.cos(am + math.radians(da)) + tgt.x, q * math.sin(am + math.radians(da)), z * R / 3.8 + tgt.z)
        o.rotation_euler = (tgt - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()
    area(-48, 4.2, 3.8, 1.6, 420, (1.0, 0.93, 0.84)); area(60, 4.5, 2.2, 3.0, 130, (0.75, 0.86, 1.0)); area(170, 4.0, 3.2, 1.6, 300, (1.0, 0.86, 0.62))   # warm key, cool fill, warm rim
    sc.render.engine = "CYCLES"; cy = sc.cycles; cy.samples = SAMPLES; cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.denoising_quality = "BALANCED"; cy.denoising_prefilter = "FAST"
    cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.caustics_reflective = False; cy.caustics_refractive = False; cy.use_light_tree = False
    cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.05
    sc.render.film_transparent = True; sc.render.image_settings.color_mode = "RGBA"; sc.render.use_persistent_data = True
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = float(spec.get("exposure", 0.25))
    sc.render.use_border = True; sc.render.use_crop_to_border = False
def region():
    """screen box around everything visible (plus room for the soft shadow): only this part of the frame is rendered"""
    xs, ys = [], []
    for o, ly, fl in objs:
        if o.hide_render: continue
        for c in o.bound_box:
            q = world_to_camera_view(sc, cam, o.matrix_world @ Vector(c)); xs.append(q.x); ys.append(q.y)
    if not xs: return [0.0, 0.05, 0.0, 0.05]
    b = [max(0, min(xs) - 0.07), min(1, max(xs) + 0.13), max(0, min(ys) - 0.07), min(1, max(ys) + 0.03)]
    return b if b[1] > b[0] + 0.01 and b[3] > b[2] + 0.01 else [0.0, 0.05, 0.0, 0.05]
borders = {}
anchors = {}
start = int(os.environ.get("DD_FROM", str(int(T0 * FPS)) if ST else "1"));   # studio: frames before T0 are never used by the compose step
stop = int(os.environ.get("DD_TO", "99999")); only = {int(x) for x in os.environ.get("DD_ONLY", "").split(",") if x}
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
    if ST:
        borders[f] = [round(v, 4) for v in region()]
        sc.render.border_min_x, sc.render.border_max_x, sc.render.border_min_y, sc.render.border_max_y = borders[f]
    if (not only or f in only) and start <= f <= stop and not os.path.exists(f"{out}/f_{f:04d}.png"):
        sc.render.filepath = f"{out}/f_{f:04d}.png"; bpy.ops.render.render(write_still=True)
json.dump({"fps": FPS, "nf": NF, "t0": T0, "step": STEP, "drop": DROP, "engine": ENG, "borders": borders, "anchors": anchors}, open(f"{out}/anchors.json", "w"))
print("DONE", NF)
