"""PP-20x30-E: young couple + toddler, first home, tight budget. G+1, 2BHK (one bedroom per floor), internal dog-leg stair.
Household problem: "Subah ki dhoop kitchen mein chahiye, aur baccha khele to kitchen se dikhe. Budget tight, ek inch waste nahi."
Design moves (East road: +x = North, +y = West; x = 0 is the SOUTH party wall):
 - morning-sun kitchen at the FRONT-LEFT (SE): east window over the counter, sun from 6 am; the kitchen is open on two sides,
   so the toddler's play mat in the living / dining is always in view of the hob
 - main door + gate in E3 Jayant, pooja niche NE (front-right) right beside the door
 - dog-leg stair in the SW (rear-left), its foot opens to the dining strip behind the kitchen; stair lands on the FF
   in a small lobby that serves master, study, kids room and toilet (no corridor longer than 1.3 m)
 - toilets stacked in the rear-middle (W), bed 2 / kids room rear-right (NW) with a west window
 - 2 bikes in the front setback (front-left) on the septic tank's heavy cover slab; sump NE beside the gate (tanker side)
 - honest trades: master on the FF front (east, over the living) because the SW carries the stair;
   septic at the front (SE side), not NW: a row house has no road access to its NW rear corner for the desludging truck
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
from core import Plot, Room, Opening, Building, stair


def make():
    P = Plot(20, 30, "E", (5, 3, 0, 0))
    XS_, XS, XK, XT, XN = 115, 2134, 2700, 3460, 5981     # south wall, stair/lobby, kitchen/living, toilet/bed2, north wall
    YF, YD, YM, YT, YR = 1639, 3800, 4880, 6200, 8115     # front, kitchen/dining, stair front, toilet front, rear
    st = stair("dogleg", (177, 4940), ftf=3150, width=900, landing=890)
    st.update({"c": ((XS_ + XS) / 2, (YM + YR) / 2), "box": (XS_, YM, XS, YR), "future": False})
    O = Opening
    # ---------------- ground floor
    gf_rooms = [
        Room("KIT", "OPEN KITCHEN", [(XS_, YF, XK, YD)], "kitchen", vastu="kitchen"),
        Room("POOJA", "POOJA", [(5000, YF, XN, 2639)], "pooja", vastu="pooja"),
        Room("LIV", "LIVING + DINING", [(XK, YF, XN, YM), (XS_, YD, XK, YM)], "hab", cut=["POOJA"]),
        Room("STAIR", "STAIR", [(XS_, YM, XS, YR)], "stair"),
        Room("LOBBY", "LOBBY", [(XS, YM, XT, YT)], "circ"),
        Room("TLT", "TOILET", [(XS, YT, XT, YR)], "bath", vastu="toilet"),
        Room("BED2", "BED 2 (GUEST)", [(XT, YM, XN, YR)], "hab"),
    ]
    gf_ops = [
        O("door", (3900, YF), (4850, YF), "D1", 0, 2100),             # main door 950, E3 Jayant
        O("window", (2850, YF), (3750, YF), "W1", 600, 2100),          # living east
        O("opening", (5000, 1800), (5000, 2500), "OP1", 0, 2100),     # pooja niche
        O("window", (400, YF), (2400, YF), "W2", 1050, 2100),          # kitchen east: morning sun over the counter
        O("door", (XT, 5000), (XT, 5800), "D2", 0, 2100),              # bed 2 from the lobby
        O("window", (3900, YR), (5600, YR), "W3", 750, 2100),          # bed 2 west
        O("door", (2400, YT), (3150, YT), "D3", 0, 2100),              # toilet
        O("vent", (2400, YR), (3150, YR), "V1", 1500, 2100),           # toilet vent
        O("window", (400, YR), (1900, YR), "W4", 1500, 2700),          # stair (lights the landing)
    ]
    gf_open = [((XS_, YD), (XK, YD)), ((XK, 2700), (XK, YD)), ((XS_, YM), (XS, YM)), ((XS, YM), (XT, YM))]
    # ---------------- first floor
    ff_rooms = [
        Room("STUDY", "STUDY / WFH", [(XS_, YF, XK, YD)], "store"),
        Room("MBR", "MASTER BED", [(XK, YF, XN, YM)], "hab", vastu="master"),
        Room("LOBBY2", "LOBBY", [(XS_, YD, XK, YM), (XS, YM, XT, YT)], "circ"),
        Room("STAIR2", "STAIR", [(XS_, YM, XS, YR)], "stair"),
        Room("TLT2", "TOILET", [(XS, YT, XT, YR)], "bath", vastu="toilet"),
        Room("KIDS", "KIDS ROOM / PLAY", [(XT, YM, XN, YR)], "hab"),
    ]
    ff_ops = [
        O("window", (400, YF), (2400, YF), "W5", 900, 2100),           # study east
        O("door", (300, YD), (1050, YD), "D4", 0, 2100),               # study from lobby
        O("window", (3000, YF), (5600, YF), "W6", 750, 2100),          # master east, wide (morning sun)
        O("door", (XK, 3950), (XK, 4750), "D5", 0, 2100),              # master from lobby
        O("door", (XT, 5000), (XT, 5800), "D6", 0, 2100),              # kids room
        O("window", (3900, YR), (5600, YR), "W7", 750, 2100),          # kids west
        O("door", (2400, YT), (3150, YT), "D3", 0, 2100),
        O("vent", (2400, YR), (3150, YR), "V1", 1500, 2100),
        O("window", (400, YR), (1900, YR), "W8", 900, 2100),           # stair hall west
    ]
    ff_open = [((XS_, YM), (XS, YM)), ((XS, YM), (XK, YM))]
    ff = Building(P, ff_rooms, ff_ops, ff_open, plinth=450, ftf=3150, levels=1, title="PP-20x30-E FF")
    ff.extras = {"label_pos": {"LOBBY2": (2800, 5250)}, "stair": st, "main_door": (3900, 4850)}
    b = Building(P, gf_rooms, gf_ops, gf_open, plinth=450, ftf=3150, levels=2,
                 title="PP-20x30-E", style="modern-glass",
                 household="Young couple + toddler, first home, tight budget: morning sun in the kitchen, child always in view", upper=ff)
    b.extras = {
        "main_door": (3900, 4850),
        "gate": (3750, 4950),                                         # 1200 gate, E3 Jayant
        "bikes": [(300, 230, 2400, 830), (300, 880, 2400, 1480)],
        "sump": (5050, 300, 5850, 1250),                              # NE, tanker from the road
        "septic": (350, 280, 2450, 1300),                             # front (SE side) under the bike slab
        "oht": (400, 6900, 1900, 7900),                               # SW, on the stair head room
        "stair": st,
        "mumty": (XS_, YM, XS, YR),
        "solar": (3000, 2100, 5600, 4500),
        "label_pos": {"LIV": (4300, 4300), "LOBBY": (2800, 5020)},
    }
    return b


if __name__ == "__main__":
    b = make()
    for i, bl in b.stack():
        for r in bl.rooms:
            print(f"L{i} {r.key:6} {r.name:22} carpet {bl.carpet(r):5.1f} m2  clear {bl.clear_dims(r)[0]:.2f} x {bl.clear_dims(r)[1]:.2f}  zone {b.plot.zone(r.poly.centroid.x, r.poly.centroid.y)}")
    print(b.area_statement())
    for c in b.checks(): print("CHK", "OK " if c[1] else "XX ", c[0], "-", c[2])
    rows, met, n = b.vastu()
    for r in rows: print("VAS", "OK " if r[1] else "XX ", r[0], "-", r[2])
    print("VASTU", met, "/", n)
    print("walls", len(b.wall_segments()), len(b.upper.wall_segments()), "columns", len(b.columns()), b.columns())
    print("stair", {k: v for k, v in b.extras["stair"].items() if k != "treads"})


def meta(b):
    b.extras["vastu_why"] = [
        "Master bedroom is on the FF front (east, over the living), not SW: the SW corner carries the dog-leg stair, and a 20 ft plot has room for only one of the two.",
        "Septic sits under the front bike slab (SE side), not NW: in a row house the NW rear corner has no road access, and the desludging truck must reach the tank.",
        "Frame columns at the lobby corners touch the centre zone: on a 20 ft wide house the beam span (<= 4.5 m) decides column positions, not the Brahmasthan.",
    ]
    F, FF = [], []
    R = lambda L, *a: L.append(("A-FURN", ("rect",) + a))
    C = lambda L, *a: L.append(("A-FURN", ("circle",) + a))
    # GF: L counter on the south party wall + east window, play mat in view of the hob
    R(F, (230, 1754, 830, 3600), "COUNTER + HOB"); R(F, (830, 1754, 2400, 2350), "SINK (E window)"); R(F, (1900, 3050, 2585, 3685), "FRIDGE")
    R(F, (500, 4000, 1900, 4765), "DINING 4 (fold)")
    R(F, (5300, 2900, 5866, 4700), "SOFA 3"); R(F, (2815, 3100, 3100, 4300), "TV"); C(F, (4200, 3500), 600, "PLAY MAT")
    R(F, (3575, 7350, 5866, 8000), "WARDROBE"); R(F, (3900, 5300, 5500, 7200), "DOUBLE 1500x1900")
    R(F, (2250, 7400, 2900, 8000), "WC"); R(F, (2800, 6350, 3345, 6800), "BASIN")
    # FF
    R(FF, (230, 1754, 2585, 2350), "DESK (E window)"); R(FF, (1900, 2600, 2585, 3685), "SHELF")
    R(FF, (3600, 2200, 5400, 4200), "QUEEN 1800x2000"); R(FF, (2815, 2300, 3300, 4600), "WARDROBE")
    R(FF, (3575, 7350, 5866, 8000), "TOY SHELF"); C(FF, (4700, 6200), 750, "PLAY MAT"); R(FF, (5200, 5000, 5866, 7200), "DAY BED")
    R(FF, (2250, 7400, 2900, 8000), "WC"); R(FF, (2800, 6350, 3345, 6800), "BASIN")
    meta = {
        "program": "2BHK G+1 (1 bed per floor), open front kitchen, study nook, kids room, 2 bikes",
        "headline": "Young couple + toddler · morning-sun kitchen · G+1",
        "style": "modern-glass",
        "cover_lines": [
            "Household: a young couple with a toddler, first home, tight budget.",
            "They want morning sun in the kitchen and the child always in view of the hob,",
            "without paying for corridors.",
            "Moves: open kitchen at the front (east window), living + dining as one L, pooja NE beside the E3 door,",
            "dog-leg stair SW, one small FF lobby for master, study, kids room and the stacked toilet.",
        ],
        "sections": [((1600, -700), (1600, 9800), "A"), ((-700, 7000), (6800, 7000), "B")],
        "section_x": 1600, "section_y": 7000,
        "section_a_label": "cut at x = 1600 through kitchen / study, dining and the stair flight",
        "section_b_label": "cut at y = 7000 through the stair, toilets and bed 2 / kids room",
        "furniture": F, "furniture_ff": FF,
        "site_notes": [
            "Side setbacks 0 (row house): north and south walls are party walls, so every room gets light from the east front or the west rear.",
            "Two bikes park in the front setback (SE side) on the septic tank's heavy-duty cover slab; desludging from the road.",
            "Sump NE beside the gate: the water tanker fills it from the road.",
        ],
        "plan_notes": [
            "Frame structure (G+1): 230x380 columns shown are INDICATIVE (span <= 4.5 m), final sizes, footings and steel by our licensed structural engineer.",
            "External walls 230, internal 115 (dims to wall centrelines; room sizes are clear sizes). Party walls on the north and south: no windows there.",
            "Kitchen at the front-left (SE) with a 2.0 m east window over the counter: first sun of the day on the cooking platform.",
            "The kitchen is open to the dining and the living: the toddler's play mat is in direct view of the hob.",
            "Stair: dog-leg, 18 risers x 175, tread 250, 900 clear; its foot opens to the dining strip.",
            "Toilets on both floors stacked in one wet zone (west): one shaft, one drain stack.",
        ],
        "ff_notes": [
            "The stair lands in a 1.0 m deep lobby that serves master, study, kids room and the toilet: no long corridor.",
            "Fix a child safety gate at the stair top and a 1000 high railing with balusters <= 100 apart.",
            "Master bed over the living, east windows (morning light); wardrobe on the lobby wall buffers stair sound.",
            "Study / WFH nook over the kitchen with the same east window; kids room (7.5 m2) over bed 2 with a west window.",
        ],
        "terrace_notes": [
            "Stair head room (mumty) over the SW stair; overhead tank on its roof (SW) - extra height gives better tap pressure.",
            "Solar zone over the master bedroom (front half); keep 600 clear of the parapet for cleaning.",
            "Rainwater pipes at the four corners; route to a recharge pit where bye-laws ask for it.",
        ],
        "elev_notes": [
            "East road = soft morning sun on the front, so it takes the modern glass style: plaster, aluminium windows, wood/HPL strip.",
            "20 ft front: horizontal fins over the wide master window, a vertical cladding strip beside the door, slim parapet.",
            "Party walls on the sides stay plain plaster (neighbours build up to them).",
            "Same plan in other styles: glass box / contemporary / classical (Ek Plot, 4 Chehre series).",
        ],
        "dw_remarks": {"D1": "Main door 950, E3 Jayant", "D2": "Bedroom", "D3": "Toilet, PVC/WPC", "D4": "Study", "D5": "Master", "D6": "Kids room",
                       "W1": "Living east", "W2": "Kitchen east, over counter", "W3": "Bed 2 west", "W4": "Stair, lights the landing",
                       "W5": "Study east", "W6": "Master east, wide", "W7": "Kids room west", "W8": "Stair hall west",
                       "OP1": "Pooja niche, no shutter", "V1": "Toilet ventilator, high"},
        "general_notes": [
            "CONCEPT DESIGN - NOT A CLIENT PROJECT. Not for construction or sanction.",
            "Setbacks, coverage and FAR are generic assumptions; check local bye-laws before use.",
            "Structure (footings, columns, beams, slabs, steel) must be designed and stamped by a licensed structural engineer; columns shown are indicative.",
            "Sanction drawings through a CoA-registered architect / licensed engineer partner as per the local authority.",
            "Room sizes checked against NBC 2016 minimums; every habitable room has openings >= 1/10 of floor area on an outside wall.",
            "Row-house party walls: confirm the neighbour's foundation level before excavation.",
        ],
    }
    return meta
