"""PP-30x40-E: retired couple, everything on one level, wheelchair-ready, footings for a future floor.
Household problem: "Hum dono 60+ hain. Ek bhi step nahi chahiye, car se seedha andar, aur baad mein bachche upar floor bana sakein."
Design moves (East road: +x = North, +y = West):
 - zero-step entry: plinth +150 with a 1:12 ramp straight from the E3 gate to a covered entry recess
 - car porch on the SE (front-left), store opens off it; future external stair in the rear setback (W)
 - pooja niche NE beside the door, living + dining + lobby open (Brahmasthan kept free)
 - one large accessible bath (1.5 m turning circle, 2 doors: master + lobby), master SW, guest/kids room NW
 - honest trade: kitchen sits in the north-middle because SE is the porch (wheelchair transfer under a roof)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
from core import Plot, Room, Opening, Building


def make():
    P = Plot(30, 40, "E", (6, 4, 3, 3))
    X0, X1, X2, X3, X4, X5 = 1029, 3629, 4729, 5629, 7229, 8114
    Y0, Y1, Y2, Y3, Y4, Y5 = 1944, 3444, 4744, 5044, 7444, 10858
    rooms = [
        Room("PORCH", "CAR PORCH", [(X0, Y0, X1, Y2)], "porch"),
        Room("STORE", "PORCH STORE", [(X0, Y2, X1, 5444)], "store"),
        Room("ENT", "ENTRY", [(5729, Y0, X4, Y1)], "open"),
        Room("POOJA", "POOJA", [(X4, Y0, X5, 2944)], "pooja", vastu="pooja"),
        Room("LIV", "LIVING + DINING", [(X1, Y0, X5, Y3)], "hab", cut=["ENT", "POOJA"]),
        Room("BATH", "ACCESSIBLE BATH", [(X0, 5444, X1, Y4)], "bath", vastu="toilet"),
        Room("LOBBY", "LOBBY", [(X1, Y3, X3, Y4)], "circ"),
        Room("KIT", "KITCHEN", [(X3, Y3, X5, Y4)], "kitchen", vastu="kitchen"),
        Room("MBR", "MASTER BED", [(X0, Y4, X2, Y5)], "hab", vastu="master"),
        Room("BR2", "BED 2 (GUEST)", [(X2, Y4, X5, Y5)], "hab"),
    ]
    O = Opening
    ops = [
        O("door", (5979, Y1), (6979, Y1), "D1", 0, 2100),                       # main door 1000 (E3)
        O("window", (X1 + 200, Y0), (X1 + 1800, Y0), "W1", 750, 2100),           # living front
        O("window", (X5, 3244), (X5, 4644), "W2", 750, 2100),                    # living north wall
        O("window", (X1, 2400), (X1, 3600), "W3", 900, 2100),                    # living to porch side
        O("window", (X5, 5544), (X5, 6744), "W4", 1050, 2100),                   # kitchen north
        O("opening", (X3, 5444), (X3, 6444), "OP1", 0, 2100),                    # lobby -> kitchen (no shutter)
        O("door", (X1, 6244), (X1, 7244), "D2", 0, 2100),                        # lobby -> bath (sliding)
        O("door", (X0 + 400, Y4), (X0 + 1400, Y4), "D2", 0, 2100),               # master -> bath (sliding)
        O("vent", (X0, 5844), (X0, 6444), "V1", 1500, 2100),                     # bath vent
        O("vent", (X0 + 1700, 5444), (X0 + 2300, 5444), "V1", 1500, 2100),      # bath vent to porch side (high)
        O("door", (X1 + 50, Y4), (X1 + 1050, Y4), "D3", 0, 2100),                # lobby -> master 1000
        O("door", (X2 + 50, Y4), (X2 + 950, Y4), "D4", 0, 2100),                 # lobby -> bed2 900
        O("window", (X0, 8344), (X0, 9844), "W5", 750, 2100),                    # master south
        O("window", (1829, Y5), (3229, Y5), "W6", 750, 2100),                    # master west
        O("window", (5529, Y5), (7029, Y5), "W8", 750, 2100),                    # bed2 west
        O("window", (X5, 8444), (X5, 9644), "W7", 750, 2100),                    # bed2 north
        O("door", (1729, Y2), (2629, Y2), "D5", 0, 2100),                        # store from porch
        O("window", (X1, 4744 - 50), (X1, 4744 - 50), "-", 0, 0),               # placeholder (ignored, zero length)
    ]
    ops = [o for o in ops if o.a != o.b]
    open_edges = [((X1, Y3), (X3, Y3))]          # living <-> lobby fully open
    b = Building(P, rooms, ops, open_edges, plinth=150, ftf=3150, levels=1,
                 title="PP-30x40-E", style="modern-glass",
                 household="Retired couple: everything on one level, wheelchair-ready, future floor possible")
    b.extras = {
        "main_door": (5979, 6979),
        "gate": (5729, 6929),                     # pedestrian gate 1200
        "vgate": (1029, 3629),                    # vehicle gate (sliding)
        "ramp": {"box": (5729, 144, 6929, 1944), "rise": 150, "slope": "1:12"},
        "car": (1300, 900, 3050, 4600),           # compact car <= 4.4 m, nose in the open front setback
        "sump": (7400, 500, 8600, 1700),          # NE, tanker access from road
        "septic": (6400, 11100, 8900, 11900),     # NW, rear setback
        "oht": (1429, 9658, 2929, 10658),         # SW on the terrace over the master bed
        "stair": {"c": (3425, 11480), "future": True, "box": (1300, 11030, 5550, 11930), "kind": "straight"},
        "solar": (3829, 7644, 7914, 10658),
        "future_stair_note": "Future external stair for a first floor: straight RCC/steel flight, 18 R x 175, 900 wide, in the rear setback (W side, check bye-laws); footings & columns sized for G+1",
    }
    return b


if __name__ == "__main__":
    b = make()
    for r in b.rooms:
        print(f"{r.key:6} {r.name:18} carpet {b.carpet(r):5.1f} m2  clear {b.clear_dims(r)[0]:.2f} x {b.clear_dims(r)[1]:.2f}  zone {b.plot.zone(r.poly.centroid.x, r.poly.centroid.y)}")
    print(b.area_statement())
    for c in b.checks(): print("CHK", "OK " if c[1] else "XX ", c[0], "-", c[2])
    rows, met, n = b.vastu()
    for r in rows: print("VAS", "OK " if r[1] else "XX ", r[0], "-", r[2])
    print("VASTU", met, "/", n)
    print("walls", len(b.wall_segments()), "columns", len(b.columns()))


def meta(b):
    b.extras["vastu_why"] = [
        "Kitchen sits in the north-middle (not SE): the SE corner is the covered car porch, so a wheelchair transfer from the car happens under a roof, 2 m from the store.",
        "The accessible bath edge and one frame column touch the centre zone: the 1.5 m turning circle and the column grid (span <= 4.5 m) come first.",
    ]
    F = []
    R = lambda *a: F.append(("A-FURN", ("rect",) + a))
    C = lambda *a: F.append(("A-FURN", ("circle",) + a))
    # master: queen bed head on the west wall, 900+ clear on both sides; wardrobe on the south wall
    R((2229, 8744, 3829, 10744), "QUEEN BED 1600x2000"); R((1144, 7559, 1744, 9359), "WARDROBE")
    R((1844, 10144, 2229, 10744)); R((3829, 10144, 4214, 10744))
    C((3329, 8244), 750, "1500 TURN")
    # bed 2
    R((5129, 9044, 6629, 10744), "DOUBLE 1500x1700"); R((7414, 7559, 7999, 9359), "WARDROBE"); R((6829, 10244, 7999, 10744), "STUDY")
    # living + dining
    R((3744, 3744, 4594, 4944), "SOFA 3"); R((5944, 4644, 7129, 4944), "TV UNIT"); R((4694, 3944, 5394, 4544), "TABLE")
    R((3944, 5644, 5244, 6544), "DINING 4"); C((4594, 6994), 750, "1500 TURN")
    # kitchen: L-counter 600 deep, hob + sink, 850 high (seated-friendly section)
    R((7514, 5159, 7999, 7329), "COUNTER"); R((5744, 6729, 7514, 7329), "COUNTER + SINK")
    C((6529, 5944), 650, "TURN")
    # accessible bath: WC with grab bars, roll-in shower, basin with knee space
    R((1144, 6744, 1844, 7329), "WC + GRAB BARS"); R((2629, 5559, 3514, 6544), "ROLL-IN SHOWER"); R((1144, 5559, 1744, 6044), "BASIN")
    C((2329, 6444), 750, "1500")
    R((7379, 2059, 7999, 2829), "SHELF")
    meta = {
        "program": "2BHK + pooja, ground only (G+1 ready), 1 car, wheelchair-ready",
        "headline": "Retired couple · zero steps · G+1 ready",
        "style": "modern-glass",
        "cover_lines": [
            "Household: a retired couple who want everything on one level,",
            "a wheelchair-ready home, and a first floor the children can add later.",
            "Moves: +150 plinth with a 1:12 ramp from the E3 gate, 1000 doors,",
            "one large accessible bath with 2 doors, pooja beside the entry,",
            "footings + columns sized for a future floor, stair kept outside.",
        ],
        "sections": [((6479, -700), (6479, 12800), "A"), ((-700, 9200), (9844, 9200), "B")],
        "section_x": 6479, "section_y": 9200,
        "furniture": F,
        "site_notes": [
            "Plinth +150 only (zero-step entry): raise the site/garden level and provide a 300 wide drain all round + a trench grating at the door.",
            "Compact car parks under the porch with its nose in the open front setback (open parking in setback - confirm locally).",
        ],
        "plan_notes": [
            "Frame structure: 230x380 columns shown are INDICATIVE (span <= 4.5 m), final sizes, footings and steel by our licensed structural engineer.",
            "External walls 230, internal 115 (dims to wall centrelines; room sizes are clear sizes).",
            "Every door on the wheelchair route is 1000 clear (main, master, lobby-bath); bath doors are sliding.",
            "Zero-step entry: ramp 1:12, 1200 wide, rise 150, handrail both sides at 900; level threshold with a grating.",
            "Accessible bath: roll-in shower (no curb, floor slope 1:50 to a linear drain), grab bars beside WC and in shower, basin with knee space.",
            "Living, dining and lobby are one open space; the 1500 turning circle fits in the lobby, master and bath.",
            "Kitchen counter 850 high with a knee-space section near the sink.",
        ],
        "ff_notes": [
            "This house is G only today; the frame, footings and the rear-setback stair position are kept for a future first floor.",
            "Columns carry on up the same grid (dash-dot lines); no transfer beams needed for a plan that follows the GF walls.",
            "Future stair: straight external flight in the rear setback, 18 risers x 175, 250 treads, 900 wide, landing at the terrace.",
            "Before adding a floor: structural check + sanction drawings by our licensed partners.",
        ],
        "terrace_notes": [
            "Overhead tank over the master bed (SW) on columns, fed from the NE sump by pump.",
            "Solar zone on the west half; keep 600 clear of the parapet for cleaning.",
            "Four rainwater pipes; route RWPs to a recharge pit (bye-law dependent).",
        ],
        "elev_notes": [
            "East road = soft morning sun, so the front takes modern glass: plaster box, aluminium windows, a wood/HPL strip and horizontal fins over windows.",
            "Fascia 150 projecting, parapet 1000.",
            "Ramp handrails read as two thin lines along the front.",
            "Elevation style options for the same plan: glass box / contemporary / classical (see the Ek Plot, 4 Chehre series).",
        ],
        "dw_remarks": {"D1": "Main door, 1000 clear, level threshold", "D2": "Sliding, 1000 clear (bath)", "D3": "Master, 1000 clear",
                       "D4": "Bed 2", "D5": "Porch store", "W1": "Living, aluminium sliding", "W2": "Living north", "W3": "Living to porch",
                       "W4": "Kitchen", "W5": "Master south", "W6": "Bedroom west, shaded by 450 chajja", "W7": "Bed 2 north", "W8": "Bed 2 west, shaded by 450 chajja",
                       "OP1": "Open arch, kitchen", "V1": "Bath ventilator, high"},
        "general_notes": [
            "CONCEPT DESIGN - NOT A CLIENT PROJECT. Not for construction or sanction.",
            "Setbacks, coverage and FAR are generic assumptions; check local bye-laws before use.",
            "Structure (footings, columns, beams, slabs, steel) must be designed and stamped by a licensed structural engineer; columns shown are indicative.",
            "Sanction drawings through a CoA-registered architect / licensed engineer partner as per the local authority.",
            "Room sizes checked against NBC 2016 minimums; every habitable room has openings >= 1/10 of floor area and an outside wall.",
            "Plinth +150 relies on site grading away from the house; confirm flood level locally.",
        ],
    }
    return meta
