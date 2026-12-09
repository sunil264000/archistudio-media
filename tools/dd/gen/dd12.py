"""Spec generator for dd12 (ground floor layers). Stepped cut-away: each upper layer recedes so every layer edge is visible."""
import json
SO=0.25; SA=0.12; BC=0.09; MB=0.025; TI=0.015
z=[-SO,0.0]; z1=[0,SA]; z2=[SA,SA+BC]; z3=[SA+BC,SA+BC+MB]; z4=[z3[1],z3[1]+TI]
tiles=[]
for i in range(4):
    for j in range(3):
        x0=-0.95+i*0.4; y0=0.0+j*0.2
        tiles.append([x0+0.003,x0+0.397,y0+0.003,y0+0.197,z4[0],z4[1]])
dd12=dict(id="dd12",ep=12,title=["GROUND FLOOR:","TILE KE NEECHE KYA?"],
 hook="Tile ke neeche 25 cm kya chhupa hai?",
 end=["Neeche ki layer kamzor,","upar ki tile phategi"],
 next="Kal: Skirting + dado",comment="Tumhare ghar ke floor mein kabhi tile dhansi hai? 👇",
 len_x=2.0,cam_z=0.0,cam_r=4.3,lens=32,shift_x=0.08,shift_y=0.0,cam_a=[-60,-36],cam_h=[1.9,2.7],
 layers=[
  dict(name="soil",label="Plinth ki mitti · kooti hui (consolidated)",x=[-1.0,1.0],y=[-0.6,0.6],z=z,mat="soil",ax=1.0,ay=-0.6,az=-0.12),
  dict(name="sand",label="Ret ki layer · ~10-15 cm",x=[-1.0,1.0],y=[-0.45,0.6],z=z1,mat="floor",ax=0.6,ay=-0.45,az=0.06),
  dict(name="base",label="Base concrete 1:3:6 · ~7.5-10 cm",x=[-1.0,1.0],y=[-0.3,0.6],z=z2,mat="concrete",ax=0.6,ay=-0.3,az=z2[0]+BC/2,key=True),
  dict(name="mortar",label="Mortar bed · ~2-3 cm",x=[-1.0,1.0],y=[-0.15,0.6],z=z3,mat="concrete_light",ax=0.6,ay=-0.15,az=z3[1]),
  dict(name="tiles",label="Tiles · finish",parts=tiles,x=[-0.95,0.65],y=[0.0,0.6],z=z4,mat="brick_plain",ax=0.0,ay=0.0,az=z4[1],key=True),
 ],
 sources=["BMTPC Housing & Building Design HBD-07 (bmtpc.org): plinth earth consolidated; coarse sand 10-15 cm; base concrete 7.5-10 cm (1:3:6 in the typical section); Kota stone on 1:4 mortar avg 2 cm, terrazzo tiles on mortar avg 3 cm",
          "IS 1443:1972 (law.resource.org): laying and finishing of cement concrete flooring tiles"])
json.dump(dd12,open("tools/dd/specs/dd12.json","w"),indent=1,ensure_ascii=False); print("ok")
