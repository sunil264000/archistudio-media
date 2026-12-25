"""Spec generator for dd25 (cantilever retaining wall with weep holes + gravel filter). Section in the x-z plane, extruded along y (0..1),
camera at -y. Retained soil on +x side. Geometry illustrative, not to scale.
Facts: pipeline/research/dd25.md (IS 14458 Part 1:1998 Cl 3.1.6 + Table 1/2 notes; JK Cement weep-hole guide; Tensar weep-hole article)."""
import json
B0, B1, BZ = -0.8, 0.95, -0.3          # base slab (toe left, heel right)
S0, S1, H = -0.32, -0.08, 1.55         # stem
G0, G1, GT = -0.08, 0.22, 1.3          # gravel drainage layer (stops below top)
p = 0.035
weep = []
for z, ys in ((0.22, (0.2, 0.7)), (0.82, (0.45,))):
    for y in ys:
        weep.append([S0 - 0.13, G0 + 0.1, y - p, y + p, z - p, z + p])
soil = [[G1 + 0.02, B1, 0, 1, 0.0, H], [B1, 1.15, 0, 1, BZ, H], [G0, G1 + 0.02, 0, 1, GT, H]]
dd25 = dict(id="dd25", ep=25, title=["RETAINING WALL:", "WEEP HOLES KA KAAM"],
 hook="Deewar mein chhed... galti nahi, zaroorat hai",
 end=["Chhed band = paani ka dabav,", "deewar pe dhakka"],
 next="Next: Chajja cantilever", comment="Tumhare area mein kisi retaining wall ke chhed se paani nikalta dekha hai? Haan / Nahi likho 👇",
 len_x=2.6, ground_z=BZ, cam_z=0.55, cam_r=6.3, lens=34, shift_x=0.13, shift_y=0.0, cam_a=[-122, -104], cam_h=[1.4, 1.9],
 layers=[
  dict(name="base", label="Base slab: toe + heel", x=[B0, B1], y=[0, 1], z=[BZ, 0.0], ax=B0 + 0.1, ay=0.0, az=-0.15, mat="concrete_dark"),
  dict(name="stem", label="Stem: mitti ko rokti", x=[S0, S1], y=[0, 1], z=[0.0, H], ax=S0, ay=0.0, az=1.3, mat="concrete", key=True),
  dict(name="weep", label="Weep holes: ~1-2 m pe", parts=weep, x=[S0 - 0.13, G0 + 0.1], y=[0.165, 0.735], z=[0.18, 0.86], ax=S0 - 0.13, ay=0.165, az=0.22, mat="pvc", key=True),
  dict(name="gravel", label="Gravel / rubble: paani neeche", x=[G0, G1], y=[0, 1], z=[0.0, GT], ax=0.07, ay=0.0, az=0.6, mat="gravel", key=True),
  dict(name="geo", label="Filter kapda: mitti roke", x=[G1, G1 + 0.02], y=[0, 1], z=[0.0, GT], ax=G1 + 0.01, ay=0.0, az=1.05, mat="chem"),
  dict(name="soil", label="Peeche mitti + baarish ka paani", parts=soil, x=[G0, 1.15], y=[0, 1], z=[BZ, H], ax=0.6, ay=0.0, az=1.2, mat="soil_brown"),
 ],
 sources=["IS 14458 (Part 1):1998 Retaining wall for hill area - Guidelines, Selection of type of wall (BIS, archive.org): Cl 3.1.6 'Proper drainage behind the walls shall, therefore, be provided'; Table 1/2 notes: weep holes 15x15 cm at about 1-2 m c/c with rubble backing for drainage; 15 cm gravel layer on clayey foundation",
          "JK Cement, Weep holes in retaining walls - purpose, design and spacing: give trapped water a controlled exit; common rule about 1 m apart horizontally and vertically, staggered; lowest row about 100-150 mm above ground; gravel / coarse sand / filter fabric behind so sediment does not enter the weeps",
          "Tensar, What are weep holes in retaining walls: water behind a wall increases lateral pressure and can cause failure; free-draining aggregate behind the wall up to within 0.5 m of the top, geotextile filter to prevent clogging"])
json.dump(dd25, open("tools/dd/specs/dd25.json", "w"), indent=1, ensure_ascii=False); print("ok", len(weep))
