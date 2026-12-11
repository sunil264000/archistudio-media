"""PP-20x30-S: young couple + toddler, first home, tight budget. G+1, 2BHK (guest bed GF, master FF) + kids room, internal dog-leg stair.
Household problem: "Plot south-facing hai: log bolte hain south road kharab hai. Master bedroom road ki taraf nahi chahiye, kitchen SE mein chahiye, aur baccha kitchen se dikhe."
Design moves (South road: +x = East, +y = North; x = 0 is the WEST party wall):
 - the front-left corner is SW: the heavy, quiet GUEST bedroom takes it on the GF and the MASTER bedroom sits above it on the FF
   (west-front, reaching into SW, one floor away from the road noise)
 - kitchen front-right = SE (Vastu ideal) with a south window over the sink; a wide servery opens to the dining, so the toddler
   playing in the living is always in view of the hob
 - main door + gate in S4 Grihakshat, a 1.15 m foyer straight into one big living + dining at the bright NORTH rear
 - pooja niche NE (rear-right corner of the living), north windows give soft daylight all day
 - dog-leg stair rear-left along the west party wall, entered from the living under its upper flight; one wet core rear-middle
   (toilets stacked, vent north)
 - FF: master front-left, WFH study SE over the kitchen, kids room + play NE; the stair lands in a small lobby
 - 2 bikes in the front setback (SE side), septic NW in the rear setback, sump NE, overhead tank SW over the master
 - honest trades (8/11): master centre lands in the W cell (front strip is 3.2 m deep), stair NW (SW given to the bedrooms),
   frame columns touch the centre (span decides)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
from core import Plot, Room, Opening, Building, stair


def make():
    P = Plot(20, 30, "S", (5, 3, 0, 0))
    XW, XS, XB, XT, XK, XE = 115, 2134, 2636, 3460, 3800, 5981   # west wall, stair|liv, bed2|foyer, toilet|liv (FF kids), foyer|kitchen, east wall
    YF, YK, YM, YN, YT, YR = 1639, 4400, 4874, 5000, 6400, 8115  # front, kitchen rear, bed2 rear / stair start, kids rear, toilet front, rear
    st = stair("dogleg", (177, YM + 6), ftf=3150, width=900, landing=890)
    st.update({"c": ((XW + XS) / 2, (YM + YR) / 2), "box": (XW, YM, XS, YR), "future": False})
    O = Opening
    # ---------------- ground floor
    gf_rooms = [
        Room("BED2", "BED 2 (GUEST)", [(XW, YF, XB, YM)], "hab"),
        Room("KIT", "KITCHEN", [(XK, YF, XE, YK)], "kitchen", vastu="kitchen"),
        Room("STAIR", "STAIR", [(XW, YM, XS, YR)], "stair"),
        Room("TLT", "TOILET", [(XS, YT, XT, YR)], "bath", vastu="toilet"),
        Room("POOJA", "POOJA", [(5100, 7250, XE, YR)], "pooja", vastu="pooja"),
        Room("LIV", "FOYER + LIVING + DINING", [(XB, YF, XK, YM), (XS, YM, XE, YT), (XK, YK, XE, YM), (XT, YT, XE, YR)], "hab", cut=["POOJA"]),
    ]
    gf_ops = [
        O("door", (2750, YF), (3650, YF), "D1", 0, 2100),             # main door 900, S4 Grihakshat
        O("window", (500, YF), (2250, YF), "W1", 900, 2100),           # guest bed south (600 chajja)
        O("window", (4200, YF), (5600, YF), "W2", 1050, 2100),         # kitchen south, over the sink
        O("door", (XB, 3800), (XB, 4600), "D2", 0, 2100),              # guest bed from the foyer
        O("opening", (5100, 7400), (5100, 7950), "OP1", 0, 2100),      # pooja niche
        O("window", (3700, YR), (4950, YR), "W3", 600, 2100),          # living north (soft light)
        O("window", (400, YR), (1800, YR), "W4", 1500, 2400),          # stair north
        O("door", (2400, YT), (3150, YT), "D3", 0, 2100),              # toilet
        O("vent", (2500, YR), (3200, YR), "V1", 1500, 2100),           # toilet vent north
        O("opening", (XK, 3300), (XK, 4150), "OP2", 0, 2100),          # kitchen from the foyer, no shutter
        O("opening", (3950, YK), (5150, YK), "OP3", 0, 2100),          # wide servery to the dining: toddler in view
    ]
    gf_open = [((XS, YM), (XS, 5800))]
    # ---------------- first floor
    ff_rooms = [
        Room("MBR", "MASTER BED", [(XW, YF, XT, YM)], "hab", vastu="master"),
        Room("STUDY", "STUDY / WFH", [(XT, YF, XE, YK)], "store"),
        Room("KIDS", "KIDS ROOM + PLAY", [(XT, YK, XE, YR)], "hab"),
        Room("STAIR2", "STAIR", [(XW, YM, XS, YR)], "stair"),
        Room("TLT2", "TOILET", [(XS, YT, XT, YR)], "bath", vastu="toilet"),
        Room("LOBBY2", "LOBBY", [(XS, YM, XT, YT)], "circ"),
    ]
    ff_ops = [
        O("window", (500, YF), (2300, YF), "W5", 900, 2100),           # master south (600 chajja)
        O("window", (2600, YF), (3200, YF), "W6", 900, 2100),          # master south, small
        O("window", (4000, YF), (5600, YF), "W7", 900, 2100),          # study south (desk)
        O("door", (XT, 2100), (XT, 2850), "D4", 0, 2100),              # study off the master
        O("door", (2400, YM), (3200, YM), "D5", 0, 2100),              # master from the lobby
        O("door", (XT, 5100), (XT, 5900), "D6", 0, 2100),              # kids room from the lobby
        O("window", (3700, YR), (4950, YR), "W8", 750, 2100),          # kids north
        O("window", (5100, YR), (5800, YR), "W9", 750, 2100),          # kids north, small
        O("window", (400, YR), (1800, YR), "W4", 1500, 2400),          # stair north
        O("door", (2400, YT), (3150, YT), "D3", 0, 2100),
        O("vent", (2500, YR), (3200, YR), "V1", 1500, 2100),
    ]
    ff_open = [((XS, YM), (XS, 5800))]
    ff = Building(P, ff_rooms, ff_ops, ff_open, plinth=450, ftf=3150, levels=1, title="PP-20x30-S FF")
    ff.extras = {"label_pos": {"LOBBY2": (2800, 5300)}, "stair": st, "main_door": (2750, 3650)}
    b = Building(P, gf_rooms, gf_ops, gf_open, plinth=450, ftf=3150, levels=2,
                 title="PP-20x30-S", style="classical",
                 household="Young couple + toddler, first home, tight budget: south road, so the SW corner holds the guest bed below and the master above, kitchen SE in view of the living", upper=ff)
    b.extras = {
        "main_door": (2750, 3650),
        "gate": (2650, 3850),                                         # 1200 gate, S4 Grihakshat
        "bikes": [(4000, 230, 6000, 830), (4000, 880, 6000, 1480)],   # SE side of the front setback
        "septic": (300, 8300, 2000, 9050),                            # NW, rear setback
        "sump": (4900, 8330, 5800, 9040),                             # NE, rear setback; tanker inlet pipe from the front
        "oht": (400, 1900, 1900, 2900),                               # SW, on the terrace over the master (on frame columns)
        "stair": st,
        "mumty": (XW, YM, XS, YR),
        "solar": (3700, 5400, 5800, 7800),
        "label_pos": {"LIV": (4600, 6000), "BED2": (1300, 3000), "KIT": (4600, 3000)},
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
        "Master bedroom centre falls in the W cell (it reaches into SW but the 3.2 m deep front strip pushes its centre north): on a 20x30 the stair depth sets the room depth.",
        "Stair is rear-left (NW), not S/SW/W: the front-left corner is given to the bedrooms (guest bed GF, master FF), which matters more for this family.",
        "Frame columns touch the centre zone: on a 20 ft wide house the beam span (<= 4.5 m) decides column positions, not the Brahmasthan.",
        "South road is NOT a bad plot: the door is in S4 Grihakshat (a good pada), kitchen SE and pooja NE are both met.",
    ]
    F, FF = [], []
    R = lambda L, *a: L.append(("A-FURN", ("rect",) + a))
    C = lambda L, *a: L.append(("A-FURN", ("circle",) + a))
    # GF
    R(F, (230, 2400, 2130, 3900), "DOUBLE 1500x1900"); R(F, (230, 4250, 1900, 4760), "WARDROBE")
    R(F, (2693, 2650, 3050, 3700), "SHOE + KEYS")
    R(F, (5300, 2400, 5866, 4343), "COUNTER + HOB"); R(F, (4100, 1754, 5300, 2350), "SINK (S window)"); R(F, (3857, 3700, 4430, 4300), "FRIDGE")
    R(F, (3950, 4650, 5100, 5350), "DINING 4 (fold)")
    R(F, (5350, 5600, 5866, 7100), "SOFA 3"); R(F, (3517, 6600, 3850, 7700), "TV"); C(F, (4500, 7150), 500, "PLAY MAT")
    R(F, (2250, 7450, 2800, 8000), "WC"); R(F, (2900, 7600, 3350, 8000), "BASIN")
    # FF
    R(FF, (230, 2150, 2230, 3950), "QUEEN 1800x2000"); R(FF, (230, 4250, 2300, 4760), "WARDROBE")
    R(FF, (4000, 1754, 5600, 2350), "DESK (S window)"); R(FF, (5300, 2600, 5866, 4300), "SHELF")
    R(FF, (5000, 4600, 5866, 6600), "SINGLE + TRUNDLE"); R(FF, (5350, 6800, 5866, 7900), "TOY SHELF"); C(FF, (4400, 7100), 550, "PLAY MAT")
    R(FF, (2250, 7450, 2800, 8000), "WC"); R(FF, (2900, 7600, 3350, 8000), "BASIN")
    meta = {
        "program": "2BHK G+1 (guest bed GF, master FF) + kids room, WFH study, 2 bikes",
        "headline": "Young couple + toddler · south road · G+1",
        "style": "classical",
        "cover_lines": [
            "Household: a young couple with a toddler, first home, tight budget, on a SOUTH-facing 20x30 plot.",
            "The problem: 'south road is bad', the master must not face road noise, kitchen in SE, child in view of the hob.",
            "Moves: the SW corner (front-left) holds the guest bed on the GF and the master bed above it on the FF,",
            "kitchen SE (front-right) open to the dining, foyer from the S4 Grihakshat door into a bright north living,",
            "pooja NE, stair rear-left, stacked toilets; FF: master, WFH study (SE) and a big kids room + play (NE).",
        ],
        "sections": [((1600, -700), (1600, 9800), "A"), ((-700, 7000), (6800, 7000), "B")],
        "section_x": 1600, "section_y": 7000,
        "section_a_label": "cut at x = 1600 through guest bed / master and the stair",
        "section_b_label": "cut at y = 7000 through stair, toilets and living / kids room",
        "furniture": F, "furniture_ff": FF,
        "site_notes": [
            "Side setbacks 0 (row house): east and west walls are party walls, so rooms get light only from the south front or the north rear.",
            "Two bikes park in the front setback on the SE side; the gate sits in S4 Grihakshat.",
            "Septic NW in the 900 rear setback (Vastu-correct); on a row plot the desludging hose needs a rear lane or a sleeve - connect to the municipal sewer where available.",
            "Sump NE in the rear setback; the tanker inlet pipe runs from the front gate along the east party wall.",
        ],
        "plan_notes": [
            "Frame structure (G+1): 230x380 columns shown are INDICATIVE (span <= 4.5 m), final sizes, footings and steel by our licensed structural engineer.",
            "External walls 230, internal 115 (dims to wall centrelines; room sizes are clear sizes). Party walls east and west: no windows there.",
            "Guest bedroom front-left (SW): heavy, quiet corner; south window with a 600 chajja.",
            "Main door S4 Grihakshat; a 1.15 m foyer leads straight into the living + dining at the north rear.",
            "Kitchen front-right (SE) with a south window over the sink; a 1.2 m servery opening to the dining, so the play mat is in view of the hob.",
            "Stair: dog-leg, 18 risers x 175, tread 250, 900 clear; entered from the living under its upper flight (headroom > 2.2 m).",
        ],
        "ff_notes": [
            "Master bed front-left over the guest room (west-front, reaching into SW): one floor away from the road noise.",
            "The stair lands in a small lobby that serves master, kids room and the toilet: no corridor; the WFH study opens off the master.",
            "Fix a child safety gate at the stair top and a 1000 high railing with balusters <= 100 apart.",
            "Kids room + play NE gets soft north light; the study SE sits over the kitchen (walls stacked on walls, no free columns in FF rooms).",
            "Toilets stacked on both floors (one shaft, one drain stack).",
        ],
        "terrace_notes": [
            "Stair head room (mumty) over the NW stair; overhead tank SW over the master on frame columns (Vastu SW, good tap pressure).",
            "Solar zone over the kids room (east half); keep 600 clear of the parapet for cleaning.",
            "Heat: light-coloured reflective terrace coating recommended over the south rooms.",
        ],
        "elev_notes": [
            "South road = classical (Indian) style: punched windows, 600 chajjas, moulded cornice, 10-20% glass.",
            "South sun is high in summer: the chajja over every window cuts it. Side walls are party walls (plain).",
            "Other styles of this plan: Ek Plot, 4 Chehre series.",
        ],
        "dw_remarks": {"D1": "Main door 900, S4 Grihakshat", "D2": "Guest bedroom", "D3": "Toilet, PVC/WPC", "D5": "Master", "D6": "Kids room",
                       "W1": "Guest bed south, 600 chajja", "W2": "Kitchen south, over the sink", "W3": "Living north", "W4": "Stair north, high",
                       "W5": "Master south, 600 chajja", "W6": "Master south, small", "W7": "Study south (desk)", "W8": "Kids room north", "W9": "Kids room north, small", "D4": "Study, off the master", "OP2": "Kitchen from the foyer", "OP3": "Servery to the dining",
                       "OP1": "Pooja niche, no shutter", "V1": "Toilet ventilator, high"},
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
