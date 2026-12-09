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
    return {"hero": ((-5, -75, 9), (-10, 15, 6), 26), "low": ((-66, -18, 3.5), (-40, 8, 6), 24),
            "aerial": ((20, -110, 70), (0, 15, 0), 28), "detail": ((8, -24, 16), (34, 14, 1), 24)}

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

def house(M):
    """Small house cut at 1.2 m (plan idea): walls cut, roof lifted away, furniture inside."""
    ground(M); C, D = M["concrete"], M["concrete_dark"]
    wallm = mat("plaster", (0.82, 0.80, 0.76), 0.85, noise=0.1, scale=20)
    cutm = mat("cut", (0.08, 0.08, 0.09), 0.8)
    floor = mat("floor", (0.55, 0.45, 0.34), 0.6, noise=0.2, scale=30)
    plane(10, 8, floor, z=0.05, x=5, y=4)
    h = 1.2; t = 0.23
    walls = [(0, 0, 10, t), (0, 8 - t, 10, t), (0, 0, t, 8), (10 - t, 0, t, 8), (6, 0, t, 3.2), (6, 4.2, t, 3.8), (6, 4.6, 4, t), (0, 5, 2.6, t), (3.6, 5, 2.4, t)]
    for x, y, sx, sy in walls:
        box(x + sx / 2, y + sy / 2, 0, sx, sy, h, wallm); box(x + sx / 2, y + sy / 2, h, sx, sy, 0.03, cutm)   # dark cut face on top
    box(8.2, 6.5, 0, 2.2, 2.0, 0.5, mat("bed", (0.85, 0.85, 0.9), 0.7)); box(0.65, 1.7, 0, 0.6, 2.6, 0.9, C)
    box(3, 2.4, 0, 2.0, 0.9, 0.45, mat("sofa", (0.25, 0.35, 0.55), 0.7)); box(3, 3.6, 0, 1.0, 0.6, 0.45, mat("wood", (0.45, 0.3, 0.18), 0.6))
    for i in range(6): tree(-6 + i * 4.5, 14, 3.2, 1.2, M["tree"], D)
    return {"hero": ((12, -4, 10), (5, 4, 0), 24), "aerial": ((5, 4, 24), (5, 4.01, 0), 30),
            "low": ((12, -5, 4), (5, 4, 0.5), 22), "detail": ((9, 1, 5), (3, 3, 0.6), 30)}

def stepwell(M):
    """Rani ki Vav (simplified): long stepped trench going down 7 levels to a round well, pillared pavilions."""
    stone = mat("stone", (0.46, 0.36, 0.25), 0.85, noise=0.5, scale=15)
    # ground with an opening for the trench (x -10..10, y -66..38)
    plane(6000, 3000, M["grass"], z=0, y=-1566); plane(6000, 3000, M["grass"], z=0, y=1538)
    plane(2990, 104, M["grass"], z=0, x=-1505, y=-14); plane(2990, 104, M["grass"], z=0, x=1505, y=-14)
    hills(M, y=1800)
    W2 = 9
    for k in range(7):                       # each level: landing + stairs going down
        y0 = -60 + k * 12; z = -k * 3.6
        box(0, y0, z - 0.6, W2 * 2, 12, 0.6, stone)
        for st in range(6): box(0, y0 + 6 + st, z - 0.6 - st * 0.6, W2 * 2 - 4, 1.0, 0.6, stone)
        for sx in (-1, 1):
            box(sx * (W2 + 0.6), y0, z - 0.6, 1.2, 12, 3.6 * k + 0.6, stone)                  # side walls up to ground level
            if k:
                for c in range(3): box(sx * (W2 - 1.5), y0 - 4 + c * 4, z, 0.7, 0.7, 3.0, stone)  # pillars
        if k: box(0, y0 - 1, z + 3.0, W2 * 2, 4, 0.5, stone)                                # pavilion beam (not at ground level)
    cyl(0, 30, -28, 6, 28, stone)                                                           # well shaft (hollow look via water)
    cyl(0, 30, -27.5, 5.2, 0.2, M["water"])
    for i in range(10): tree(-40 + i * 9, 60, 9, 4, M["tree"], M["concrete_dark"])
    return {"hero": ((16, -78, 24), (0, -18, -16), 22), "aerial": ((30, -90, 70), (0, -15, -12), 28),
            "low": ((0, -74, 5), (0, -8, -18), 20), "detail": ((15, -24, 7), (0, 2, -15), 20)}  # render low/detail with sun elev 55

def jaali(M):
    """Room behind a stone jaali wall: sun comes through the holes as a pattern of light."""
    stone = mat("stone", (0.70, 0.58, 0.42), 0.85, noise=0.4, scale=12)
    floor = mat("floor", (0.55, 0.50, 0.44), 0.5, noise=0.2, scale=20)
    plane(30, 30, floor, z=0)
    box(0, -6, 0, 12, 0.3, 0.01, stone)
    # wall with a grid of square holes: build as bars
    for i in range(25):
        x = -6 + i * 0.5; box(x, 0, 0, 0.22, 0.35, 5, stone)
    for j in range(11):
        z = j * 0.5; box(0, 0, z, 12.2, 0.35, 0.22, stone)
    box(0, 0, 5, 12.4, 0.5, 0.4, stone)
    box(-6.3, -4, 0, 0.4, 8, 5.4, stone); box(6.3, -4, 0, 0.4, 8, 5.4, stone); box(0, -8, 0, 12.6, 0.4, 5.4, stone); box(0, -4, 5.4, 12.6, 8.4, 0.3, stone)   # room on -y side (sun comes from +y)
    return {"hero": ((-3.5, -7.2, 1.7), (1, 0, 1.0), 18), "low": ((0, -6.5, 0.6), (0, 0, 2.4), 16),
            "aerial": ((-4, -7.5, 4.6), (0, -1, 0), 18), "detail": ((-1.0, -2.2, 1.6), (0, 0, 1.6), 24)}

SCENES.update(house=house, stepwell=stepwell, jaali=jaali)

def _rot(o, rx=0.0, ry=0.0, rz=0.0):
    o.rotation_euler = (rx, ry, rz); return o

def konark(M):
    """Konark Sun Temple chariot wheel (simplified): stone wheel, 8 thick + 8 thin spokes, beaded rim, carved plinth behind."""
    stone = mat("khond", (0.52, 0.42, 0.33), 0.9, noise=0.5, scale=14)
    dark = mat("khond2", (0.40, 0.32, 0.25), 0.9, noise=0.5, scale=20)
    plane(200, 200, M["grass"], z=0)
    plane(40, 14, mat("pave", (0.62, 0.58, 0.52), 0.8, noise=0.3, scale=8), z=0.01, y=-4)
    # plinth wall with mouldings (wheel is carved against it), wall face at y=0
    box(0, 1.5, 0, 30, 3, 4.6, stone)
    for z, h, d in ((0, 0.35, 0.5), (0.6, 0.2, 0.35), (3.4, 0.25, 0.35), (4.3, 0.3, 0.5)):
        box(0, -d / 2 + 0.01, z, 30, d, h, dark)
    for i in range(-14, 15, 2): box(i, -0.12, 1.0, 0.7, 0.25, 2.2, dark)   # carved panels
    upper = box(0, 3.5, 4.6, 26, 7, 5, stone)
    for i in range(-12, 13, 3): box(i, -0.15, 5.2, 1.2, 0.3, 3.6, dark)
    def wheel(cx, cz, R=1.55):
        y = -0.45
        bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=0.16, location=(cx, y, cz), rotation=(math.pi / 2, 0, 0), major_segments=96, minor_segments=16)
        add(bpy.context.active_object, stone)
        bpy.ops.mesh.primitive_torus_add(major_radius=R - 0.22, minor_radius=0.06, location=(cx, y - 0.05, cz), rotation=(math.pi / 2, 0, 0), major_segments=96)
        add(bpy.context.active_object, dark)
        for k in range(64):                       # beads on the rim
            a = 2 * math.pi * k / 64
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.055, location=(cx + (R + 0.17) * math.cos(a), y - 0.12, cz + (R + 0.17) * math.sin(a)), segments=10, ring_count=6)
            add(bpy.context.active_object, dark)
        for k in range(16):
            a = 2 * math.pi * k / 16; thick = k % 2 == 0
            w = 0.30 if thick else 0.12; L = R - 0.28
            bpy.ops.mesh.primitive_cube_add(size=1, location=(cx + L / 2 * math.cos(a), y, cz + L / 2 * math.sin(a)))
            o = bpy.context.active_object; o.scale = (L, 0.2 if thick else 0.14, w); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
            o.location = (cx + L / 2 * math.cos(a) + 0.14 * math.cos(a), y, cz + L / 2 * math.sin(a) + 0.14 * math.sin(a)); _rot(o, 0, -a, 0); add(o, stone)
            if thick:   # carved medallion on thick spoke
                bpy.ops.mesh.primitive_cylinder_add(radius=0.17, depth=0.12, location=(cx + L * 0.62 * math.cos(a), y - 0.12, cz + L * 0.62 * math.sin(a)), rotation=(math.pi / 2, 0, 0), vertices=24)
                add(bpy.context.active_object, dark)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.36, depth=0.5, location=(cx, y - 0.1, cz), rotation=(math.pi / 2, 0, 0), vertices=40); add(bpy.context.active_object, dark)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=0.9, location=(cx, y - 0.4, cz), rotation=(math.pi / 2, 0, 0), vertices=16); add(bpy.context.active_object, stone)   # axle pin (gnomon)
    for cx in (-9, -3, 3, 9): wheel(cx, 1.6)
    return {"hero": ((-1.5, -6.5, 1.9), (3, 0, 1.6), 30), "low": ((-6, -3.2, 0.5), (3, 0, 1.9), 20),
            "aerial": ((-14, -16, 8), (0, 2, 3), 24), "detail": ((3.3, -3.0, 1.7), (3, 0, 1.6), 30)}

def brickwall(M):
    """Rat-trap bond wall (simplified, cut-away top): bricks on edge, cavity inside, header bricks across."""
    brick = mat("brick", (0.62, 0.28, 0.17), 0.9, noise=0.35, scale=30)
    mortar = mat("mortar", (0.78, 0.75, 0.70), 0.95)
    plane(60, 60, mat("soil", (0.45, 0.38, 0.30), 0.95, noise=0.4, scale=10), z=0)
    L, T, Hb, J = 0.23, 0.075, 0.11, 0.01        # brick length, thickness, height on edge, joint
    D = 0.23                                       # wall thickness
    box(0, 0, 0, 5.0, 0.5, 0.3, mortar)            # plinth
    unit = T + J + L + J
    n = int(4.2 / unit)
    for c in range(14):
        z = 0.3 + c * (Hb + J); off = (unit / 2) if c % 2 else 0.0
        top = 14 - c
        for i in range(n + 1):
            x0 = -2.1 + i * unit + off
            if x0 > 2.0: continue
            cut = c >= 11 and x0 > 2.0 - (c - 10) * 0.9   # stepped cut-away at the top right
            if cut: continue
            box(x0 + T / 2, 0, z, T, D, Hb, brick)                       # header on edge, across the wall
            xs = x0 + T + J + L / 2
            if xs + L / 2 > 2.15: continue
            box(xs, -D / 2 + T / 2, z, L, T, Hb, brick)                  # front stretcher on edge
            box(xs, D / 2 - T / 2, z, L, T, Hb, brick)                   # back stretcher on edge
        box(0, 0, z - J, 4.3, D, J, mortar) if c == 0 else None
    return {"hero": ((2.9, -3.2, 2.6), (0.6, 0, 1.4), 30), "low": ((-2.6, -2.4, 0.5), (0, 0, 1.2), 22),
            "aerial": ((1.6, -1.1, 3.6), (1.2, 0, 1.6), 30), "detail": ((1.9, -0.9, 2.3), (1.5, 0, 1.6), 34)}

SCENES.update(konark=konark, brickwall=brickwall)

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    scene, out = argv[0], argv[1]; view = argv[2] if len(argv) > 2 else "hero"; samples = int(argv[3]) if len(argv) > 3 else 48
    elev = float(argv[4]) if len(argv) > 4 else 16
    reset(); world_sky(sun_elev=elev, sun_rot=215); M = materials()
    cams = SCENES[scene](M)
    loc, tgt, lens = cams[view]; camera(loc, tgt, lens)
    render(out, samples=samples)
    print("RENDERED", out)
