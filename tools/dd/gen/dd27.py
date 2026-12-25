"""Spec generator for dd27 (earthquake bands in a masonry house). One small room at half scale (1 unit = 2 m), layers from plinth to roof.
Camera at the front-right corner. Geometry illustrative, not to scale (bands drawn thicker than the 75 mm minimum so they read on a phone).
Facts: pipeline/research/dd27.md (IITK-BMTPC Earthquake Tips 14 and 15; IS 4326:1993, IS 13828:1993)."""
import json
XL, XR, YF, YB, W = -0.65, 0.85, -0.62, 0.62, 0.115
Z0, ZP, ZL, ZLB, ZR = -0.36, 0.07, 1.10, 1.18, 1.46            # plinth base, top of plinth band, top of wall 1 (door height), top of lintel band, underside of slab
def ring(z0, z1, o=0.0):
    """four walls (or a band) all around, o = projection beyond the wall face"""
    return [[XL - o, XR + o, YF - o, YF + W, z0, z1], [XL - o, XR + o, YB - W, YB + o, z0, z1], [XL - o, XL + W, YF + W, YB - W, z0, z1], [XR - W, XR + o, YF + W, YB - W, z0, z1]]
wx, dx, sy, SILL = (-0.42, -0.10), (0.18, 0.58), (-0.24, 0.26), 0.55       # front window, front door, side window, sill level
wall1 = [[XL, wx[0], YF, YF + W, ZP, ZL], [wx[1], dx[0], YF, YF + W, ZP, ZL], [dx[1], XR, YF, YF + W, ZP, ZL], [wx[0], wx[1], YF, YF + W, ZP, SILL],
         [XR - W, XR, YF + W, sy[0], ZP, ZL], [XR - W, XR, sy[1], YB - W, ZP, ZL], [XR - W, XR, sy[0], sy[1], ZP, SILL],
         [XL, XR, YB - W, YB, ZP, ZL], [XL, XL + W, YF + W, YB - W, ZP, ZL]]
b = 0.018
def bar(x, y, z0, z1): return [x - b / 2, x + b / 2, y - b / 2, y + b / 2, z0, z1]
cf, cr = YF + W / 2, XR - W / 2
vb = [bar(x, y, Z0 + 0.06, ZR - 0.02) for x, y in ((XL + W / 2, cf), (cr, cf), (cr, YB - W / 2), (XL + W / 2, YB - W / 2),
      (dx[0] - 0.035, cf), (dx[1] + 0.035, cf), (wx[0] - 0.035, cf), (wx[1] + 0.035, cf), (cr, sy[0] - 0.035), (cr, sy[1] + 0.035))]
# lintel band steel: two bars all around + cross links (a ladder lying flat on the wall)
zb = ZL + 0.03; g = 0.026
ls = []
for yy in (YF + g, YF + W - g, YB - W + g, YB - g): ls.append([XL + g, XR - g, yy - b / 2, yy + b / 2, zb, zb + b])
for xx in (XL + g, XL + W - g, XR - W + g, XR - g): ls.append([xx - b / 2, xx + b / 2, YF + g, YB - g, zb, zb + b])
x = XL + 0.14
while x < XR - 0.12:
    for y0 in (YF, YB - W): ls.append([x - 0.005, x + 0.005, y0 + g, y0 + W - g, zb + 0.004, zb + 0.014])
    x += 0.095
y = YF + 0.17
while y < YB - 0.14:
    for x0 in (XL, XR - W): ls.append([x0 + g, x0 + W - g, y - 0.005, y + 0.005, zb + 0.004, zb + 0.014])
    y += 0.095
A = dict(x=[XL, XR], y=[YF, YB])
dd27 = dict(id="dd27", ep=27, engine="studio", slow=0.5, min_dur=15.0, bevel=0.003, title=["BHOOKAMP BANDS:", "GHAR KI BELT"],
 hook="1993 Latur bhookamp: ek ghar khada raha. Kyun?",
 end=["Band = ghar ki belt,", "chaaron deewar ek saath"],
 next="Next: Recharge pit ke andar", comment="Tumhare ghar mein poora lintel band hai ya sirf khidki ke upar lintel? Likho 👇",
 len_x=2.6, ground_z=Z0, cam_z=0.42, cam_r=7.0, lens=34, shift_x=0.128, shift_y=-0.04, cam_a=[-66, -42], cam_h=[1.9, 2.6],
 layers=[
  dict(name="plinth", label="Plinth ki deewar", why="Ghar ka base, yahin pehli belt lagti hai", parts=ring(Z0, 0.0, 0.03), z=[Z0, 0.0], ax=XR + 0.03, ay=0.1, az=-0.2, mat="granite", **A),
  dict(name="pband", label="Plinth band", why="Neev ki mitti asamaan baithe, tab kaam aata hai", parts=ring(0.0, ZP, 0.012), z=[0.0, ZP], ax=XR + 0.012, ay=-0.2, az=ZP / 2, mat="concrete_light", key=True, **A),
  dict(name="vbars", label="Corner pe vertical bars", why="Neev se chhat tak anchor, deewar phisalti nahi", parts=vb, z=[Z0 + 0.06, ZR - 0.02], ax=cr, ay=cf, az=1.30, mat="rebar", **A),
  dict(name="wall1", label="Deewar: door + khidki", why="Har opening deewar ko kamzor karta hai", parts=wall1, z=[ZP, ZL], ax=XR, ay=0.42, az=0.72, mat="brick", **A),
  dict(name="lsteel", label="Band steel: 2 bar + links", why="Kam se kam 2 bar 8 mm, links 6 mm har 150 mm pe", parts=ls, z=[zb, zb + b], ax=XR - g, ay=0.0, az=zb + b, mat="rebar", **A),
  dict(name="lband", label="Lintel band: sabse zaroori", why="Belt ki tarah chaaron deewar ko baandh deta hai", parts=ring(ZL, ZLB, 0.012), z=[ZL, ZLB + 0.001], ax=XR + 0.012, ay=0.25, az=(ZL + ZLB) / 2, mat="concrete_light", key=True, **A),
  dict(name="wall2", parts=ring(ZLB, ZR), z=[ZLB, ZR], mat="brick", **A),
  dict(name="roof", label="RCC slab = roof band", why="Flat RCC chhat ho to alag roof band nahi chahiye", parts=[[XL - 0.09, XR + 0.09, YF - 0.09, YB + 0.09, ZR, ZR + 0.075]], z=[ZR, ZR + 0.075], ax=XR + 0.09, ay=0.1, az=ZR + 0.04, mat="concrete", **A),
 ],
 sources=["IITK-BMTPC Earthquake Tip 14, Why are horizontal bands necessary in masonry buildings? Bands tie all the walls together like a closed belt around a cardboard box; lintel band is the most important and needed in almost all buildings; roof band is not required under a flat RCC roof because the slab acts as the band; plinth band mainly where uneven settlement of soil is a concern; 1993 Latur earthquake, Killari: the masonry building with a lintel band had hardly any damage; RC band minimum 75 mm thick, two 8 mm bars, 6 mm links at 150 mm",
          "IITK-BMTPC Earthquake Tip 15, Why is vertical reinforcement required in masonry buildings? Masonry is weakened by openings; vertical bars at the edges of wall piers, anchored in the foundation and the roof band, stop sliding and collapse in the weak direction",
          "IS 4326:1993 Earthquake resistant design and construction of buildings, code of practice (BIS); IS 13828:1993 Improving earthquake resistance of low strength masonry buildings (BIS)"])
json.dump(dd27, open("tools/dd/specs/dd27.json", "w"), indent=1, ensure_ascii=False); print("ok", len(ls), len(vb))
