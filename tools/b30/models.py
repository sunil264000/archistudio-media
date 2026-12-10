"""Extra b30 massing models (added to scenes.SCENES by b30_blender.py). All are simplified 3D illustrations.
gandhibhawan: Gandhi Bhawan, Panjab University (Pierre Jeanneret with B.P. Mathur): three wings (library, seminar room,
lecture hall) in a pinwheel around a skylit centre, sharp up-swept roofs read as petals, set in a reflecting pool."""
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


SCENES = {"gandhibhawan": gandhibhawan}
