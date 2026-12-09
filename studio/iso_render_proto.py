import sys, math, bpy
sys.path.insert(0, "/home/claude/bundle/lib")
import h2bhk
h = h2bhk.make()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
M = 0.001
def box(name, x0, y0, z0, x1, y1, z1, col=(0.93,0.93,0.92,1)):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object; o.name = name
    o.scale = ((x1-x0)*M, (y1-y0)*M, (z1-z0)*M)
    o.location = ((x0+x1)/2*M, (y0+y1)/2*M, (z0+z1)/2*M)
    o.color = col
    return o
H = 2400
# plinth + floor
box("plinth", -600, -1800, -450, 9600, 10800, 0, (0.88,0.88,0.86,1))
ops_by_wall = {}
for op in h.ops: ops_by_wall.setdefault(id(op.wall), []).append(op)
for w in h.walls:
    (x1,y1),(x2,y2),t = w.a, w.b, w.t
    horiz = w.h
    lo, hi = (x1, x2) if horiz else (y1, y2)
    lo -= t/2; hi += t/2
    cuts = sorted([(op.at, op.at + op.w, op.kind) for op in ops_by_wall.get(id(w), [])])
    def seg(a, b, z0, z1):
        if b - a < 1: return
        if horiz: box("w", a, y1-t/2, z0, b, y1+t/2, z1)
        else: box("w", x1-t/2, a, z0, x1+t/2, b, z1)
    pos = lo
    for a, b, k in cuts:
        seg(pos, a, 0, H)
        if k == "window": seg(a, b, 0, 900); seg(a, b, 2100, H)
        elif k == "vent": seg(a, b, 0, 1800); seg(a, b, 2400, H)
        elif k == "door": seg(a, b, 2100, H)
        elif k == "gap": seg(a, b, 2400, H)
        pos = b
    seg(pos, hi, 0, H)
# simple furniture massing
F = {"SOFA-3": (2100, 850, 800), "BED-QUEEN": (1600, 2000, 500), "BED-KING": (1800, 2000, 500), "DINING-6": (1800, 900, 750),
     "WARDROBE-1800": (1800, 600, 2100), "COFFEE-TABLE": (1000, 500, 400), "TV-UNIT-1800": (1800, 450, 500)}
for f in h.furn:
    name, x, y = f[:3]; rot = f[3] if len(f) > 3 else 0
    if name not in F: continue
    w, d, z = F[name]
    if abs(rot) == 90: w, d = d, w
    cx = x + (d/2 if rot == 90 else -d/2 if rot == -90 else 0) if abs(rot)==90 else x
    cy = y if abs(rot)==90 else y + (d/2 if rot != 180 else -d/2)
    box(name, cx-w/2, cy-d/2, 0, cx+w/2, cy+d/2, z, (1,1,1,1))
# accent: master bedroom floor in blue
box("accent", 4615, 6715, 0, 8885, 10085, 15, (0.55,0.6,0.95,1))
# camera iso
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 19
cam.rotation_euler = (math.radians(55), 0, math.radians(-135))
import mathutils
tgt = mathutils.Vector((4.5, 5.0, 0.5))
d = mathutils.Vector((0, 0, 1)); d.rotate(cam.rotation_euler)
cam.location = tgt + d * 40
sc.render.engine = 'CYCLES'
sc.cycles.device='CPU'; sc.cycles.samples=12; sc.cycles.use_denoising=True
sc.render.use_freestyle=True; sc.render.line_thickness_mode='ABSOLUTE'; sc.render.line_thickness=1.3
ls = sc.view_layers[0].freestyle_settings.linesets[0] if sc.view_layers[0].freestyle_settings.linesets else sc.view_layers[0].freestyle_settings.linesets.new("L")
ls.select_by_visibility=True; ls.select_crease=True; ls.select_border=True; ls.select_silhouette=True
ls.linestyle = ls.linestyle or bpy.data.linestyles.new("LS"); ls.linestyle.color=(0.32,0.32,0.33); ls.linestyle.thickness=1.3
# materials: white clay, faces differ by light
def mat(name, c):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=c; b.inputs["Roughness"].default_value=0.9
    return m
mw=mat("white",(0.86,0.86,0.84,1)); ma=mat("accent",(0.42,0.47,0.95,1))
for o in bpy.data.objects:
    if o.type=='MESH': o.data.materials.append(ma if o.name.startswith("accent") else mw)
w=bpy.data.worlds.new("W"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(0.80,0.79,0.77,1); w.node_tree.nodes["Background"].inputs[1].default_value=0.9
bpy.ops.object.light_add(type='SUN'); sun=bpy.context.object; sun.data.energy=2.2; sun.data.angle=math.radians(8); sun.rotation_euler=(math.radians(40),math.radians(10),math.radians(200))
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.view_settings.view_transform = 'Standard'
sc.render.filepath = "/home/claude/pp/test_iso2.png"
bpy.ops.render.render(write_still=True)
