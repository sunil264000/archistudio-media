"""Spec generator for dd23 (RC shear wall / special structural wall with boundary elements). Wall runs along x, camera at -y.
Concrete is a cut-away (lower part only) so the steel cage stays visible. Geometry is illustrative, not to scale.
Facts: pipeline/research/dd23.md (IS 13920 Cl 9.1.2/9.1.4/9.1.5/9.4.1/9.4.5, NICEE IITK Earthquake Tip 23)."""
import json
H = 1.8; XB = 1.0; BE = 0.4; T0, T1 = 0.0, 0.2; E0, E1 = -0.06, 0.26
b = 0.024
ends = [(-XB, -XB + BE), (XB - BE, XB)]
bev = []
for x0, x1 in ends:
    for x in (x0 + 0.05, (x0 + x1) / 2, x1 - 0.05):
        for y in (E0 + 0.05, E1 - 0.05):
            bev.append([x - b / 2, x + b / 2, y - b / 2, y + b / 2, -0.25, H])
ties = []; t = 0.012
z = 0.1
while z < H - 0.05:
    for x0, x1 in ends:
        a0, a1, c0, c1 = x0 + 0.03, x1 - 0.03, E0 + 0.03, E1 - 0.03
        ties += [[a0, a1, c0, c0 + t, z, z + t], [a0, a1, c1 - t, c1, z, z + t], [a0, a0 + t, c0, c1, z, z + t], [a1 - t, a1, c0, c1, z, z + t]]
    z += 0.12
webv = []
for x in (-0.45, -0.25, -0.05, 0.15, 0.35):
    for y in (0.045, 0.155):
        webv.append([x + 0.05 - b / 2, x + 0.05 + b / 2, y - b / 2, y + b / 2, -0.25, H])
webh = []
z = 0.15
while z < H - 0.05:
    for y in (0.03, 0.17):
        webh.append([-XB + 0.04, XB - 0.04, y - b / 2, y + b / 2, z, z + b])
    z += 0.22
CZ = 0.75
conc = [[-XB + BE, XB - BE, T0, T1, 0.0, CZ], [-XB, -XB + BE, E0, E1, 0.0, CZ], [XB - BE, XB, E0, E1, 0.0, CZ]]
dd23 = dict(id="dd23", ep=23, title=["SHEAR WALL:", "BHOOKAMP KA KAVACH"],
 hook="Bhookamp mein building ko kaun pakadta hai?",
 end=["Kinare pe column jaisi ties,", "beech mein steel ki jaali"],
 next="Next: Beam-column joint", comment="Tumhari building mein lift ke aas-paas mote RCC walls dikhe hain? Haan / Nahi likho 👇",
 len_x=2.6, ground_z=-0.35, cam_z=0.6, cam_r=6.6, lens=34, shift_x=0.1, shift_y=0.0, cam_a=[-72, -50], cam_h=[1.6, 2.2],
 layers=[
  dict(name="footing", label="Neev: bars andar anchor", x=[-1.3, 1.3], y=[-0.4, 0.6], z=[-0.35, 0.0], ax=-1.1, ay=-0.4, az=-0.1, mat="concrete_dark"),
  dict(name="bev", label="Kinare: column jaisa boundary element", parts=bev, x=[-XB, XB], y=[E0, E1], z=[-0.25, H], ax=XB - 0.05, ay=E0 + 0.05, az=1.55, mat="rebar", key=True),
  dict(name="ties", label="Paas-paas ties, 135° hook", parts=ties, x=[-XB, XB], y=[E0, E1], z=[0.1, H], ax=XB - BE + 0.03, ay=E0 + 0.03, az=1.18, mat="pvc", key=True),
  dict(name="webv", label="Beech: steel jaali, 0.25%+", parts=webv, x=[-0.45, 0.45], y=[0.03, 0.17], z=[-0.25, H], ax=0.0, ay=0.045, az=1.35, mat="rebar"),
  dict(name="webh", label="200 mm se mota: 2 jaali", parts=webh, x=[-XB, XB], y=[0.0, 0.2], z=[0.15, H], ax=-0.3, ay=0.03, az=0.81, mat="rebar"),
  dict(name="conc", label="Wall: kam se kam 150 mm", parts=conc, x=[-XB, XB], y=[E0, E1], z=[0.0, CZ], ax=-0.2, ay=T0, az=0.4, mat="concrete_light", key=True),
 ],
 sources=["IS 13920:1993 Ductile detailing of RC structures subjected to seismic forces (law.resource.org): Cl 9.1.2 wall thickness preferably not less than 150 mm; Cl 9.1.4 minimum reinforcement 0.0025 of gross area in each direction; Cl 9.1.5 two curtains when factored shear stress exceeds 0.25 sqrt(fck) or thickness exceeds 200 mm; Cl 9.4.1 boundary elements where extreme fibre compressive stress exceeds 0.2 fck; Cl 9.4.5 boundary elements with special confining reinforcement (Cl 7.4) over full height; Cl 3.4 hoop with 135 degree hook and 10d extension",
          "IS 13920:2016 summary (infralens.in Cl 9): minimum thickness 150 mm, 0.25% each direction, two curtains above 200 mm, boundary elements above 0.2 fck with column-type confinement",
          "NICEE / IIT Kanpur Earthquake Tip 23 (C.V.R. Murty), Why are buildings with shear walls preferred in seismic zones: walls 150-400 mm thick, at least 0.25% steel each way in one or two curtains, boundary elements with closely spaced 135-degree ties like columns, vertical bars anchored in the foundation, walls symmetric in plan in both directions"])
json.dump(dd23, open("tools/dd/specs/dd23.json", "w"), indent=1, ensure_ascii=False); print("ok", len(ties), len(bev))
