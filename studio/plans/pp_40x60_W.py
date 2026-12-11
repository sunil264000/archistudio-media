"""PP-40x60-W: a doctor works from home. G+1, 4BHK + clinic (waiting + consult + patient toilet) with its own front door, 2 cars.
Household problem: "Main ghar se hi clinic chalata hoon. Patient kabhi bhi family wale hisse se na guzre, par mujhe
clinic tak jaane ke liye bahar se ghoom ke na aana pade. Do gaadiyan, buzurg maa-baap neeche, bachche upar."
Design moves (West road: +x = South, +y = East; x = 0 is the NORTH side, y = 0 the road):
 - clinic block at the front-left (NW): waiting room on the road with its own door + own gate, consult room behind it,
   patient toilet; patients never enter the family zone. The doctor walks in through a private door from the family foyer.
 - family entry W4 Pushpadanta through the 2-car porch (front-right); foyer -> living with a skylight over the centre
 - elders' bedroom on the GF (no stairs for them) with an attached toilet; 3 bedrooms on the FF, master in the SW (front-right)
 - one wet core on the north side: patient toilet + elders' toilet on the GF, two FF toilets stacked above them
 - kitchen SE (rear-right) with a utility + back door; pooja NE (rear-left) in the dining; FF rear = open east terrace (morning sun)
 - west front is hot: vertical fins on the FF west windows, clinic windows shaded by the porch slab line
 - honest trades: the car porch takes the SW ground corner (master is above it), the clinic door is in a weak pada
   (it is a secondary door; the family main door is W4)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
from core import Plot, Room, Opening, Building, stair

XL, XA, XD, XK, XS, XU, XR = 1639, 5639, 8401, 7239, 9063, 9663, 11163
XM = 6639        # FF lounge strip / dress line
YF, Y1, Y2, Y3, YR = 3163, 5863, 8863, 12863, 16344
YT = 7263          # FF front rooms / wet-core line
XT = 3139          # wet core width (1500)


def make():
    P = Plot(40, 60, "W", (10, 6, 5, 3))
    st = stair("dogleg", (XS, Y2 + 1000), ftf=3150, width=1000, landing=1000)
    st.update({"c": ((XS + XR) / 2, (Y2 + Y3) / 2), "box": (XS, Y2, XR, Y3), "future": False})
    O = Opening
    # ---------------- ground floor
    gf_rooms = [
        Room("WAIT", "CLINIC WAITING", [(XL, YF, XA, Y1)], "hab"),
        Room("CTLT", "CLINIC WC", [(XL, YT, XT, Y2)], "bath", vastu="toilet"),
        Room("CONS", "CONSULT ROOM", [(XL, Y1, XA, Y2)], "hab", cut=["CTLT"]),
        Room("PORCH", "CAR PORCH (2 CARS)", [(XA, YF, XR, Y1)], "porch"),
        Room("FOY", "FAMILY FOYER", [(XA, Y1, XD, Y2)], "circ"),
        Room("STUDY", "STUDY / RECORDS", [(XD, Y1, XR, Y2)], "hab"),
        Room("TLT1", "TOILET", [(XL, Y2, XT, Y2 + 2000)], "bath", vastu="toilet"),
        Room("BED2", "ELDERS' BED", [(XL, Y2, XA, Y3)], "hab", cut=["TLT1"]),
        Room("LIV", "LIVING + DINING", [(XA, Y2, XS, Y3), (XL, Y3, XK, YR)], "hab", cut=["POOJA"]),
        Room("STAIR", "STAIR", [(XS, Y2, XR, Y3)], "stair"),
        Room("POOJA", "POOJA", [(XL, YR - 1500, XL + 1500, YR)], "pooja", vastu="pooja"),
        Room("KIT", "KITCHEN", [(XK, Y3, XU, YR)], "kitchen", vastu="kitchen"),
        Room("UTIL", "UTILITY", [(XU, Y3, XR, YR)], "store"),
    ]
    gf_ops = [
        O("door", (2900, YF), (3900, YF), "D1", 0, 2100),             # clinic door (own entry from the road)
        O("window", (1900, YF), (2700, YF), "W1", 750, 2100),          # waiting west, shaded
        O("window", (4100, YF), (5300, YF), "W1", 750, 2100),
        O("door", (3600, Y1), (4500, Y1), "D2", 0, 2100),              # waiting -> consult
        O("window", (XL, 5900 + 300), (XL, 5900 + 1500), "W2", 750, 2100),   # consult north
        O("door", (2000, YT), (2750, YT), "D3", 0, 2100),              # patient toilet from consult
        O("vent", (XL, 7700), (XL, 8400), "V1", 1500, 2100),
        O("door", (XA, 7700), (XA, 8550), "D4", 0, 2100),              # doctor's private door foyer -> consult
        O("door", (6250, Y1), (7250, Y1), "D5", 0, 2100),              # family main door W4 Pushpadanta
        O("door", (XD, 6300), (XD, 7100), "D6", 0, 2100),              # study from foyer
        O("window", (XR, 6400), (XR, 8100), "W3", 750, 2100),          # study south
        O("door", (3500, Y2), (4350, Y2), "D7", 0, 2100),              # elders' bed from the passage edge of living? -> via living wall
        O("door", (XA, 10300), (XA, 11200), "D8", 0, 2100),            # elders' bed from living
        O("door", (XT, 9300), (XT, 10050), "D3", 0, 2100),             # elders' toilet
        O("vent", (XL, 9200), (XL, 9900), "V1", 1500, 2100),
        O("window", (XL, 11000), (XL, 12500), "W2", 750, 2100),        # elders' bed north
        O("window", (XR, 11950), (XR, 12750), "W4", 1500, 2700),       # stair south (landing)
        O("window", (XL, 13300), (XL, 14600), "W5", 750, 2100),        # dining north
        O("window", (3600, YR), (5800, YR), "W6", 750, 2100),          # dining east (garden)
        O("opening", (XL + 1500, YR - 1250), (XL + 1500, YR - 250), "OP1", 0, 2100),   # pooja niche
        O("door", (7700, Y3), (8550, Y3), "D9", 0, 2100),              # kitchen from living
        O("window", (7600, YR), (9300, YR), "W7", 1050, 2100),         # kitchen east, morning sun
        O("door", (XU, 13500), (XU, 14300), "D10", 0, 2100),           # kitchen -> utility
        O("door", (9900, YR), (10800, YR), "D11", 0, 2100),            # utility back door to the rear setback
        O("window", (XR, 14000), (XR, 15500), "W8", 1050, 2100),       # utility south
    ]
    gf_ops = [o for o in gf_ops if o.tag != "D7"]
    gf_open = [((XA, Y2), (XD, Y2)),            # foyer flows into living
               ((XS, Y2), (XS, Y2 + 1000))]     # first step of the stair from living
    # ---------------- first floor (FFL = plinth + 3150)
    ff_rooms = [
        Room("BED3", "BED 3 (CHILD)", [(XL, YF, XA, YT)], "hab"),
        Room("TLT3", "TOILET", [(XL, YT, XT, Y2)], "bath", vastu="toilet"),
        Room("FST", "STUDY / READING", [(XA, YF, XD, YT)], "hab"),
        Room("MBR", "MASTER BED", [(XD, YF, XR, YT)], "hab", vastu="master"),
        Room("DRS", "DRESS", [(XM, YT, XU, Y2)], "store"),
        Room("MTLT", "M. TOILET", [(XU, YT, XR, Y2)], "bath", vastu="toilet"),
        Room("LNG", "FAMILY LOUNGE", [(XT, YT, XM, Y2), (XA, Y2, XS, Y3)], "hab"),
        Room("TLT4", "TOILET", [(XL, Y2, XT, Y2 + 2000)], "bath", vastu="toilet"),
        Room("BED4", "BED 4 (CHILD)", [(XL, Y2, XA, Y3)], "hab", cut=["TLT4"]),
        Room("STAIR2", "STAIR", [(XS, Y2, XR, Y3)], "stair"),
        Room("TERR", "EAST TERRACE", [(XL, Y3, XR, YR)], "open"),
    ]
    ff_ops = [
        O("window", (2300, YF), (4900, YF), "W9", 750, 2100),          # bed 3 west (fins)
        O("window", (6100, YF), (7900, YF), "W13", 750, 2100),         # FF study west (fins)
        O("door", (5800, YT), (6550, YT), "D18", 0, 2100),             # FF study from lounge
        O("window", (XL, 4000), (XL, 5600), "W10", 750, 2100),         # bed 3 north
        O("door", (4300, YT), (5100, YT), "D12", 0, 2100),             # bed 3 from lounge strip
        O("door", (2000, YT), (2750, YT), "D3", 0, 2100),              # toilet 3 (from bed 3)
        O("vent", (XL, 7700), (XL, 8400), "V1", 1500, 2100),
        O("window", (8900, YF), (10700, YF), "W14", 750, 2100),        # master west (fins)
        O("window", (XR, 4000), (XR, 6300), "W11", 750, 2100),         # master south
        O("door", (6700, Y2), (7500, Y2), "D14", 0, 2100),             # dress from lounge
        O("door", (8550, YT), (9350, YT), "D15", 0, 2100),             # dress -> master
        O("door", (XU, 7700), (XU, 8450), "D3", 0, 2100),              # master toilet
        O("vent", (XR, 7600), (XR, 8400), "V1", 1500, 2100),
        O("door", (XT, 9300), (XT, 10050), "D3", 0, 2100),             # toilet 4
        O("vent", (XL, 9200), (XL, 9900), "V1", 1500, 2100),
        O("door", (3600, Y2), (4400, Y2), "D16", 0, 2100),             # bed 4 from lounge strip
        O("window", (XL, 11000), (XL, 12500), "W10", 750, 2100),       # bed 4 north
        O("window", (3300, Y3), (4900, Y3), "W12", 750, 2100),         # bed 4 east to terrace
        O("door", (6600, Y3), (7600, Y3), "D17", 0, 2100),             # lounge -> east terrace
        O("window", (7750, Y3), (9000, Y3), "FW1", 300, 2100),         # lounge french window to the terrace
        O("window", (XR, 11950), (XR, 12750), "W4", 1500, 2700),       # stair south
    ]
    ff_open = [((XS, Y2), (XS, Y2 + 1000)), ((XA, Y2), (XM, Y2))]
    ff = Building(P, ff_rooms, ff_ops, ff_open, plinth=450, ftf=3150, levels=1, title="PP-40x60-W FF")
    ff.extras = {"label_pos": {"LNG": (7350, 10600)}, "stair": st, "main_door": (6250, 7250)}
    b = Building(P, gf_rooms, gf_ops, gf_open, plinth=450, ftf=3150, levels=2,
                 title="PP-40x60-W", style="contemporary",
                 household="Doctor working from home: clinic with its own door, patients never cross the family zone; elders on the GF, 2 cars",
                 upper=ff)
    b.extras = {
        "main_door": (6250, 7250),
        "gate": (6150, 7350),                                         # family pedestrian gate 1200, W4
        "vgate": (7500, 11000),                                       # vehicle gate (sliding) for the 2 cars
        "car": (7650, 500, 9350, 5300),
        "car2": (9450, 500, 11050, 5300),
        "car_label": "CAR",
        "sump": (2200, 16700, 3400, 17800),                           # NE (rear-left), inlet pipe from the front
        "septic": (250, 3900, 1350, 6400),                            # NW, north side passage
        "oht": (9600, 9700, 10900, 11000),                            # on the stair head room (S)
        "stair": st,
        "mumty": (XS, Y2, XR, Y3),
        "solar": (XL + 500, YF + 500, XS - 600, YT - 300),
        "clinic_gate": (2700, 4100),
        "label_pos": {"LIV": (7350, 10900)},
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
        "Frame columns at the foyer / living corners sit inside the centre (Brahmasthan) cell: on a 32 ft wide house the 4.5 m beam span decides them. The centre itself stays open living floor (no toilet, stair or wall).",
        "The SW ground corner is the open 2-car porch (cars need the front); the master bedroom sits above it on the FF, so the SW is still the heaviest, most private room.",
    ]
    F, FF = [], []
    R = lambda L, *a: L.append(("A-FURN", ("rect",) + a))
    C = lambda L, *a: L.append(("A-FURN", ("circle",) + a))
    # clinic: waiting chairs on the north + east walls, reception desk by the consult door
    R(F, (1800, 3300, 2400, 5700), "CHAIRS 5"); R(F, (2600, 5150, 3500, 5700), "CHAIRS 2"); R(F, (4600, 3400, 5500, 4600), "RECEPTION")
    R(F, (3700, 6200, 5450, 7000), "DOCTOR DESK"); R(F, (1800, 5980, 3600, 6800), "EXAM COUCH"); R(F, (4500, 7300, 5450, 8700), "RECORDS")
    R(F, (1800, 7700, 2400, 8250), "WC"); R(F, (2500, 8350, 3000, 8750), "BASIN")
    R(F, (8600, 8050, 10900, 8650), "BOOKSHELF"); R(F, (9000, 6200, 10600, 7200), "DESK")
    R(F, (5800, 6000, 6100, 7200), "SHOE")
    # elders: twin beds, wardrobe, grab-rail toilet
    R(F, (3300, 10200, 5400, 12100), "DOUBLE 1800x2000"); R(F, (1800, 12000, 3200, 12700), "WARDROBE")
    R(F, (1800, 9600, 2400, 10150), "WC"); R(F, (2500, 10300, 3000, 10700), "BASIN")
    # living + dining
    R(F, (5800, 10200, 6450, 12600), "SOFA 3"); R(F, (6700, 11900, 8600, 12600), "SOFA 2"); R(F, (8750, 9200, 8950, 11600), "TV")
    R(F, (3300, 13600, 5600, 15000), "DINING 6"); C(F, (6300, 14800), 450, "PLANT")
    R(F, (7400, 15500, 9500, 16200), "SINK + COUNTER"); R(F, (8900, 13000, 9500, 15400), "HOB COUNTER"); R(F, (7400, 13000, 8100, 13700), "FRIDGE")
    R(F, (9800, 13000, 11000, 13700), "WASHER")
    # FF
    R(FF, (2000, 4000, 3800, 6000), "SINGLE + STUDY"); R(FF, (1800, 6500, 4200, 7100), "WARDROBE"); R(FF, (3900, 3300, 5400, 3900), "DESK")
    R(FF, (9000, 3700, 10900, 5700), "KING 1800x2000"); R(FF, (5800, 3600, 6700, 5300), "READING"); R(FF, (6900, 3300, 8200, 3900), "DESK"); R(FF, (5800, 6550, 8200, 7100), "BOOKSHELF")
    R(FF, (6800, 7400, 9400, 7900), "WARDROBE"); R(FF, (9850, 7400, 10500, 7850), "BASIN"); R(FF, (10400, 8200, 11000, 8750), "WC")
    R(FF, (6300, 9600, 7000, 12200), "SOFA 3"); C(FF, (7800, 10900), 600, "PLAY / TV")
    R(FF, (3300, 10200, 5400, 12100), "DOUBLE 1500x1900"); R(FF, (1800, 12000, 3200, 12700), "WARDROBE")
    R(FF, (1800, 7700, 2400, 8250), "WC"); R(FF, (1800, 9600, 2400, 10150), "WC")
    R(FF, (2500, 14000, 5000, 15500), "TERRACE GARDEN"); R(FF, (6500, 14200, 8500, 15600), "SIT-OUT"); R(FF, (9200, 13500, 10900, 16000), "DRYING")
    meta = {
        "program": "4BHK G+1 + home clinic (own door) + study, 2 cars",
        "headline": "Doctor's home + clinic · patients never cross the family zone · G+1",
        "style": "contemporary",
        "cover_lines": [
            "Household: a doctor who runs a clinic from home, spouse, two children, elderly parents.",
            "Patients must never walk through the family zone, but the doctor should reach",
            "the clinic without going outside. Two cars. Parents cannot climb stairs.",
            "Moves: clinic block front-left with its own door + gate, doctor's private door from the foyer,",
            "elders' room on the GF, 3 bedrooms upstairs (master SW over the porch), one north wet core.",
        ],
        "sections": [((10600, -700), (10600, 19000), "A"), ((-700, 10400), (12900, 10400), "B")],
        "section_x": 10600, "section_y": 10400,
        "section_a_label": "cut at x = 10600 through porch / study, the stair flight and the utility",
        "section_b_label": "cut at y = 10400 through elders' bed, living and the stair",
        "furniture": F, "furniture_ff": FF,
        "site_notes": [
            "Setbacks 10 ft front, 6 ft rear, 5 ft north side, 3 ft south side (generic; check local bye-laws).",
            "Two gates: clinic gate (left) straight to the waiting-room door; family gate W4 + sliding car gate (right).",
            "Septic tank in the north side passage (NW), desludged from the road; UG sump at the rear-left (NE), inlet pipe run from the front.",
        ],
        "plan_notes": [
            "Frame structure (G+1): 230x380 columns shown are INDICATIVE (span <= 4.5 m); final sizes, footings and steel by our licensed structural engineer.",
            "External walls 230, internal 115 (dims to wall centrelines; room sizes are clear sizes).",
            "Clinic zone (waiting, consult, patient toilet) has its own road door; the only link to the house is the doctor's private door D4 from the family foyer (keep it lockable).",
            "Elders' bedroom on the GF with an attached toilet: no steps inside, 900+ clear doors, grab rails in the toilet.",
            "Stair: dog-leg, 18 risers x 175, tread 250, 1000 clear, starting from the living; south window lights the landing.",
            "Wet core on the north side: patient + elders' toilets on the GF, two toilets stacked above them on the FF.",
        ],
        "ff_notes": [
            "Master bedroom in the SW (front-right) over the car porch: dress + toilet behind it; west windows set behind vertical fins.",
            "A quiet study / reading room upstairs for the doctor (reports, reading), off the family lounge.",
            "Two children's bedrooms on the north side; the family lounge links them and opens to the east terrace (morning sun).",
            "East terrace over the dining/kitchen: garden, sit-out and drying; waterproofing + 1:100 slope to rainwater outlets.",
        ],
        "terrace_notes": [
            "Stair head room (mumty) over the stair (S); overhead tank on its roof for tap pressure.",
            "Solar zone over the front bedrooms (west half); keep 600 clear of the parapet for cleaning.",
            "Rainwater pipes at the corners; route to a recharge pit where bye-laws ask for it.",
        ],
        "elev_notes": [
            "West road = harsh afternoon sun on the front, so it takes the contemporary kit: exposed brick, vertical fins, jaali screens.",
            "Clinic front at the left has its own door and a small signage band; the family side reads as a separate, quieter entrance.",
            "Glass on the front kept to about 20%: west windows are set back behind the fins.",
            "Same plan in other styles: modern glass / classical / glass box (Ek Plot, 4 Chehre series).",
        ],
        "dw_remarks": {"D1": "Clinic door (own road entry)", "D2": "Waiting -> consult", "D3": "Toilet, PVC/WPC", "D4": "Doctor's private door, lockable",
                       "D5": "Family main door, W4 Pushpadanta", "D6": "Study", "D8": "Elders' bed, 900+ clear", "D9": "Kitchen", "D10": "Utility",
                       "D11": "Back door to rear setback", "D12": "Bed 3", "D18": "FF study", "W13": "FF study west, behind fins", "W14": "Master west, behind fins", "D14": "Dress", "D15": "Master",
                       "D16": "Bed 4", "D17": "Lounge -> east terrace", "FW1": "Lounge french window",
                       "W1": "Waiting west, shaded", "W2": "North, steady light", "W3": "Study south", "W4": "Stair, lights the landing",
                       "W5": "Dining north", "W6": "Dining east, garden", "W7": "Kitchen east, morning sun", "W8": "Utility south",
                       "W9": "Bed 3 west, behind fins", "W10": "Bedroom north", "W11": "Master south", "W12": "Bed 4 east, terrace",
                       "OP1": "Pooja niche, no shutter", "V1": "Toilet ventilator, high"},
        "general_notes": [
            "CONCEPT DESIGN - NOT A CLIENT PROJECT. Not for construction or sanction.",
            "Setbacks, coverage and FAR are generic assumptions; check local bye-laws (and clinic / commercial-use rules) before use.",
            "Structure (footings, columns, beams, slabs, steel) must be designed and stamped by a licensed structural engineer; columns shown are indicative.",
            "Sanction drawings through a CoA-registered architect / licensed engineer partner as per the local authority.",
            "Room sizes checked against NBC 2016 minimums; every habitable room has openings >= 1/10 of floor area on an outside wall.",
        ],
    }
    return meta
