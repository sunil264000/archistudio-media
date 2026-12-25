"""Spec generator for dd28 (rainwater recharge pit). Half-section through the ground: soil cut at y = 0, camera at -y looking down a little.
Geometry illustrative, not to scale. Facts: pipeline/research/dd28.md (CGWB standard designs / rain water harvesting guidelines; IS 15797:2008)."""
import json
PX0, PX1, PY, D = -0.48, 0.42, 0.62, -1.30              # pit left, right, back, bottom
SX0, SX1, SY, SB = -0.92, 0.86, 0.95, -1.62             # soil block
soil = [[SX0, PX0, 0.0, SY, SB, 0.0], [PX1, SX1, 0.0, SY, SB, 0.0], [PX0, PX1, PY, SY, SB, 0.0], [PX0, PX1, 0.0, PY, SB, D]]
W = 0.075
e = 0.006                                                # the lining stands a hair proud of the cut earth (no coplanar faces)
curb = [[PX0 - W, PX0 + e, -e, PY + W, -0.34, 0.09], [PX1 - e, PX1 + W, -e, PY + W, -0.34, 0.09], [PX0 + e, PX1 - e, PY - e, PY + W, -0.34, 0.09]]     # brick lining at the top of the pit
# desilting chamber on the left of the pit, pipe from the roof into it, pipe on into the pit
CH = [-0.86, -0.60]                                      # chamber x range is inside the left soil: drawn on top of the ground as a brick box
cham = [[-0.90, -0.62, 0.02, 0.08, 0.0, 0.26], [-0.90, -0.62, 0.36, 0.42, 0.0, 0.26], [-0.90, -0.84, 0.08, 0.36, 0.0, 0.26], [-0.68, -0.62, 0.08, 0.36, 0.0, 0.26]]
OX = 0.02
dd28 = dict(id="dd28", ep=28, engine="studio", slow=0.5, min_dur=15.0, bevel=0.003, title=["RECHARGE PIT:", "BAARISH WAPAS ZAMEEN MEIN"],
 hook="Chhat ka paani naali mein? Zameen mein bhejo",
 end=["Boulder, gravel, sand:", "paani saaf hoke neeche"],
 next="Next: Filler slab", comment="Tumhare ghar mein rainwater harvesting hai? Haan / Nahi likho 👇",
 len_x=2.6, ground_z=SB, cam_z=-0.45, cam_r=7.3, lens=34, shift_x=0.122, shift_y=-0.02, cam_a=[-108, -80], cam_h=[1.9, 2.9],
 layers=[
  dict(name="soil", label="Gaddha: 1-2 m chauda, 2-3 m gehra", why="Chhat 100 sq m tak ho to aisa pit chalta hai", parts=soil, x=[SX0, SX1], y=[0, SY], z=[SB, 0.0], ax=0.64, ay=0.0, az=-1.40, mat="soil_brown"),
  dict(name="boulder", label="Boulders: 5-20 cm", why="Sabse neeche: bade gap se paani jaldi utarta hai", stones={"box": [PX0, PX1, 0.0, PY, D, -0.86], "r": [0.065, 0.105], "seed": 4, "fill": 9000}, x=[PX0, PX1], y=[0, PY], z=[D, -0.86], ax=0.30, ay=0.0, az=-1.08, mat="boulder"),
  dict(name="gravel", label="Gravel: beech ki layer", why="Sand ko neeche girne se rokta hai", stones={"box": [PX0, PX1, 0.0, PY, -0.89, -0.60], "r": [0.026, 0.040], "seed": 9, "fill": 26000}, x=[PX0, PX1], y=[0, PY], z=[-0.89, -0.60], ax=0.30, ay=0.0, az=-0.74, mat="pebble"),
  dict(name="sand", label="Coarse sand: 1.5-2 mm", why="Mitti yahin ruk jaati hai, upar se saaf kar lo", parts=[[PX0 + 0.002, PX1 - 0.002, 0.0, PY - 0.002, -0.615, -0.36]], x=[PX0, PX1], y=[0, PY], z=[-0.615, -0.36], ax=0.30, ay=0.0, az=-0.48, mat="sand", key=True),
  dict(name="curb", label="Upar eent ki lining", why="Kinare ki mitti pit mein nahi girti", parts=curb, x=[PX0 - W, PX1 + W], y=[0, PY + W], z=[-0.34, 0.09], ax=PX1 + W, ay=0.0, az=-0.10, mat="brick"),
  dict(name="cham", label="Chamber: kachra yahin", why="Patte aur ret pit se pehle hi ruk jaate hain", parts=cham, x=[-0.90, -0.62], y=[0.02, 0.42], z=[0.0, 0.26], ax=-0.62, ay=0.2, az=0.22, mat="brick"),
  dict(name="pipe", label="Chhat ka pipe + bypass", why="Pehli baarish bahar nikaalo, wahi gandagi laati hai", cyls=[[-0.76, 0.22, 0.20, -0.76, 0.22, 1.02, 0.045, 24], [-0.62, 0.22, 0.13, -0.40, 0.22, 0.13, 0.04, 24], [-0.76, 0.22, 0.60, -0.98, 0.22, 0.52, 0.035, 24]], x=[-1.02, -0.40], y=[0.17, 0.27], z=[0.09, 1.15], ax=-0.72, ay=0.2, az=0.85, mat="pvc", key=True),
  dict(name="water", label="Paani zameen mein", parts=[[PX0 + e, PX1 - e, 0.004, PY - e, -0.36, -0.20]], x=[PX0, PX1], y=[0, PY], z=[-0.36, -0.20], ax=0.20, ay=0.0, az=-0.27, mat="water", key=True),
 ],
 sources=["CGWB (Central Ground Water Board), Standard designs of artificial recharge structures for Delhi: boulders 5-20 cm at the bottom, gravel in the middle, coarse sand 1.5-2.0 mm at the top so that silt deposits on top and can easily be removed; by-pass arrangement before the collection chamber to reject the first showers",
          "Vikaspedia (Government of India), Rain water harvesting techniques to augment ground water: recharge pits for buildings with a roof area of 100 sq m, generally 1 to 2 m wide and 2 to 3 m deep, back filled with boulders, gravel and coarse sand",
          "IS 15797:2008 Roof top rainwater harvesting, guidelines (BIS)"])
json.dump(dd28, open("tools/dd/specs/dd28.json", "w"), indent=1, ensure_ascii=False); print("ok")
