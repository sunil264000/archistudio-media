"""Spec generator for dd14 (toilet floor slope over a sunken slab). Floor toward camera (y<0), back wall y 0..0.23.
Floor trap at x=-0.8; mortar bed + tiles tilted (rot_y, exaggerated ~2 deg) so the floor rises away from the trap."""
import json
import math
ROT = -3.0; PIV = [-0.8, -0.03]; TN = math.tan(math.radians(-ROT))
mort = []
for k in range(10):
    xa = -1.0 + k * 0.2; xm = xa + 0.1
    mort.append([xa, xa + 0.2, -0.62, -0.012, -0.06, round(-0.03 + (xm + 0.8) * TN, 4)])
tiles = []
for i in range(5):
    for j in range(2):
        if (i, j) == (0, 1): continue  # gap for the trap grate
        x0 = -1.0 + i * 0.4; y0 = -0.62 + j * 0.3
        tiles.append([x0 + 0.003, x0 + 0.397, y0 + 0.003, y0 + 0.297, -0.03, -0.015])
spec = dict(id="dd14", ep=14, title=["TOILET FLOOR:", "SLOPE KA KHEL"],
 hook="Bathroom mein paani ruka? 1 cm ka khel.",
 end=["Slope trap ki taraf,", "waterproofing deewar tak"],
 next="Kal: Kitchen platform ki layers", comment="Tumhare bathroom mein paani kahan rukta hai? Batao 👇",
 len_x=2.0, cam_z=0.25, cam_r=4.8, lens=32, shift_x=0.08, shift_y=0.0, cam_a=[-62, -38], cam_h=[1.9, 2.5],
 layers=[
  dict(name="slab", label="Sunken RCC slab · 20-30 cm neeche", x=[-1.0, 1.0], y=[-0.62, 0.0], z=[-0.42, -0.30], mat="concrete_dark", ax=1.0, ay=-0.62, az=-0.36),
  dict(name="wall", label="Deewar", x=[-1.0, 1.0], y=[0.0, 0.23], z=[-0.42, 0.9], mat="brick", ax=1.0, ay=0.0, az=0.7),
  dict(name="wp", label="Waterproofing · deewar pe ~15 cm upar", parts=[[-1.0, 1.0, -0.62, -0.012, -0.30, -0.29], [-1.0, 1.0, -0.012, 0.0, -0.30, 0.15]],
       x=[-1.0, 1.0], y=[-0.62, 0.0], z=[-0.30, 0.15], mat="dpc", ax=0.6, ay=-0.012, az=0.1, key=True),
  dict(name="screed", label="Protective screed", x=[-1.0, 1.0], y=[-0.62, -0.012], z=[-0.29, -0.26], mat="concrete_light", ax=1.0, ay=-0.62, az=-0.275),
  dict(name="fill", label="Filling · brickbat / halka", x=[-1.0, 1.0], y=[-0.62, -0.012], z=[-0.26, -0.06], mat="brick_plain", ax=1.0, ay=-0.62, az=-0.16),
  dict(name="trap", label="Floor trap · sabse neecha point", x=[-0.86, -0.74], y=[-0.30, -0.18], z=[-0.29, -0.02], mat="steel", ax=-0.8, ay=-0.30, az=-0.02, key=True),
  dict(name="mortar", label="Mortar bed · slope ~1:100 trap taraf", parts=mort, x=[-1.0, 1.0], y=[-0.62, -0.012], z=[-0.06, 0.07], mat="concrete", ax=0.9, ay=-0.62, az=0.05, key=True),
  dict(name="tiles", label="Anti-skid tiles", parts=tiles, x=[-1.0, 1.0], y=[-0.62, -0.02], z=[-0.03, -0.015], mat="floor", rot_y=ROT, pivot=PIV, ax=0.4, ay=-0.62, az=0.09),
 ],
 sources=["jkcement.com 'What is a sunken slab': residential bathrooms usually 200-300 mm sunken; order slab, pipes+traps, waterproofing, protective screed, lightweight filling, sloped mortar, tiles; ponding test 48-72 h",
          "civilatwork.blogspot.com 'How to do bathroom waterproofing': brickbat coba sloped 1:100 to outlet; 25 mm fall over 3 m to nahani trap",
          "houzz.in 'How to make your bathroom watertight': slope 1/8-1/4 inch per foot to drain; membrane min 6 inch up the wall"])
json.dump(spec, open("tools/dd/specs/dd14.json", "w"), indent=1, ensure_ascii=False); print("ok")
