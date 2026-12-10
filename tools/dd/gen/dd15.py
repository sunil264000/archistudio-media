"""Spec generator for dd15 (kitchen platform layers). Wall along x at y 0..0.23, platform in front (y<0).
Facts: pipeline/research/dd15.md (height 32-36 in, depth ~2 ft, granite 18-20 mm, brick/RCC supports, dado above)."""
import json
FL=0.015; TOP=0.85; G=0.02; BS=0.05; D=-0.60
floor_tiles=[]
for i in range(5):
    for j in range(3):
        x0=-1.0+i*0.4; y0=-0.9+j*0.3
        floor_tiles.append([x0+0.003,x0+0.397,y0+0.003,y0+0.297,0.0,FL])
dado=[]
for i in range(7):
    for k in range(2):
        x0=-1.0+i*0.3; z0=TOP+k*0.3
        dado.append([x0+0.002,min(x0+0.298,1.0),-0.01,0.0,z0+0.002,z0+0.298])
piers=[[-1.0,-0.885,D,0.0,FL,TOP-G-BS],[0.885,1.0,D,0.0,FL,TOP-G-BS],[-0.06,0.055,D,0.0,FL,TOP-G-BS]]
dd15=dict(id="dd15",ep=15,title=["KITCHEN PLATFORM:","ANDAR KYA HAI?"],
 hook="Kitchen platform: 32-36 inch. Andar kya hai?",
 end=["Height 32-36 inch, depth ~2 ft:","apni height ke hisaab se"],
 next="Kal: Darwaze ki chaukhat",comment="Tumhara kitchen platform kitna ooncha hai? Inch mein naap ke batao 👇",
 len_x=2.0,cam_z=0.55,cam_r=5.2,lens=32,shift_x=0.08,shift_y=0.0,cam_a=[-62,-38],cam_h=[1.9,2.5],
 layers=[
  dict(name="slab",label="Floor slab",x=[-1.0,1.0],y=[-0.9,0.23],z=[-0.12,0.0],mat="concrete_dark",ax=1.0,ay=-0.9,az=-0.06),
  dict(name="ftiles",label="Floor tiles",parts=floor_tiles,x=[-1.0,1.0],y=[-0.9,0.0],z=[0.0,FL],mat="floor",ax=0.6,ay=-0.9,az=FL),
  dict(name="wall",label="Kitchen ki deewar",x=[-1.0,1.0],y=[0.0,0.23],z=[FL,1.6],mat="brick",ax=1.0,ay=0.0,az=1.5),
  dict(name="piers",label="Support · eent ki chhoti deewar",parts=piers,x=[-1.0,1.0],y=[D,0.0],z=[FL,TOP-G-BS],mat="brick_plain",ax=1.0,ay=D,az=0.45),
  dict(name="base",label="Base slab · RCC ya kadappa",x=[-1.0,1.0],y=[D-0.01,0.0],z=[TOP-G-BS,TOP-G],mat="concrete",ax=1.0,ay=D-0.01,az=TOP-G-BS/2,key=True),
  dict(name="granite",label="Granite top · 18-20 mm",x=[-1.0,1.0],y=[D-0.03,0.0],z=[TOP-G,TOP],mat="granite",ax=0.7,ay=D-0.03,az=TOP,key=True),
  dict(name="dado",label="Dado tiles · daag aur chhinton se bachav",parts=dado,x=[-1.0,1.0],y=[-0.01,0.0],z=[TOP,TOP+0.6],mat="tile_white",ax=0.2,ay=-0.01,az=TOP+0.45),
 ],
 sources=["jkcement.com 'Kitchen slab guide': height usually 32-36 inch; granite 18-20 mm; support: brick masonry, RCC platform or modular frames",
          "ultratechcement.com 'Kitchen slab design': height 32-36 inch; width/depth 20-24 inch; strong support needed for granite",
          "houseyog.com 'Kitchen platform height, depth & walkway (India)': 810-915 mm, depth ~600 mm (2 ft), walkway min 900 mm",
          "designcafe.com 'Standard kitchen dimensions': counter 32-36 inch, depth ~24 inch, stone top 18-20 mm",
          "buildingconstruction247 'Kitchen platform work': platform + granite bear in wall recess; RCC base where no vertical supports",
          "Asian Paints Beautiful Homes / casagrand dado guides: kitchen backsplash protects wall from stains, heat, splashes"])
json.dump(dd15,open("tools/dd/specs/dd15.json","w"),indent=1,ensure_ascii=False); print("ok")
