"""Captions for v3 voiced reels -> state/captions_v3.json. python3 tools/v3/captions3.py"""
import json, os, csv, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
spec = importlib.util.spec_from_file_location("s", f"{ROOT}/pipeline/story/scripts.py"); m = importlib.util.module_from_spec(spec)
cwd = os.getcwd(); os.chdir(f"{ROOT}/pipeline/story"); spec.loader.exec_module(m); os.chdir(cwd); S = m.S
AI = "(AI voiceover. Facts checked from published sources.)"
MAPC = "Imagery: Esri, Maxar, Earthstar Geographics."
SER = {"cd": ("Chandigarh Decoded", "#chandigarh #chandigarhcity #lecorbusier #citybeautiful #urbanplanning #architecture #tricity #chandigarhdiaries",
              "Chandigarh Decoded Ep 01 (Chandigarh kyun bana)", ["chandigarh", "le corbusier", "chandigarh history", "urban planning", "architecture hinglish", "archi studio"]),
       "ae": ("Architecture Explained", "#architecture #architecturestudent #barch #indianarchitecture #heritage #designstudent #hinglish #learnarchitecture",
              "Architecture Explained Ep 01 (Load path)", ["architecture explained", "indian architecture", "architecture student", "b arch", "architecture hinglish", "archi studio"]),
       "db": ("Drawing Basics", "#architecture #architecturestudent #barch #architecturedrawing #technicaldrawing #floorplan #designstudent #hinglish",
              None, ["architecture drawing", "drawing basics", "floor plan", "b arch first year", "architecture hinglish", "archi studio"])}
EXTRA = {"cd11": "#openhand #capitolcomplex", "cd12": "#vidhansabha #capitolcomplex", "cd13": "#highcourt #capitolcomplex", "cd14": "#secretariat #capitolcomplex",
         "cd15": "#towerofshadows #brisesoleil", "cd16": "#capitolcomplex #geometrichill", "cd17": "#chandigarhchair #pierrejeanneret", "cd18": "#edictofchandigarh #publicspace",
         "cd19": "#peripherycontrolact #tricity", "cd20": "#rosegarden #zakirhussainrosegarden", "ae10": "#ranikivav #stepwell", "ae11": "#jaali #jaaliwork", "ae12": "#konark #suntemple #odisha", "ae13": "#lauriebaker #rattrapbond #sustainablearchitecture",
         "db01": "#floorplan", "db02": "#section", "db03": "#elevation", "db04": "#lineweight", "db05": "#scale", "cd21": "#modulor #capitolcomplex", "db06": "#dimensioning #autocad", "db07": "#floorplan #doorsandwindows", "cd22": "#chandigarhsectors #neighbourhoodplanning", "db08": "#staircase #floorplan", "db09": "#siteplan #floorplan", "ae08": "#dampproofing #construction", "ae09": "#expansionjoint #structure"}
MAP = {"cd11", "cd20", "cd22", "cd23"}
EXTRA.update({"cd23": "#sector22 #kirancinema", "db10": "#detaildrawing #workingdrawing", "db11": "#wallsection #workingdrawing"})
def dd(t):
    seen = []
    [seen.append(w) for w in t.split() if w not in seen]
    return " ".join(seen)
out = {}
FC = {"db09": "Tumhare college mein site plan kis scale pe banta hai? 1:200 ya 1:500 👇", "cd22": "Apna sector number likho 👇 (ya jahan rahe ho)", "db08": "Tumhare ghar ki seedhi mein kitne steps hain? Number likho 👇", "cd21": "Apni height likho cm mein 👇 kaun 183 ke sabse paas hai?", "db06": "Tum kya lagate ho: tick ya arrow? 👇", "db07": "Tumhare kamre ka darwaza: andar ya bahar? 👇"}
SRC = {"db09": "Sources: RMIT Learning Lab, Build Right: Site plans (1:500 / 1:200, setbacks); designingbuildings.co.uk Site plan; CUNY CityTech CAD site plan notes (north arrow, property lines, setbacks, streets)",
       "cd22": "Sources: CEC/UGC e-PG module Planning of Chandigarh (cec.nic.in); Jit Kumar Gupta, Neighbourhood planning in Chandigarh: an appraisal; Lingaya's Vidyapeeth Chandigarh case study (lingayasvidyapeeth.edu.in)",
       "db08": "Sources: nobledesktop.com (stairs in plan: rupture line = plan cut, up/down arrows); Graphisoft Archicad help (stair breakline, UP/DOWN signs, tread numbering); Autodesk Revit help (stair cut line)",
       "cd21": "Sources: Le Corbusier, Le Modulor (1948); en.wikipedia.org/wiki/Modulor; highcourtchd.gov.in (Building & Architecture); cca.qc.ca (Modulor bas-relief, Chandigarh); iconeye.com",
       "db07": "Sources: nobledesktop.com (doors and windows in floor plans: leaf, hinge, swing arc, tags + schedule); roomsketcher.com (floor plan symbols: sliding door lines)",
       "db06": "Source: IS 962:1989 (BIS, architectural & building drawings), clause 10.2 Dimensioning"}
FC.update({"cd23": "Sector 22 ki kaunsi jagah yaad hai? Ek naam likho 👇", "db10": "Tumne kabhi 1:5 ka detail banaya hai? Haan / Nahi 👇", "db11": "Tumhare ghar ka plinth kitna ooncha hai? Andaza likho cm mein 👇"})
SRC.update({"cd23": "Sources: Planning Perspectives (2013), Sector-22 = first portion of Chandigarh built, Jane Drew / Maxwell Fry (architexturez.net); The Tribune: The hole story of Chandigarh; Tribune: Heritage panel shoots down proposal to raze Kiran Cinema; Tribune: Ray of hope eludes Kiran Cinema",
            "db10": "Sources: designingbuildings.co.uk (Detail drawing; Drawing scales: plan 1:100, component 1:5); LibreCAD docs Common drawing scales (details 1:1-1:10); graduateschool.edu Blueprint reading (enlarged details referenced in plans); vdci.edu (callouts to detail sheets)",
            "db11": "Sources: Model Building Bye-Laws 2016 Cl 4.2.1 (plinth min 45 cm above avg road level; local bye-laws override); NBC 2016 Part 4 (roof parapet ~1.0 m); studiomatrx.org Building section (footing, plinth, DPC, sill, lintel, chhajja); vdci.edu Wall sections"})
MAP.add("cd24")
EXTRA.update({"cd24": "#leisurevalley #rosegarden", "db12": "#hatching #sectiondrawing"})
FC.update({"cd24": "Leisure Valley ka tumhara favourite garden kaunsa? Ek naam likho 👇", "db12": "Sabse confusing hatch pattern kaunsa laga? Brick / Concrete / Insulation 👇"})
SRC.update({"cd24": "Sources: chandigarhdistrict.nic.in (Leisure Valley: eroded valley of a seasonal rivulet retained by Le Corbusier, linear park over 8 km, Sector 1 to Sector 53); chandigarhtourism.gov.in (Leisure Valley 8 km, Rajendra Park Sector 1; gardens; 'lungs of Chandigarh'); en.wikipedia.org/wiki/Leisure_Valley,_Chandigarh",
            "db12": "Sources: IS 962:1989 (BIS) Cl 13 Conventional representation of materials in section, Cl 13.2.1, 13.3, 13.5; studiomatrx.org Material hatching patterns (brick 45°, concrete stipple, insulation wavy, hatch only what's cut); blog.draftsperson.net Material hatch patterns"})
EXTRA.update({"db13": "#titleblock #sheetlayout"})
FC.update({"db13": "Tumhari submission sheet kaunsi hoti hai? A1 / A2 / A3 👇"})
SRC.update({"db13": "Sources: IS 10711:2001 (BIS) Cl 3.1 sheet sizes (A1 594x841, A2 420x594), Cl 4.1 title block bottom right, Cl 4.2 border 20 mm left / 10 mm others; NPTEL Engineering Drawing, Layout of a drawing sheet (filing margin 20 mm, title block bottom right); IS 962:1989 Cl 6.2 (title block visible on folded drawings)"})
MAP.add("cd25"); MAP.add("cd26")
EXTRA.update({"cd25": "#sector17 #chandigarhplaza"})
FC.update({"cd25": "Sector 17 mein tumhari favourite jagah kaunsi? Ek naam likho 👇"})
SRC.update({"cd25": "Sources: en.wikipedia.org/wiki/Sector-17,_Chandigarh (no vehicles on the plaza, multilevel parking, fountain, Neelam/Jagat/KC); chandigarhtourism.gov.in Sector 17 (tree-lined pedestrian plaza, musical fountain shows); urbanitarian.com Pedestrian Plaza by Le Corbusier (shaded arcade, tree clumps for summer shade, cascading fountain); architexturez.net / Hindustan Times 2017 (piazza on the European pattern, pedestrian's paradise); core.ac.uk Heart of Chandigarh study (concrete buildings, banks and offices on upper floors, shops at ground)"})
EXTRA.update({"db14": "#plansectionelevation #orthographic"})
FC.update({"db14": "Plan dekh ke 3D imagine hota hai? Haan / Thoda / Bilkul nahi 👇"})
SRC.update({"db14": "Sources: studiomatrx.org Multiview drawings (plan = horizontal slice ~1.2-1.4 m above floor, shows width and length but never height; section = vertical cut showing heights; heights must agree between section and elevation); CUNY City Tech ARCH 1101 Plan-Section-Elevation (plan cut at about 4 ft above floor; section = vertical slice; elevation = view of one side); IS 962:1989 (BIS) Cl 8 methods of projection"})
EXTRA.update({"cd26": "#neelamtheatre #sector17", "db15": "#bubblediagram #zoning"})
FC.update({"cd26": "Neelam mein kabhi film dekhi hai? Haan / Nahi / Abhi tak nahi 👇", "db15": "Design bubble diagram se shuru karte ho? Haan / Nahi / Ab karunga 👇"})
SRC.update({"cd26": "Sources: dezeen.com 2017 Neelam Theatre (Aditya Prakash, early 1950s, brick shell, windowless walls, curve extends the acoustic curve, sound-wave panels, tile panelling); tribuneindia.com Neelam a no-go show (early 1950s, first three theatres, Aditya Prakash under Pierre Jeanneret); metalocus.es Neelam theatre (brick load-bearing walls, curved roof, metal pieces representing sound waves)", "db15": "Sources: illustrarch.com Bubble diagram design guide (no exact dimensions, size by importance, solid line = strong link, public/private/service zoning, circulation arrows, before the floor plan); TIU lecture notes Bubble Diagram (rooms as circles, steps to floor plan); CUNY CityTech ARCH 3512 Programming (bubble size = importance, thicker lines = stronger relationships)"})
EXTRA.update({"ae14": "#courtyardhouse #aangan"})
FC.update({"ae14": "Tumhare ghar mein aangan hai? Haan / Nahi / Dada-dadi ke ghar mein tha 👇"})
SRC.update({"ae14": "Sources: business-standard.com Courting comfort (2010, Vinod Gupta: stack effect, shaded courts, Jaisalmer haveli two courts, covered court without ventilators gets hot); studiomatrx.org Courtyard homes in India (stack effect, night cool-air pooling, deep courts self-shade, sealed court = heat trap); Vinod Gupta, Study of the natural cooling systems of Jaisalmer, IIT Delhi PhD 1984 (ir.iitd.ac.in); theprint.in Jaisalmer architecture and heat (2025)"})
EXTRA.update({"cd27": "#governmentmuseum #gandhara", "db16": "#northarrow #orientation"})
FC.update({"cd27": "Sector 10 museum dekha hai? Haan / Nahi / Ab jaunga 👇", "db16": "Tumhare room ki khidki kis taraf khulti hai? N / S / E / W 👇"})
SRC.update({"cd27": "Sources: en.wikipedia.org Government Museum and Art Gallery, Chandigarh (Lahore collection divided 10 Apr 1948, 60% Pakistan / 40% India, 627 Gandhara sculptures, Amritsar-Shimla-Patiala, inaugurated 6 May 1968, one of 3 Le Corbusier museums); tribuneindia.com 2005 Meditation in stone (60% retained by Pakistan, Chandigarh received 627 sculptures); chdmuseum.gov.in (collection from Central Museum Lahore 1948, inaugurated 1968); incredibleindia.gov.in (Amritsar and Shimla before Chandigarh); c20society.org.uk (pilotis, ramp, roof light shafts); inexhibit.com (floors linked by a ramp, openings under the roof with louvers)",
            "db16": "Sources: Autodesk Revit help, Project North and True North (true north for sun studies); one-to-one-design CD checklist, Indication of North (all floor/site/roof plans, north toward top of sheet); TERI Thermal Comfort Prescription (north facade very little direct radiation; east and west high radiation, keep glazing small, shade); studiomatrx.org North-facing windows in India (diffuse light, west needs fins/louvres)"})
EXTRA.update({"ae15": "#iimahmedabad #louiskahn"})
FC.update({"ae15": "Tumhare college mein brick arch hai? Haan / Nahi / Sirf concrete 👇"})
SRC.update({"ae15": "Sources: archives.iima.ac.in Louis Kahn and the Campus Architecture (Kahn contacted 1962 via Doshi/NID, locally available red brick); wmf.org IIM Ahmedabad (built 1962-1975, local brick and concrete); archeyes.com IIM by Louis Kahn ('I like an Arch', relieving arches, shade and ventilation); business-standard.com The shape of an icon (brick wants to be an arch, blocks harsh sun); studiomatrx.org IIM Ahmedabad guide (concrete tie beam takes arch thrust, brick compression / concrete tension)"})
# prepared 2026-12-11 (worker), add "cd28 db17 ae16" to the loop below once their eps/<id>.json exist (after voicing)
EXTRA.update({"cd28": "#collegeofart #mayoschool #sector10", "db17": "#roofplan #terrace #rainwater", "ae16": "#lotustemple #delhi #concreteshell"})
FC.update({"cd28": "Is college ke kisi artist ko jaante ho? Naam likho 👇 (ya: pehli baar suna)", "db17": "Tumhari chhat pe baarish ka paani rukta hai? Haan / Nahi / Kabhi kabhi 👇", "ae16": "Lotus Temple andar se dekha hai? Haan / Nahi / Jaana hai 👇"})
SRC.update({"cd28": "Sources: tribuneindia.com Mayo to Government College of Art (Mayo School est. 1875, founder principal Lockwood Kipling, Shimla 16 Aug 1951, Chandigarh 1962, cultural complex by Le Corbusier); gcart.edu.in College history (splinter of Mayo School, Sector 10-C next to Government Museum); sahapedia.org Govt School of Art and Craft Shimla 1951-61 (moved 1962); chdmuseum.gov.in (College of Art designed by Le Corbusier); victorianweb.org John Lockwood Kipling (father of Rudyard Kipling)",
            "db17": "Sources: IS 3036:1992 Cl 8.2.2 (one 100 mm rainwater pipe per 40 m2 roof) + Cl 7.2; IS 2527:1984 Table 3 (pipe size vs roof area and rainfall); studiomatrx.org Roof drainage guide India (~1 in 100 = 10 mm per metre minimum fall, fall arrows to outlets, at least two outlets); infralens.in terrace thumb rules (1:100 to 1:80 to outlets); n-somerset.gov.uk Drawing standard: roof plan",
            "ae16": "Sources: en.wikipedia.org/wiki/Lotus_Temple (27 marble-clad concrete petals in threes, nine sides, cast in place and left bare inside, Pentelic marble from Greece, ~40 m, 2,500 people, 1986, wind-tower ventilation, nine pools); ice.org.uk Lotus Temple (free-standing concrete leaves, basement + top openings draw air); britannica.com Lotus Temple; incredibleindia.gov.in Lotus Temple; archeyes.com Lotus Temple by Fariborz Sahba"})
# prepared 2026-12-11 (worker run 2), add "cd29 db18 ae17" to the loop below once their eps/<id>.json exist (after voicing)
EXTRA.update({"cd29": "#lecorbusiercentre #sector19 #pierrejeanneret", "db18": "#levels #ffl #plinth", "ae17": "#aranya #bvdoshi #incrementalhousing"})
FC.update({"cd29": "Le Corbusier Centre gaye ho? Haan / Nahi / Is weekend 👇", "db18": "Tumhare ghar ka plinth road se kitna upar hai? Andaza likho 👇", "ae17": "Tumhara ghar bhi dheere dheere bana? Haan / Nahi / Ban raha hai 👇"})
SRC.update({"cd29": "Sources: chandigarhtourism.gov.in Le Corbusier Centre (old architects' office, Sector 19B, exhibits, Tue-Sun 10-5); worldarchitecture.org Le Corbusier Centre Sector 19 (Architecture Museums of Chandigarh: Old Architects' Office until 1965, then Secretariat Sector 9; Pierre Jeanneret design; RCC shell porch, precast roof beams, brick tile floors, jute-lac panels); oneindia.com 6 Oct 2008 inauguration on Corbusier's birth anniversary; twocircles.net (exhibits, his table and chair, free entry); museumsofindia.org Le Corbusier Centre",
            "db18": "Sources: blog.draftsperson.net What does FFL mean on a drawing (ground floor often 0.000; FFL vs SSL; FFL +3.300 example; level symbols); designingbuildings.co.uk Finished floor level (levels above a datum; boxed levels on plans); Model Building Bye-Laws (TCPO/MoUD) Cl 4.2.1 plinth not less than 45 cm (advocatetanmoy.com); infralens.in NBC 2016 Part 3 (450 mm). Local bye-laws can differ.",
            "ae17": "Sources: pritzkerprize.com 2018 media kit (Aranya Low Cost Housing, Indore, 1989: over 6,500 residences, presently over 80,000 people, houses, courtyards and internal pathways); the.akdn Aranya Community Housing (Aga Khan Award 1993-95; Indore Development Authority; poorest get plot, concrete plinth, service core and one room); architectureindevelopment.org Aranya (site and plinth, service core and one room; over 6500 dwellings); mcgill.ca MCHG post-occupancy study (core = latrine + kitchen; built in stages); aljazeera.com Doshi first Indian Pritzker winner"})
EXT_END = {"ae08": {"ask": "Ghar mein seelan ki problem hai?", "next_sub": "Expansion joint"}, "ae09": {"ask": "Kahin expansion joint dekha hai?", "next_sub": "Rani ki Vav: ulta mandir"}}
for k in "ae08 ae09 cd11 cd12 cd13 cd14 cd15 cd16 cd17 cd18 cd19 cd20 db01 db02 db03 db04 db05 ae10 ae11 ae12 ae13 cd21 db06 db07 cd22 db08 db09 cd23 db10 db11 cd24 db12 db13 cd25 db14 cd26 db15 ae14 cd27 db16 ae15".split():
    s = S[k]; end = EXT_END[k] if k in EXT_END else json.load(open(f"{ROOT}/tools/v3/eps/{k}.json")).get("end", {})
    pre = k[:2]; name, tags, pin, yt_tags = SER[pre]; ep = int(k[2:])
    if k in EXT_END: yt_tags = ["architecture explained", "building construction", "architecture student", "b arch", "architecture hinglish", "archi studio"]; tags = "#architecture #architecturestudent #barch #civilengineering #construction #buildingconstruction #designstudent #hinglish"
    hook = s["lines"][0][0]; title = s["title"]
    prev = f"⏪ Pichla episode: Ep {ep-1:02d}." if ep > 1 else "📌 Series ka pehla episode. Save karo, roz naya episode aayega!"
    nxt = f"Next: {end.get('next_sub')}" if end.get("next_sub") and "Jald" not in end.get("next_sub", "") and "jald" not in end.get("next_sub", "") else "Next episode jald."
    pinl = f"\n📌 Shuru se samajhna hai? {pin} dekho, profile pe pinned." if pin and ep > 1 else ""
    mapl = f"\n{MAPC}" if k in MAP else ""
    ig = (f"{hook}\n\n{name} • Ep {ep:02d}: {title}\n\n💬 {end.get('ask','Comment karo!')}\n{prev}{pinl}\n{nxt}\nFollow @the.arch_studio_{mapl}\n\n"
          f"{dd(tags + ' ' + EXTRA.get(k,''))}\n\n" + (SRC[k] + "\n" if k in SRC else "") + AI)
    yt = (f"{hook}\n\n{name} • Ep {ep:02d}: {title}\n\n💬 {end.get('ask','Comment karo!')}\n{prev}\nSubscribe karo, poori series aa rahi hai!{mapl}\n\n"
          f"{' '.join(tags.split()[:4])} {EXTRA.get(k,'')}\n\n" + (SRC[k] + "\n" if k in SRC else "") + AI)
    ytt = f"{title} | {name} Ep {ep:02d} #shorts"
    out[k] = dict(ig=ig, yt=yt, yt_title=ytt[:100], yt_tags=yt_tags, first_comment=FC.get(k, "Kal ka topic tum chuno: comment mein likho kaunsi building ya concept samjhaun."))
json.dump(out, open(f"{ROOT}/state/captions_v3.json", "w"), ensure_ascii=False, indent=1)
print(out["db01"]["ig"]); print("----"); print(out["cd11"]["yt"]); print(out["cd11"]["yt_title"])
