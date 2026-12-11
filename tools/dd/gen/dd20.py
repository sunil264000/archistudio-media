"""Spec generator for dd20 (inspection chamber). Drain runs along x; the +x half of the chamber is cut away (section) so the
channel and benching are visible from the camera at +x/-y. Facts: pipeline/research/dd20.md (IS 1742:1983, IS 4111 Part 1:1986)."""
import json
lx = 1.6; X1 = lx / 2
H = 0.6                       # wall top
walls = [[-0.63, -0.40, 0.0, 1.26, 0.0, H], [-0.63, 0.40, 0.0, 0.23, 0.0, H], [-0.63, 0.40, 1.03, 1.26, 0.0, H]]
bench = [[-0.40, 0.40, 0.23, 0.42, 0.0, 0.16], [-0.40, 0.40, 0.42, 0.57, 0.0, 0.11],
         [-0.40, 0.40, 0.69, 0.84, 0.0, 0.11], [-0.40, 0.40, 0.84, 1.03, 0.0, 0.16]]
frame = [[-0.63, 0.40, 0.0, 0.33, H, H + 0.06], [-0.63, 0.40, 0.93, 1.26, H, H + 0.06], [-0.63, -0.30, 0.33, 0.93, H, H + 0.06]]
dd20 = dict(id="dd20", ep=20, title=["INSPECTION CHAMBER:", "DRAINAGE KA DARWAZA"],
 hook="Naali jaam? Ye dabba na ho toh floor todna padega",
 end=["Har mod, dhalaan ya pipe size", "badle: wahan ek chamber"],
 next="Kal: Septic tank", comment="Tumhare ghar ke bahar ye dhakkan hai? Haan / Na likho 👇",
 len_x=lx, ground_z=0.0, cam_z=0.15, cam_r=3.7, lens=34, shift_x=0.15, shift_y=0.0, cam_a=[-32, -10], cam_h=[2.2, 2.7],
 layers=[
  dict(name="bed", label="Concrete bed (neeche)", y=[-0.1, 1.36], z=[-0.15, 0.0], x=[-0.75, X1], mat="concrete_dark"),
  dict(name="walls", label="Eent ki deewar: kam se kam 1 eent", parts=walls, y=[0.0, 1.26], z=[0.0, H], x=[-0.63, 0.40], ay=0.12, az=0.45, mat="brick"),
  dict(name="inlet", label="Ghar se aata pipe", y=[0.57, 0.69], z=[0.0, 0.12], x=[-1.15, -0.30], ax=-0.34, mat="pvc"),
  dict(name="channel", label="Channel: aadha gol, pipe jitna", y=[0.57, 0.69], z=[0.0, 0.03], x=[-0.40, 0.40], ax=0.30, mat="concrete", key=True),
  dict(name="bench", label="Benching: channel ki taraf dhalaan", parts=bench, y=[0.23, 1.03], z=[0.0, 0.16], x=[-0.40, 0.40], ax=0.35, ay=0.34, az=0.16, mat="concrete", key=True),
  dict(name="outlet", label="Aage sewer ki taraf", y=[0.57, 0.69], z=[0.0, 0.12], x=[0.40, X1], ax=X1, mat="pvc"),
  dict(name="frame", label="Frame + slab upar", parts=frame, y=[0.0, 1.26], z=[H, H + 0.06], x=[-0.63, 0.40], ay=1.1, mat="concrete_dark"),
  dict(name="lid", label="Dhakkan khol ke safai", y=[0.33, 0.93], z=[H + 0.35, H + 0.40], x=[-0.30, 0.30], ax=0.30, mat="concrete", key=True),
 ],
 sources=["IS 1742:1983 Code of practice for building drainage: Cl 4.9 manhole or inspection chamber at every change of alignment, gradient or diameter of a drain; Cl 4.3.4 no bends or junctions except at manholes / inspection chambers; Cl 4.9.5 walls one brick thick up to 1.5 m depth, Cl 4.9.9 English bond in cement mortar not leaner than 1:3; Cl 4.9.4 concrete base; Cl 4.9.7 channel semi-circular in the bottom half with diameter equal to the drain; Cl 4.9.11 benching with no lodgement for splashings; Cl 4.9.8.1 no inspection chamber inside a building",
          "IS 4111 (Part 1):1986 Ancillary structures in sewerage system, manholes: Cl 3.2.1 manholes at every change of alignment, gradient or diameter; Cl 4.2 bed concrete; Cl 4.4 wall never less than one brick length; Cl 4.7 channels semi-circular in bottom half, diameter equal to sewer; Cl 5.2 benching falls towards the invert"])
json.dump(dd20, open("tools/dd/specs/dd20.json", "w"), indent=1, ensure_ascii=False); print("ok")
