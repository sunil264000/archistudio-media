"""ArchiStudio 3D: procedural Blender scenes for Chandigarh landmarks (bpy, Cycles CPU).
Renders stills (1080x1920 or larger) that the v3 composer animates. No paid AI credits.
Models are simplified massing studies, labelled "3D illustration" on screen.
"""
import bpy, bmesh, math, os
from mathutils import Vector

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 48
    sc.cycles.use_denoising = True
    try: sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception: pass
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.film_transparent = False
    try: sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        try: sc.view_settings.view_transform = "Filmic"
        except Exception: pass
    sc.cycles.max_bounces = 4
    sc.cycles.time_limit = 150
    sc.cycles.use_adaptive_sampling = True
    sc.render.use_persistent_data = True
    sc.view_settings.exposure = -0.9
    return sc

def world_sky(sun_elev=18, sun_rot=210, strength=0.45):
    w = bpy.data.worlds.new("W"); bpy.context.scene.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    sky = nt.nodes.new("ShaderNodeTexSky")
    try:
        sky.sky_type = "NISHITA"; sky.sun_elevation = math.radians(sun_elev); sky.sun_rotation = math.radians(sun_rot)
        sky.altitude = 300; sky.air_density = 1.2; sky.dust_density = 2.5
    except Exception: pass
    bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs[1].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(sky.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], out.inputs[0])
    # sun lamp for crisp shadows
    ld = bpy.data.lights.new("Sun", "SUN"); ld.energy = 3.2; ld.angle = math.radians(1.2); ld.color = (1.0, 0.93, 0.82)
    lo = bpy.data.objects.new("Sun", ld); bpy.context.collection.objects.link(lo)
    lo.rotation_euler = (math.radians(90 - sun_elev), 0, math.radians(sun_rot))
    return lo

def mat(name, color, rough=0.8, noise=0.0, scale=6.0, metal=0.0, emit=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if noise:
        tex = nt.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value = scale; tex.inputs["Detail"].default_value = 8
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].color = (*[c * (1 - noise) for c in color], 1); ramp.color_ramp.elements[1].color = (*[min(1, c * (1 + noise * 0.5)) for c in color], 1)
        nt.links.new(tex.outputs["Fac"], ramp.inputs[0]); nt.links.new(ramp.outputs[0], b.inputs["Base Color"])
        bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.15
        nt.links.new(tex.outputs["Fac"], bump.inputs["Height"]); nt.links.new(bump.outputs[0], b.inputs["Normal"])
    if emit:
        b.inputs["Emission Color"].default_value = (*emit[0], 1); b.inputs["Emission Strength"].default_value = emit[1]
    return m

CONCRETE = None
def materials():
    global CONCRETE
    M = {
        "concrete": mat("concrete", (0.62, 0.60, 0.56), 0.85, noise=0.35, scale=18),
        "concrete_dark": mat("concrete_dark", (0.40, 0.39, 0.37), 0.9, noise=0.3, scale=14),
        "glass": mat("glass", (0.05, 0.08, 0.10), 0.08, metal=0.2),
        "grass": mat("grass", (0.10, 0.20, 0.06), 0.95, noise=0.4, scale=40),
        "paving": mat("paving", (0.30, 0.29, 0.27), 0.9, noise=0.25, scale=60),
        "water": mat("water", (0.05, 0.12, 0.15), 0.03, metal=0.1),
        "red": mat("red", (0.70, 0.10, 0.07), 0.6), "yellow": mat("yellow", (0.85, 0.62, 0.08), 0.6),
        "green": mat("green", (0.10, 0.42, 0.22), 0.6), "blue": mat("blue", (0.10, 0.22, 0.55), 0.6),
        "brick": mat("brick", (0.55, 0.22, 0.13), 0.9, noise=0.35, scale=30),
        "tree": mat("tree", (0.10, 0.22, 0.07), 0.9, noise=0.5, scale=8),
        "gold": mat("gold", (1.0, 0.72, 0.18), 0.35, metal=0.8),
    }
    CONCRETE = M["concrete"]; return M

def add(obj, m=None):
    if m is not None:
        obj.data.materials.clear(); obj.data.materials.append(m)
    return obj

def box(x, y, z, sx, sy, sz, m=None, name="box"):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + sz / 2))
    o = bpy.context.active_object; o.scale = (sx, sy, sz); o.name = name
    bpy.ops.object.transform_apply(scale=True)
    return add(o, m)

def cyl(x, y, z, r, h, m=None, verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=verts, location=(x, y, z + h / 2))
    return add(bpy.context.active_object, m)

def hyperboloid(x, y, z, r_bot, r_waist, r_top, h, m=None, seg=64, rings=24, slant=0.0):
    me = bpy.data.meshes.new("hyp"); bm = bmesh.new(); rows = []
    for i in range(rings + 1):
        t = i / rings; zz = h * t
        # quadratic profile through bottom, waist(0.55), top
        a = r_bot; c = r_top; b = r_waist; tw = 0.6
        r = (a * (1 - t / tw) ** 2 + b * (1 - (1 - t / tw) ** 2)) if t <= tw else (b + (c - b) * ((t - tw) / (1 - tw)) ** 2)
        cx = slant * t * h
        rows.append([bm.verts.new((cx + r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), zz)) for k in range(seg)])
    for i in range(rings):
        for k in range(seg):
            bm.faces.new((rows[i][k], rows[i][(k + 1) % seg], rows[i + 1][(k + 1) % seg], rows[i + 1][k]))
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("hyperboloid", me); bpy.context.collection.objects.link(o); o.location = (x, y, z)
    mod = o.modifiers.new("s", "SOLIDIFY"); mod.thickness = 0.4
    for p in me.polygons: p.use_smooth = True
    return add(o, m)

def plane(sx, sy, m=None, z=0.0, x=0, y=0):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, z)); o = bpy.context.active_object
    o.scale = (sx, sy, 1); bpy.ops.object.transform_apply(scale=True); return add(o, m)

def tree(x, y, h=9, r=3.5, m=None, trunk=None):
    cyl(x, y, 0, 0.25, h * 0.45, trunk)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r, location=(x, y, h * 0.45 + r * 0.7))
    o = bpy.context.active_object; o.scale = (1, 1, 0.85)
    d = o.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new("tn", "CLOUDS"); tx.noise_scale = 1.2; d.texture = tx; d.strength = 0.9
    return add(o, m)

def camera(loc, target, lens=24, shift_y=0.0):
    cd = bpy.data.cameras.new("Cam"); cd.lens = lens; cd.shift_y = shift_y; cd.clip_end = 200000
    co = bpy.data.objects.new("Cam", cd); bpy.context.collection.objects.link(co); co.location = loc
    d = Vector(target) - Vector(loc); co.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = co; return co

def render(path, w=1080, h=1920, samples=48):
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = w, h; sc.cycles.samples = samples
    sc.render.filepath = path; sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
    bpy.ops.render.render(write_still=True)
