"""Building in 30 (b30): Blender stage. Builds a landmark massing model (tools/r3d/scenes.py or tools/b30/models.py)
and renders a slow camera orbit with the Workbench engine (fast, clean 'architect's model' look, transparent sky).
Usage: python3 tools/b30/b30_blender.py <spec.json> <outdir> [fps=24] [scale=0.75]
Env: B30_ONLY=1,100 (test frames)  B30_FROM=n (resume / second process)  B30_TO=n
Spec keys used: scene, orbit {target [x,y,z], r, h0, h1, a0, a1 (deg), lens0, lens1}, dur."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "r3d")); sys.path.insert(0, HERE)
import bpy
from mathutils import Vector
import lib as L
import scenes as S
try:
    import models as BM; S.SCENES.update(BM.SCENES)
except ImportError: pass

spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
FPS = int(sys.argv[3]) if len(sys.argv) > 3 else 24; SCALE = float(sys.argv[4]) if len(sys.argv) > 4 else 0.75
DUR = float(spec.get("dur", 26)); NF = int(DUR * FPS)
sc = L.reset(); M = L.materials()
S.SCENES[spec["scene"]](M)
# workbench uses the viewport colour: copy the Principled base colour into diffuse_color
for m in bpy.data.materials:
    try:
        b = m.node_tree.nodes["Principled BSDF"]; c = list(b.inputs["Base Color"].default_value)
        m.diffuse_color = (c[0], c[1], c[2], 1.0); m.roughness = 0.6
    except Exception: pass
PAL = {"concrete": (0.80, 0.78, 0.74), "concrete_dark": (0.62, 0.61, 0.58), "paving": (0.52, 0.51, 0.48), "grass": (0.30, 0.42, 0.20),
       "water": (0.22, 0.42, 0.52), "tree": (0.20, 0.38, 0.14), "glass": (0.16, 0.20, 0.24), "brick": (0.66, 0.32, 0.20)}
PAL.update({k: tuple(v) for k, v in spec.get("colors", {}).items()})
for k, col in PAL.items():
    if k in bpy.data.materials: bpy.data.materials[k].diffuse_color = (*col, 1.0)
ob = spec["orbit"]; tgt = Vector(ob["target"])
cam = L.camera((0, -10, 5), tuple(tgt), ob.get("lens0", 30))
def eio(u): return u * u * (3 - 2 * u)
for f in range(1, NF + 1, 4):
    u = eio((f - 1) / max(1, NF - 1))
    a = math.radians(ob["a0"] + (ob["a1"] - ob["a0"]) * u); h = ob["h0"] + (ob["h1"] - ob["h0"]) * u
    r = ob["r"] * (1 + (ob.get("r1", 1.0) - 1) * u)
    cam.location = (tgt.x + r * math.cos(a), tgt.y + r * math.sin(a), h)
    _e = (tgt - Vector(cam.location)).to_track_quat("-Z", "Y").to_euler("XYZ", cam.rotation_euler) if f > 1 else (tgt - Vector(cam.location)).to_track_quat("-Z", "Y").to_euler()
    cam.rotation_euler = _e   # compatible euler: no +-180 yaw flip between keys
    cam.data.lens = ob.get("lens0", 30) + (ob.get("lens1", ob.get("lens0", 30)) - ob.get("lens0", 30)) * u
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f); cam.data.keyframe_insert("lens", frame=f)
cam.data.clip_start = 0.5; cam.data.clip_end = 20000
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
sc.render.resolution_x, sc.render.resolution_y = int(1080 * SCALE), int(1920 * SCALE)
sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading
sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_shadows = True; sh.shadow_intensity = 0.6
sh.show_cavity = True; sh.cavity_type = "BOTH"; sh.cavity_ridge_factor = 1.0; sh.cavity_valley_factor = 1.0
sh.show_object_outline = True; sh.object_outline_color = (0.05, 0.05, 0.06)
sc.display.light_direction = tuple(spec.get("light", (0.55, -0.45, 0.70))); sc.display.shadow_shift = 0.05
sc.display.render_aa = os.environ.get("B30_AA", "5")
sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = float(spec.get("exposure", 0.35))
sc.render.film_transparent = True; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
only = {int(x) for x in os.environ.get("B30_ONLY", "").split(",") if x}
a0 = int(os.environ.get("B30_FROM", "1")); a1 = int(os.environ.get("B30_TO", str(NF)))
for f in range(a0, a1 + 1):
    if only and f not in only: continue
    p = f"{out}/f_{f:04d}.png"
    if os.path.exists(p): continue
    sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
json.dump({"fps": FPS, "nf": NF}, open(f"{out}/meta.json", "w"))
print("DONE", NF)
