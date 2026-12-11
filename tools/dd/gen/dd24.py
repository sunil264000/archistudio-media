"""Spec generator for dd24 (exterior beam-column joint, IS 13920 ductile detailing). Column along z at x 0.2..0.6,
beam comes from -x into the column, camera at -y. Concrete is a cut-away stub (column foot + beam far end) so the
cage stays visible. Geometry is illustrative, not to scale. Joint ties in teal (the key point).
Facts: pipeline/research/dd24.md (IS 13920:1993 Cl 3.4/6.2.5/6.3.5/7.4.1/7.4.6/8.1, NICEE IITK EQ Tips 19+20,
civilengineeringweb IS 13920:2016 beam detailing)."""
import json
b = 0.024; t = 0.012; tj = 0.02
CX0, CX1, CY0, CY1 = 0.2, 0.6, -0.2, 0.2          # column 400 x 400 (illustrative)
ZB, ZT = -0.95, 1.3                                # column extent shown
BZ0, BZ1 = 0.0, 0.45                               # beam depth (joint zone z)
BX0 = -1.0                                        # beam far end
BY0, BY1 = -0.15, 0.15
# column main bars: 4 corners + 4 middle (inside the cover)
cb = []
cx = [CX0 + 0.05, (CX0 + CX1) / 2, CX1 - 0.05]; cy = [CY0 + 0.05, 0.0, CY1 - 0.05]
for x in cx:
    for y in cy:
        if x == cx[1] and y == cy[1]: continue
        cb.append([x - b / 2, x + b / 2, y - b / 2, y + b / 2, ZB + 0.05, ZT])
def loop(x0, x1, y0, y1, z, t=t):
    return [[x0, x1, y0, y0 + t, z, z + t], [x0, x1, y1 - t, y1, z, z + t], [x0, x0 + t, y0, y1, z, z + t], [x1 - t, x1, y0, y1, z, z + t]]
a0, a1, c0, c1 = CX0 + 0.03, CX1 - 0.03, CY0 + 0.03, CY1 - 0.03
# column ties outside the joint: close (0.09) within lo = 0.5 of each joint face, wider (0.2) beyond
ct = []
z = BZ0 - 0.06
while z > ZB + 0.1:
    ct += loop(a0, a1, c0, c1, z); z -= 0.09 if z > BZ0 - 0.5 else 0.2
z = BZ1 + 0.05
while z < ZT - 0.05:
    ct += loop(a0, a1, c0, c1, z); z += 0.09 if z < BZ1 + 0.5 else 0.2
# ties INSIDE the joint (Cl 8.1)
jt = []
for z in (0.06, 0.15, 0.24, 0.33, 0.40):
    jt += loop(a0 - 0.004, a1 + 0.004, c0 - 0.004, c1 + 0.004, z, tj)
# beam bars: 3 top + 3 bottom, run into the column and turn 90 deg (top bends down, bottom bends up) near the far face
bb = []
XT = CX1 - 0.09   # bend line inside the column, beyond its inner face
for y in (-0.09, 0.0, 0.09):
    zt, zb = BZ1 - 0.06, BZ0 + 0.05
    bb.append([BX0 + 0.04, XT + b / 2, y - b / 2, y + b / 2, zt, zt + b])          # top bar
    bb.append([XT - b / 2, XT + b / 2, y - b / 2, y + b / 2, zt - 0.62, zt + b])   # down leg
    bb.append([BX0 + 0.04, XT + b / 2 - 0.04, y - b / 2, y + b / 2, zb, zb + b])   # bottom bar
    bb.append([XT - 0.04 - b / 2, XT - 0.04 + b / 2, y - b / 2, y + b / 2, zb, zb + 0.62])  # up leg
# beam stirrups: first at 50 mm from the column face, close over 2d (~0.9 m), then wider
bs = []
x = CX0 - 0.05
while x > BX0 + 0.05:
    bs += [[x, x + t, BY0 + 0.03, BY1 - 0.03, BZ0 + 0.02, BZ0 + 0.02 + t], [x, x + t, BY0 + 0.03, BY1 - 0.03, BZ1 - 0.02 - t, BZ1 - 0.02],
           [x, x + t, BY0 + 0.03, BY0 + 0.03 + t, BZ0 + 0.02, BZ1 - 0.02], [x, x + t, BY1 - 0.03 - t, BY1 - 0.03, BZ0 + 0.02, BZ1 - 0.02]]
    x -= 0.1 if x > CX0 - 0.9 else 0.2
conc = [[CX0, CX1, CY0, CY1, ZB, ZB + 0.3], [BX0, BX0 + 0.3, BY0, BY1, BZ0, BZ1]]
dd24 = dict(id="dd24", ep=24, title=["BEAM-COLUMN JOINT:", "TIES ANDAR BHI"],
 hook="Joint mein ties chhodi = bhookamp mein crack",
 end=["Joint ke andar bhi ties,", "beam bars mod ke anchor"],
 next="Next: Retaining wall", comment="Tumhari site pe beam-column joint ke andar ties dekhi hain? Haan / Nahi likho 👇",
 len_x=2.6, ground_z=-0.95, cam_z=0.15, cam_r=4.0, lens=34, shift_x=0.07, shift_y=0.0, cam_a=[-74, -52], cam_h=[1.5, 2.1],
 layers=[
  dict(name="colbars", label="Column ke main bars", parts=cb, x=[CX0, CX1], y=[CY0, CY1], z=[ZB, ZT], ax=CX1 - 0.05, ay=CY0 + 0.05, az=1.15, mat="rebar"),
  dict(name="colties", label="Joint ke paas: ties max 100 mm", parts=ct, x=[CX0, CX1], y=[CY0, CY1], z=[ZB, ZT], ax=CX1 - 0.03, ay=CY0 + 0.03, az=-0.3, mat="pvc"),
  dict(name="beambars", label="Beam bars: 90° mod ke anchor", parts=bb, x=[BX0, CX1], y=[BY0, BY1], z=[BZ0 - 0.2, BZ1 + 0.2], ax=-0.7, ay=-0.09, az=BZ1 - 0.05, mat="rebar", key=True),
  dict(name="jointties", label="Joint ke andar bhi ties, 135° hook", parts=jt, x=[CX0, CX1], y=[CY0, CY1], z=[BZ0, BZ1], ax=CX1 - 0.03, ay=CY0 + 0.03, az=0.24, mat="chem", key=True),
  dict(name="beamst", label="Pehla stirrup: face se 50 mm", parts=bs, x=[BX0, CX0], y=[BY0, BY1], z=[BZ0, BZ1], ax=CX0 - 0.05, ay=BY0 + 0.03, az=0.02, mat="glass"),
  dict(name="conc", parts=conc, x=[BX0, CX1], y=[CY0, CY1], z=[ZB, BZ1], ax=CX0 + 0.05, ay=CY0, az=ZB + 0.15, mat="concrete_light"),
 ],
 sources=["IS 13920:1993 Ductile detailing of RC structures subjected to seismic forces (law.resource.org): Cl 8.1 special confining reinforcement of the column end shall be provided through the joint as well (unless confined per 8.2); Cl 6.2.5 external joint: top and bottom beam bars anchored beyond the inner face of the column by Ld + 10 db minus allowance for 90 degree bend; Cl 6.3.5 first beam hoop within 50 mm of the joint face, close hoops over 2d; Cl 7.4.1 confined length lo not less than larger column dimension, 1/6 clear span, 450 mm; Cl 7.4.6 hoop spacing <= 1/4 min dimension, need not be less than 75 mm nor more than 100 mm; Cl 3.4 hoop = closed stirrup with 135 degree hook and 10d extension (>= 75 mm)",
          "NICEE / IIT Kanpur Earthquake Tip 20 (C.V.R. Murty), How do beam-column joints in RC buildings resist earthquakes?: closely spaced closed-loop ties around column bars continue through the joint (IS 13920), exterior joints need beam bars anchored into the column; joint diagonal cracking/crushing is hard to repair",
          "NICEE / IIT Kanpur Earthquake Tip 19, columns: ties near the joint at <= D/4 (not < 75 mm, not > 100 mm), confined end length >= larger column dimension, 1/6 column height, 450 mm, 135 degree hooks with 10d extension",
          "civilengineeringweb.com, Ductile detailing of beam as per IS 13920:2016: first stirrup within 50 mm of the column face, 135 degree hooks, exterior anchorage = Ld + 10 db - 90 degree bend allowance"])
json.dump(dd24, open("tools/dd/specs/dd24.json", "w"), indent=1, ensure_ascii=False); print("ok", len(jt), len(ct), len(bs))
