"""PP-20x30-N: young couple + toddler, first home, tight budget. G+1, 2BHK (one bedroom per floor), internal dog-leg stair.
Household problem: "Pehla ghar, budget tight. Ek bada living chahiye jahan baccha khele aur kitchen se dikhe. Corridor pe ek inch waste nahi."
Design moves (North road: +x = West, +y = South; x = 0 is the EAST party wall):
 - no corridors: living + dining + open kitchen are ONE L-shaped space on the ground floor; the toddler plays in view of the hob
 - pooja niche NE (front-left) right beside the N5 main door; bright north living (north light all day, no glare)
 - internal dog-leg stair in the SW (rear-right), its first steps open to the dining; on the first floor the stair lands
   straight into a family lounge / play room (safety gate at the top)
 - toilets stacked one above the other in the S (rear-middle): one shaft, short pipes, cheaper plumbing
 - 2 bikes in the front setback; septic under the bike slab (NW, desludging from the road), sump NE
 - honest trade: the master bedroom sits on the FF front-left (east), because the SW corner carries the stair
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
from core import Plot, Room, Opening, Building, stair


def make():
    P = Plot(20, 30, "N", (5, 3, 0, 0))
    XE, XK, XB, XS, XW = 115, 2300, 3300, 3900, 5981
    YF, YM, YT, YR = 1639, 5100, 6300, 8115
    st = stair("dogleg", (3990, 5160), ftf=3150, width=900, landing=890)
    st.update({"c": ((XS + XW) / 2, (YM + YR) / 2), "box": (XS, YM, XW, YR), "future": False})
    O = Opening
    # ---------------- ground floor
    gf_rooms = [
        Room("POOJA", "POOJA", [(XE, YF, 1115, 2639)], "pooja", vastu="pooja"),
        Room("LIV", "LIVING + DINING", [(XE, YF, XB, YM), (XK, YM, XS, YT)], "hab", cut=["POOJA"]),
        Room("BED2", "BED 2 (GUEST)", [(XB, YF, XW, YM)], "hab"),
        Room("KIT", "OPEN KITCHEN", [(XE, YM, XK, YR)], "kitchen", vastu="kitchen"),
        Room("TLT", "TOILET", [(XK, YT, XS, YR)], "bath", vastu="toilet"),
        Room("STAIR", "STAIR", [(XS, YM, XW, YR)], "stair"),
    ]
    gf_ops = [
        O("door", (2250, YF), (3200, YF), "D1", 0, 2100),             # main door 950, N5 Soma
        O("window", (1250, YF), (2100, YF), "W1", 750, 2100),          # living north
        O("opening", (1115, 1800), (1115, 2500), "OP1", 0, 2100),     # pooja niche
        O("window", (3700, YF), (5400, YF), "W2", 750, 2100),          # bed 2 north
        O("door", (XB, 4050), (XB, 4900), "D2", 0, 2100),              # bed 2 from living
        O("window", (500, YR), (1900, YR), "W3", 1050, 2100),          # kitchen south
        O("door", (2550, YT), (3300, YT), "D3", 0, 2100),              # toilet
        O("vent", (2700, YR), (3400, YR), "V1", 1500, 2100),           # toilet vent
        O("window", (4300, YR), (5600, YR), "W4", 1500, 2700),         # stair (lights the landing)
    ]
    gf_open = [((XE, YM), (XK, YM)), ((XK, YM), (XK, YT)), ((XS, YM), (XS, YT))]
    # ---------------- first floor (FFL = plinth + 3150)
    ff_rooms = [
        Room("MBR", "MASTER BED", [(XE, YF, XB, YM)], "hab", vastu="master"),
        Room("LNG", "FAMILY LOUNGE / PLAY", [(XB, YF, XW, YM)], "hab"),
        Room("UTIL", "UTILITY + DRYING", [(XE, YM, XK, YR)], "store"),
        Room("LOBBY", "LOBBY", [(XK, YM, XS, YT)], "circ"),
        Room("TLT2", "TOILET", [(XK, YT, XS, YR)], "bath", vastu="toilet"),
        Room("STAIR2", "STAIR", [(XS, YM, XW, YR)], "stair"),
    ]
    ff_ops = [
        O("window", (600, YF), (2700, YF), "W5", 750, 2100),           # master north, wide
        O("door", (2400, YM), (3200, YM), "D4", 0, 2100),              # master from lobby
        O("window", (3700, YF), (5500, YF), "W6", 750, 2100),          # lounge north
        O("door", (XK, 5250), (XK, 6050), "D5", 0, 2100),              # utility from lobby
        O("window", (500, YR), (1900, YR), "W7", 900, 2100),           # utility south
        O("door", (2550, YT), (3300, YT), "D3", 0, 2100),              # toilet
        O("vent", (2700, YR), (3400, YR), "V1", 1500, 2100),
        O("window", (4300, YR), (5600, YR), "W8", 900, 2100),          # stair hall south
    ]
    ff_open = [((XB, YM), (XW, YM)), ((XS, YM), (XS, YT))]
    ff = Building(P, ff_rooms, ff_ops, ff_open, plinth=450, ftf=3150, levels=1, title="PP-20x30-N FF")
    ff.extras = {"stair": st, "main_door": (2250, 3200)}
    b = Building(P, gf_rooms, gf_ops, gf_open, plinth=450, ftf=3150, levels=2,
                 title="PP-20x30-N", style="glass-box",
                 household="Young couple + toddler, first home, tight budget: one big living space, no wasted passage", upper=ff)
    b.extras = {
        "main_door": (2250, 3200),
        "gate": (2150, 3350),                                         # 1200 gate, N5
        "bikes": [(3500, 230, 5600, 830), (3500, 880, 5600, 1480)],
        "sump": (300, 300, 1300, 1300),                               # NE, tanker from the road
        "septic": (3700, 250, 5800, 1350),                            # NW, under the bike slab
        "oht": (4300, 6900, 5600, 7900),                              # SW, on the stair head room
        "stair": st,
        "mumty": (XS, YM, XW, YR),
        "solar": (500, 2100, 3000, 4700),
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
    print("walls", len(b.wall_segments()), len(b.upper.wall_segments()), "columns", len(b.columns()))
    print("stair", {k: v for k, v in b.extras["stair"].items() if k != "treads"})


def meta(b):
    b.extras["vastu_why"] = [
        "Master bedroom is on the FF front-left (east side of the front), not SW: the SW corner carries the dog-leg stair (stair in SW is itself a Vastu rule), and a 20 ft plot has room for only one of the two.",
        "Frame columns at the dining corners touch the centre zone: on a 20 ft wide house the beam span (<= 4.5 m) decides column positions, not the Brahmasthan.",
    ]
    F, FF = [], []
    R = lambda L, *a: L.append(("A-FURN", ("rect",) + a))
    C = lambda L, *a: L.append(("A-FURN", ("circle",) + a))
    # GF living: 3-seat sofa on the east party wall, TV on the bed-2 wall, play mat in view of the kitchen
    R(F, (230, 2800, 830, 4700), "SOFA 3"); R(F, (2900, 2800, 3243, 4000), "TV"); C(F, (1750, 3600), 600, "PLAY MAT")
    R(F, (2450, 5250, 3750, 6150), "DINING 4 (fold)")
    # open kitchen: L counter on the east party wall + south wall, fridge at the open end
    R(F, (230, 5300, 830, 8000), "COUNTER + HOB"); R(F, (830, 7400, 2240, 8000), "SINK"); R(F, (1500, 5250, 2200, 5900), "FRIDGE")
    R(F, (3415, 4300, 5866, 4950), "WARDROBE"); R(F, (3800, 2000, 5300, 3900), "DOUBLE 1500x1900")
    R(F, (2450, 7400, 3100, 8000), "WC"); R(F, (3200, 6450, 3780, 6900), "BASIN")
    # FF
    R(FF, (700, 2000, 2500, 4100), "QUEEN 1800x2000"); R(FF, (230, 4400, 2500, 4985), "WARDROBE"); R(FF, (2700, 2000, 3185, 3200), "DESK")
    R(FF, (3415, 1754, 4500, 2600), "TOY SHELF"); C(FF, (4250, 3300), 750, "PLAY MAT"); R(FF, (5200, 2000, 5866, 4600), "DAY BED")
    R(FF, (230, 7300, 900, 8000), "WASHER"); R(FF, (1100, 5300, 2185, 7900), "DRYING RACK")
    R(FF, (2450, 7400, 3100, 8000), "WC"); R(FF, (3200, 6450, 3780, 6900), "BASIN")
    meta = {
        "program": "2BHK G+1 (1 bed per floor), open kitchen, family lounge, 2 bikes",
        "headline": "Young couple + toddler · no wasted passage · G+1",
        "style": "glass-box",
        "cover_lines": [
            "Household: a young couple with a toddler, first home, tight budget.",
            "They want one big living space where the child plays in view of the kitchen,",
            "and not one inch lost to corridors.",
            "Moves: living + dining + open kitchen as one L, pooja beside the N5 door,",
            "dog-leg stair in the SW landing straight into a FF family lounge, stacked toilets.",
        ],
        "sections": [((4440, -700), (4440, 9800), "A"), ((-700, 7000), (6800, 7000), "B")],
        "section_x": 4440, "section_y": 7000,
        "section_a_label": "cut at x = 4440 through the stair flight, bed 2 / lounge",
        "section_b_label": "cut at y = 7000 through kitchen / utility, toilets and the stair",
        "furniture": F, "furniture_ff": FF,
        "site_notes": [
            "Side setbacks 0 (row house): east and west walls are party walls, so every room gets light from the north front or the south rear.",
            "Two bikes park in the front setback on the septic tank's heavy-duty cover slab; desludging from the road.",
        ],
        "plan_notes": [
            "Frame structure (G+1): 230x380 columns shown are INDICATIVE (span <= 4.5 m), final sizes, footings and steel by our licensed structural engineer.",
            "External walls 230, internal 115 (dims to wall centrelines; room sizes are clear sizes). Party walls on the east and west: no windows there.",
            "Living, dining and the open kitchen are one space: the toddler's play mat is in direct view of the hob.",
            "Stair: dog-leg, 18 risers x 175, tread 250, 900 clear; the first steps open to the dining.",
            "Toilets on both floors stacked in one wet zone (south): one shaft, one drain stack.",
        ],
        "ff_notes": [
            "The stair lands straight into the family lounge / play room: fix a child safety gate at the top and 1000 high railing with balusters <= 100 apart.",
            "The lounge becomes bedroom 2 for the child later (8.6 m2, north window) without any wall change.",
            "Master bed on the north front: steady daylight, no glare; wardrobe on the lobby wall buffers the stair sound.",
            "Utility + drying over the kitchen: washer, drying rack and the south window for sun-drying.",
        ],
        "terrace_notes": [
            "Stair head room (mumty) over the SW stair; overhead tank on its roof (SW) - extra height gives better tap pressure.",
            "Solar zone over the master bedroom (front half); keep 600 clear of the parapet for cleaning.",
            "Rainwater pipes at the four corners; route to a recharge pit where bye-laws ask for it.",
        ],
        "elev_notes": [
            "North road = no direct sun on the front, so it takes the luxury glass box: a white plaster frame around a full-height glass bay, wood soffit.",
            "20 ft front: one floor-to-floor glass bay (FF lounge + GF bed 2) plus one solid bay with the door and pooja side.",
            "Party walls on the sides stay plain plaster (neighbours build up to them).",
            "Same plan in other styles: modern glass / contemporary / classical (Ek Plot, 4 Chehre series).",
        ],
        "dw_remarks": {"D1": "Main door 950, N5 Soma", "D2": "Bedroom", "D3": "Toilet, PVC/WPC", "D4": "Master", "D5": "Utility",
                       "W1": "Living north", "W2": "Bed 2 north", "W3": "Kitchen south, over counter", "W4": "Stair, lights the landing",
                       "W5": "Master north, wide", "W6": "Lounge north", "W7": "Utility south", "W8": "Stair hall south",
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
