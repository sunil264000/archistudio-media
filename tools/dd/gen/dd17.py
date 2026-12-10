"""Spec generator for dd17 (pre-constructional anti-termite soil treatment). Section in y-z (dd01 geometry), wall along x.
Build order = treatment order: trench bottom+sides -> PCC/footing -> treated backfill -> plinth fill top -> floor -> outside perimeter.
Facts: pipeline/research/dd17.md (IS 6313 (Part 2):2001 Cl 6.1-6.3, 7.2.1, 7.2.2, 7.4, 7.6; brainkart specification notes agree).
No chemical names / rates on screen (2001 chemicals superseded in later editions)."""
import json
T=0.07  # visible thickness of a treated-soil film
fs=[(-0.345,0.345,-0.9,-0.6),(-0.23,0.23,-0.6,-0.3),(-0.172,0.172,-0.3,0.0)]   # footing steps + plinth below ground
back=[]
for (a,b,z0,z1) in fs:
    back.append([-0.8,0.8,-0.8,a-0.0,z0,z1]) if False else None
lx=1.6
# treated film hugging the foundation on both sides (backfill in contact with the wall), stepped
film=[]
for (a,b,z0,z1) in fs:
    film.append([-lx/2,lx/2,a-T,a,z0,z1]); film.append([-lx/2,lx/2,b,b+T,z0,z1])
soil=[]
for (a,b,z0,z1) in fs:
    soil.append([-lx/2,lx/2,-0.5,a-T,z0,z1]); soil.append([-lx/2,lx/2,b+T,0.6,z0,z1])
trench=[[-lx/2,lx/2,-0.5,0.5,-1.0-T,-1.0],[-lx/2,lx/2,-0.5,-0.5+T,-1.0,-0.7],[-lx/2,lx/2,0.5-T,0.5,-1.0,-0.7]]
perim=[]
for i in range(6):   # rodded holes along the outside wall (to ~300 mm) + treated top band
    x=-0.7+i*0.28; perim.append([x-0.012,x+0.012,-0.30,-0.276,-0.30,0.0])
perim.append([-lx/2,lx/2,-0.5,-0.172-T,-0.07,0.0])
dd17=dict(id="dd17",ep=17,title=["ANTI-TERMITE:","NEEV MEIN DEEMAK KA TAALA"],
 hook="Darwaze mein deemak? Raasta neeche se hai",
 end=["Neeche se upar tak lagatar barrier,","treated mitti ko todo mat"],
 next="Kal: Expansion joint",comment="Tumhare ghar ki neev mein anti-termite hua tha? Haan / Na / Pata nahi likho 👇",
 len_x=lx,ground_z=0.0,cam_z=-0.15,cam_r=4.1,lens=34,shift_x=-0.02,shift_y=0.0,cam_a=[-30,-8],cam_h=[1.3,1.9],
 layers=[
  dict(name="trench",label="1 · Trench: neeche + sides (~30 cm)",parts=trench,y=[-0.5,0.5],z=[-1.0-T,-0.7],mat="chem",key=True),
  dict(name="pcc",label="PCC (dawa sookhne ke baad)",y=[-0.45,0.45],z=[-1.0,-0.9],mat="concrete_dark"),
  dict(name="f1",label="Footing + plinth deewar",y=[-0.345,0.345],z=[-0.9,-0.6],mat="brick"),
  dict(name="f2",label="",y=[-0.23,0.23],z=[-0.6,-0.3],mat="brick"),
  dict(name="plinth",label="",y=[-0.172,0.172],z=[-0.3,0.45],mat="brick"),
  dict(name="film",label="2 · Deewar se lagi mitti (dono taraf)",parts=film,y=[-0.38,0.38],z=[-0.9,0.0],mat="chem",key=True),
  dict(name="soil",label="",parts=soil,y=[-0.6,0.6],z=[-0.9,0.0],mat="soil"),
  dict(name="fill",label="",y=[0.172,0.6],z=[0.0,0.25],mat="soil"),
  dict(name="ptop",label="3 · Plinth filling ka top",y=[0.172,0.6],z=[0.25,0.25+T],mat="chem",key=True),
  dict(name="floor",label="Floor (barrier ke upar)",y=[0.172,0.6],z=[0.25+T,0.45],mat="floor"),
  dict(name="wall",label="",y=[-0.115,0.115],z=[0.45,1.5],mat="brick"),
  dict(name="perim",label="4 · Bahar perimeter (ghar banne ke baad)",parts=perim,y=[-0.5,-0.172],z=[-0.3,0.0],mat="chem",key=True),
 ],
 sources=["IS 6313 (Part 2):2001 Anti-termite measures in buildings, pre-constructional chemical treatment: Cl 6.1 barrier complete and continuous under the whole structure; 6.2 start when trenches are ready for mass concrete, lay concrete only after the chemical has soaked in and the surface is dry, not in rain or wet soil; 6.3 treated barrier not to be disturbed, restore immediately if disturbed; 7.2.1 bottom and sides of excavation (sides up to ~300 mm); 7.2.2 backfill in contact with the foundation walls, both sides; 7.4 top surface of consolidated plinth filling before the sub-grade; 7.6 soil along the external perimeter after the building is complete (current edition IS 6313-2:2022, chemicals and dilutions as per that edition / CIB-registered label)",
          "brainkart.com 'Specification and tenders: antitermite treatment': same stages (trench bottom + sides 300 mm, backfill rodded at 150 mm, plinth top before sub-base with holes at 150 mm, wall-floor junction channel), barrier not to be disturbed",
          "infralens.in IS 6313 (Part 2) summary: objective is a continuous chemical barrier around and under the building"])
json.dump(dd17,open("tools/dd/specs/dd17.json","w"),indent=1,ensure_ascii=False); print("ok")
