"""Spec generator for dd07 (isolated footing) and dd08 (plinth beam)."""
import json
def bar_x(x0,x1,ys,z0,d): return [[x0,x1,y-d/2,y+d/2,z0,z0+d] for y in ys]
def bar_y(xs,y0,y1,z0,d): return [[x-d/2,x+d/2,y0,y1,z0,z0+d] for x in xs]
def rng(a,b,s):
    out=[];v=a
    while v<=b+1e-9: out.append(round(v,4)); v+=s
    return out
# ---------- dd07 isolated footing (z=0 = PCC bottom) ----------
F=0.6; PCC=0.1; FT=0.35; d=0.012
ys=rng(-0.5,0.5,0.125); xs=rng(-0.5,0.5,0.125)
st=[]
for (x,y) in [(-0.085,-0.085),(0.085,-0.085),(-0.085,0.085),(0.085,0.085)]:
    st.append([x-0.008,x+0.008,y-0.008,y+0.008,PCC+0.05+2*d,1.35])
    # L-bend foot on the mesh, pointing outwards
    sx=1 if x>0 else -1
    st.append(sorted([x,x+sx*0.22])+[y-0.008,y+0.008,PCC+0.05+2*d,PCC+0.05+2*d+0.016])
dd07=dict(id="dd07",ep=7,title=["ISOLATED FOOTING:","COLUMN KA PAIR"],
 hook="Column ke neeche steel ka jaal UPAR kyun nahi, NEECHE kyun?",
 end=["Mitti upar dhakelti hai,","steel neeche baithta hai"],
 next="Next: Plinth beam",comment="Tumhare ghar ka footing kitna gehra hai? Pata karo, comment karo 👇",
 len_x=2.4,cam_z=0.5,cam_r=5.0,lens=32,shift_x=0.09,shift_y=0.0,cam_a=[-64,-36],cam_h=[1.7,2.4],
 layers=[
  dict(name="soil",label="Neev ≥ 50 cm gehri (IS 1904)",x=[-1.1,1.1],y=[-0.9,0.9],z=[-0.25,0.0],mat="soil",ax=1.1,ay=-0.9),
  dict(name="pcc",label="PCC bed · level, saaf base",x=[-0.7,0.7],y=[-0.7,0.7],z=[0.0,PCC],mat="concrete_dark",ax=0.7,ay=-0.7),
  dict(name="mx",label="Steel jaal NEECHE · dono direction",parts=bar_x(-0.55,0.55,ys,PCC+0.05,d),x=[-0.55,0.55],y=[-0.55,0.55],z=[PCC+0.05,PCC+0.05+d],mat="rebar",ax=0.55,ay=-0.5,key=True),
  dict(name="my",label="Cover 50 mm · mitti se bachav (IS 456)",parts=bar_y(xs,-0.55,0.55,PCC+0.05+d,d),x=[-0.55,0.55],y=[-0.55,0.55],z=[PCC+0.05+d,PCC+0.05+2*d],mat="rebar",ax=0.5,ay=-0.55),
  dict(name="starter",label="Column starter bars · L-bend jaal pe",parts=st,x=[-0.31,0.31],y=[-0.1,0.1],z=[PCC+0.074,1.35],mat="rebar",ax=0.093,ay=-0.093),
  dict(name="pad",label="Footing pad · edge ≥ 150 mm (IS 456)",x=[-F,0.0],y=[-F,F],z=[PCC,PCC+FT],mat="concrete_light",ax=0.0,ay=-F,key=True),
  dict(name="col",label="Column · building ka load neeche",x=[-0.115,0.0],y=[-0.115,0.115],z=[PCC+FT,1.35],mat="concrete_light",ax=0.0,ay=-0.115),
 ],
 sources=["IS 1904 cl 7.2: foundations at least 50 cm below natural ground level",
          "IS 456:2000 cl 34.1.2: footing edge thickness >= 150 mm on soil; Table 16: 50 mm cover for footings",
          "engineeringhulk.com / theconstructor.org: soil pressure bends footing upward -> tension at bottom -> two-way mesh at bottom"])
# ---------- dd08 plinth beam (z=0 = ground) ----------
B0,B1=0.075,0.375; W=0.115
stir=[]
for x in rng(-0.9,0.9,0.15):
    for p in ([x-0.004,x+0.004,-W+0.025,-W+0.033,B0+0.025,B1-0.025],[x-0.004,x+0.004,W-0.033,W-0.025,B0+0.025,B1-0.025],
              [x-0.004,x+0.004,-W+0.025,W-0.025,B0+0.025,B0+0.033],[x-0.004,x+0.004,-W+0.025,W-0.025,B1-0.033,B1-0.025]): stir.append(p)
dd08=dict(id="dd08",ep=8,title=["PLINTH BEAM:","GHAR KI KAMARBANDH"],
 hook="Zameen ke paas ye beam kyun daalte hain?",
 end=["Columns ko baandhe,","deewar ko sahara de"],
 next="Next: Seedhi ka waist slab",comment="Tumhare ghar ka plinth kitna ooncha hai? Guess karo 👇",
 len_x=2.6,cam_z=0.3,cam_r=5.3,lens=32,shift_x=0.08,shift_y=0.0,cam_a=[-62,-38],cam_h=[1.5,2.2],
 layers=[
  dict(name="soil",label="Zameen (ground level)",x=[-1.3,1.3],y=[-0.6,0.6],z=[-0.3,0.0],mat="soil",ax=1.3,ay=-0.6),
  dict(name="cols",label="Columns · footing se upar aate hain",parts=[[-1.215,-0.985,-0.115,0.115,-0.3,0.9],[0.985,1.215,-0.115,0.115,-0.3,0.9]],x=[-1.215,1.215],y=[-0.115,0.115],z=[-0.3,0.9],mat="concrete_light",ax=1.215,ay=-0.115),
  dict(name="pcc",label="PCC bed",x=[-0.985,0.985],y=[-0.15,0.15],z=[0.0,B0],mat="concrete_dark",ax=0.6,ay=-0.15),
  dict(name="bbar",label="2 bars NEECHE · ~12 mm",parts=bar_x(-1.15,1.15,[-0.07,0.07],B0+0.033,0.012),x=[-1.15,1.15],y=[-0.08,0.08],z=[B0+0.033,B0+0.045],mat="rebar",ax=0.85,ay=-0.07),
  dict(name="stir",label="Stirrups ~150 mm c/c · min 6 mm",parts=stir,x=[-0.9,0.9],y=[-W,W],z=[B0+0.025,B1-0.025],mat="rebar",ax=0.75,ay=-0.09),
  dict(name="tbar",label="2 bars UPAR · ~10 mm",parts=bar_x(-1.15,1.15,[-0.07,0.07],B1-0.043,0.010),x=[-1.15,1.15],y=[-0.08,0.08],z=[B1-0.043,B1-0.033],mat="rebar",ax=0.85,ay=-0.07),
  dict(name="beam",label="Plinth beam ~225×300 · columns ko baandhe",x=[-0.985,0.0],y=[-W,W],z=[B0,B1],mat="concrete_light",ax=0.0,ay=-W,key=True),
  dict(name="dpc",label="DPC · plinth ke top pe, nami rokti hai",x=[-0.985,0.985],y=[-W,W],z=[B1,B1+0.025],mat="dpc",ax=0.5,ay=-W,key=True),
  dict(name="wall",label="Deewar ka load · beam pe barabar",x=[-0.985,0.985],y=[-W,W],z=[B1+0.025,0.9],mat="brick",ax=0.985,ay=-W),
 ],
 sources=["housing.com/news/plinth-beam: min 225x225 (1 storey), 225x300 (2-4 storeys); 2 bars top + 2 bottom, stirrups min 6 mm ~150 mm c/c, cover >= 25 mm; DPC on top of plinth",
          "jkcement.com plinth beam blog: distributes load, reduces differential settlement, ties columns; depth 225-450 mm, no single standard size",
          "IS 456:2000 (beam design; tension steel) and local byelaws for plinth height (commonly 30-45 cm)"])
for s in (dd07,dd08): json.dump(s,open(f"tools/dd/specs/{s['id']}.json","w"),indent=1)
print("ok")
