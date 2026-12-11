"""Spec generator for dd21 (septic tank, 5-user size from IS 2470 Pt 1 / CPHEEO training table). Tank runs along x;
the front (-y) long wall is left out (section) so both chambers are visible from the camera at -y.
Facts: pipeline/research/dd21.md (IS 2470 Part 1:1985, Trichy FSM training Module 3)."""
import json
H = 1.35; TWL = 1.05            # internal height = 1.05 liquid + 0.30 freeboard
X0, XP0, XP1, X1 = -0.80, 0.20, 0.315, 0.815   # ch1 1.0 m, partition, ch2 0.5 m
YB = 0.75                        # internal width 0.75 m
walls = [[X0 - 0.23, X0, -0.05, YB + 0.23, 0.0, H], [X1, X1 + 0.23, -0.05, YB + 0.23, 0.0, H], [X0 - 0.23, X1 + 0.23, YB, YB + 0.23, 0.0, H]]
part = [[XP0, XP1, 0.0, YB, 0.0, 0.55], [XP0, XP1, 0.0, YB, 0.75, H]]          # partition with a mid-depth opening
sludge = [[X0, XP0, 0.0, YB, 0.0, 0.24], [XP1, X1, 0.0, YB, 0.0, 0.08]]
water = [[X0, XP0, 0.46, YB, 0.24, TWL], [XP1, X1, 0.46, YB, 0.08, TWL]]   # back half only: T-pipes stay visible
inlet = [[-1.55, -0.62, 0.32, 0.43, 1.12, 1.23], [-0.73, -0.62, 0.32, 0.43, TWL - 0.30, 1.30]]
outlet = [[0.68, 1.55, 0.32, 0.43, 1.07, 1.18], [0.68, 0.79, 0.32, 0.43, TWL - 0.35, 1.25]]
cover = [[X0 - 0.23, X1 + 0.23, 0.38, YB + 0.23, H, H + 0.10]]
vent = [[-0.45, -0.39, 0.62, 0.68, H + 0.10, 2.15]]
dd21 = dict(id="dd21", ep=21, title=["SEPTIC TANK:", "2 CHAMBER KA RAAZ"],
 hook="Septic tank sirf gaddha nahi: andar 2 kamre hain",
 end=["2 chamber + T-pipe + vent,", "har 2 saal mein safai"],
 next="Kal: Sunken slab", comment="Tumhare ghar mein septic tank hai ya sewer line? Tank / Sewer likho 👇",
 len_x=2.4, ground_z=0.0, cam_z=0.7, cam_r=4.0, lens=34, shift_x=0.06, shift_y=0.0, cam_a=[-86, -68], cam_h=[2.3, 2.8],
 layers=[
  dict(name="base", label="Concrete base (kam se kam M15)", y=[-0.05, YB + 0.23], z=[-0.15, 0.0], x=[X0 - 0.23, X1 + 0.23], ay=0.0, mat="concrete_dark"),
  dict(name="walls", label="Andar chaudai kam se kam 750 mm", parts=walls, y=[-0.05, YB + 0.23], z=[0.0, H], x=[X0 - 0.23, X1 + 0.23], ax=X1 + 0.23, ay=0.3, az=0.5, mat="brick"),
  dict(name="part", label="2 chamber: pehla, doosre ka 2 guna", parts=part, y=[0.0, YB], z=[0.0, H], x=[XP0, XP1], ax=0.26, ay=0.0, az=0.95, mat="concrete", key=True),
  dict(name="sludge", label="Sludge neeche baithta hai", parts=sludge, y=[0.0, YB], z=[0.0, 0.24], x=[X0, X1], ax=-0.3, ay=0.0, az=0.12, mat="soil"),
  dict(name="water", label="Paani kam se kam 1 m gehra", parts=water, y=[0.46, YB], z=[0.08, TWL], x=[X0, X1], ax=-0.15, ay=0.46, az=TWL, mat="glass"),
  dict(name="inlet", label="Inlet T-pipe: ~300 mm paani mein", parts=inlet, y=[0.32, 0.43], z=[TWL - 0.30, 1.30], x=[-1.55, -0.62], ax=-1.2, az=1.2, mat="pvc", key=True),
  dict(name="outlet", label="Outlet T: neeche, saaf paani bahar", parts=outlet, y=[0.32, 0.43], z=[TWL - 0.35, 1.25], x=[0.68, 1.55], ax=1.3, az=1.15, mat="pvc"),
  dict(name="cover", label="Upar 300 mm khaali + dhakkan", parts=cover, y=[0.38, YB + 0.23], z=[H, H + 0.10], x=[X0 - 0.23, X1 + 0.23], ax=0.5, ay=0.38, az=H + 0.1, mat="concrete"),
  dict(name="vent", label="Vent pipe: gas bahar (jaali ke saath)", parts=vent, y=[0.62, 0.68], z=[H + 0.10, 2.15], x=[-0.45, -0.39], ax=-0.42, az=2.1, mat="pvc", key=True),
 ],
 sources=["IS 2470 (Part 1):1985 Code of practice for installation of septic tanks, design criteria and construction: Cl 3.4.6 tanks over 2000 L in two chambers, first chamber twice the capacity of the second; Cl 3.4.5.1 minimum width 750 mm, minimum liquid depth 1 m; Cl 3.4.8 minimum free board 300 mm; Cl 3.4.5.4 inlet T dip-pipe about 300 mm below top water level; Cl 3.4.5.5 outlet dip-pipe to about 1/3 of liquid depth; Cl 3.4.10 ventilating pipe with mosquito-proof mesh; Cl 4.1.1 floor at least M15 concrete; Cl 5.1 desludging at least once in 2 years for small domestic tanks; Cl 3.1.3 no untreated effluent into open drains",
          "Training programme on Faecal Sludge Management for engineers, Trichy Corporation, Module 3 (CPHEEO Manual + IS 2470 Parts 1 and 2): second compartment half of the first, minimum breadth 0.75 m, 300 mm free board, inlet T-pipe at least 300 mm below water level, outlet 50 mm below inlet, vent pipe for gases"])
json.dump(dd21, open("tools/dd/specs/dd21.json", "w"), indent=1, ensure_ascii=False); print("ok")
