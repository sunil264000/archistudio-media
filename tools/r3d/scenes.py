"""Landmark scenes. Usage: python3 tools/r3d/scenes.py <scene> <out.jpg> [view] [samples]
Scenes: palace, highcourt, secretariat, openhand, shadows, sector, capitol
Views select camera presets per scene (hero, low, aerial, detail)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import bpy
from lib import *

def ground(M, size=80000):
    plane(size, size, M["grass"], z=0)

def fins(x0, y0, z0, length, height, axis="x", pitch=2.2, depth=1.6, thick=0.25, m=None, levels=None):
    """brise-soleil: vertical fins + horizontal slabs on a facade line"""
    n = int(length / pitch)
    for i in range(n + 1):
        p = i * pitch
        if axis == "x": box(x0 + p, y0 - depth / 2, z0, thick, depth, height, m)
        else: box(x0 - depth / 2, y0 + p, z0, depth, thick, height, m)
    for lz in (levels or [z0 + k * 3.6 for k in range(int(height / 3.6) + 1)]):
        if axis == "x": box(x0 + length / 2, y0 - depth / 2, lz, length, depth, 0.25, m)
        else: box(x0 - depth / 2, y0 + length / 2, lz, depth, length, 0.25, m)

def palace(M):
    ground(M)
    plane(140, 60, M["water"], z=0.05, x=0, y=-95)          # reflecting pool
    plane(200, 30, M["paving"], z=0.04, x=0, y=-55)
    C, D = M["concrete"], M["concrete_dark"]
    box(0, 0, 0, 84, 84, 17, C, "block")                     # main block
    box(0, 0, 0, 78, 78, 16.6, M["glass"])
    fins(-42, -42, 0, 84, 17, "x", m=D); fins(-42, -42, 0, 84, 17, "y", m=D)
    fins(-42, 42 + 1.6, 0, 84, 17, "x", m=D); fins(42 + 1.6, -42, 0, 84, 17, "y", m=D)
    # portico: upturned canopy (gutter) on blade columns
    import bmesh
    me = bpy.data.meshes.new("canopy"); bm = bmesh.new(); W2, Dp = 42, 14; segs = 24; rows = []
    for j in range(2):
        yy = -42 - 16 + j * 16
        row = []
        for k in range(segs + 1):
            x = -W2 + 2 * W2 * k / segs; z = 22 + 5.5 * (abs(x) / W2) ** 1.8 + 3.5 * (1 - j)   # upturned ends, scoop
            row.append(bm.verts.new((x, yy, z)))
        rows.append(row)
    for k in range(segs): bm.faces.new((rows[0][k], rows[0][k + 1], rows[1][k + 1], rows[1][k]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("canopy", me); bpy.context.collection.objects.link(o)
    o.modifiers.new("s", "SOLIDIFY").thickness = 1.2; add(o, C)
    for k in range(8):
        x = -36 + k * 10.3; box(x, -50, 0, 0.9, 9, 22, C)       # blade columns
    box(0, -42.2, 0, 8, 0.6, 8, M["yellow"]); box(0, -42.25, 0, 4, 0.6, 8, M["red"])   # enamel door hint
    hyperboloid(-8, 6, 17, 17, 13, 15, 22, C, slant=0.0)       # assembly chamber tower
    cut = box(-8, 6, 38.5, 40, 40, 3, M["concrete"]); cut.rotation_euler = (0, math.radians(-14), 0)
    bpy.ops.object.select_all(action="DESELECT")
    # pyramid (council chamber)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=11, radius2=0, depth=11, location=(20, 18, 17 + 5.5))
    p = bpy.context.active_object; p.rotation_euler[2] = math.radians(45); add(p, C)
    for i in range(14): tree(-120 + i * 18, 70 + (i % 2) * 8, 10, 4, M["tree"], D)
    return {"hero": ((78, -128, 34), (-4, 0, 20), 34), "low": ((30, -120, 2.5), (0, -30, 22), 20),
            "aerial": ((180, -200, 140), (0, 0, 10), 35), "detail": ((-30, -95, 8), (-8, 6, 30), 40)}

def highcourt(M):
    ground(M); plane(220, 50, M["water"], z=0.05, y=-80)
    C, D = M["concrete"], M["concrete_dark"]
    box(0, 0, 0, 160, 40, 18, D); box(0, -0.5, 0, 156, 39, 17.5, M["glass"])
    fins(-80, -20, 0, 160, 18, "x", pitch=3.0, depth=2.4, m=C)
    # parasol roof: row of shallow vaults
    for i in range(11):
        x = -75 + i * 15; bpy.ops.mesh.primitive_cylinder_add(radius=8, depth=46, vertices=32, location=(x, 0, 24), rotation=(math.radians(90), 0, 0))
        v = bpy.context.active_object; v.scale = (1, 0.35, 1); add(v, C)
    box(0, 0, 21, 166, 46, 1.2, C)
    for x, m in ((-6, M["green"]), (0, M["yellow"]), (6, M["red"])):   # three coloured pylons
        box(x, -22, 0, 3.2, 3.2, 24, m)
    for i in range(10): tree(-110 + i * 24, 60, 10, 4.5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((52, -112, 9), (0, 0, 15), 34), "low": ((8, -60, 2), (0, -20, 22), 18),
            "aerial": ((150, -220, 130), (0, 0, 8), 32), "detail": ((-14, -50, 4), (0, -22, 18), 35)}

def secretariat(M):
    ground(M, 1400); C, D = M["concrete"], M["concrete_dark"]
    L = 254; box(0, 0, 0, L, 20, 32, D); box(0, -0.4, 0, L - 2, 19.5, 31.5, M["glass"])
    fins(-L / 2, -10, 0, L, 32, "x", pitch=3.6, depth=1.8, m=C)
    for zr in (8, 16, 24):
        box(-L / 2 - 6, -5, zr - 4, 10, 10, 4, C)            # ramp tower hint
    box(-L / 2 - 6, -5, 0, 12, 12, 32, C)
    for i in range(16): tree(-200 + i * 26, -60 - (i % 2) * 10, 11, 5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((-45, -105, 5), (35, 0, 16), 22), "low": ((-150, -80, 3), (60, 0, 20), 18),
            "aerial": ((-50, -190, 85), (30, 0, 6), 22), "detail": ((-110, -40, 12), (-80, 0, 18), 35)}

def hills(M, y=1800, n=14, seed=5):
    import random; random.seed(seed)
    hm = M.get("hill") or mat("hill", (0.16, 0.22, 0.17), 0.95, noise=0.5, scale=3)
    M["hill"] = hm
    for i in range(n):
        x = -3000 + i * 460 + random.uniform(-120, 120); r = random.uniform(380, 650)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(x, y + random.uniform(0, 300), -r * 0.55))
        o = bpy.context.object; o.scale = (r * 1.4, r, r * random.uniform(0.75, 1.0)); add(o, hm)

def openhand(M):
    ground(M); plane(90, 90, mat("pav2", (0.36, 0.33, 0.29), 0.9, noise=0.3, scale=40), z=0.04)
    D = M["concrete_dark"]
    steel = mat("steel", (0.62, 0.64, 0.68), 0.32, noise=0.15, scale=10, metal=0.85)
    # sunken 'Trench of Consideration' with stepped seats
    for k in range(4): box(0, -30 + k * 1.2, -3 + k * 0.75, 34 - k * 2, 12 - k * 2.4, 0.75, D)
    box(0, 10, 0, 6, 6, 1.2, D)
    cyl(0, 10, 1.2, 0.45, 12.6, steel)
    import bmesh
    pts = [(-6, 0), (-6.5, 4), (-8.5, 9.5), (-7.2, 10.2), (-5.2, 7), (-4.4, 12.5), (-2.8, 12.6), (-2.2, 7.8), (-1, 13.4), (0.8, 13.3), (0.8, 7.8),
           (2.2, 12.6), (3.8, 12.2), (3.2, 7), (5.6, 9.8), (7, 8.6), (5.4, 3.2), (4.2, 0)]
    me = bpy.data.meshes.new("hand"); bm = bmesh.new()
    vs = [bm.verts.new((x * 0.95, 0, y)) for x, y in pts]; bm.faces.new(vs); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("hand", me); bpy.context.collection.objects.link(o); o.location = (0, 10, 13.6)
    o.modifiers.new("s", "SOLIDIFY").thickness = 0.45; bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.12; bv.segments = 2
    o.rotation_euler = (math.radians(6), 0, math.radians(-25)); add(o, steel)
    for i in range(14): tree(-110 + i * 16, 80, 11, 4.5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((24, -40, 5), (0, 10, 19), 30), "low": ((7, -13, 1.6), (0, 10, 22), 22),
            "aerial": ((55, -70, 38), (0, 12, 14), 38), "detail": ((9, -7, 21), (0, 10, 21.5), 55)}

def shadows(M):
    ground(M); C, D = M["concrete"], M["concrete_dark"]
    plane(70, 70, M["paving"], z=0.04)
    box(0, 0, 0, 20, 20, 0.8, C)                                   # plinth
    box(0, 0, 0.8, 16, 16, 14, D)                                  # dark inner volume (shade)
    box(0, 0, 15.2, 21, 21, 0.7, C)                                # roof slab
    lv = [0.8 + k * 1.8 for k in range(8)]
    fins(-10, -10, 0.8, 20, 14.4, "x", pitch=1.8, depth=2.2, thick=0.22, m=C, levels=lv)   # south: dense grid
    fins(10, -10, 0.8, 20, 14.4, "y", pitch=2.5, depth=2.6, thick=0.25, m=C, levels=lv[::2])  # east
    fins(-10, -10, 0.8, 20, 14.4, "y", pitch=2.5, depth=2.6, thick=0.25, m=C, levels=lv[::2])  # west
    for i in range(10): tree(-70 + i * 15, 50, 9, 4, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((30, -42, 6), (0, 0, 8), 28), "low": ((7, -16, 1.6), (0, -6, 10), 18),
            "aerial": ((55, -70, 45), (0, 0, 5), 32), "detail": ((3, -14, 6), (0, -9, 9), 30)}

def sector(M):
    """A neighbourhood sector: 800 x 1200 m, green belt through the middle, market street, houses."""
    plane(1600, 2200, M["grass"], z=0)
    road = M["paving"]
    for x in (-400, 400): plane(24, 2000, road, z=0.03, x=x)
    for y in (-600, 600): plane(1200, 24, road, z=0.03, y=y)
    plane(14, 1200, road, z=0.03, x=0)                                   # V4 shopping street (simplified)
    plane(90, 1180, M["grass"], z=0.035, x=180)                          # green belt (V7)
    import random; random.seed(3)
    for gx in range(-370, 380, 34):
        for gy in range(-570, 580, 34):
            if 130 < gx < 230: continue
            if abs(gx) < 20: continue
            h = random.choice([6, 6, 9, 9, 12]); box(gx, gy, 0, 22, 18, h, M["brick"] if random.random() < 0.6 else M["concrete"])
    for gy in range(-560, 570, 40): tree(180 + random.uniform(-30, 30), gy, 12, 6, M["tree"], M["concrete_dark"])
    return {"hero": ((600, -900, 420), (0, 0, 0), 30), "aerial": ((0, -10, 1500), (0, 0, 0), 28),
            "low": ((-120, -640, 30), (0, 0, 0), 24), "detail": ((260, -200, 60), (180, 0, 0), 30)}

SCENES = {"palace": palace, "highcourt": highcourt, "secretariat": secretariat, "openhand": openhand, "shadows": shadows, "sector": sector}

def monuments(M):
    """Geometric Hill (earth mound with relief) + Martyrs' Memorial (square enclosure with ramp), simplified"""
    ground(M); C, D = M["concrete"], M["concrete_dark"]
    plane(160, 120, M["paving"], z=0.04)
    earth = mat("earth", (0.42, 0.40, 0.28), 0.95, noise=0.4, scale=8)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(-40, 20, -6)); o = bpy.context.object; o.scale = (26, 16, 14); add(o, M["grass"])
    box(-40, 3, 0, 40, 1.2, 4.5, C)                                # relief wall at the foot
    for k in range(6):                                             # sun / moon arc reliefs
        cyl(-56 + k * 6.4, 2.2, 2.2, 1.3, 0.5, D)
    # Martyrs' Memorial: square walled enclosure, one side becomes a ramp
    box(30, 0, 0, 26, 1.2, 6, C); box(30, 26, 0, 26, 1.2, 6, C); box(17, 13, 0, 1.2, 26, 6, C)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(48, 13, 3)); r = bpy.context.object
    r.scale = (22, 4, 0.6); r.rotation_euler[1] = math.radians(-15); bpy.ops.object.transform_apply(scale=True); add(r, C)
    box(43, 13, 0, 1.2, 26, 3, D)
    for i in range(12): tree(-100 + i * 18, 70, 10, 4.5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((-5, -75, 9), (-10, 15, 6), 26), "low": ((-40, -14, 1.6), (-40, 6, 4), 22),
            "aerial": ((20, -110, 70), (0, 15, 0), 28), "detail": ((34, -22, 3), (36, 13, 4), 26)}

def rosegarden(M):
    """Rose garden: lawns, curved paths, flower beds, fountain (generic, simplified)"""
    import random; random.seed(7)
    ground(M); D = M["concrete_dark"]
    rose = [mat("rose1", (0.75, 0.05, 0.12), 0.6), mat("rose2", (0.95, 0.45, 0.6), 0.6), mat("rose3", (0.95, 0.85, 0.3), 0.6), mat("rose4", (0.98, 0.95, 0.92), 0.6)]
    leaf = mat("leaf", (0.06, 0.22, 0.06), 0.8)
    for ring in range(1, 6):
        R = ring * 14
        for k in range(int(R * 0.9)):
            a = 2 * math.pi * k / int(R * 0.9)
            if (k // 6) % 3 == 2: continue
            x, y = R * math.cos(a), R * math.sin(a)
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.9, location=(x, y, 0.7)); add(bpy.context.object, leaf)
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.42, location=(x + random.uniform(-.3, .3), y + random.uniform(-.3, .3), 1.45)); add(bpy.context.object, rose[(ring + k // 6) % 4])
        cyl(0, 0, 0.0, R - 5, 0.05, M["paving"]) if ring == 1 else None
    cyl(0, 0, 0.06, 6, 0.8, M["concrete"]); cyl(0, 0, 0.1, 5.2, 0.8, M["water"]); cyl(0, 0, 0.8, 0.6, 3, M["concrete"])
    for i in range(16): tree(-120 + i * 16, 95, 11, 5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((30, -62, 8), (0, 0, 1), 28), "low": ((22, -30, 1.4), (0, 0, 1.6), 30),
            "aerial": ((0, -95, 85), (0, 0, 0), 26), "detail": ((12, -20, 2.2), (6, -10, 1.2), 45)}

SCENES.update(monuments=monuments, rosegarden=rosegarden)

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    scene, out = argv[0], argv[1]; view = argv[2] if len(argv) > 2 else "hero"; samples = int(argv[3]) if len(argv) > 3 else 48
    elev = float(argv[4]) if len(argv) > 4 else 16
    reset(); world_sky(sun_elev=elev, sun_rot=215); M = materials()
    cams = SCENES[scene](M)
    loc, tgt, lens = cams[view]; camera(loc, tgt, lens)
    render(out, samples=samples)
    print("RENDERED", out)
