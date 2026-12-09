"""Spec generator for dd10 (cavity wall). Wall runs along x; outer leaf faces the camera (y<0)."""
import json
T=0.115; C=0.05; H=1.2; Z0=0.025
yo=[-(C/2+T),-C/2]; yi=[C/2,C/2+T]
ties=[]
for z,xs in ((0.25,(-0.9,0.0,0.9)),(0.70,(-0.45,0.45)),(1.15,(-0.9,0.0,0.9))):
    for x in xs: ties.append([x-0.01,x+0.014,-(C/2+0.05),C/2+0.05,z,z+0.016])
weep=[[x-0.035,x+0.035,yo[0]-0.006,yo[0]+0.002,Z0+0.005,Z0+0.075] for x in (-0.6,)]
dd10=dict(id="dd10",ep=10,title=["CAVITY WALL:","DO DEEWAR, BEECH MEIN HAWA"],
 hook="Ek deewar ke andar doosri deewar? Kyun?",
 end=["Baarish bahar ki leaf pe ruke,","andar ki deewar sookhi"],
 next="Kal: Terrace waterproofing",comment="Tumhare sheher mein cavity wall dekhi hai? Kahan? 👇",
 len_x=2.2,cam_z=0.45,cam_r=4.4,lens=32,shift_x=0.08,shift_y=0.0,cam_a=[-58,-36],cam_h=[2.0,2.7],
 layers=[
  dict(name="plinth",label="Plinth · neeche ka base",x=[-1.1,1.1],y=[-0.3,0.3],z=[-0.25,0.0],mat="concrete_dark",ax=1.1,ay=-0.3),
  dict(name="dpc",label="DPC · dono leaf mein alag",parts=[[-1.0,1.0,yo[0],yo[1],0,Z0],[-1.0,1.0,yi[0],yi[1],0,Z0]],x=[-1.0,1.0],y=[yo[0],yi[1]],z=[0,Z0],mat="dpc",ax=0.6,ay=yo[0]),
  dict(name="inner",label="Andar ki leaf · 115 mm eent",x=[-1.0,1.0],y=yi,z=[Z0,H],mat="brick",ax=1.0,ay=yi[0],az=1.0),
  dict(name="ties",label="Wall ties · max 900 aadi, 450 khadi",parts=ties,x=[-0.906,0.906],y=[-(C/2+0.05),C/2+0.05],z=[0.25,1.166],mat="rebar",ax=0.45,ay=-0.025,az=0.706,key=True),
  dict(name="outer",label="Bahar ki leaf · 115 mm, cavity ~50 mm",parts=[[-1.0,-0.25,yo[0],yo[1],Z0,H],[-0.25,0.3,yo[0],yo[1],Z0,0.55]],x=[-1.0,0.3],y=yo,z=[Z0,H],mat="brick",ax=-0.25,ay=yo[0],az=0.95,key=True),
  dict(name="weep",label="Weep hole · neeche se paani bahar",parts=weep,x=[-0.635,-0.565],y=[yo[0]-0.004,yo[0]+0.002],z=[Z0+0.005,Z0+0.08],mat="dpc",ax=-0.565,ay=yo[0]-0.004,az=0.06),
 ],
 sources=["theconstructor.org/structural-engg/cavity-walls-construction-advantages/14000/: cavity 4-10 cm; wall ties max 900 mm horizontal, 450 mm vertical; weep holes in outer leaf at bottom ~1 m apart; DPC for both leaves separately",
          "labc.co.uk 'How to use cavity wall ties correctly': ties max 900 mm horizontal x 450 mm vertical, 50 mm embedment each leaf, slight outward fall",
          "NHBC Standards 6.1.18 (Table 9): 900 mm horizontal / 450 mm vertical; ties level or sloping outwards, drip centred in cavity"])
json.dump(dd10,open("tools/dd/specs/dd10.json","w"),indent=1,ensure_ascii=False); print("ok")
