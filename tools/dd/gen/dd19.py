"""Spec generator for dd19 (rainwater outlet / khurra). Wall + parapet run along x; outside = -y. Camera looks at the +x cut face,
so the khurra, the outlet notch and the spout sit at the +x end (section through the outlet).
Facts: pipeline/research/dd19.md (BMTPC HBD 12; CPWD DSR wording via SBI BOQ Item 1.3; IS 2527:1984 Cl 5.1, 5.2.2.2, Table 3)."""
import json
lx = 1.6; X1 = lx / 2
KX = 0.35            # khurra from x=KX to the cut face (0.45 m)
OX = 0.58            # outlet opening from x=OX to the cut face
S0 = 0.158           # top of PVC sheet
screed = [[-X1, KX, 0.23, 0.68, S0, 0.23], [-X1, X1, 0.68, 0.87, S0, 0.26], [-X1, X1, 0.87, 1.05, S0, 0.29]]  # slope exaggerated for clarity
parapet = [[-X1, OX, 0.0, 0.23, 0.15, 0.95], [OX, X1, 0.0, 0.23, 0.30, 0.95]]
dd19 = dict(id="dd19", ep=19, title=["KHURRA:", "CHHAT KA PAANI KAHAN JAAYE?"],
 hook="Chhat pe paani rukta hai? Ye 45 cm missing hai",
 end=["Khurra neecha + kinare gol,", "~30 m² chhat pe ek 100 mm pipe"],
 next="Kal: Inspection chamber", comment="Tumhari chhat pe baarish ke baad paani rukta hai? Haan / Na likho 👇",
 len_x=lx, ground_z=0.0, cam_z=0.0, cam_r=4.6, lens=34, shift_x=0.22, shift_y=0.0, cam_a=[-30, -8], cam_h=[2.3, 2.8],
 layers=[
  dict(name="wall", label="", y=[0.0, 0.23], z=[-1.0, 0.0], mat="brick"),
  dict(name="slab", label="RCC roof slab", y=[-0.1, 1.05], z=[0.0, 0.15], mat="concrete_dark"),
  dict(name="pvc", label="PVC sheet neeche (~1 m x 1 m)", y=[0.0, 0.95], z=[0.15, S0], x=[X1 - 1.0, X1], ay=0.85, mat="dpc", key=True),
  dict(name="screed", label="Terrace ka slope khurra ki taraf", parts=screed, y=[0.23, 1.05], z=[S0, 0.29], ay=0.9, az=0.26, mat="floor"),
  dict(name="khurra", label="Khurra 45x45 cm: CC 1:2:4, ~5 cm, neecha", y=[0.23, 0.68], z=[S0, 0.178], x=[KX, X1], ax=0.6, ay=0.45, az=0.178, mat="concrete", key=True),
  dict(name="parapet", label="Parapet mein outlet ka raasta", parts=parapet, y=[0.0, 0.23], z=[0.15, 0.95], az=0.6, mat="brick"),
  dict(name="spout", label="Outlet: kinare gol, paani smooth", y=[-0.19, 0.25], z=[0.165, 0.24], x=[0.62, 0.76], ax=0.76, mat="pvc", key=True),
  dict(name="pipe", label="100 mm pipe: ~30 m² chhat pe ek", y=[-0.27, -0.15], z=[-1.0, 0.25], x=[0.63, 0.75], ax=0.75, az=-0.5, mat="pvc", key=True),
 ],
 sources=["BMTPC House Building Digest 12 (Prevention of Dampness): khurra is a depressed portion of the roof just before the rainwater pipe outlet, about 45 x 45 cm, cement concrete about 1:2:4, about 5 cm thick, over a thin plastic or aluminium sheet, top lower than the adjacent roof, sloping uniformly to the outlet, sides of khurra and outlet well rounded; RCC roofs normally sloped; one 10 cm rainwater pipe for every 30 sq m of roof",
          "CPWD DSR item wording (SBI terrace repair BOQ, Item 1.3): making khurras 45x45 cm with average minimum thickness of 5 cm cement concrete 1:2:4 over PVC sheet 1 m x 1 m x 400 micron, finished with 12 mm cement plaster 1:3, rounding the edges and finishing the outlet",
          "IS 2527:1984 Code of practice for fixing rainwater gutters and down pipes for roof drainage: Cl 5.1 roofs designed for effectual drainage; 5.2.2.2 round-cornered outlets give smoother flow; Table 3: 100 mm pipe serves 28.5 m2 of roof at 150 mm/h rainfall (42.7 m2 at 100 mm/h)"])
json.dump(dd19, open("tools/dd/specs/dd19.json", "w"), indent=1, ensure_ascii=False); print("ok")
