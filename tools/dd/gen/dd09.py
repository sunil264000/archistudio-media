"""Spec generator for dd09 (staircase waist slab). Tilted layers use rot_y + pivot (dd_blender)."""
import json, math
R, T, N = 0.15, 0.30, 6
X0 = -0.9; ang = math.degrees(math.atan2(R, T)); L = math.hypot(N * T, N * R); th = 0.15
PIV = [X0, 0.0]; ROT = -ang
def g(lx, lz):  # local (along slope, perpendicular) -> global x, z
    a = math.radians(ang); return round(X0 + lx * math.cos(a) - lz * math.sin(a), 4), round(lx * math.sin(a) + lz * math.cos(a), 4)
def rng(a, b, s):
    out = []; v = a
    while v <= b + 1e-9: out.append(round(v, 4)); v += s
    return out
mb = [[X0, X0 + L, y - 0.006, y + 0.006, -th + 0.02, -th + 0.032] for y in rng(-0.42, 0.42, 0.12)]
db = [[x - 0.004, x + 0.004, -0.46, 0.46, -th + 0.032, -th + 0.04] for x in rng(X0 + 0.1, X0 + L - 0.1, 0.2)]
steps = [[X0 + k * T, X0 + (k + 1) * T, 0.0, 0.5, k * R, (k + 1) * R] for k in range(N)]
ax_m, az_m = g(1.2, -th + 0.026); ax_d, az_d = g(0.9, -th + 0.036); ax_w, az_w = g(1.5, -th / 2)
spec = dict(id="dd09", ep=9, title=["SEEDHI KA", "WAIST SLAB"],
 hook="Seedhi ka asli wazan kaun uthata hai? Steps nahi!",
 end=["Steps sirf shape hain,", "load waist slab uthata hai"],
 next="Next: Cavity wall", comment="Tumhari seedhi ka riser kitna hai? Naap ke batao 👇",
 len_x=2.8, cam_z=0.35, cam_r=5.2, lens=32, shift_x=0.05, shift_y=0.0, cam_a=[-152, -128], cam_h=[1.7, 2.4],
 layers=[
  dict(name="floor", label="Neeche ka support (floor/beam)", x=[-1.4, X0], y=[-0.5, 0.5], z=[-th, 0.0], mat="concrete", ax=-1.15, ay=-0.5),
  dict(name="mbar", label="Main steel NEECHE · span ki disha", parts=mb, x=[X0, X0 + L], y=[-0.42, 0.42], z=[-th + 0.02, -th + 0.032],
       mat="rebar", rot_y=ROT, pivot=PIV, ax=ax_m, ay=-0.42, az=az_m, key=True),
  dict(name="dbar", label="Distribution bars · aadi", parts=db, x=[X0, X0 + L], y=[-0.46, 0.46], z=[-th + 0.032, -th + 0.04],
       mat="rebar", rot_y=ROT, pivot=PIV, ax=ax_d, ay=-0.46, az=az_d),
  dict(name="waist", label="Waist slab · ~span/20 mota", x=[X0, X0 + L], y=[0.0, 0.5], z=[-th, 0.0], mat="concrete_light",
       rot_y=ROT, pivot=PIV, ax=ax_w, ay=0.0, az=az_w, key=True),
  dict(name="steps", label="Steps · sirf shape + wazan", parts=steps, x=[X0, X0 + N * T], y=[0.0, 0.5], z=[0.0, N * R], mat="concrete_light",
       ax=X0 + 3.5 * T, ay=0.0, az=3.6 * R),
  dict(name="landing", label="Landing · upar ka support", x=[X0 + N * T, X0 + N * T + 0.5], y=[-0.5, 0.5], z=[N * R - th, N * R], mat="concrete", ax=X0 + N * T + 0.5, ay=-0.5),
 ],
 sources=["infralens.in/handbook/staircase-design: waist slab ~span/20-25; main steel at bottom along span; distribution bars transverse (0.12% bD); IS 456 cl 33; NBC residential riser max 190 mm, tread >= 250 mm",
          "theconstructor.org (longitudinally spanning RCC stair): waist slab spans between supports, step weight taken as dead load on the waist, distribution 0.12%"])
json.dump(spec, open("tools/dd/specs/dd09.json", "w"), indent=1); print("ok", round(ang, 2), round(L, 3))
