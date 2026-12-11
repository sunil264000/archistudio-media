"""PP-30x40-N: retired couple, everything on one level, wheelchair-ready, footings for a future floor.
Household problem: "Hum dono 60+ hain. Ek bhi step nahi chahiye, car se seedha andar, aur baad mein bachche upar floor bana sakein."
Design moves (North road: +x = West, +y = South; x = 0 is the EAST side):
 - zero-step entry: plinth +150 with a 1:12 ramp straight from the N5 Soma gate to a covered entry recess
 - pooja NE (front-left) in the bright north living; UG sump front-left (NE) - tanker fills it straight from the road
 - car porch front-right (NW) with a store behind it; septic NW under the parking slab (desludging truck from the road)
 - one wide lobby (1.4 m, 1500 turning circle) links living, guest bed (E), kitchen + dining (SE), master (SW) and the bath
 - accessible bath on the west (NW-middle) with 2 sliding doors (lobby + master), roll-in shower
 - master SW (rear-right), kitchen + dining SE (rear-left), both open to the south garden; future external stair in the rear setback
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
from core import Plot, Room, Opening, Building


def make():
    P = Plot(30, 40, "N", (6, 4, 3, 3))
    XE, XB, XL, XM, XP, XC, XW = 1029, 4029, 3714, 4929, 5514, 5929, 8114     # east wall, bed2|lobby, ent left, kit|master, porch|liv, lobby|bath, west wall
    Y0, YE, YP, YS, Y3, Y4, Y5 = 1944, 3144, 4744, 5444, 4844, 7644, 10858     # front, entry door, porch rear, store rear, living rear, rear band, rear wall
    rooms = [
        Room("PORCH", "CAR PORCH", [(XP, Y0, XW, YP)], "porch"),
        Room("STORE", "PORCH STORE", [(XP, YP, XW, YS)], "store"),
        Room("ENT", "ENTRY", [(XL, Y0, XL + 1200, YE)], "open"),
        Room("POOJA", "POOJA", [(XE, Y0, 1929, 2944)], "pooja", vastu="pooja"),
        Room("LIV", "LIVING", [(XE, Y0, XP, Y3)], "hab", cut=["ENT", "POOJA"]),
        Room("BR2", "BED 2 (GUEST)", [(XE, Y3, XB, Y4)], "hab"),
        Room("LOBBY", "LOBBY", [(XB, Y3, XP, Y4), (XP, YS, XC, Y4)], "circ"),
        Room("BATH", "ACCESSIBLE BATH", [(XC, YS, XW, Y4)], "bath", vastu="toilet"),
        Room("KIT", "KITCHEN + DINING", [(XE, Y4, XM, Y5)], "kitchen", vastu="kitchen"),
        Room("MBR", "MASTER BED", [(XM, Y4, XW, Y5)], "hab", vastu="master"),
    ]
    O = Opening
    ops = [
        O("door", (XL + 100, YE), (XL + 1100, YE), "D1", 0, 2100),             # main door 1000 (N5 Soma)
        O("window", (1600, Y0), (3400, Y0), "W1", 750, 2100),                 # living north (soft light, glass box front)
        O("window", (XE, 3200), (XE, 4400), "W2", 750, 2100),                 # living east
        O("window", (XE, 5400), (XE, 6900), "W3", 750, 2100),                 # bed 2 east (morning sun)
        O("door", (XB, 6400), (XB, 7300), "D4", 0, 2100),                     # lobby -> bed 2 900
        O("door", (XC, 6250), (XC, 7250), "D2", 0, 2100),                     # lobby -> bath, sliding 1000
        O("door", (6300, Y4), (7300, Y4), "D2", 0, 2100),                     # master -> bath, sliding 1000
        O("vent", (XW, 6000), (XW, 7000), "V1", 1500, 2100),                  # bath vent west
        O("door", (XM + 50, Y4), (XM + 1000, Y4), "D3", 0, 2100),              # lobby -> master 950
        O("window", (XE, 8100), (XE, 9600), "W4", 1050, 2100),                # kitchen east
        O("window", (1500, Y5), (3500, Y5), "W5", 750, 2100),                 # dining south (garden)
        O("window", (5500, Y5), (7300, Y5), "W6", 750, 2100),                 # master south, 450 chajja
        O("window", (XW, 8200), (XW, 9600), "W7", 750, 2100),                 # master west, fins
        O("door", (6000, YP), (6900, YP), "D5", 0, 2100),                     # store from porch
        O("window", (XP, 2400), (XP, 3600), "W8", 900, 2100),                 # living to porch side
    ]
    open_edges = [((XB, Y3), (XP, Y3)), ((XB, Y4), (XM, Y4))]   # living <-> lobby, lobby <-> kitchen + dining fully open
    b = Building(P, rooms, ops, open_edges, plinth=150, ftf=3150, levels=1,
                 title="PP-30x40-N", style="glass-box",
                 household="Retired couple: everything on one level, wheelchair-ready, future floor possible (north road)")
    b.extras = {
        "main_door": (XL + 100, XL + 1100),
        "gate": (XL, XL + 1200),                  # pedestrian gate 1200, N5 Soma
        "vgate": (XP, XW),                        # vehicle gate (sliding)
        "ramp": {"box": (XL, 144, XL + 1200, Y0), "rise": 150, "slope": "1:12"},
        "car": (6100, 900, 7850, 4600),           # compact car <= 4.4 m, nose in the open front setback
        "sump": (1200, 500, 2400, 1700),          # NE (front-left), tanker access from the road
        "septic": (5800, 250, 8000, 1150),        # NW (front-right) under the parking slab, truck from the road
        "oht": (6000, 9000, 7500, 10000),         # SW on the terrace over the master bed
        "stair": {"c": (3425, 11480), "future": True, "box": (1300, 11030, 5550, 11930), "kind": "straight"},
        "solar": (1229, 7844, 4729, 10658),
        "label_pos": {"LOBBY": (4770, 6000), "LIV": (2800, 4000)},
        "future_stair_note": "Future external stair for a first floor: straight RCC/steel flight, 18 R x 175, 900 wide, in the rear setback (S side, check bye-laws); footings & columns sized for G+1",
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
        "The 1.4 m wheelchair lobby and a frame column sit in the centre zone: the 1500 turning circle and the column grid (span <= 4.5 m) come first.",
    ]
    F = []
    R = lambda *a: F.append(("A-FURN", ("rect",) + a))
    C = lambda *a: F.append(("A-FURN", ("circle",) + a))
    # master: queen bed head on the south wall, 900+ clear both sides; wardrobe on the east wall
    R((6000, 8900, 7600, 10744), "QUEEN BED 1600x2000"); R((5044, 8800, 5644, 10600), "WARDROBE")
    C((6400, 8200), 750, "1500 TURN")
    # bed 2
    R((1144, 5600, 2844, 7100), "DOUBLE 1500x1700"); R((3400, 4960, 3914, 6200), "WARDROBE")
    # living
    R((1144, 3200, 1994, 4600), "SOFA 3"); R((4400, 3500, 5399, 3800), "TV UNIT"); R((2400, 3600, 3100, 4300), "TABLE")
    R((4300, 2000, 5399, 2600), "SHOE + BENCH"); R((1144, 2000, 1800, 2829), "SHELF")
    # lobby turning circle
    C((4770, 6400), 750, "1500 TURN")
    # kitchen + dining: L-counter 850 high with knee space at the sink, dining 4 near the south garden window
    R((1144, 7759, 1744, 10000), "COUNTER + HOB"); R((1744, 7759, 3600, 8359), "COUNTER + SINK")
    R((2300, 9500, 3800, 10400), "DINING 4"); C((3000, 8900), 650, "TURN")
    # accessible bath
    R((7400, 5559, 7999, 6200), "WC + GRAB BARS"); R((6044, 5559, 6900, 6400), "ROLL-IN SHOWER"); R((7400, 6900, 7999, 7529), "BASIN")
    C((6800, 6800), 750, "1500")
    meta = {
        "program": "2BHK + pooja, ground only (G+1 ready), 1 car, wheelchair-ready",
        "headline": "Retired couple · zero steps · north road",
        "style": "glass-box",
        "cover_lines": [
            "Household: a retired couple who want everything on one level,",
            "a wheelchair-ready home, and a first floor the children can add later. Plot faces NORTH.",
            "Moves: +150 plinth with a 1:12 ramp from the N5 Soma gate, 1000 doors, a 1.4 m lobby that links every room,",
            "pooja NE in the bright north living, kitchen + dining SE and master SW on the south garden,",
            "accessible bath with 2 sliding doors, car porch NW, footings + columns sized for a future floor.",
        ],
        "sections": [((4400, -700), (4400, 12800), "A"), ((-700, 9200), (9844, 9200), "B")],
        "section_x": 4400, "section_y": 9200,
        "section_a_label": "cut at x = 4400 through the entry, living, lobby and kitchen + dining",
        "section_b_label": "cut at y = 9200 through kitchen + dining and the master bed",
        "furniture": F,
        "site_notes": [
            "Plinth +150 only (zero-step entry): grade the site away from the house, 300 wide drain all round + a trench grating at the door.",
            "UG sump front-left (NE): the tanker fills it straight from the road, no pipe through the house.",
            "Septic front-right (NW) under the parking slab (heavy-duty cover): Vastu-correct and the desludging truck reaches it from the road.",
            "Compact car parks under the porch with its nose in the open front setback (open parking in setback - confirm locally).",
        ],
        "plan_notes": [
            "Frame structure: 230x380 columns shown are INDICATIVE (span <= 4.5 m), final sizes, footings and steel by our licensed structural engineer.",
            "External walls 230, internal 115 (dims to wall centrelines; room sizes are clear sizes).",
            "Every door on the wheelchair route is 950-1000 clear; bath doors are sliding.",
            "Zero-step entry: ramp 1:12, 1200 wide, rise 150, handrail both sides at 900; level threshold with a grating.",
            "One 1.4 m wide lobby links living, guest bed, kitchen + dining, master and bath: the 1500 turning circle fits in it.",
            "Accessible bath: roll-in shower (no curb, floor slope 1:50 to a linear drain), grab bars, basin with knee space.",
            "Kitchen counter 850 high with a knee-space section at the sink; kitchen + dining open to the lobby (no door to fight).",
        ],
        "ff_notes": [
            "This house is G only today; the frame, footings and the rear-setback stair position are kept for a future first floor.",
            "Columns carry on up the same grid; no transfer beams needed for a plan that follows the GF walls.",
            "Future stair: straight external flight in the rear (south) setback, 18 risers x 175, 250 treads, 900 wide.",
            "Before adding a floor: structural check + sanction drawings by our licensed partners.",
        ],
        "terrace_notes": [
            "Overhead tank over the master bed (SW) on columns, fed from the NE sump by pump.",
            "Solar zone over the kitchen + dining (south-east), unshaded all day; keep 600 clear of the parapet.",
            "Four rainwater pipes; route RWPs to a recharge pit (bye-law dependent).",
        ],
        "elev_notes": [
            "North road = no direct sun on the front, so it takes the glass box: white plaster frame, large glass, wood soffit.",
            "Ramp handrails read as two thin lines along the front; porch on the right.",
            "Other styles of this plan: Ek Plot, 4 Chehre series.",
        ],
        "dw_remarks": {"D1": "Main door, 1000 clear, level threshold", "D2": "Sliding, 1000 clear (bath)", "D3": "Master, 950 clear",
                       "D4": "Bed 2", "D5": "Porch store", "W1": "Living north, large glass", "W2": "Living east", "W3": "Bed 2 east",
                       "W4": "Kitchen east", "W5": "Dining south (garden)", "W6": "Master south, 450 chajja", "W7": "Master west, vertical fins",
                       "W8": "Living to porch", "V1": "Bath ventilator, high"},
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
