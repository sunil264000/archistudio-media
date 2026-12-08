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
}

if __name__ == "__main__":
    for k in (sys.argv[1:] or PLANS):
        p = dict(PLANS[k]); build(k, p.pop("plan"), p.pop("end"), p.pop("map_beat", None))
