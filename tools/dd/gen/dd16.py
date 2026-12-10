"""Spec generator for dd16 (door frame / chaukhat with holdfasts). Wall along x (y 0..0.23), opening x -0.5..0.5.
Cutaway: front half of the wall removed next to the jambs so the holdfasts and concrete pockets show.
Facts: pipeline/research/dd16.md (BMTPC: 3 holdfasts per door jamb, 2 for windows, embedded in concrete,
primer/coaltar on faces touching the wall; UltraTech + studiomatrx agree on 3 per door)."""
import json
FD=0.10; JW=0.09; HT=2.1; WH=2.25; CW=0.30   # frame depth, jamb width, frame height, wall height, cutaway width
HS=[0.35,1.05,1.75]
hold=[]; pock=[]; tar=[]
for s in (-1,1):
    xo=0.5*s
    for h in HS:
        a,b=sorted([xo, xo+s*0.24]); hold.append([a,b,0.035,0.065,h,h+0.035])
        ta,tb=sorted([xo+s*0.22, xo+s*0.25]); hold.append([ta,tb,0.035,0.065,h-0.06,h+0.035])   # bent tail (fishtail)
        pa,pb=sorted([xo, xo+s*0.29]); pock.append([pa,pb,0.065,0.10,h-0.10,h+0.10])
    ta,tb=sorted([xo, xo+s*0.006]); tar.append([ta,tb,0.0,FD,0.0,HT])
wall=[[-1.3,-0.5-CW,0.0,0.23,0.0,WH],[0.5+CW,1.3,0.0,0.23,0.0,WH],
      [-0.5-CW,-0.5,0.10,0.23,0.0,WH],[0.5,0.5+CW,0.10,0.23,0.0,WH]]
frame=[[-0.5+0.006,-0.5+JW,0.0,FD,0.0,HT],[0.5-JW,0.5-0.006,0.0,FD,0.0,HT],[-0.5+0.006,0.5-0.006,0.0,FD,HT-JW,HT]]
dd16=dict(id="dd16",ep=16,title=["DARWAZE KI CHAUKHAT:","HOLDFAST KA RAAZ"],
 hook="Darwaza hilta hai? Raaz deewar ke andar hai",
 end=["Darwaza: har side 3 holdfast,","khidki: 2 · concrete mein jakde"],
 next="Kal: Anti-termite treatment",comment="Tumhare ghar ka koi darwaza hilta hai? Haan ya Na likho 👇",
 len_x=2.6,cam_z=1.0,cam_r=4.3,lens=32,shift_x=0.0,shift_y=0.02,cam_a=[-74,-54],cam_h=[1.9,2.5],
 layers=[
  dict(name="slab",label="Floor slab",x=[-1.3,1.3],y=[-0.7,0.23],z=[-0.12,0.0],mat="concrete_dark",ax=1.3,ay=-0.7,az=-0.06),
  dict(name="wall",label="Eent ki deewar (cutaway)",parts=wall,x=[-1.3,1.3],y=[0.0,0.23],z=[0.0,WH],mat="brick",ax=-1.3,ay=0.0,az=2.0),
  dict(name="tar",label="Coaltar/primer · deewar wali side",parts=tar,x=[-0.5,0.5],y=[0.0,FD],z=[0.0,HT],mat="dpc",ax=-0.5,ay=0.0,az=0.7),
  dict(name="frame",label="Chaukhat (door frame)",parts=frame,x=[-0.5,0.5],y=[0.0,FD],z=[0.0,HT],mat="wood",ax=0.0,ay=0.0,az=HT,key=True),
  dict(name="hold",label="Holdfast · har side 3",parts=hold,x=[-0.8,0.8],y=[0.035,0.065],z=[0.29,1.79],mat="steel",ax=-0.74,ay=0.035,az=1.05,key=True),
  dict(name="pocket",label="Concrete pocket · holdfast jakda",parts=pock,x=[-0.8,0.8],y=[0.065,0.10],z=[0.25,1.85],mat="concrete",ax=0.79,ay=0.065,az=1.75),
 ],
 sources=["BMTPC (Govt of India) 'HBD 06' door/window guide: normally three holdfasts in each vertical member of a door frame, two for ordinary windows; projecting part embedded in concrete in the wall; anti-termite treatment + primer/coaltar on all surfaces touching the wall; dowels at floor level good practice",
          "UltraTech Cement 'How to avoid loose door and window frames': 3 holdfasts for doors, 2 for windows, Z-shaped, filled with concrete; gaps at sides and below filled with concrete",
          "studiomatrx.org 'Door frame fixing methods (India)' + 'Door frame installation': M.S. holdfasts 3 per jamb for a ~2.1 m frame, in cement-concrete pockets on brick bed joints; more for frames 2.4 m+; foot on DPC/base block, anti-termite treated"])
json.dump(dd16,open("tools/dd/specs/dd16.json","w"),indent=1,ensure_ascii=False); print("ok")
