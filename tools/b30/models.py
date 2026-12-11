"""Extra b30 massing models (added to scenes.SCENES by b30_blender.py). All are simplified 3D illustrations.
gandhibhawan: Gandhi Bhawan, Panjab University (Pierre Jeanneret with B.P. Mathur): three wings (library, seminar room,
lecture hall) in a pinwheel around a skylit centre, sharp up-swept roofs read as petals, set in a reflecting pool.
govtmuseum: Government Museum and Art Gallery, Chandigarh (Le Corbusier, opened 1968): ~165 ft (50 m) square brick-clad
block on concrete pilotis, 8 sawtooth roof light shafts, gargoyles front and rear spilling into pools, off-centre SW balcony."""
import math, bpy, bmesh
from lib import box, plane, tree, cyl, add, mat
from scenes import ground, hills


def prism(name, pts, zb, ztops, m):
    """vertical prism over a polygon; each vertex gets its own top height (sloped roofs)"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    lo = [bm.verts.new((x, y, zb)) for x, y in pts]; hi = [bm.verts.new((x, y, zt)) for (x, y), zt in zip(pts, ztops)]
    n = len(pts); bm.faces.new(lo[::-1]); bm.faces.new(hi)
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bm.normal_update(); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); return add(o, m)


def _rot(p, a, ox=0, oy=0):
    c, s = math.cos(a), math.sin(a); return (ox + p[0] * c - p[1] * s, oy + p[0] * s + p[1] * c)


def gandhibhawan(M):
    ground(M)
    C, D = M["concrete"], M["concrete_dark"]
    stone = mat("stone", (0.62, 0.50, 0.40), 0.9, noise=0.3, scale=20)
    plane(120, 120, M["paving"], z=0.03)
    plane(70, 70, M["water"], z=0.06)                                  # reflecting pool all round
    box(0, 0, 0, 72, 72, 0.5, D); box(0, 0, 0, 68, 68, 0.62, M["water"])  # pool kerb + water surface
    box(0, -30, 0, 5, 26, 0.9, C)                                       # entry bridge from the south
    # skylit central hall (triangle)
    tri = [_rot((0, 7.5), k * 2 * math.pi / 3) for k in range(3)]
    prism("core", tri, 0.6, [7.5] * 3, C)
    prism("sky", [_rot((0, 5.0), k * 2 * math.pi / 3) for k in range(3)], 7.5, [8.6] * 3, M["glass"])
    # three wings in a pinwheel; each roof sweeps up to a sharp outer tip (the "petals")
    for k in range(3):
        a = k * 2 * math.pi / 3
        wing = [(-4.0, 3.0), (5.0, 3.0), (5.5, 18.0), (0.8, 28.0), (-5.5, 17.0)]
        tops = [7.0, 8.0, 14.0, 22.0, 11.0]
        P = [_rot(p, a) for p in wing]
        prism(f"wing{k}", P, 0.6, tops, C)
        # stone-clad lower wall band + dark slot window
        band = [_rot(p, a) for p in [(-5.7, 17.0), (0.7, 28.2), (0.9, 27.9), (-5.3, 16.8)]]
        prism(f"slot{k}", band, 2.0, [4.2] * 4, M["glass"])
        for t in range(5):                                                # stone piers on the outer face
            u = t / 4; x = 5.0 + 0.5 * u + 0.3; y = 4.0 + 13.0 * u
            q = [_rot(p, a) for p in [(x, y - 0.5), (x + 0.6, y - 0.5), (x + 0.6, y + 0.5), (x, y + 0.5)]]
            prism(f"pier{k}{t}", q, 0.6, [4.0 + 3 * u] * 4, stone)
    for i in range(9):                                                   # trees only behind (camera orbits the south-east)
        ang = math.radians(80 + i * 19); tree(64 * math.cos(ang), 64 * math.sin(ang), 11, 4.5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((40, -60, 8), (0, 0, 8), 30)}


def govtmuseum(M):
    ground(M)
    C, D, B, G = M["concrete"], M["concrete_dark"], M["brick"], M["glass"]
    plane(140, 140, M["paving"], z=0.03)
    S = 50.0; z0, z1 = 4.6, 14.0
    # ground floor: pilotis grid + recessed glazed / walled core (free circulation under the block)
    for i in range(5):
        for j in range(5):
            x = -20 + 10 * i; y = -20 + 10 * j
            if abs(x) < 15 and abs(y) < 15: continue
            cyl(x, y, 0, 0.55, z0, C, verts=24)
    box(0, 2, 0, 30, 26, z0, G); box(-6, 2, 0, 12, 26.4, z0, D)          # glazed foyer + solid service core
    box(0, 0, z0 - 0.5, S + 0.6, S + 0.6, 0.5, C)                        # first-floor slab edge
    box(0, 0, z0, S, S, z1 - z0, B)                                      # brick-tile clad gallery block
    for k in range(4):                                                   # one large window per elevation + slim aerators
        a = k * math.pi / 2; ca, sa = round(math.cos(a)), round(math.sin(a))
        cx, cy = 25.05 * ca, 25.05 * sa
        box(cx - 6 * sa, cy + 6 * ca, 7.0, 0.3 + 9.7 * abs(sa), 0.3 + 9.7 * abs(ca), 4.2, G)
        for t in (-18, -15, 13, 16, 19):
            box(cx + t * sa, cy + t * ca, z0 + 0.8, 0.3 + 0.5 * abs(sa), 0.3 + 0.5 * abs(ca), z1 - z0 - 2.0, D)
    box(-14, -25.3, 8.6, 9, 1.4, 3.2, D); box(-14, -26.2, 8.4, 10, 2.4, 0.35, C)   # off-centre balcony (south-west face)
    box(0, 0, z1, S + 0.8, S + 0.8, 0.5, C)                              # roof parapet / slab
    # 8 sawtooth light shafts across the roof (glazed vertical face, sloped concrete back)
    for n in range(8):
        y0 = -24.5 + n * 6.2; y1 = y0 + 5.0
        prism(f"saw{n}", [(-23.5, y0), (23.5, y0), (23.5, y1), (-23.5, y1)], z1 + 0.5, [z1 + 0.5, z1 + 0.5, z1 + 3.4, z1 + 3.4], C)
        box(0, y1 + 0.12, z1 + 0.5, 46.6, 0.24, 2.8, G)
    # rainwater troughs + sculptural gargoyles front and rear, spilling into pools
    for sgn in (-1, 1):
        box(8, sgn * 29.5, z1 - 1.8, 3.6, 9.0, 1.8, C)                    # trough projecting ~4.5 m
        prism(f"garg{sgn}", [(6.2, sgn * 33.2), (9.8, sgn * 33.2), (9.8, sgn * 34.4), (6.2, sgn * 34.4)], z1 - 6.0, [z1 - 0.1] * 4, C)
        box(8, sgn * 36.0, 0, 16, 8, 0.5, D); box(8, sgn * 36.0, 0, 14.6, 6.6, 0.6, M["water"])
    for i in range(9):                                                   # trees behind (camera orbits the south side)
        ang = math.radians(60 + i * 8); tree(75 * math.cos(ang) - 10, 75 * math.sin(ang), 11, 4.5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((60, -90, 10), (0, 0, 9), 30)}


def cds(M):
    """Centre for Development Studies, Thiruvananthapuram (Laurie Baker, 1970s): wheel-like plan with the 7-storey round
    brick library tower as hub (South First / cds.edu), low exposed-brick wings radiating out, brick jaali, wooded hillside."""
    ground(M)
    B, D, C = M["brick"], M["concrete_dark"], M["concrete"]
    dark = mat("jaali_void", (0.08, 0.06, 0.05), 0.9)
    plane(150, 150, mat("laterite", (0.48, 0.30, 0.20), 0.95, noise=0.4, scale=12), z=0.02)
    R, FL, NF = 6.0, 3.2, 7
    cyl(0, 0, 0, R, FL * NF, B, verts=64)                                  # round library tower, 7 floors
    cyl(0, 0, FL * NF, R + 0.35, 0.6, D, verts=64)                          # roof edge
    for f in range(NF):                                                    # floor bands + brick jaali (dark gaps)
        z = f * FL
        cyl(0, 0, z + FL - 0.18, R + 0.12, 0.18, D, verts=64)
        for k in range(36):
            a = 2 * math.pi * (k + 0.5 * (f % 2)) / 36
            for r in range(3):
                zz = z + 1.0 + r * 0.55
                q = [_rot(p, a) for p in [(R - 0.05, -0.22), (R + 0.06, -0.22), (R + 0.06, 0.22), (R - 0.05, 0.22)]]
                prism(f"j{f}_{k}_{r}", q, zz, [zz + 0.32] * 4, dark)
    # wings radiating from the hub (wheel), 2 storeys, exposed brick, flat roofs with a dark parapet line
    for w, (ang, L, H) in enumerate([(-100, 30, 7.0), (-30, 26, 7.0), (40, 28, 6.4), (110, 24, 7.0), (175, 27, 6.4)]):
        a = math.radians(ang)
        P = [_rot(p, a) for p in [(R + 2.0, -4.0), (R + 2.0 + L, -4.5), (R + 2.0 + L, 4.5), (R + 2.0, 4.0)]]
        prism(f"wing{w}", P, 0, [H] * 4, B)
        prism(f"wroof{w}", [_rot(p, a) for p in [(R + 1.8, -4.2), (R + 2.2 + L, -4.7), (R + 2.2 + L, 4.7), (R + 1.8, 4.2)]], H, [H + 0.4] * 4, D)
        for t in range(int(L / 3.2)):                                        # jaali panels along both long faces
            x = R + 4.0 + t * 3.2
            for sgn in (-1, 1):
                yy = sgn * (4.0 + 0.5 * (x - R - 2.0) / L) + sgn * 0.05
                for r in range(2):
                    zz = 1.0 + r * 3.3
                    q = [_rot(p, a) for p in [(x - 0.9, yy - 0.06), (x + 0.9, yy - 0.06), (x + 0.9, yy + 0.06), (x - 0.9, yy + 0.06)]]
                    prism(f"wj{w}_{t}_{sgn}_{r}", q, zz, [zz + 1.6] * 4, dark)
        prism(f"link{w}", [_rot(p, a) for p in [(R - 0.2, -2.0), (R + 2.2, -2.0), (R + 2.2, 2.0), (R - 0.2, 2.0)]], 0, [3.4] * 4, B)
    for i in range(40):                                                    # wooded hillside: trees between and around
        ang = math.radians(i * 37 % 360 + 9); rr = 46 + (i * 13) % 30
        x, y = rr * math.cos(ang), rr * math.sin(ang)
        if y < 10 and x > -45: continue                                    # keep the camera side (south / east) open
        tree(x, y, 10 + (i % 4) * 2, 4.0 + (i % 3), M["tree"], D)
    hills(M, y=1600)
    return {"hero": ((50, -80, 12), (0, 0, 10), 30)}


def _disc(x, y, z, r, ang, m, depth=0.4):
    """dark round 'opening' disc whose axis is horizontal at heading ang (rad, the face normal)"""
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, vertices=48, location=(x, y, z),
                                        rotation=(math.pi / 2, 0, ang + math.pi / 2))
    return add(bpy.context.active_object, m)


def _rbox(cx, cy, z, sx, sy, sz, a, m, name="rb"):
    """box rotated by a (rad) about its centre"""
    P = [_rot(p, a, cx, cy) for p in [(-sx / 2, -sy / 2), (sx / 2, -sy / 2), (sx / 2, sy / 2), (-sx / 2, sy / 2)]]
    return prism(name, P, z, [z + sz] * 4, m)


def _facecircles(cx, cy, a, half_depth, width, z0, h, n, r, B, C, V, arch=False):
    """n big round (or arched) openings on the face of a block whose outward normal is heading a; concrete tie beam under each"""
    nx, ny = math.cos(a), math.sin(a); tx, ty = -ny, nx
    for k in range(n):
        u = (k + 0.5) / n - 0.5; px = cx + nx * (half_depth + 0.05) + tx * u * width; py = cy + ny * (half_depth + 0.05) + ty * u * width
        zc = z0 + h * 0.55
        if arch:   # Kahn's segmental brick arch with a concrete tie: dark half disc on a dark rectangle
            _disc(px, py, z0 + h * 0.45, r, a, V, 0.12)
            _rbox(px, py, z0, 2 * r * 0.98, 0.12, h * 0.45, a + math.pi / 2, V, "arch")
            _rbox(px + nx * 0.06, py + ny * 0.06, z0 + h * 0.45 - 0.35, 2 * r + 0.8, 0.3, 0.45, a + math.pi / 2, C, "tie")
        else:
            _disc(px, py, zc, r, a, V, 0.12)
            _rbox(px + nx * 0.06, py + ny * 0.06, zc - r * 0.55, 2 * r * 0.84, 0.3, 0.5, a + math.pi / 2, C, "tie")


def iima(M):
    """IIM Ahmedabad (Louis Kahn with B.V. Doshi, 1962-1974; completed by Anant Raje): load-bearing exposed red brick,
    big circular and arched openings with concrete tie beams. Simplified: Louis Kahn Plaza in the middle, library block
    with big round openings on its north side, classroom and faculty wings left/right, dormitories set on a 45-degree
    diagonal to the south-east, grouped around courts and joined by brick arcades, with tall brick service towers."""
    ground(M)
    B, C, D = M["brick"], M["concrete"], M["concrete_dark"]
    V = mat("void", (0.07, 0.05, 0.04), 0.95)
    plane(100, 70, M["paving"], z=0.02, y=12)
    box(0, 0, 0, 46, 40, 0.35, C)                                           # Louis Kahn Plaza (raised paved court)
    for k in range(4): box(0, -20.5 - k * 0.7, 0, 46 - k * 0.0, 0.7, 0.35 - k * 0.08, D)  # steps down to the south
    # library block (north): 4 floors, big round openings facing the plaza
    box(0, 32, 0, 50, 22, 17, B); box(0, 32, 17, 50.6, 22.6, 0.6, D)
    _facecircles(0, 32, -math.pi / 2, 11, 46, 0, 17, 3, 5.0, B, C, V)
    # classroom wing (west) and faculty wing (east): arched openings onto the plaza
    box(-33, 2, 0, 20, 58, 12, B); box(-33, 2, 12, 20.6, 58.6, 0.5, D)
    _facecircles(-33, 2, 0.0, 10, 52, 0, 12, 5, 3.6, B, C, V, arch=True)
    box(33, 2, 0, 20, 58, 12, B); box(33, 2, 12, 20.6, 58.6, 0.5, D)
    _facecircles(33, 2, math.pi, 10, 52, 0, 12, 5, 3.6, B, C, V, arch=True)
    for sx in (-1, 1):                                                       # outer faces: round openings too
        _facecircles(33 * sx, 2, 0.0 if sx > 0 else math.pi, 10, 52, 0, 12, 4, 3.0, B, C, V)
    # dormitories: 45-degree diagonal rows to the south-east, 3 storeys, round openings, service towers, arcades
    a = math.radians(-45); d1 = (math.cos(a), math.sin(a)); d2 = (-math.sin(a), math.cos(a))
    for i in range(3):
        for j in range(2):
            cx = 18 + i * 21 * d1[0] - j * 24 * d2[0]; cy = -52 + i * 21 * d1[1] - j * 24 * d2[1]
            _rbox(cx, cy, 0, 16, 14, 10.5, a, B, f"dorm{i}{j}")
            _rbox(cx, cy, 10.5, 16.5, 14.5, 0.45, a, D, f"droof{i}{j}")
            for side in range(4):
                fa = a + side * math.pi / 2; hd = 7.0 if side % 2 else 8.0; w = 14 if side % 2 == 0 else 16
                _facecircles(cx, cy, fa, hd, w * 0.9, 0.3, 10.2, 2, 2.4, B, C, V)
            tx, ty = _rot((9.5, 7.5), a, cx, cy)                             # tall brick service tower at a corner
            _rbox(tx, ty, 0, 3.2, 3.2, 14.5, a, B, f"tower{i}{j}")
            _rbox(tx, ty, 14.5, 3.5, 3.5, 0.35, a, D, f"ttop{i}{j}")
            if i < 2:                                                        # arcade to the next dorm in the row
                ax, ay = _rot((13, 0), a, cx, cy)
                _rbox(ax, ay, 0, 10, 3.4, 4.0, a, B, f"arc{i}{j}")
                for t in (-1, 1):
                    px, py = _rot((13 + t * 2.4, -1.75), a, cx, cy)
                    _disc(px, py, 2.0, 1.4, a - math.pi / 2, V, 0.1)
    for i in range(26):                                                      # neem trees round the edges (camera side open)
        ang = math.radians(i * 29 % 360 + 5); rr = 95 + (i * 11) % 30
        x, y = rr * math.cos(ang), rr * math.sin(ang)
        if y < -20 and -60 < x < 120: continue
        tree(x, y, 11, 4.5, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((60, -120, 30), (10, -10, 5), 30)}


def _vault(name, cx, cy, span, L, zb, rise, m, endm=None, seg=24):
    """barrel vault along y: half-ellipse section (span x rise) springing at zb, closed ends (endm = dark glazed end)"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    prof = [(cx - span / 2 * math.cos(math.pi * i / seg), zb + rise * math.sin(math.pi * i / seg)) for i in range(seg + 1)]
    a = [bm.verts.new((x, cy - L / 2, z)) for x, z in prof]; b = [bm.verts.new((x, cy + L / 2, z)) for x, z in prof]
    for i in range(seg): bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    bm.faces.new(a[::-1]); bm.faces.new(b)
    bm.normal_update(); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); add(o, m)
    if endm is not None:   # recessed dark glazing at both ends (slightly inset, full section)
        for sy in (-1, 1):
            box(cx, cy + sy * (L / 2 + 0.02), zb - 1.6, span * 0.8, 0.06, 1.6 + rise * 0.75, endm)
    return o


def sangath(M):
    """Sangath, Ahmedabad (B.V. Doshi's own studio, 1979-81): long barrel vaults of different lengths and heights finished
    in white broken-china mosaic, the studio partly sunk into the ground so some vaults rise only to eye level, flat terraces,
    a chain of water channels and pools with stepped grass seating (amphitheatre), all inside a walled rectangular site."""
    ground(M)
    W = mat("mosaic", (0.95, 0.95, 0.92), 0.45)
    C, D, G = M["concrete"], M["concrete_dark"], M["glass"]
    Wt, Gr = M["water"], M["grass"]
    lawn = mat("lawn", (0.20, 0.36, 0.12), 0.95, noise=0.4, scale=40)
    plane(80, 52, lawn, z=0.04)                                          # walled site lawn (~2,400 m2 site)
    for x, y, sx, sy in ((0, 26, 80, 0.4), (0, -26, 80, 0.4), (-40, 0, 0.4, 52), (40, 0, 0.4, 52)):
        box(x, y, 0, sx, sy, 1.6, C)                                     # compound wall
    # vault cluster (north half). Walls under the vaults are low: the floor is sunk below ground.
    V = [(-16, 9, 6.0, 24, 1.2, 2.4), (-9.5, 11, 6.0, 18, 1.8, 2.6), (-3, 8, 6.0, 28, 0.9, 2.3),
         (3.5, 13, 5.4, 13, 4.2, 2.4), (9.5, 13, 5.4, 13, 4.2, 2.4), (16, 10, 5.4, 18, 1.4, 2.1)]
    for i, (x, y, s, L, zb, r) in enumerate(V):
        box(x, y, 0, s, L, zb, C)                                        # low wall / plinth under the vault
        _vault(f"v{i}", x, y, s, L, zb, r, W, G)
    box(6.5, 13, 0, 12.4, 13, 4.2, C)                                    # the two triple-height vaulted units
    box(6.5, 4.6, 0, 12.4, 3.6, 3.0, W)                                  # flat terrace in front (white)
    box(-12.5, -3.5, 0, 10, 4, 0.9, W)                                   # low flat roof by the court
    # water chain: channel from the vaults down terraced steps into pools
    for k in range(5):
        box(0.5, -4 - k * 3.2, 0, 1.4, 3.2, 0.9 - k * 0.18, C)          # stepped channel walls
        box(0.5, -4 - k * 3.2, 0.9 - k * 0.18, 0.9, 3.0, 0.03, Wt)
    box(0.5, -21, 0, 7, 5, 0.12, D); box(0.5, -21, 0.12, 6.4, 4.4, 0.03, Wt)   # lower pool
    box(-6, -4, 0, 4, 4, 0.25, D); box(-6, -4, 0.25, 3.5, 3.5, 0.03, Wt)        # split-level pool by the court
    # stepped grass seating (amphitheatre) on the west side facing the water
    for k in range(5):
        box(-14 - k * 2.0, -15, 0, 2.0, 16 - k * 1.0, 0.35 + k * 0.35, Gr)
        box(-14 - k * 2.0 + 0.95, -15, 0.35 + k * 0.35, 0.12, 16 - k * 1.0, 0.03, C)
    # trees: behind the vaults and along the east wall (camera orbits the south)
    for i, (x, y) in enumerate([(-30, 20), (-22, 22), (-34, 6), (24, 20), (32, 14), (34, 2), (30, -10), (-34, -8), (26, 24)]):
        tree(x, y, 9 + (i % 3), 4.0, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((40, -60, 20), (0, 0, 3), 30)}


def kanchanjunga(M):
    """Kanchanjunga Apartments, Mumbai (Charles Correa, 1970-83): slender RC tower ~21 m square and ~84 m high, 32 flats
    interlocking in section around double-height garden terraces cut out of the corners at staggered levels, central
    concrete core, white plastered walls. Simplified: 13 two-storey bands (6 m) on a recessed ground floor."""
    ground(M)
    W = mat("kwhite", (0.93, 0.92, 0.88), 0.6)
    C, D, G = M["concrete"], M["concrete_dark"], M["glass"]
    plane(70, 70, M["paving"], z=0.03)
    box(0, 0, 0, 17, 17, 3.0, G); box(0, 0, 0, 7, 7, 3.0, D)               # recessed glazed lobby + core
    for x in (-9.6, 9.6):
        for y in (-9.6, 9.6): box(x, y, 0, 1.8, 1.8, 3.0, W)              # corner piers at ground
    edges = [(-10.5, -2.5), (-2.5, 2.5), (2.5, 10.5)]
    H = 6.0; nb = 13; z0 = 3.0
    for b in range(nb):
        z = z0 + b * H
        # terraces: west side (x-) alternates south/north corner each band; east side (x+) the opposite corner
        tw = (0, 0) if b % 2 == 0 else (0, 2)
        te = (2, 2) if b % 2 == 0 else (2, 0)
        for i, (xa, xb) in enumerate(edges):
            for j, (ya, yb) in enumerate(edges):
                cx, cy, sx, sy = (xa + xb) / 2, (ya + yb) / 2, xb - xa, yb - ya
                if (i, j) in (tw, te):
                    box(cx, cy, z, sx, sy, 0.45, W)                       # terrace floor slab
                    ix = 1 if i == 0 else -1; iy = 1 if j == 0 else -1     # inner sides face the tower centre
                    box(cx + ix * (sx / 2 - 0.9), cy, z + 0.45, 1.8, sy, H - 0.45, G)   # glazed living wall (deep)
                    box(cx, cy + iy * (sy / 2 - 0.9), z + 0.45, sx, 1.8, H - 0.45, G)
                    box(cx - ix * (sx / 2 - 0.4), cy - iy * 1.5, z + 0.45, 0.8, 4.5, 0.9, W)   # parapet planter
                    box(cx - ix * 1.5, cy - iy * (sy / 2 - 0.4), z + 0.45, 4.5, 0.8, 0.9, W)
                    for k in range(3):
                        tree(cx - ix * (sx / 2 - 0.6), cy - iy * (k * 2.2 - 0.5), 2.2, 0.9, M["tree"], D)
                else:
                    box(cx, cy, z, sx, sy, H, W)
                    box(cx, cy, z + 3.0, sx + 0.1, sy + 0.1, 0.12, D)       # floor line (thin dark groove)
        for f in (0, 1):                                                  # small punched windows on the solid faces
            for s in (-1, 1):
                box(s * 10.52, 0, z + 1.0 + f * 3, 0.06, 3.2, 1.3, G)
                box(0, s * 10.52, z + 1.0 + f * 3, 3.2, 0.06, 1.3, G)
    zt = z0 + nb * H
    box(0, 0, zt, 21, 21, 1.2, W); box(0, 0, zt + 1.2, 8, 8, 3.0, W)        # roof parapet + lift machine room
    # Mumbai context: low neighbours + trees (kept off the orbit arc, camera orbits the south-west)
    for x, y, sx, sy, h in ((40, 30, 22, 16, 18), (-42, 34, 18, 20, 24), (45, -10, 16, 24, 12), (-12, 48, 30, 14, 15)):
        box(x, y, 0, sx, sy, h, C)
    for i, (x, y) in enumerate([(24, 22), (-26, 22), (28, 2), (-6, 30), (14, 32), (-30, 4)]):
        tree(x, y, 9 + (i % 3), 4.0, M["tree"], D)
    hills(M, y=1800)
    return {"hero": ((80, -90, 40), (0, 0, 40), 30)}


SCENES = {"gandhibhawan": gandhibhawan, "govtmuseum": govtmuseum, "cds": cds, "iima": iima, "sangath": sangath, "kanchanjunga": kanchanjunga}
