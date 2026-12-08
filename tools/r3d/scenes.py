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
    plane(600, 500, M["paving"], z=0.03, x=0, y=-120)      # Capitol esplanade (concrete)
    plane(120, 50, M["water"], z=0.05, x=0, y=-100)         # reflecting pool in front of the portico
    C, D = M["concrete"], M["concrete_dark"]
    box(0, 0, 0, 84, 84, 17, C, "block")                     # main block
    box(0, 0, 0, 78, 78, 16.6, M["glass"])
    fins(-42, -42, 0, 84, 17, "x", m=D); fins(-42, -42, 0, 84, 17, "y", m=D)
    fins(-42, 42 + 1.6, 0, 84, 17, "x", m=D); fins(42 + 1.6, -42, 0, 84, 17, "y", m=D)
    # portico: long concrete "gutter" roof, curved up front-to-back (trough section), straight along its length
    import bmesh
    me = bpy.data.meshes.new("canopy"); bm = bmesh.new(); W2 = 46; segs = 20; rows = []
    for j in range(segs + 1):
        t = j / segs; yy = -42 - 18 * t                       # from facade (t=0) out to front edge (t=1)
        z = 21 + 9.0 * t ** 2.2                                 # sweeps upward toward the front edge
        rows.append((bm.verts.new((-W2, yy, z)), bm.verts.new((W2, yy, z))))
    for j in range(segs): bm.faces.new((rows[j][0], rows[j][1], rows[j + 1][1], rows[j + 1][0]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("canopy", me); bpy.context.collection.objects.link(o)
    o.modifiers.new("s", "SOLIDIFY").thickness = 1.4; add(o, C)
    for side in (-1, 1): box(side * 46, -51, 21, 1.2, 18, 9, C)   # end walls of the gutter
    for k in range(8):
        x = -38 + k * 10.85; box(x, -52, 0, 1.0, 14, 21 + 2 * ((k % 2)), C)   # 8 thin blade walls carrying the gutter
    box(0, -42.2, 0, 8, 0.6, 8, M["yellow"]); box(0, -42.25, 0, 4, 0.6, 8, M["red"])   # enamel door hint
    hyperboloid(-8, 6, 17, 17, 13, 15, 22, C, slant=0.0)       # assembly chamber tower
    cut = box(-8, 6, 38.5, 40, 40, 3, M["concrete"]); cut.rotation_euler = (0, math.radians(-14), 0)
    bpy.ops.object.select_all(action="DESELECT")
    # pyramid (council chamber)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=11, radius2=0, depth=11, location=(20, 18, 17 + 5.5))
    p = bpy.context.active_object; p.rotation_euler[2] = math.radians(45); add(p, C)
    for i in range(14): tree(-120 + i * 18, 70 + (i % 2) * 8, 10, 4, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((120, -210, 34), (-4, -10, 22), 34), "low": ((30, -120, 2.5), (0, -30, 22), 20),
            "aerial": ((180, -200, 140), (0, 0, 10), 35), "detail": ((-30, -95, 8), (-8, 6, 30), 40)}

def highcourt(M):
    ground(M); plane(600, 400, M["paving"], z=0.03, y=-100)
    plane(200, 44, M["water"], z=0.05, y=-82)                  # reflecting pools in front
    C, D = M["concrete"], M["concrete_dark"]
    # office / court-room block: left part (8 court rooms) and right part, gap = full-height entrance
    box(-48, 0, 0, 104, 36, 17, D); box(48 + 14, 0, 0, 72, 36, 17, D)
    box(-48, -0.5, 0, 102, 35, 16.5, M["glass"]); box(62, -0.5, 0, 70, 35, 16.5, M["glass"])
    fins(-100, -18, 0, 104, 17, "x", pitch=4.2, depth=2.8, thick=0.35, m=C, levels=[0, 5.6, 11.2, 16.8])   # deep court-room grid
    fins(26, -18, 0, 72, 17, "x", pitch=2.4, depth=1.6, m=C)                                                   # finer office grid
    # parasol: a separate roof held above the building, edge seen as a row of arches
    box(0, 0, 25.6, 176, 46, 1.0, C)
    for i in range(12):
        x = -82.5 + i * 15
        bpy.ops.mesh.primitive_cylinder_add(radius=7.5, depth=46, vertices=48, location=(x, 0, 22.5), rotation=(math.radians(90), 0, 0))
        v = bpy.context.active_object; v.scale = (1, 1, 0.42); add(v, C)
        box(x - 7.4, 0, 17, 0.8, 44, 6, C)                      # cross walls between arches lifting the parasol
    box(0, 0, 17, 176, 46, 0.6, C)
    # entrance: three full-height coloured pylons (thin deep walls), green - yellow - red
    for x, m in ((6, M["green"]), (12, M["yellow"]), (18, M["red"])):
        box(x, -6, 0, 1.4, 30, 25.6, m)
    box(12, 8, 0, 14, 2, 17, C)                                 # ramp wall behind the pylons
    for i in range(10): tree(-110 + i * 24, 60, 10, 4.5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((70, -120, 8), (4, 0, 15), 30), "low": ((26, -46, 2), (12, -6, 22), 20),
            "aerial": ((150, -220, 130), (0, 0, 8), 32), "detail": ((-14, -50, 4), (0, -22, 18), 35)}

def secretariat(M):
    ground(M); C, D = M["concrete"], M["concrete_dark"]
    plane(500, 300, M["paving"], z=0.03, y=-90)
    L, Hh = 254, 42
    box(0, 0, 0, L, 22, Hh, D); box(0, -0.4, 0, L - 2, 21.5, Hh - 0.5, M["glass"])
    lv = [k * 5.0 for k in range(9)]
    fins(-L / 2, -11, 0, 96, Hh, "x", pitch=3.0, depth=1.8, m=C, levels=lv)              # office grid (left)
    fins(L / 2 - 96, -11, 0, 96, Hh, "x", pitch=3.0, depth=1.8, m=C, levels=lv)          # office grid (right)
    # ministers' block: big double-height loggias in the middle
    fins(-31, -11, 0, 62, Hh, "x", pitch=7.75, depth=3.2, thick=0.6, m=C, levels=[0, 10, 20, 30, 40])
    box(0, -12.8, 20, 62, 0.6, 1.4, C)
    # two sculptural ramp towers projecting from the facade
    for xr in (-62, 58):
        box(xr, -19, 0, 14, 12, Hh + 2, C)
        for k in range(8): box(xr + (-4 if k % 2 else 4), -25.1, 3 + k * 5, 2.2, 0.4, 0.9, D)   # small ramp windows
    # roof terrace forms
    box(-40, 4, Hh, 18, 10, 4, C); cyl(30, 2, Hh, 6, 3.5, C); box(80, 0, Hh, 10, 14, 2.5, C)
    for i in range(16): tree(-200 + i * 26, -75 - (i % 2) * 10, 11, 5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((-150, -140, 10), (10, 0, 20), 26), "low": ((-80, -60, 2), (-60, -19, 26), 18),
            "aerial": ((-160, -240, 110), (0, 0, 10), 28), "detail": ((-30, -60, 18), (-10, -11, 22), 32)}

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
    # stylised like the real one: wide flat palm, short broad fused fingers with narrow slits, thumb swept far out to the side
    pts = [(-1.2, 0), (-2.4, 1.8), (-4.0, 3.6), (-7.2, 4.6), (-9.4, 6.8), (-8.6, 7.8), (-5.6, 7.0), (-5.0, 11.2), (-3.6, 12.0), (-3.0, 9.2),
           (-2.6, 12.6), (-1.0, 13.0), (-0.9, 9.4), (-0.6, 13.2), (1.0, 13.0), (0.8, 9.4), (1.4, 12.6), (2.9, 12.2), (2.6, 9.2), (3.4, 11.4),
           (4.8, 10.8), (5.0, 6.4), (4.4, 3.4), (2.4, 1.6), (1.2, 0)]
    me = bpy.data.meshes.new("hand"); bm = bmesh.new()
    vs = [bm.verts.new((x * 0.95, 0, y)) for x, y in pts]; bm.faces.new(vs); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("hand", me); bpy.context.collection.objects.link(o); o.location = (0, 10, 13.6)
    o.modifiers.new("s", "SOLIDIFY").thickness = 0.9; bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.12; bv.segments = 2
    o.rotation_euler = (math.radians(6), 0, math.radians(-25)); add(o, steel)
    for i in range(14): tree(-110 + i * 16, 80, 11, 4.5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((24, -40, 5), (0, 10, 19), 30), "low": ((7, -13, 1.6), (0, 10, 22), 22),
            "aerial": ((55, -70, 38), (0, 12, 14), 38), "detail": ((9, -7, 21), (0, 10, 21.5), 55)}

def shadows(M):
    ground(M); C, D = M["concrete"], M["concrete_dark"]
    plane(70, 70, M["paving"], z=0.04)
    box(0, 0, 0, 20, 20, 0.8, C)                                   # plinth
    for cx, cy in ((-9.6, -9.6), (9.6, -9.6), (-9.6, 9.6), (9.6, 9.6)): box(cx, cy, 0.8, 0.8, 0.8, 14.4, C)   # open frame, see-through
    box(0, 0, 0.8, 18, 18, 0.3, D)                                 # shaded floor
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
