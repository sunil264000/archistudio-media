"""Spec generator for dd11 (terrace waterproofing, brick bat coba). Coba/IPS/tiles are one tilted stack (right end lower = outlet side).
Slope drawn exaggerated (~1:35) so it reads on a phone; the label states the real ~1:100."""
import json, math
S=0.15; SL=0.008; Z1=S+SL; CB=0.14; IPS=0.025; TL=0.012
DROP=0.06; LX=1.8; th=math.degrees(math.atan(DROP/LX)); px,pz=-1.0,Z1
def rot(x,z):
    t=math.radians(th); return px+(x-px)*math.cos(t)+(z-pz)*math.sin(t), pz-(x-px)*math.sin(t)+(z-pz)*math.cos(t)
def anc(x,z,y): X,Z=rot(x,z); return dict(ax=round(X,4),ay=y,az=round(Z,4))
dd11=dict(id="dd11",ep=11,title=["TERRACE WATERPROOFING:","CHHAT KI 6 LAYERS"],
 hook="Chhat tapakti hai? Galti in 6 layers mein hai",
 end=["Slope + layers sahi,","chhat sookhi"],
 next="Kal: Floor ki layers",comment="Tumhari chhat pe paani kahan rukta hai? Batao 👇",
 len_x=2.0,cam_z=0.15,cam_r=4.3,lens=32,shift_x=0.08,shift_y=0.0,cam_a=[-60,-36],cam_h=[2.0,2.8],
 layers=[
  dict(name="slab",label="RCC slab · structure",x=[-1.0,1.0],y=[-0.6,0.6],z=[0.0,S],mat="concrete",ax=1.0,ay=-0.6,az=0.07),
  dict(name="outlet",label="Outlet · paani yahin jaata",x=[0.84,0.94],y=[0.1,0.2],z=[-0.35,0.2],mat="steel",ax=0.89,ay=0.1,az=-0.2),
  dict(name="slurry",label="Cement slurry + WP compound",x=[-1.0,1.0],y=[-0.5,0.6],z=[S,Z1],mat="dpc",ax=0.5,ay=-0.5,az=Z1),
  dict(name="coba",label="Brick bat coba · slope ~1:100 outlet taraf",x=[-1.0,0.8],y=[-0.4,0.6],z=[Z1,Z1+CB],mat="brick",rot_y=th,pivot=[px,pz],key=True,**anc(0.0,Z1+CB*0.6,-0.4)),
  dict(name="ips",label="IPS screed ~25 mm",x=[-1.0,0.8],y=[-0.25,0.6],z=[Z1+CB,Z1+CB+IPS],mat="concrete",rot_y=th,pivot=[px,pz],**anc(0.3,Z1+CB+IPS/2,-0.25)),
  dict(name="tiles",label="Tiles / china mosaic · top finish",x=[-1.0,0.8],y=[-0.1,0.6],z=[Z1+CB+IPS,Z1+CB+IPS+TL],mat="floor",rot_y=th,pivot=[px,pz],key=True,**anc(0.0,Z1+CB+IPS+TL,0.2)),
 ],
 sources=["infralens.in/thumbrules/waterproofing-terrace-thickness: RCC slab -> screed/WP -> brick-bat coba 75-100 mm -> IPS ~25 mm; slope 1:100 to 1:80 to outlets (IS 14215 / IS 7193)",
          "asianpaints.com/blogs/brick-bat-coba-waterproofing.html: cement slurry bond coat, brick bats with gaps filled in 1:4 mortar, waterproofing compound, cure at least 7 days",
          "CPWD-style spec (scribd 444294070): brick bat coba avg 120 mm, min 65 mm; civilatwork.blogspot.com: china mosaic finish on terrace"])
json.dump(dd11,open("tools/dd/specs/dd11.json","w"),indent=1,ensure_ascii=False); print("ok",round(th,2))
