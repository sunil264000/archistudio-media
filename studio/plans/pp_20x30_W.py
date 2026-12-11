"""PP-20x30-W: young couple + toddler, first home, tight budget. G+1, 2BHK (one bedroom per floor + kids room), internal dog-leg stair.
Household problem: "Ghar ka front west mein hai: dopahar ki dhoop seedhi andar aati hai, garmi. Baccha ghar mein khele to kitchen se dikhe. Budget tight."
Design moves (West road: +x = South, +y = East; x = 0 is the NORTH party wall):
 - the hot west front is a BUFFER: the dog-leg stair sits front-right (SW) and takes the afternoon sun; the guest bedroom (NW,
   front-left) is shaded by a 900 deep FF balcony with a jaali screen; living, dining and kitchen live at the cool EAST rear
 - main door + gate in W4 Pushpadanta (south half of the front), through a 1.2 m entry passage straight into the living + dining
 - kitchen rear-right (SE) with an east window: morning sun on the counter; open to the dining so the toddler is always in view
 - pooja niche NE (rear-left) inside the living, toilets stacked rear-middle (one drain stack, vent to the east)
 - FF: master over the guest room (front, behind the jaali balcony), kids room rear-left, study over the kitchen, one small lobby
 - 2 bikes in the front setback (NW side) on the septic tank's heavy cover slab (septic NW: Vastu-correct AND truck access from the road)
 - honest trades: master on the FF front-left (NW), not SW, because the SW carries the stair (the stair is the heat buffer);
   toilet on the east rear (not W/NW) to keep the whole hot front for buffers
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
from core import Plot, Room, Opening, Building, stair


def mirror_stair(st, y0, y1):
    """engine stairs run +y first; flip so the foot faces the rear (y1 side)."""
    f = lambda y: y0 + y1 - y
    st["treads"] = [(a, min(f(b), f(d)), c, max(f(b), f(d))) for (a, b, c, d) in st["treads"]]
    return st


def make():
    P = Plot(20, 30, "W", (5, 3, 0, 0))
    XS_, XB, XF, XN = 115, 2636, 3962, 5981          # north wall, bed2|entry, entry|stair, south wall
    YF, YM, YK, YT, YR = 1639, 4874, 5300, 6450, 8115  # front, stair end, kitchen front, toilet front, rear
    st = stair("dogleg", (4024, 1700), ftf=3150, width=900, landing=890)
    bx = st["box"]; mirror_stair(st, bx[1], bx[3])
    st.update({"c": ((XF + XN) / 2, (YF + YM) / 2), "box": (XF, YF, XN, YM), "future": False})
    O = Opening
    # ---------------- ground floor
    gf_rooms = [
        Room("BED2", "BED 2 (GUEST)", [(XS_, YF, XB, YM)], "hab"),
        Room("STAIR", "STAIR", [(XF, YF, XN, YM)], "stair"),
        Room("POOJA", "POOJA", [(XS_, 7250, 1100, YR)], "pooja", vastu="pooja"),
        Room("LIV", "ENTRY + LIVING + DINING", [(XB, YF, XF, YM), (XS_, YM, XB, YR), (XB, YM, XF, YT), (XF, YM, XN, YK)], "hab", cut=["POOJA"]),
        Room("TLT", "TOILET", [(XB, YT, XF, YR)], "bath", vastu="toilet"),
        Room("KIT", "KITCHEN", [(XF, YK, XN, YR)], "kitchen", vastu="kitchen"),
    ]
    gf_ops = [
        O("door", (2850, YF), (3750, YF), "D1", 0, 2100),             # main door 900, W4 Pushpadanta
        O("window", (500, YF), (2250, YF), "W1", 900, 2100),           # bed 2 west, under the FF jaali balcony
        O("window", (4350, YF), (5600, YF), "W2", 1500, 2400),         # stair, small (hot side)
        O("door", (XB, 3750), (XB, 4550), "D2", 0, 2100),              # bed 2 from the entry
        O("opening", (1100, 7400), (1100, 7950), "OP1", 0, 2100),      # pooja niche
        O("window", (1450, YR), (2450, YR), "W3", 300, 2100),          # living / dining east
        O("door", (2750, YT), (3500, YT), "D3", 0, 2100),              # toilet
        O("vent", (2900, YR), (3700, YR), "V1", 1500, 2100),           # toilet vent east
        O("window", (4200, YR), (5750, YR), "W4", 1050, 2100),         # kitchen east: morning sun over the counter
    ]
    gf_open = [((XF, YK), (XF, YT)), ((XF, YK), (4900, YK))]
    # ---------------- first floor
    ff_rooms = [
        Room("BALC", "BALCONY + JAALI", [(XS_, 739, XF, YF)], "open"),
        Room("MBR", "MASTER BED", [(XS_, YF, XF, YM)], "hab", vastu="master"),
        Room("STAIR2", "STAIR", [(XF, YF, XN, YM)], "stair"),
        Room("LOBBY2", "LOBBY", [(XB, YM, XN, YK), (XB, YK, XF, YT)], "circ"),
        Room("KIDS", "KIDS ROOM / PLAY", [(XS_, YM, XB, YR)], "hab"),
        Room("TLT2", "TOILET", [(XB, YT, XF, YR)], "bath", vastu="toilet"),
        Room("STUDY", "STUDY / WFH", [(XF, YK, XN, YR)], "store"),
    ]
    ff_ops = [
        O("window", (500, YF), (2250, YF), "W5", 600, 2100),           # master west, behind the jaali balcony
        O("door", (2500, YF), (3450, YF), "D7", 0, 2100),              # master -> balcony (glazed)
        O("window", (4350, YF), (5600, YF), "W6", 1500, 2400),         # stair hall
        O("door", (2750, YM), (3550, YM), "D5", 0, 2100),              # master from the lobby
        O("door", (XB, 5000), (XB, 5800), "D6", 0, 2100),              # kids room
        O("window", (600, YR), (2300, YR), "W7", 750, 2100),           # kids east (morning)
        O("door", (2750, YT), (3500, YT), "D3", 0, 2100),
        O("vent", (2900, YR), (3700, YR), "V1", 1500, 2100),
        O("door", (4100, YK), (4850, YK), "D4", 0, 2100),              # study from the lobby
        O("window", (4200, YR), (5750, YR), "W8", 900, 2100),          # study east
    ]
    ff_open = []
    ff = Building(P, ff_rooms, ff_ops, ff_open, plinth=450, ftf=3150, levels=1, title="PP-20x30-W FF")
    ff.extras = {"label_pos": {"LOBBY2": (3300, 5150)}, "stair": st, "main_door": (2850, 3750)}
    b = Building(P, gf_rooms, gf_ops, gf_open, plinth=450, ftf=3150, levels=2,
                 title="PP-20x30-W", style="contemporary",
                 household="Young couple + toddler, first home, tight budget: hot west road, so the front is a buffer and family life sits at the cool east rear", upper=ff)
    b.extras = {
        "main_door": (2850, 3750),
        "gate": (2700, 3900),                                         # 1200 gate, W4 Pushpadanta
        "bikes": [(300, 230, 2400, 830), (300, 880, 2400, 1480)],
        "septic": (350, 280, 2450, 1300),                             # NW (front-left) under the bike slab, truck from the road
        "sump": (250, 8330, 1000, 9040),                              # NE (rear-left), tanker inlet pipe run from the front along the north party wall
        "oht": (4200, 1900, 5700, 2900),                              # SW, on the stair head room
        "stair": st,
        "mumty": (XF, YF, XN, YM),
        "solar": (400, 5000, 2400, 7800),
        "label_pos": {"LIV": (1500, 5700), "TLT": (3300, 7300)},
    }
    return b


if __name__ == "__main__":
    b = make()
    for i, bl in b.stack():
        for r in bl.rooms:
            print(f"L{i} {r.key:6} {r.name:24} carpet {bl.carpet(r):5.1f} m2  clear {bl.clear_dims(r)[0]:.2f} x {bl.clear_dims(r)[1]:.2f}  zone {b.plot.zone(r.poly.centroid.x, r.poly.centroid.y)}")
    print(b.area_statement())
    for c in b.checks(): print("CHK", "OK " if c[1] else "XX ", c[0], "-", c[2])
    rows, met, n = b.vastu()
    for r in rows: print("VAS", "OK " if r[1] else "XX ", r[0], "-", r[2])
    print("VASTU", met, "/", n)
    print("columns", len(b.columns()))


def meta(b):
    b.extras["vastu_why"] = [
        "Master bedroom is on the FF front-left (NW half, over the guest room), not SW: the SW corner carries the dog-leg stair, which is also the buffer against the hot west sun.",
        "Frame columns at the entry passage corners touch the centre zone: on a 20 ft wide house the beam span (<= 4.5 m) decides column positions, not the Brahmasthan.",
        "Toilets sit on the east rear (not W/NW): the whole hot west front is kept for buffers (stair + jaali balcony); the vent still opens to the outside.",
    ]
    F, FF = [], []
    R = lambda L, *a: L.append(("A-FURN", ("rect",) + a))
    C = lambda L, *a: L.append(("A-FURN", ("circle",) + a))
    # GF
    R(F, (300, 2000, 1900, 3900), "DOUBLE 1500x1900"); R(F, (230, 4250, 2300, 4760), "WARDROBE")
    R(F, (230, 5000, 800, 6900), "SOFA 3"); R(F, (2050, 5100, 2521, 6300), "TV"); C(F, (1400, 6000), 550, "PLAY MAT")
    R(F, (1150, 7300, 2400, 8000), "DINING 4 (fold)")
    R(F, (5300, 5420, 5866, 8000), "COUNTER + HOB"); R(F, (4100, 7400, 5300, 8000), "SINK (E window)"); R(F, (4077, 5420, 4650, 6000), "FRIDGE")
    R(F, (3300, 7400, 3847, 8000), "WC"); R(F, (2751, 6600, 3200, 7000), "BASIN")
    # FF
    R(FF, (500, 2100, 2300, 4100), "QUEEN 1800x2000"); R(FF, (2900, 2200, 3847, 4400), "WARDROBE")
    R(FF, (300, 5000, 1800, 6900), "SINGLE + TRUNDLE"); C(FF, (1500, 7400), 550, "PLAY MAT"); R(FF, (2000, 5000, 2521, 6500), "TOY SHELF")
    R(FF, (4077, 7350, 5866, 8000), "DESK (E window)"); R(FF, (5300, 5420, 5866, 7000), "SHELF")
    R(FF, (3300, 7400, 3847, 8000), "WC"); R(FF, (2751, 6600, 3200, 7000), "BASIN")
    meta = {
        "program": "2BHK G+1 (guest bed GF, master FF) + kids room, jaali balcony, study nook, 2 bikes",
        "headline": "Young couple + toddler · hot west road · G+1",
        "style": "contemporary",
        "cover_lines": [
            "Household: a young couple with a toddler, first home, tight budget, on a WEST-facing 20x30 plot.",
            "The problem: afternoon sun hits the whole front; they want a cool home and the child in view of the hob.",
            "Moves: the stair (SW) and a 900 deep jaali balcony take the hot west front as buffers,",
            "living + dining + kitchen sit at the cool east rear, kitchen SE gets the morning sun, pooja NE in the living,",
            "W4 Pushpadanta door, guest bed GF (NW), master + kids room + study on the FF, stacked toilets.",
        ],
        "sections": [((1600, -700), (1600, 9800), "A"), ((-700, 7000), (6800, 7000), "B")],
        "section_x": 1600, "section_y": 7000,
        "section_a_label": "cut at x = 1600 through guest bed / master + balcony, living and kids room",
        "section_b_label": "cut at y = 7000 through living / kids, toilets and kitchen / study",
        "furniture": F, "furniture_ff": FF,
        "site_notes": [
            "Side setbacks 0 (row house): north and south walls are party walls, so rooms get light only from the west front or the east rear.",
            "Two bikes park in the front setback (NW side) on the septic tank's heavy-duty cover slab: septic NW is Vastu-correct and the desludging truck reaches it from the road.",
            "Sump NE in the rear setback (Vastu); the tanker inlet pipe runs from the front gate along the north party wall.",
            "FF balcony cantilevers 900 over the front setback (within the usual 1.2 m projection allowance; check local bye-laws).",
        ],
        "plan_notes": [
            "Frame structure (G+1): 230x380 columns shown are INDICATIVE (span <= 4.5 m), final sizes, footings and steel by our licensed structural engineer.",
            "External walls 230, internal 115 (dims to wall centrelines; room sizes are clear sizes). Party walls on the north and south: no windows there.",
            "Hot west front = buffers: the stair (SW) takes the afternoon sun; the guest room window sits under the FF jaali balcony.",
            "Main door W4 Pushpadanta, 1.2 m entry passage straight into the living + dining at the cool east rear.",
            "Kitchen rear-right (SE) with a 1.55 m east window over the sink: morning sun; open to the dining, so the play mat is in view of the hob.",
            "Stair: dog-leg, 18 risers x 175, tread 250, 900 clear; its foot opens to the dining hall at the back.",
        ],
        "ff_notes": [
            "Master bed at the front behind a 900 deep balcony with a terracotta/GRC jaali: afternoon sun is cut before it reaches the glass.",
            "The stair lands in a small lobby that serves master, kids room, study and the toilet: no long corridor.",
            "Fix a child safety gate at the stair top and a 1000 high railing with balusters <= 100 apart; balcony jaali 1100 high min.",
            "Kids room (NE) and study (SE) get east morning light; toilets stacked on both floors (one shaft, one drain stack).",
        ],
        "terrace_notes": [
            "Stair head room (mumty) over the SW stair; overhead tank on its roof (SW) - extra height gives better tap pressure.",
            "Solar zone over the kids room (north half); keep 600 clear of the parapet for cleaning.",
            "Heat: light-coloured reflective terrace coating + 75 mm insulation over the master (west) recommended.",
        ],
        "elev_notes": [
            "West road = harsh afternoon sun, so it takes the contemporary style: exposed brick, vertical fins, jaali, little front glass (15-25%).",
            "20 ft front: one deep FF balcony with a full-width jaali screen over the guest room window; stair window kept small.",
            "Party walls on the sides stay plain plaster (neighbours build up to them).",
            "Same plan in other styles: glass box / modern glass / classical (Ek Plot, 4 Chehre series).",
        ],
        "dw_remarks": {"D1": "Main door 900, W4 Pushpadanta", "D2": "Guest bedroom", "D3": "Toilet, PVC/WPC", "D4": "Study", "D5": "Master", "D6": "Kids room",
                       "D7": "Master to balcony, glazed", "W1": "Guest bed west, under the jaali balcony", "W2": "Stair, small (hot side)",
                       "W3": "Living / dining east", "W4": "Kitchen east, over the sink", "W5": "Master west, behind jaali", "W6": "Stair hall",
                       "W7": "Kids room east", "W8": "Study east", "OP1": "Pooja niche, no shutter", "V1": "Toilet ventilator, high"},
        "general_notes": [
            "CONCEPT DESIGN - NOT A CLIENT PROJECT. Not for construction or sanction.",
            "Setbacks, coverage, projections and FAR are generic assumptions; check local bye-laws before use.",
            "Structure (footings, columns, beams, slabs, steel) must be designed and stamped by a licensed structural engineer; columns shown are indicative.",
            "Sanction drawings through a CoA-registered architect / licensed engineer partner as per the local authority.",
            "Room sizes checked against NBC 2016 minimums; every habitable room has openings >= 1/10 of floor area on an outside wall.",
            "Row-house party walls: confirm the neighbour's foundation level before excavation.",
        ],
    }
    return meta
