"""Spec generator for dd13 (skirting + dado). Wall runs along x, finished face toward the camera (y<0).
Left part: dado tiles (kitchen/bath); right part: plaster + skirting (room)."""
import json
H=1.5; FT=0.015; PL=0.015; TT=0.01
floor_tiles=[]
for i in range(5):
    for j in range(2):
        x0=-1.0+i*0.4; y0=-0.62+j*0.3
        floor_tiles.append([x0+0.003,x0+0.397,y0+0.003,y0+0.297,0.0,FT])
dado=[]
for i in range(3):
    for k in range(4):
        x0=-1.0+i*0.3; z0=FT+k*0.3
        dado.append([x0+0.002,x0+0.298,-PL-TT,-PL,z0+0.002,z0+0.298])
dd13=dict(id="dd13",ep=13,title=["SKIRTING + DADO:","DEEWAR KA KAVACH"],
 hook="Pochhe se deewar neeche se kharab? 10 cm ka fix.",
 end=["Skirting = pochhe se bachav,","dado = paani ke chhinton se"],
 next="Kal: Toilet floor ki slope",comment="Tumhare kitchen mein dado kitna ooncha hai? Naap ke batao 👇",
 len_x=2.0,cam_z=0.55,cam_r=5.2,lens=32,shift_x=0.08,shift_y=0.0,cam_a=[-62,-38],cam_h=[1.9,2.5],
 layers=[
  dict(name="slab",label="Floor base",x=[-1.0,1.0],y=[-0.62,0.23],z=[-0.12,0.0],mat="concrete_dark",ax=1.0,ay=-0.62,az=-0.06),
  dict(name="ftiles",label="Floor tiles · pehle lagti hain",parts=floor_tiles,x=[-1.0,1.0],y=[-0.62,-0.02],z=[0.0,FT],mat="floor",ax=0.6,ay=-0.62,az=FT),
  dict(name="wall",label="Eent ki deewar",x=[-1.0,1.0],y=[0.0,0.23],z=[FT,H],mat="brick",ax=1.0,ay=0.0,az=1.3),
  dict(name="plaster",label="Plaster · deewar ka coat",x=[-0.1,1.0],y=[-PL,0.0],z=[FT,H-0.12],mat="concrete_light",ax=0.7,ay=-PL,az=0.8),
  dict(name="dado",label="Dado tiles · 0.9-2.1 m tak",parts=dado,x=[-1.0,-0.1],y=[-PL-TT,-PL],z=[FT,FT+1.2],mat="tile_white",ax=-0.4,ay=-PL-TT,az=0.9,key=True),
  dict(name="skirting",label="Skirting · 75-150 mm",parts=[[-0.1+0.003,0.45,-PL-TT-0.004,-PL,FT,FT+0.1],[0.453,1.0,-PL-TT-0.004,-PL,FT,FT+0.1]],x=[-0.1,1.0],y=[-PL-TT,-PL],z=[FT,FT+0.1],mat="granite",ax=0.5,ay=-PL-TT,az=FT+0.1,key=True),
 ],
 sources=["bricknbolt.com 'What is skirting in construction': skirting 75-150 mm (bedroom 75-100, kitchen/bath/living 100-150), protects lower wall from mop water, stains, furniture; fixed after flooring",
          "civilplanets.com 'What are skirting tiles': standard 100-150 mm, closes the wall-floor gap",
          "gharpedia.com 'Dos and don'ts of dado tiles work': dado up to 0.9-2.1 m (3-7 ft), or up to lintel / full height",
          "casagrand.co.in & Asian Paints Beautiful Homes dado guides: kitchen backsplash (stains, heat), bathroom (moisture, splashes)"])
json.dump(dd13,open("tools/dd/specs/dd13.json","w"),indent=1,ensure_ascii=False); print("ok")
