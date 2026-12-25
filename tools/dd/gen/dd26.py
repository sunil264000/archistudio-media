"""Spec generator for dd26 (RCC chajja cantilevering from a lintel over a window). Section in the x-z plane, extruded along y (0..1),
camera at -y. Wall thickness x 0..0.23, outside is -x, chajja projects to x=-0.6. Concrete and the wall above are a cut-away
(back half only, y 0.5..1) so the steel stays visible in front. Geometry illustrative, not to scale.
Facts: pipeline/research/dd26.md (SP 34:1987 Section 9 cantilever slabs; IS 456:2000 Cl 26.2.1, 23.2.1, 26.5.2.1, 26.3.3)."""
import json
WX = 0.23                      # wall / lintel width
PX = -0.60                     # chajja free end
LZ = 0.15                      # lintel depth (top level = chajja top)
CT = 0.10                      # chajja thickness (z 0.05..0.15)
CUT = 0.50                     # concrete only behind this y
b = 0.016; t = 0.009
ZB = LZ - 0.035                # underside of the chajja top bars
wall = [[0, WX, 0.62, 1.0, -0.95, 0.0], [0, WX, 0.0, 0.62, -0.95, -0.72]]            # jamb + sill wall
frame = [[0.07, 0.15, 0.0, 0.62, -0.05, 0.0], [0.07, 0.15, 0.57, 0.62, -0.72, -0.05], [0.07, 0.15, 0.0, 0.62, -0.72, -0.67],
         [0.07, 0.15, 0.0, 0.05, -0.67, -0.05], [0.095, 0.125, 0.295, 0.325, -0.67, -0.05]]   # head, post, sill member, cut post, mullion
# lintel cage: 4 bars along y + stirrups (loops in the x-z plane)
lb = [[x - b / 2, x + b / 2, 0.02, 0.98, z - b / 2, z + b / 2] for x in (0.045, 0.185) for z in (0.032, 0.092)]
y = 0.06
while y < 0.97:
    lb += [[0.03, 0.20, y, y + t, 0.016, 0.016 + t], [0.03, 0.20, y, y + t, 0.099, 0.099 + t],
           [0.03, 0.03 + t, y, y + t, 0.016, 0.108], [0.20 - t, 0.20, y, y + t, 0.016, 0.108]]
    y += 0.13
# chajja main bars: ON TOP, run from near the free end into the lintel
XA = 0.166                     # bend line inside the lintel
ys = [0.05 + 0.115 * k for k in range(9)]
cb = [[PX + 0.03, 0.0, yy - b / 2, yy + b / 2, ZB, ZB + b] for yy in ys]                    # the cantilever part, up to the wall face
ba = 0.022
an = []                                                                              # anchorage: the same bars continue INTO the lintel and turn down
for yy in ys:
    an += [[0.0, XA, yy - ba / 2, yy + ba / 2, ZB, ZB + ba], [XA - ba, XA, yy - ba / 2, yy + ba / 2, 0.02, ZB + ba]]
ds = [[x - t / 2 - 0.002, x + t / 2 + 0.002, 0.02, 0.98, ZB - 0.013, ZB] for x in (-0.50, -0.34, -0.18, -0.04)]   # distribution bars tied under the main bars
conc = [[PX, 0.0, CUT, 1.0, LZ - CT, LZ], [0.0, WX, CUT, 1.0, 0.0, LZ], [PX, PX + 0.035, CUT, 1.0, LZ - CT - 0.025, LZ - CT]]   # slab + lintel + drip lip
dd26 = dict(id="dd26", ep=26, engine="studio", title=["CHAJJA:", "STEEL UPAR KYUN?"],
 hook="Chajja ka steel neeche? Yahi sabse badi galti",
 end=["Cantilever mein steel UPAR,", "aur lintel ke andar anchor"],
 next="Next: Bhookamp bands", comment="Tumhari site pe chajja ka steel upar tha ya neeche? Upar / Neeche likho 👇",
 slow=0.5, min_dur=15.0, len_x=2.6, ground_z=-0.95, cam_z=-0.16, cam_r=3.8, lens=34, shift_x=0.07, shift_y=0.0, cam_a=[-150, -126], cam_h=[1.2, 1.9],
 layers=[
  dict(name="wall", label="Khidki ka opening", why="Khule hisse ke upar ki eent ko sahara chahiye", parts=wall, x=[0, WX], y=[0, 1], z=[-0.95, 0.0], ax=0.0, ay=0.30, az=-0.84, mat="brick"),
  dict(name="frame", parts=frame, x=[0.07, 0.15], y=[0, 0.62], z=[-0.72, 0.0], mat="wood"),
  dict(name="lbars", label="Lintel: opening ke upar beam", why="Lintel wazan ko dono taraf ki deewar pe daalta hai", parts=lb, x=[0.03, 0.20], y=[0.02, 0.98], z=[0.016, 0.108], ax=0.045, ay=0.02, az=0.032, mat="rebar"),
  dict(name="cbars", label="Main bars UPAR (tension upar)", why="Chajja neeche jhukta hai, isliye khichaav upar aata hai", parts=cb, x=[PX + 0.03, 0.0], y=[0.04, 0.98], z=[ZB, ZB + b], ax=-0.40, ay=0.05, az=ZB + b, mat="rebar", key=True),
  dict(name="anchor", label="Lintel ke andar Ld tak anchor", why="Anchor kam, to bar concrete se khinch ke nikal sakti hai", parts=an, x=[0.0, XA], y=[0.04, 0.98], z=[0.02, ZB + b - 0.001], ax=0.09, ay=0.05, az=ZB + b, mat="chem", key=True),
  dict(name="dist", label="Distribution bars: main bars ke neeche", why="Load baant-ti hain aur daraar rokti hain", parts=ds, x=[-0.51, -0.03], y=[0.02, 0.98], z=[ZB - 0.013, ZB], ax=-0.34, ay=0.30, az=ZB, mat="pvc"),
  dict(name="conc", label="Chajja + lintel ek saath cast", why="Dono ek hi casting mein, beech mein joint nahi", parts=conc, x=[PX, WX], y=[CUT, 1.0], z=[0.0, LZ + 0.001], ax=-0.42, ay=0.78, az=LZ, mat="concrete"),
  dict(name="above", x=[0, WX], y=[CUT, 1.0], z=[LZ, 0.80], mat="brick"),
 ],
 sources=["SP 34:1987 Handbook on Concrete Reinforcement and Detailing (BIS), Section 9 Slabs, cantilever slabs: the main reinforcement is placed in the TOP of a cantilever slab and extended a sufficient length over the support",
          "IS 456:2000 Plain and Reinforced Concrete (BIS): Cl 26.2.1 development length Ld = phi x sigma_s / (4 x tau_bd), bars must be anchored by Ld beyond the section; Cl 23.2.1 basic span / effective depth for a cantilever = 7; Cl 26.5.2.1 minimum steel in slabs 0.12 percent (HYSD) / 0.15 percent (mild steel) in either direction; Cl 26.3.3 main bar spacing not more than 3d or 300 mm",
          "DSCE (Manish S, Raghu T), Chajja or Sunshades notes: RCC chajja is reinforced in both directions and cast along with the lintel",
          "Comaron, Cantilever slab in house construction - design, reinforcement and common mistakes: bending puts the TOP face in tension, so main steel sits on top; putting it at the bottom like a normal slab is the biggest site mistake"])
OX = 0.33
for ly in dd26["layers"]:
    ly["x"] = [round(ly["x"][0] + OX, 4), round(ly["x"][1] + OX, 4)]
    if "ax" in ly: ly["ax"] = round(ly["ax"] + OX, 4)
    if ly.get("parts"): ly["parts"] = [[round(q[0] + OX, 4), round(q[1] + OX, 4)] + q[2:] for q in ly["parts"]]
json.dump(dd26, open("tools/dd/specs/dd26.json", "w"), indent=1, ensure_ascii=False); print("ok", len(lb), len(cb), len(ds))
