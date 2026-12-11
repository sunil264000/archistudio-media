"""Build tools/v3/eps/<id>.json from a compact per-line plan + measured line starts.
Each plan row = (plate_img, move, headline, extra_dict). Credits per image prefix."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{ROOT}/pipeline/story")
import scripts as SC

CREDIT = {"ig_": "", "r3_": "3D illustration: ArchiStudio"}
TIMES = json.load(open(f"{ROOT}/state/voice_times.json"))

def credit_for(img):
    if img.startswith("r3_"): return "3D illustration (simplified): The Arch Studio"
    if img.startswith("ig_"): return ""
    return ""

def build(key, plan, end, map_beat=None, cover_t=1.8, bpm=100):
    T = TIMES[key]; dur, starts = T[0], T[1:]
    S = SC.S[key]; lines = S["lines"]
    assert len(plan) == len(lines) == len(starts), (key, len(plan), len(lines), len(starts))
    ends = starts[1:] + [dur]
    L, B, P = [], [], []
    for i, ((roman, _, _), (img, move, head, ex)) in enumerate(zip(lines, plan)):
        t0, t1 = starts[i], ends[i]
        L.append({"t0": t0, "t1": t1 - 0.04, "roman": roman})
        if head:
            b = {"t0": t0 + 0.02, "t1": t1 - 0.05, "head": head}; b.update(ex or {}); B.append(b)
        pe = ends[i] if i < len(lines) - 1 else dur + 3.4
        P.append({"t0": t0 if i else 0.0, "t1": pe, "img": img, "move": move, "credit": credit_for(img)})
    ep = {"series": S["series"].title(), "ep": S["ep"], "voice_dur": dur, "bpm": bpm, "cover_t": cover_t,
          "lines": L, "beats": B, "plates": P, "end": end}
    if map_beat:
        i = map_beat.pop("line"); map_beat["t0"] = starts[i]; map_beat["t1"] = ends[i]; ep["map"] = map_beat
    os.makedirs(f"{ROOT}/tools/v3/eps", exist_ok=True)
    json.dump(ep, open(f"{ROOT}/tools/v3/eps/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("SPEC", key, dur, len(P), "plates")

C = lambda **k: k
PLANS = {
 "cd11": dict(plan=[
   ("r3_openhand_hero", "in_fast", "GHOOMTA|HAATH?", C(size=150, y=300)),
   ("r3_openhand_aerial", "in", "SECTOR 1", C(sub="Capitol Complex")),
   ("ig_openhand_scale", "in_slow", "# M", C(count=[0, 26], size=200)),
   ("r3_openhand_detail", "in", "50 TON", C(sub="haath 14 m ka", size=200)),
   ("r3_openhand_low", "right", "HAWA SE|GHOOMTA", C(size=150)),
   ("r3_openhand_hero", "out", "DENE KE LIYE|LENE KE LIYE", C(size=110)),
   ("r3_openhand_aerial", "in", "OFFICIAL|EMBLEM", C(size=150)),
   ("r3_openhand_low", "up", "DEKHA HAI?", C(size=170))],
   end=dict(next_head="EP 12", next_sub="Vidhan Sabha pe cooling tower?", ask="Open Hand dekha hai?"),
   map_beat=dict(line=1, center=[30.7600, 76.8050], z0=1.2, z1=1.9, zones=[],
                 pins=[{"at": [30.758974, 76.807348], "label": "OPEN HAND"}, {"at": [30.76111, 76.80306], "label": "VIDHAN SABHA"}])),
 "cd12": dict(plan=[
   ("r3_palace_hero", "in_fast", "COOLING|TOWER?", C(size=160, y=300)),
   ("r3_palace_aerial", "right", "1962", C(sub="Palace of Assembly", size=220)),
   ("ig_assembly_section", "in", "HYPERBOLIC|TOWER", C(size=130)),
   ("r3_palace_detail", "in", "POWER PLANT|INSPIRED", C(size=120)),
   ("ig_assembly_section", "up", "SKYLIGHT", C(size=170)),
   ("r3_palace_low", "left", "PORTICO", C(sub="upar mudi chhat", size=170)),
   ("r3_palace_hero", "out", "25 FEET|DARWAZA", C(sub="Paris se aaya", size=140)),
   ("r3_palace_detail", "in", "NADI · PED|BAIL · KACHHUA", C(size=105)),
   ("r3_palace_aerial", "out", "UNESCO|2016", C(size=160)),
   ("r3_palace_low", "in", "TUMHARA|SYMBOL?", C(size=150))],
   end=dict(next_head="EP 13", next_sub="High Court: do chhaton ka raaz", ask="Tum kaunsa symbol banate?")),
 "cd13": dict(plan=[
   ("r3_highcourt_hero", "in_fast", "DO|CHHATEIN?", C(size=170, y=300)),
   ("r3_highcourt_aerial", "right", "1955", C(sub="Capitol ki pehli building", size=220)),
   ("ig_highcourt_section", "in", "CHHATRI|ROOF", C(size=150)),
   ("ig_highcourt_section", "up", "HAWA KA|RAASTA", C(size=150)),
   ("r3_highcourt_low", "left", "ARCHES", C(size=180)),
   ("r3_highcourt_detail", "in", "LAAL · PEELA|HARA", C(size=140)),
   ("r3_highcourt_hero", "out", "JUDGES KI|ENTRANCE", C(size=140)),
   ("r3_highcourt_aerial", "in", "CLIMATE|DESIGN", C(size=150)),
   ("r3_secretariat_hero", "right", "NEXT:|254 M", C(size=160))],
   end=dict(next_head="EP 14", next_sub="254 meter ki building", ask="High Court ke pillars dekhe hain?")),
 "cd14": dict(plan=[
   ("r3_secretariat_hero", "in_fast", "# METER", C(count=[0, 254], size=190, y=300)),
   ("r3_secretariat_aerial", "right", "1953", C(sub="Secretariat", size=220)),
   ("ig_secretariat_blocks", "in", "42 M|8 MANZIL", C(size=150)),
   ("ig_secretariat_blocks", "up", "6 BLOCKS", C(sub="expansion joints", size=180)),
   ("r3_secretariat_detail", "in", "BRISE-|SOLEIL", C(size=160)),
   ("r3_secretariat_low", "left", "RAMP", C(size=200)),
   ("r3_secretariat_hero", "out", "PUNJAB +|HARYANA", C(size=150)),
   ("r3_secretariat_aerial", "in", "KAHAN|DEKHI?", C(size=160))],
   end=dict(next_head="EP 15", next_sub="Tower of Shadows", ask="Itni lambi building dekhi hai?")),
 "cd15": dict(plan=[
   ("r3_shadows_hero", "in_fast", "DHOOP|BAN!", C(size=180, y=300)),
   ("r3_shadows_detail", "right", "TOWER OF|SHADOWS", C(size=140)),
   ("ig_shadows_plan", "in", "NORTH|KHULA", C(size=160)),
   ("r3_shadows_aerial", "out", "POORE CAPITOL|MEIN", C(size=120)),
   ("r3_shadows_low", "in", "SAVE|KARO", C(size=180))],
   end=dict(next_head="EP 16", next_sub="Nakli pahadi aur adhoora memorial", ask="Sun-breaker ghar pe hai?")),
 "cd16": dict(plan=[
   ("r3_monuments_hero", "in_fast", "NAKLI|PAHADI?", C(size=170, y=300)),
   ("r3_monuments_aerial", "right", "GEOMETRIC|HILL", C(size=150)),
   ("r3_monuments_low", "in", "DIN + RAAT", C(sub="concrete relief", size=150)),
   ("ig_daynight", "in_slow", "24 GHANTE|KA RHYTHM", C(size=130)),
   ("r3_monuments_detail", "left", "MARTYRS'|MEMORIAL", C(size=140)),
   ("r3_monuments_aerial", "up", "SQUARE +|RAMP", C(size=150)),
   ("r3_monuments_hero", "out", "1956", C(sub="kabhi poore nahi hue", size=220)),
   ("r3_monuments_low", "in", "TOUR|KIYA HAI?", C(size=160))],
   end=dict(next_head="EP 17", next_sub="Kabaad se crore tak: kursi", ask="Capitol ka tour kiya hai?")),
 "cd17": dict(plan=[
   ("ig_chair_auction", "in_fast", "KURSI =|CRORE?", C(size=170, y=300)),
   ("r3_secretariat_low", "right", "PIERRE|JEANNERET", C(sub="1950s", size=140)),
   ("ig_chair_auction", "in", "TEAK +|CANE", C(size=160)),
   ("ig_chair_timeline", "up", "KABAAD!", C(sub="80s aur 90s", size=190)),
   ("ig_chair_timeline", "in", "AUCTION|HOUSES", C(size=150)),
   ("ig_chair_auction", "out", "₹1.14 CR", C(sub="ek jodi · Chicago", size=170)),
   ("ig_chair_timeline", "in", "2011 BAN", C(sub="par auction jaari", size=180)),
   ("r3_secretariat_hero", "out", "KABAAD →|HERITAGE", C(size=130)),
   ("ig_chair_auction", "in", "KAHIN|DEKHI?", C(size=160))],
   end=dict(next_head="EP 18", next_sub="Statue lagana mana hai", ask="Aisi kursi kahin dekhi hai?")),
 "cd18": dict(plan=[
   ("r3_rosegarden_aerial", "in_fast", "STATUE|KAHAN HAI?", C(size=160, y=300)),
   ("ig_edict", "in", "EDICT OF|CHANDIGARH", C(size=140)),
   ("ig_edict", "up", "STATUE|KA ZAMANA GAYA", C(size=120)),
   ("r3_rosegarden_hero", "out", "SIRF|PLAQUES", C(size=170)),
   ("r3_openhand_aerial", "in", "SHEHER =|MONUMENT", C(size=150))],
   end=dict(next_head="EP 19", next_sub="Sheher ki invisible deewar", ask="Kaunsa rule pasand aaya?")),
 "cd19": dict(plan=[
   ("ig_periphery", "in_fast", "INVISIBLE|DEEWAR", C(size=160, y=300)),
   ("ig_periphery", "in_slow", "1952", C(sub="Periphery Control Act", size=220)),
   ("r3_sector_aerial", "right", "NO|CONSTRUCTION", C(sub="bina ijazat", size=150)),
   ("r3_sector_hero", "in", "KHETI +|HARIYALI", C(size=150)),
   ("ig_periphery", "out", "TRICITY", C(sub="Mohali · Panchkula", size=190)),
   ("r3_sector_aerial", "in", "SAHI YA|GALAT?", C(size=160))],
   end=dict(next_head="EP 20", next_sub="Asia ka sabse bada rose garden", ask="Ye rule sahi tha ya galat?")),
 "cd20": dict(plan=[
   ("r3_rosegarden_hero", "in_fast", "ASIA KA|NO. 1?", C(size=170, y=300)),
   ("r3_rosegarden_aerial", "right", "SECTOR 16", C(sub="Zakir Hussain Rose Garden", size=180)),
   ("ig_rose", "in", "1967", C(sub="Dr M.S. Randhawa", size=220)),
   ("r3_rosegarden_low", "in", "# ACRE", C(count=[0, 30], size=200)),
   ("r3_rosegarden_detail", "in", "50,000+", C(sub="gulab ke paudhe", size=190)),
   ("r3_rosegarden_aerial", "out", "ROSE|FESTIVAL", C(sub="har saal", size=150)),
   ("r3_rosegarden_low", "in", "GAYE HO|KABHI?", C(size=160))],
   end=dict(next_head="EP 21", next_sub="Modulor: insaan ka naap", ask="Rose Festival gaye ho?"),
   map_beat=dict(line=1, center=[30.7461, 76.7819], z0=1.3, z1=2.0, zones=[], pins=[{"at": [30.7461, 76.7819], "label": "ROSE GARDEN"}])),
 "db01": dict(plan=[
   ("r3_house_hero", "in_fast", "PHOTO NAHI,|CUT HAI", C(size=150, y=300)),
   ("r3_house_low", "right", "1.2 M", C(sub="pe aadha kaato", size=220)),
   ("r3_house_aerial", "in", "UPAR SE|DEKHO", C(size=160)),
   ("ig_db_plan", "in_slow", "MOTI LINE =|KATI DIWAR", C(size=120)),
   ("r3_house_detail", "in", "ASLI JAGAH", C(sub="darwaze · furniture", size=160)),
   ("ig_db_plan", "up", "KAHAN · KITNA|KAISE", C(size=130)),
   ("r3_house_hero", "out", "KAL:|SECTION", C(size=160))],
   end=dict(next_head="DB 02", next_sub="Section: khada kaato", ask="Apna ghar ka plan banaya hai?")),
 "db02": dict(plan=[
   ("r3_house_low", "in_fast", "ANDAR SE|DEKHO", C(size=160, y=300)),
   ("r3_house_hero", "right", "KHADA|KAATO", C(size=170)),
   ("ig_db_cutline", "in", "A - A", C(sub="cut ka raasta", size=220)),
   ("ig_db_cutline", "up", "TEER =|DIRECTION", C(size=150)),
   ("ig_db_section", "in", "MOTI LINE|+ HATCH", C(size=140)),
   ("ig_db_section", "in_slow", "PATLI =|PEECHE", C(size=150)),
   ("ig_db_section", "up", "HEIGHT ·|LEVELS", C(size=150)),
   ("r3_house_aerial", "out", "CHAUDA vs|OONCHA", C(size=140)),
   ("ig_db_elevation", "in", "KAL:|ELEVATION", C(size=150))],
   end=dict(next_head="DB 03", next_sub="Elevation: building ka chehra", ask="Section banana mushkil laga?")),
 "db03": dict(plan=[
   ("ig_db_elevation", "in_fast", "BUILDING KA|CHEHRA", C(size=150, y=300)),
   ("r3_house_low", "right", "NO|PERSPECTIVE", C(size=160)),
   ("ig_db_elevation", "in", "SCALE KE|SAATH", C(size=150)),
   ("ig_db_elevation", "up", "4 CHEHRE", C(sub="front · rear · left · right", size=190)),
   ("ig_db_lines", "in", "KAL: LINE|WEIGHTS", C(size=140))],
   end=dict(next_head="DB 04", next_sub="Line weights ka raaz", ask="Kaunsa elevation pehle banate ho?")),
 "db04": dict(plan=[
   ("ig_db_section", "in_fast", "LINES ALAG|MOTI KYUN?", C(size=140, y=300)),
   ("ig_db_lines", "in", "MOTAI =|MATLAB", C(size=160)),
   ("ig_db_lines", "up", "SABSE MOTI", C(sub="jo cut hua", size=170)),
   ("ig_db_section", "in", "MEDIUM", C(sub="cut ke peeche", size=190)),
   ("ig_db_plan", "in_slow", "PATLI", C(sub="dimension · hatch", size=200)),
   ("ig_db_lines", "in", "DASHED", C(sub="chhupa / upar", size=200)),
   ("ig_db_plan", "out", "SAB EK JAISI?|FLAT!", C(size=130)),
   ("ig_db_lines", "in", "TRY KARO", C(size=190))],
   end=dict(next_head="DB 05", next_sub="1:100 ka matlab", ask="Tum kitne pen use karte ho?")),
 "db05": dict(plan=[
   ("ig_db_scale", "in_fast", "1 : 100", C(sub="1 cm = 1 m", size=220, y=300)),
   ("ig_db_scale", "in", "10 M = 10 CM", C(size=150)),
   ("ig_db_scale", "up", "PLAN 1:100|DETAIL 1:10", C(size=130)),
   ("ig_db_plan", "out", "SAVE KARO", C(size=190))],
   end=dict(next_head="DB 06", next_sub="Jald aa raha hai", ask="Tumhari sheet kis scale pe hai?")),
 "ae10": dict(plan=[
   ("r3_stepwell_hero", "in_fast", "ULTA|MANDIR?", C(size=170, y=300)),
   ("r3_stepwell_aerial", "right", "RANI KI VAV", C(sub="Patan, Gujarat", size=150)),
   ("ig_vav_numbers", "in", "11VI SADI", C(sub="Rani Udayamati", size=170)),
   ("r3_stepwell_low", "in", "ULTA|MANDIR", C(size=170)),
   ("ig_vav_section", "in_slow", "# LEVELS", C(count=[0, 7], size=200)),
   ("ig_vav_numbers", "up", "500+", C(sub="badi murtiyan", size=220)),
   ("r3_stepwell_detail", "in", "NEECHE|THANDAK", C(size=170)),
   ("r3_stepwell_aerial", "out", "BAADH NE|BACHAYA", C(size=150)),
   ("ig_vav_numbers", "in", "UNESCO|2014", C(size=170)),
   ("ig_vav_numbers", "up", "₹100", C(sub="naye note pe", size=220)),
   ("r3_stepwell_hero", "in", "AUR KAUNSA|STEPWELL?", C(size=140))],
   end=dict(next_head="NEXT", next_sub="Jaali ka jaadu", ask="Kaunsa stepwell dekha hai?")),
 "ae11": dict(plan=[
   ("r3_jaali_hero", "in_fast", "ROSHNI HAAN,|NAZAR NAHI", C(size=140, y=300)),
   ("r3_jaali_low", "in", "JAALI", C(size=240)),
   ("ig_jaali_light", "in", "GLARE KAM", C(sub="naram roshni", size=180)),
   ("r3_jaali_detail", "right", "HAWA|CHALTI RAHE", C(size=160)),
   ("r3_jaali_aerial", "in", "PRIVACY", C(size=210)),
   ("ig_jaali_pattern", "in_slow", "SIDI SAIYYED", C(sub="Ahmedabad · 16vi sadi", size=150)),
   ("r3_jaali_hero", "out", "BRICK JAALI|AAJ BHI", C(size=150)),
   ("r3_jaali_low", "in", "PURANI TECH|AAJ BHI KAAM KI", C(size=120)),
   ("r3_jaali_aerial", "in", "KAHAN|DEKHI?", C(size=170))],
   end=dict(next_head="NEXT", next_sub="Naya episode jald", ask="Tumhare sheher mein jaali kahan hai?")),
 "ae12": dict(plan=[
   ("r3_konark_hero", "in_fast", "PAHIYA =|GHADI?", C(size=160, y=300)),
   ("r3_konark_aerial", "right", "KONARK", C(sub="Sun Temple · Odisha", size=200)),
   ("r3_konark_low", "in", "~1250", C(sub="Narasimhadeva I", size=220)),
   ("ig_konark_orient", "in", "# PAHIYE", C(count=[0, 24], sub="7 ghode", size=200)),
   ("ig_konark_dial", "in_slow", "8 + 8", C(sub="bade + chhote spoke", size=220)),
   ("r3_konark_detail", "in", "PARCHHAI =|SAMAY", C(size=150)),
   ("ig_konark_orient", "in_slow", "POORAB KI|TARAF", C(size=150)),
   ("r3_konark_aerial", "out", "UNESCO|1984", C(size=170)),
   ("r3_konark_hero", "in", "₹10", C(sub="naye note pe", size=230))],
   end=dict(next_head="NEXT", next_sub="Laurie Baker: kam kharch, zyada design", ask="Konark gaye ho kabhi?")),
 "ae13": dict(plan=[
   ("r3_brickwall_hero", "in_fast", "KAM PAISA,|SUNDAR GHAR?", C(size=140, y=300)),
   ("r3_brickwall_aerial", "right", "LAURIE|BAKER", C(sub="England → Kerala", size=170)),
   ("r3_brickwall_low", "in", "ARCHITECTURE|KE GANDHI", C(size=130)),
   ("r3_brickwall_detail", "in", "RAT-TRAP|BOND", C(size=170)),
   ("ig_rattrap", "in_slow", "~25-30%", C(sub="material ki bachat", size=200)),
   ("ig_filler", "in", "FILLER|SLAB", C(size=180)),
   ("ig_filler", "up", "KHARCHA|KAM", C(size=180)),
   ("r3_jaali_hero", "in", "BRICK|JAALI", C(sub="hawa + roshni", size=180)),
   ("r3_brickwall_hero", "out", "TUM KAUNSA|TRICK?", C(size=150))],
   end=dict(next_head="NEXT", next_sub="Courtyard house: aangan ka climate", ask="Kaunsa trick pasand aaya?")),
 "cd21": dict(plan=[
   ("r3_highcourt_hero", "in_fast", "6 FOOT KA|AADMI = NAAP", C(size=140, y=300)),
   ("ig_modulor_man", "in", "MODULOR", C(sub="Le Corbusier · 1943-48", size=200)),
   ("ig_modulor_height", "in_slow", "1.75 M", C(sub="aam French aadmi", size=210)),
   ("ig_modulor_height", "in", "1946: 1.83 M", C(sub="novels ke policewale = 6 ft", size=150)),
   ("ig_modulor_man", "in_slow", "2.26 · 1.13", C(sub="haath upar · naabhi = aadha", size=150)),
   ("ig_modulor_ratio", "in", "1.618", C(sub="golden ratio · red + blue scale", size=220)),
   ("ig_modulor_relief", "in_slow", "CONCRETE|MEIN UKERA", C(sub="Capitol Complex", size=140)),
   ("r3_palace_low", "right", "BURA MUSHKIL,|ACHHA AASAAN", C(sub="Einstein", size=120)),
   ("r3_secretariat_hero", "in", "TUMHARI|HEIGHT?", C(size=170))],
   end=dict(next_head="EP 22", next_sub="Sector = 800 x 1200 m ka gaon", ask="Tumhari height kitni hai?")),
 "db06": dict(plan=[
   ("r3_house_low", "in_fast", "GALAT DIMENSION =|GALAT DEEWAR", C(size=115, y=300)),
   ("ig_db_dim_mm", "in", "RULE 1: mm", C(sub="all dimensions in mm", size=170)),
   ("ig_db_dim_ext", "in_slow", "RULE 2: GAP|+ THODA AAGE", C(sub="extension line", size=130)),
   ("ig_db_dim_tick", "in", "RULE 3: TICK", C(sub="45° ka chhota tick", size=160)),
   ("ig_db_dim_text", "in", "RULE 4: UPAR", C(sub="neeche / right se padho", size=160)),
   ("ig_db_dim_chain", "in_slow", "RULE 5: CHAIN|+ OVERALL", C(sub="total milna chahiye", size=130)),
   ("ig_db_dim_chain", "in", "SAVE KARO", C(size=190))],
   end=dict(next_head="DB 07", next_sub="Door aur window plan mein kaise", ask="Tum tick lagate ho ya arrow?")),
 "db07": dict(plan=[
   ("ig_db_door_arc", "in_fast", "ARC BHOOLE =|DARWAZA TAKRAYA", C(size=115, y=300)),
   ("ig_db_door_parts", "in", "LINE = PALLA", C(sub="kabza = hinge point", size=160)),
   ("ig_db_door_arc", "in_slow", "ARC = JAGAH", C(sub="wahan furniture nahi", size=170)),
   ("ig_db_sliding", "in", "SLIDING", C(sub="arc nahi · 2 lines + arrow", size=190)),
   ("ig_db_window", "in_slow", "WINDOW", C(sub="glass + sill dikhte hain", size=200)),
   ("ig_db_tags", "in", "D1 · W1", C(sub="size schedule mein", size=200)),
   ("ig_db_door_parts", "in", "ANDAR YA|BAHAR?", C(size=160))],
   end=dict(next_head="DB 08", next_sub="Staircase plan mein kaise", ask="Darwaza andar khulta hai ya bahar?")),
 "cd22": dict(plan=[
   ("r3_sector_aerial", "in_fast", "800 x 1200 M|EK CHHOTA SHEHER", C(size=110, y=300)),
   ("ig_sector_inside", "in", "SAB ANDAR", C(sub="dukaan · school · mandir", size=180)),
   ("ig_sector_v3", "in_slow", "V3 PE|EK BHI DARWAZA NAHI", C(size=110)),
   ("ig_sector_entries", "in", "SIRF 4 ENTRY", C(sub="har side se ek", size=150)),
   ("ig_sector_green", "in_slow", "HARI PATTI", C(sub="gaadi mana", size=180)),
   ("ig_sector_bazaar", "in", "BAZAAR STREET", C(sub="chaudaai mein", size=140)),
   ("r3_sector_hero", "in_slow", "PAIDAL", C(sub="traffic bahar", size=200)),
   ("ig_sector_dims", "in", "TUMHARA|SECTOR?", C(size=160))],
   end=dict(next_head="EP 23", next_sub="Sector 22: sabse pehla sector", ask="Kaunse sector mein rehte ho?"),
   map_beat=dict(line=0, center=[30.7340, 76.7760], z0=1.1, z1=1.8, zones=[], pins=[{"at": [30.7340, 76.7760], "label": "EK SECTOR"}])),
 "db08": dict(plan=[
   ("ig_db_stair_break", "in_fast", "SEEDHI KATI?|GALTI NAHI, RULE", C(size=110, y=300, ink=True)),
   ("ig_db_stair_cut", "in", "CUT ~4.5 FT", C(sub="khidki ki height", size=160)),
   ("ig_db_stair_break", "in_slow", "BREAK LINE", C(sub="tirchhi · zig-zag", size=170)),
   ("ig_db_stair_dashed", "in", "UPAR KA HISSA", C(sub="chhodo ya dashed", size=150)),
   ("ig_db_stair_arrow", "in", "ARROW + UP", C(sub="chadhne ki direction", size=170)),
   ("ig_db_stair_num", "in_slow", "1 · 2 · 3 ...", C(sub="har tread pe number", size=170)),
   ("ig_db_stair_dn", "in", "UPAR = DN", C(sub="same seedhi", size=190)),
   ("ig_db_stair_num", "in", "SAVE KARO", C(sub="agli sheet ke liye", size=170))],
   end=dict(next_head="DB 09", next_sub="Site plan vs floor plan", ask="Seedhi mein kitne steps?")),
 "db09": dict(plan=[
   ("ig_db_site_vs", "in_fast", "SITE vs FLOOR|SAME NAHI!", C(size=130, y=300, ink=True)),
   ("ig_db_site_floor", "in", "FLOOR PLAN", C(sub="building ke andar", size=170)),
   ("ig_db_site_outline", "in_slow", "SITE PLAN", C(sub="poora plot, upar se", size=180)),
   ("ig_db_site_setback", "in", "SETBACK", C(sub="boundary se doori", size=190)),
   ("ig_db_site_north", "in", "NORTH + SADAK", C(size=150)),
   ("ig_db_site_scale", "in_slow", "1:200 · 1:500", C(sub="chhota scale", size=160)),
   ("ig_db_site_vs", "in", "ANDAR vs BAHAR", C(size=150)),
   ("ig_db_site_north", "in", "SAVE KARO", C(sub="pehli submission ke liye", size=170))],
   end=dict(next_head="DB 10", next_sub="Detailing kya hota hai?", ask="Site plan kis scale pe banate ho?")),
}

PLANS.update({
 "cd23": dict(plan=[
   ("r3_sector_aerial", "in_fast", "SABSE PEHLA SECTOR?|1 NAHI, 17 NAHI", C(size=100, y=300)),
   ("ig_cd23_first", "in", "YAHIN SE SHURU", C(sub="sheher ka pehla hissa", size=150)),
   ("ig_cd23_drew", "in_slow", "JANE DREW", C(sub="Le Corbusier ki team", size=180)),
   ("ig_cd23_fry", "in", "MAXWELL FRY", C(sub="yahan ke ghar", size=170)),
   ("ig_cd23_cinema", "in", "PEHLA CINEMA|KIRAN", C(size=140)),
   ("ig_cd23_heritage", "in_slow", "TODNA? NAHI.", C(sub="heritage committee", size=170)),
   ("r3_sector_hero", "in_slow", "PEHLA DIN", C(sub="= Sector 22", size=200)),
   ("ig_cd23_grid", "in", "TUMHARI|YAAD?", C(size=160))],
   end=dict(next_head="EP 24", next_sub="Leisure Valley: 8 km hari patti", ask="Sector 22 ki kaunsi jagah?"),
   map_beat=dict(line=0, center=[30.7318, 76.7712], z0=1.0, z1=1.7, zones=[], pins=[{"at": [30.7318, 76.7712], "label": "SECTOR 22"}])),
 "db10": dict(plan=[
   ("ig_db10_q", "in_fast", "KHIDKI LAGEGI KAISE?|PLAN CHUP HAI", C(size=100, y=300, ink=True)),
   ("ig_db10_zoom", "in", "DETAIL = ZOOM", C(sub="chhota hissa, bada drawing", size=160)),
   ("ig_db10_scales", "in_slow", "1:100 vs 1:5", C(sub="plan vs detail", size=170)),
   ("ig_db10_20x", "in", "20 GUNA BADA", C(sub="1:5 vs 1:100", size=160)),
   ("ig_db10_sill", "in", "MATERIAL · MOTAI · JOD", C(size=110)),
   ("ig_db10_callout", "in_slow", "CIRCLE = PATA", C(sub="detail kis sheet pe", size=160)),
   ("ig_db10_kya", "in", "PLAN: KYA|DETAIL: KAISE", C(size=140, ink=True)),
   ("ig_db10_zoom", "in", "SAVE KARO", C(sub="next: wall section", size=170))],
   end=dict(next_head="DB 11", next_sub="Wall section kaise padhein", ask="Kaunsa detail sabse mushkil laga?")),
 "db11": dict(plan=[
   ("ig_db11_all", "in_fast", "EK CUT|POORE GHAR KI KAHANI", C(size=110, y=300, ink=True)),
   ("ig_db11_nolab", "in", "WALL SECTION", C(sub="neev se parapet tak", size=160)),
   ("ig_db11_footing", "in", "FOOTING", C(sub="load mitti par", size=190)),
   ("ig_db11_plinth", "in_slow", "PLINTH 45 CM+", C(sub="sadak level se (bye-laws)", size=150)),
   ("ig_db11_dpc", "in", "DPC", C(sub="seelan stop", size=200)),
   ("ig_db11_sill", "in", "SILL · LINTEL · CHHAJJA", C(size=110)),
   ("ig_db11_parapet", "in_slow", "PARAPET ~1 M", C(sub="chalne wali chhat", size=160)),
   ("ig_db11_all", "in", "SAVE KARO", C(sub="agli sheet ke liye", size=170))],
   end=dict(next_head="DB 12", next_sub="Hatching: material ka code", ask="Plinth tumhare ghar mein kitni oonchi?")),
})

PLANS.update({
 "cd24": dict(plan=[
   ("r3_sector_aerial", "in_fast", "SOOKHI GHAATI|BHARWAYI NAHI", C(size=100, y=300)),
   ("ig_cd24_valley", "in", "MAUSAMI NADI", C(sub="baarish mein paani", size=160)),
   ("ig_cd24_park", "in_slow", "LEISURE VALLEY", C(sub="ghaati = park", size=150)),
   ("ig_cd24_length", "in", "# KM+", C(count=[0, 8], sub="Sector 1 se 53 tak", size=200)),
   ("ig_cd24_gardens", "in", "GARDEN HI GARDEN", C(sub="ek ke baad ek", size=140)),
   ("ig_cd24_lungs", "in_slow", "SHEHER KE|PHEPHDE", C(size=150)),
   ("ig_cd24_lesson", "in", "KAMZORI = DESIGN", C(sub="chhupao mat", size=140)),
   ("ig_cd24_gardens", "in", "TUMHARA|FAVOURITE?", C(size=150))],
   end=dict(next_head="EP 25", next_sub="Sector 17 ka Plaza", ask="Favourite garden kaunsa?"),
   map_beat=dict(line=0, center=[30.7425, 76.7740], z0=1.0, z1=1.5, zones=[], pins=[{"at": [30.7461, 76.7819], "label": "ROSE GARDEN"}])),
 "db12": dict(plan=[
   ("ig_db12_q", "in_fast", "HATCHING NAHI?|SAB EK JAISA", C(size=100, y=300, ink=True)),
   ("ig_db12_code", "in", "MATERIAL KA CODE", C(sub="bina ek shabd", size=140)),
   ("ig_db12_brick", "in_slow", "BRICK = 45°", C(sub="tirchhi lines", size=160)),
   ("ig_db12_conc", "in", "CONCRETE", C(sub="dots + triangles", size=170)),
   ("ig_db12_ins", "in", "ZIGZAG · KAALA", C(sub="insulation · patla steel", size=130)),
   ("ig_db12_cut", "in_slow", "SIRF CUT HATCH", C(sub="rule no. 1", size=140)),
   ("ig_db12_uniform", "in", "IS 962", C(sub="doori + disha ek jaisi", size=180)),
   ("ig_db12_sheet", "in", "SAVE KARO", C(sub="next: title block", size=170))],
   end=dict(next_head="DB 13", next_sub="Title block aur sheet layout", ask="Sabse confusing pattern?")),
})

PLANS.update({
 "db13": dict(plan=[
   ("ig_db13_q", "in_fast", "TITLE BLOCK NAHI?|SHEET ADHOORI", C(size=100, y=300, ink=True)),
   ("ig_db13_sizes", "in", "A1 = 2 x A2", C(sub="594 x 841 mm", size=170)),
   ("ig_db13_border", "in_slow", "20 MM | 10 MM", C(sub="left | baaki teen", size=150)),
   ("ig_db13_file", "in", "FILE + PUNCH", C(sub="isliye left zyada", size=150)),
   ("ig_db13_tb", "in", "NEECHE RIGHT", C(sub="IS 10711", size=160)),
   ("ig_db13_fields", "in_slow", "NAAM · NO. · SCALE", C(size=120)),
   ("ig_db13_fold", "in", "FOLD KE BAAD BHI", C(sub="title block upar", size=130)),
   ("ig_db13_all", "in", "SAVE KARO", C(sub="next: plan se 3D", size=170))],
   end=dict(next_head="DB 14", next_sub="Plan se 3D sochna", ask="Tumhari sheet A1 ya A2?")),
})

PLANS.update({
 "cd25": dict(plan=[
   ("r3_sector_aerial", "in_fast", "CAR MANA HAI|SHEHER KE BEECH", C(size=100, y=300)),
   ("ig_cd25_piazza", "in", "SECTOR 17", C(sub="City Centre · piazza", size=180)),
   ("ig_cd25_cars", "in", "GAADIYAN BAHAR", C(sub="parking kinaare", size=140)),
   ("ig_cd25_blocks", "in_slow", "NEECHE DUKAAN|UPAR OFFICE", C(size=120)),
   ("ig_cd25_arcade", "in", "ARCADE", C(sub="dhoop + baarish se bachav", size=180)),
   ("ig_cd25_fountain", "in_slow", "PED + FOUNTAIN", C(sub="shaam ka adda", size=140)),
   ("ig_cd25_lesson", "in", "LOGON KE LIYE", C(sub="gaadiyon ke liye nahi", size=150)),
   ("ig_cd25_piazza", "in", "FAVOURITE|JAGAH?", C(size=150))],
   end=dict(next_head="EP 26", next_sub="Neelam theatre ka raaz", ask="Sector 17 mein favourite jagah?"),
   map_beat=dict(line=0, center=[30.7405, 76.7800], z0=1.0, z1=1.6, zones=[], pins=[{"at": [30.7398, 76.7830], "label": "SECTOR 17 PLAZA"}])),
})

PLANS.update({
 "db14": dict(plan=[
   ("ig_db14_q", "in_fast", "PLAN SE GHAR|NAHI DIKHTA?", C(size=100, y=300, ink=True)),
   ("ig_db14_cut", "in", "HORIZONTAL CUT", C(sub="floor se ~4 ft upar", size=140)),
   ("ig_db14_lw", "in", "SIRF L x W", C(sub="plan mein oonchai nahi", size=160)),
   ("ig_db14_sec", "in_slow", "SECTION = OONCHAI", C(sub="khada cut", size=130)),
   ("ig_db14_elev", "in", "ELEVATION", C(sub="bahar ka seedha chehra", size=160)),
   ("ig_db14_join", "in", "TEENO JODO = 3D", C(size=130)),
   ("ig_db14_rule", "in_slow", "HEIGHT MATCH", C(sub="section = elevation", size=150)),
   ("ig_db14_join", "in", "SAVE KARO", C(sub="next: bubble diagram", size=170))],
   end=dict(next_head="DB 15", next_sub="Bubble diagram se design", ask="Plan se 3D imagine hota hai?")),
})

PLANS.update({
 "cd26": dict(plan=[
   ("ig_cd26_waves", "in_fast", "DEEWAR PE|AWAAZ KI LEHREIN?", C(size=100, y=300)),
   ("r3_sector_aerial", "in", "NEELAM", C(sub="sheher ke pehle 3 cinema mein se", size=180)),
   ("ig_cd26_team", "in", "ADITYA PRAKASH", C(sub="Corbusier-Jeanneret team", size=130)),
   ("ig_cd26_box", "in_slow", "BRICK KA DABBA", C(sub="bina khidki ki deewarein", size=130)),
   ("ig_cd26_curve", "in", "CURVE = ACOUSTIC", C(sub="andar ki curve, bahar tak", size=120)),
   ("ig_cd26_metal", "in_slow", "METAL SOUND WAVES", C(sub="+ tiles ki dhaariyan", size=110)),
   ("ig_cd26_home", "in", "AWAAZ KA GHAR", C(size=150)),
   ("ig_cd26_ask", "in", "FILM DEKHI|HAI?", C(size=150))],
   end=dict(next_head="EP 27", next_sub="Government Museum ka raaz", ask="Neelam mein film dekhi hai?"),
   map_beat=dict(line=1, center=[30.7405, 76.7800], z0=1.0, z1=1.6, zones=[], pins=[{"at": [30.7398, 76.7830], "label": "SECTOR 17"}])),
 "db15": dict(plan=[
   ("ig_db15_hook", "in_fast", "PLAN SEEDHA|MAT BANAO", C(size=110, y=300, ink=True)),
   ("ig_db15_circles", "in", "BUBBLE DIAGRAM", C(sub="har room = ek circle", size=130)),
   ("ig_db15_size", "in", "BADA ROOM", C(sub="bada bubble", size=160)),
   ("ig_db15_zones", "in_slow", "3 ZONES", C(sub="public · private · service", size=170)),
   ("ig_db15_links", "in", "MOTI LINE", C(sub="= saath hona chahiye", size=160)),
   ("ig_db15_flow", "in", "ARROW = RAASTA", C(sub="entrance se kahan?", size=130)),
   ("ig_db15_rooms", "in_slow", "BUBBLE > ROOM", C(sub="plan ban gaya", size=140)),
   ("ig_db15_rooms", "in", "SAVE KARO", C(sub="next: north arrow", size=170))],
   end=dict(next_head="DB 16", next_sub="North arrow aur orientation", ask="Bubble diagram banaya hai?")),
})

PLANS.update({
 "ae14": dict(plan=[
   ("ig_ae14_sheet", "in_fast", "SHEET DAALI|GARMI BADHI?", C(size=105, y=300)),
   ("ig_ae14_ac", "in", "NATURAL AC", C(sub="aangan = ghar ke beech khuli jagah", size=170)),
   ("ig_ae14_day", "in_slow", "STACK EFFECT", C(sub="din: garam hawa upar", size=150)),
   ("ig_ae14_night", "in", "RAAT: ULTA", C(sub="thandi hawa neeche", size=170)),
   ("ig_ae14_shade", "in", "GEHRA = THANDA", C(sub="deewarein chhaon deti hain", size=140)),
   ("ig_ae14_haveli", "in_slow", "JAISALMER:|2 AANGAN", C(size=120)),
   ("ig_ae14_vent", "in", "VENTILATOR|CHHODO", C(size=130)),
   ("ig_ae14_ac", "in", "AANGAN HAI?", C(size=160))],
   end=dict(next_head="EP 15", next_sub="IIM Ahmedabad: Kahn ki eent", ask="Ghar mein aangan hai?")),
})

PLANS.update({
 "cd27": dict(plan=[
   ("ig_cd27_split", "in_fast", "1948: KHAZANA|BAANTA GAYA", C(size=100, y=300)),
   ("ig_cd27_627", "in", "# MURTIYAN", C(count=[0, 627], sub="Gandhara, India ke hisse ki", size=150)),
   ("ig_cd27_journey", "in_slow", "~20 SAAL", C(sub="koi pakka ghar nahi", size=180)),
   ("ig_cd27_museum", "in", "1968 · SECTOR 10", C(sub="Corbusier ke sirf 3 museums mein se 1", size=120)),
   ("ig_cd27_pilotis", "in", "PILLARS PE", C(sub="neeche khuli jagah", size=160)),
   ("ig_cd27_ramp", "in_slow", "RAMP", C(sub="chalte chalte upar", size=200)),
   ("ig_cd27_light", "in", "UPAR SE ROSHNI", C(sub="louvers: seedhi dhoop nahi", size=120)),
   ("ig_cd27_home", "in_slow", "KHAZANE KA|GHAR", C(size=140)),
   ("ig_cd27_ask", "in", "MUSEUM|DEKHA HAI?", C(size=140))],
   end=dict(next_head="EP 28", next_sub="College of Art: Corbusier ki building", ask="Sector 10 museum dekha hai?")),
 "db16": dict(plan=[
   ("ig_db16_hook", "in_fast", "NORTH ARROW|BHOOLE?", C(size=110, y=300, ink=True)),
   ("ig_db16_true", "in", "ASLI NORTH", C(sub="site pe kis taraf?", size=160)),
   ("ig_db16_every", "in", "HAR PLAN PE", C(sub="floor · site · roof", size=150)),
   ("ig_db16_two", "in_slow", "DO NORTH", C(sub="plan north vs true north", size=170)),
   ("ig_db16_sun", "in", "DHOOP KAHAN?", C(sub="arrow se pata chalta hai", size=150)),
   ("ig_db16_north", "in", "NORTH = SOFT", C(sub="seedhi dhoop lagbhag nahi", size=150)),
   ("ig_db16_ew", "in_slow", "EAST · WEST", C(sub="sabse zyada dhoop: shading", size=150)),
   ("ig_db16_pay", "in", "1 ARROW =|GARMI KA FAISLA", C(size=110)),
   ("ig_db16_save", "in", "SAVE KARO", C(sub="next: roof plan", size=170))],
   end=dict(next_head="DB 17", next_sub="Roof plan aur terrace slope", ask="Plan pe north arrow lagate ho?")),
})

PLANS.update({
 "ae15": dict(plan=[
   ("ig_ae15_hook", "in_fast", "EENT SE|POOCHHA?", C(size=130, y=300)),
   ("ig_ae15_campus", "in", "IIM AHMEDABAD", C(sub="1962 se · local laal eent", size=120)),
   ("ig_ae15_thrust", "in", "ARCH KA DHAKKA", C(sub="neeche se bahar ki taraf", size=120)),
   ("ig_ae15_tie", "in_slow", "TIE BEAM", C(sub="eent: dabaav · concrete: khinchaav", size=170)),
   ("ig_ae15_shade", "in", "MOTI DEEWAR", C(sub="dhoop bahar, andar chhaon", size=150)),
   ("ig_ae15_ask", "in", "COLLEGE MEIN|ARCH HAI?", C(size=130))],
   end=dict(next_head="EP 16", next_sub="Lotus Temple: petals ka structure", ask="College mein arch hai?")),
})

# prepared 2026-12-11 (worker): run only after voicing (needs state/voice_times.json entries)
PLANS.update({
 "cd28": dict(plan=[
   ("ig_cd28_hook", "in_fast", "JUNGLE BOOK|SE CHANDIGARH?", C(size=100, y=300)),
   ("ig_cd28_mayo", "in", "1875 · LAHORE", C(sub="Mayo School of Art · Lockwood Kipling", size=130)),
   ("ig_cd28_split", "in", "1947", C(sub="Lahore gaya, school bhi", size=200)),
   ("ig_cd28_shimla", "in_slow", "16 AUG 1951", C(sub="Shimla mein naya school", size=130)),
   ("ig_cd28_sector10", "in", "1962 · SECTOR 10", C(sub="museum ke bagal mein", size=120)),
   ("ig_cd28_complex", "in", "CULTURAL|COMPLEX", C(sub="Le Corbusier", size=120)),
   ("ig_cd28_studio", "in_slow", "NATURAL ROSHNI", C(sub="bade studios", size=120)),
   ("ig_cd28_journey", "in", "# SAAL KA SAFAR", C(count=[0, 87], sub="Lahore · Shimla · Chandigarh", size=120)),
   ("ig_cd28_ask", "in", "ARTIST KO|JAANTE HO?", C(size=130))],
   end=dict(next_head="EP 29", next_sub="Le Corbusier Centre, Sector 19", ask="Is college ke kisi artist ko jaante ho?")),
 "db17": dict(plan=[
   ("ig_db17_hook", "in_fast", "CHHAT PE|PAANI RUKA?", C(size=120, y=300, ink=True)),
   ("ig_db17_what", "in", "ROOF PLAN", C(sub="upar se: parapet · tanki · mumty", size=170)),
   ("ig_db17_flat", "in", "FLAT NAHI", C(sub="halka slope hota hai", size=170)),
   ("ig_db17_ratio", "in_slow", "1 IN 100", C(sub="1 metre = 1 cm neeche", size=180)),
   ("ig_db17_arrows", "in", "ARROW → OUTLET", C(sub="paani ki disha", size=130)),
   ("ig_db17_pipe", "in", "~40 m² = 1 PIPE", C(sub="100 mm · thumb rule", size=120)),
   ("ig_db17_two", "in", "2 OUTLETS", C(sub="ek band, doosra chalu", size=170)),
   ("ig_db17_pay", "in_slow", "EK BOOND|NAHI RUKEGI", C(size=120)),
   ("ig_db17_save", "in", "SAVE KARO", C(sub="next: levels +0.00", size=170))],
   end=dict(next_head="DB 18", next_sub="Levels: +0.00 ka matlab", ask="Tumhari chhat pe paani rukta hai?")),
 "ae16": dict(plan=[
   ("ig_ae16_hook", "in_fast", "MARBLE NAHI,|CONCRETE!", C(size=120, y=300)),
   ("ig_ae16_petals", "in", "# PETALS", C(count=[0, 27], sub="3 ke group · 9 side · 9 darwaze", size=160)),
   ("ig_ae16_shell", "in", "CURVE = TAAKAT", C(sub="jaise ande ka chhilka", size=130)),
   ("ig_ae16_cast", "in", "SITE PE DHALA", C(sub="andar bina plaster", size=140)),
   ("ig_ae16_marble", "in", "GREECE KA MARBLE", C(sub="sirf bahar ki chaadar", size=120)),
   ("ig_ae16_air", "in_slow", "BINA AC", C(sub="neeche se andar · upar se bahar", size=170)),
   ("ig_ae16_pools", "in", "9 POOL", C(sub="phool paani pe tairta lage", size=170)),
   ("ig_ae16_pay", "in_slow", "TAAKAT + HAWA", C(sub="shape hi structure hai", size=130)),
   ("ig_ae16_ask", "in", "ANDAR SE|DEKHA HAI?", C(size=130))],
   end=dict(next_head="EP 17", next_sub="B.V. Doshi: Aranya housing", ask="Lotus Temple andar se dekha hai?")),
})

# prepared 2026-12-11 (worker run 2): plates tools/v3/infog9.py; run only after voicing (needs state/voice_times.json entries)
PLANS.update({
 "cd29": dict(plan=[
   ("ig_cd29_hook", "in_fast", "POORA SHEHER|EK OFFICE SE?", C(size=100, y=300)),
   ("ig_cd29_office", "in", "SECTOR 19", C(sub="Old Architects' Office", size=150)),
   ("ig_cd29_1965", "in", "1965 TAK", C(sub="phir Secretariat, Sector 9", size=160)),
   ("ig_cd29_shell", "in_slow", "CONCRETE SHELL", C(sub="Pierre Jeanneret · precast beam", size=120)),
   ("ig_cd29_material", "in", "BRICK + JUTE", C(sub="sasta · local · experiment", size=140)),
   ("ig_cd29_climate", "in", "BINA MACHINE", C(sub="dhoop bahar · roshni andar · hawa", size=140)),
   ("ig_cd29_centre", "in", "6 OCT 2008", C(sub="Corbusier ka janamdin", size=140)),
   ("ig_cd29_free", "in_slow", "SHEHER YAHAN BANA", C(sub="entry aaj bhi free", size=110)),
   ("ig_cd29_ask", "in", "TUM GAYE HO?", C(size=130))],
   end=dict(next_head="EP 30", next_sub="Pierre Jeanneret House Museum", ask="Le Corbusier Centre gaye ho?")),
 "db18": dict(plan=[
   ("ig_db18_hook", "in_fast", "+0.00 =|ZAMEEN NAHI!", C(size=120, y=300, ink=True)),
   ("ig_db18_datum", "in", "DATUM", C(sub="ek hi reference", size=180)),
   ("ig_db18_ffl", "in", "+0.00 = FFL", C(sub="ground floor ka finished floor", size=140)),
   ("ig_db18_minus", "in", "ROAD: -0.45", C(sub="45 cm neeche", size=140)),
   ("ig_db18_plinth", "in_slow", "MIN 45 cm", C(sub="plinth · model bye-laws", size=160)),
   ("ig_db18_slab", "in", "FFL vs SLAB", C(sub="beech mein tiles + masala", size=140)),
   ("ig_db18_upper", "in", "+3.30", C(sub="floor to floor jodo (example)", size=180)),
   ("ig_db18_symbol", "in", "NISHAN + BOX", C(sub="section · plan", size=140)),
   ("ig_db18_pay", "in_slow", "EK REFERENCE", C(sub="site pe confusion nahi", size=140)),
   ("ig_db18_save", "in", "SAVE KARO", C(sub="next: furniture plan", size=170))],
   end=dict(next_head="DB 19", next_sub="Furniture plan: sahi size", ask="Tumhare plan mein +0.00 kahan hai?")),
 "ae17": dict(plan=[
   ("ig_ae17_hook", "in_fast", "ADHOORA GHAR,|PHIR BHI INAAM?", C(size=100, y=300)),
   ("ig_ae17_indore", "in", "ARANYA · INDORE", C(sub="B.V. Doshi · 1980s", size=120)),
   ("ig_ae17_kit", "in", "PLOT + PLINTH|+ CORE + 1 KAMRA", C(size=100)),
   ("ig_ae17_grow", "in_slow", "BAAKI KHUD", C(sub="jab paisa aaye", size=160)),
   ("ig_ae17_core", "in", "CORE PEHLE SE", C(sub="paani · drainage theek", size=130)),
   ("ig_ae17_court", "in", "AANGAN + GALI", C(sub="bachche · padosi", size=130)),
   ("ig_ae17_numbers", "in", "# LOG", C(count=[0, 80000], sub="6,500+ ghar", size=140)),
   ("ig_ae17_award", "in", "PRITZKER 2018", C(sub="pehle Indian · Aga Khan Award", size=120)),
   ("ig_ae17_pay", "in_slow", "BADHNE KA|TAREEKA", C(size=130)),
   ("ig_ae17_ask", "in", "GHAR DHEERE|DHEERE BANA?", C(size=120))],
   end=dict(next_head="EP 18", next_sub="Hawa Mahal: 953 jharokhe kyun", ask="Tumhara ghar bhi dheere dheere bana?")),
})

if __name__ == "__main__":
    for k in (sys.argv[1:] or [k for k in PLANS if k in TIMES]):
        p = dict(PLANS[k]); build(k, p.pop("plan"), p.pop("end"), p.pop("map_beat", None))
