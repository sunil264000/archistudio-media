import json
Q = []
def quiz(ep, short, title, hook, ask, nxt, qs, intro_dg="truss", intro_dp=None):
    Q.append(dict(ep=ep, short=short, title=title, hook=hook, ask=ask, next=nxt, qs=qs, intro_dg=intro_dg, intro_dp=intro_dp or {}))
def q(text, opts, ans, expl, dg="none", dp=None): return dict(q=text, o=opts, a=ans, e=expl, dg=dg, dp=dp or {})

quiz(2, "STRUCTURE", ("STRUCTURE", "SENSE"), "Beam aur load ko feel kar sakte ho?", "Kaunsa sawaal sabse tricky laga?", "Next: Stair logic quiz", [
 q("Is simply supported beam pe uniform load hai. Maximum bending moment kahan aayega?", ["Supports pe", "Beech mein (midspan)", "Quarter span pe"], 1,
   "UDL wale simply supported beam mein max moment midspan pe: wL²/8", "beam_udl", {"label": "w kN/m", "span": "L"}),
 q("RCC simply supported beam mein main tension steel kahan rakhte hain?", ["Upar (top)", "Neeche (bottom)", "Beech mein"], 1,
   "Neeche tension aata hai (beam neeche ki taraf jhukta hai), isliye main bars bottom mein"),
 q("Balcony jaisa cantilever: main steel kahan chahiye?", ["Top mein", "Bottom mein", "Dono same"], 0,
   "Cantilever upar se khinchta hai (hogging), tension top mein hoti hai", "cantilever", {"label": "P", "span": "L", "ask": True}),
 q("Same UDL, span double kar diya. Max bending moment kitna ho jayega?", ["2 guna", "4 guna", "8 guna"], 1,
   "M = wL²/8, L do guna to L² chaar guna"),
 q("Beam ki depth double karo (width same). Stiffness (I) kitni badhegi?", ["2 guna", "4 guna", "8 guna"], 2,
   "I = bd³/12. Depth ka cube: 2³ = 8 guna. Isliye beams gehri hoti hain"),
 q("Is truss pe upar se load hai. Top chord mein kya force hogi?", ["Tension", "Compression", "Zero"], 1,
   "Gravity load mein top chord compression, bottom chord tension", "truss", {"hl": "top"}),
], "beam_udl", {"label": "", "span": ""})

quiz(3, "STAIRS", ("STAIR", "LOGIC"), "Seedhi banana itna easy nahi", "Tumhare ghar ki seedhi comfortable hai?", "Next: Drawing & scale quiz", [
 q("Comfortable stair ke liye kaunsa rule use hota hai?", ["R + T = 300 mm", "2R + T ≈ 600-630 mm", "R × T = 1000"], 1,
   "Blondel rule: 2 riser + 1 tread ≈ ek normal kadam", "stair", {"r": "R", "tr": "T"}),
 q("Floor-to-floor 3000 mm, riser 150 mm. Kitne risers lagenge?", ["18", "20", "22"], 1,
   "3000 / 150 = 20 risers", "stair", {"r": "150", "tr": "T", "height": "3000"}),
 q("Usi seedhi ki ek straight flight mein treads kitne honge?", ["19", "20", "21"], 0,
   "Treads = risers - 1. Aakhri step floor khud hai"),
 q("NBC ke hisaab se residential stair mein riser maximum kitna?", ["150 mm", "190 mm", "230 mm"], 1,
   "NBC 2016: residential mein riser max 190 mm, tread min 250 mm"),
 q("Usi residential stair mein tread minimum kitna?", ["200 mm", "250 mm", "350 mm"], 1,
   "Residential: tread kam se kam 250 mm"),
 q("Comfortable stair ka pitch (angle) roughly kitna hota hai?", ["15-20°", "30-35°", "50-55°"], 1,
   "~30-35° comfortable. Zyada steep = ladder jaisa"),
], "stair", {"r": "", "tr": ""})

quiz(4, "DRAWING", ("DRAWING", "& SCALE"), "Drawing padhna aata hai?", "Tumhe kaunsa scale sabse zyada use karna padta hai?", "Next: Sun & climate quiz", [
 q("1:50 scale pe 6 cm ki line asli mein kitni hai?", ["30 cm", "3 m", "30 m"], 1,
   "6 cm × 50 = 300 cm = 3 m", "scale", {"label": "1:50", "cm": 6, "dl": "? m"}),
 q("30 m lamba plot A3 sheet (420 mm) pe. Sabse bada scale jo fit hoga?", ["1:50", "1:100", "1:200"], 1,
   "1:100 pe 30 m = 300 mm (fit). 1:50 pe 600 mm (fit nahi)"),
 q("Section drawing mein jo element CUT ho raha hai woh kaise dikhaate hain?", ["Halki line", "Sabse moti line / poché", "Dotted line"], 1,
   "Cut elements sabse heavy line weight ya fill (poché) mein"),
 q("Hidden edge (jo dikh nahi raha) ka convention?", ["Dashed line", "Chain line", "Thick line"], 0,
   "Hidden = dashed. Centre line = chain (dash-dot)"),
 q("1:100 drawing pe room 4 cm × 3 cm. Asli area?", ["1.2 m²", "12 m²", "120 m²"], 1,
   "4 m × 3 m = 12 m²"),
 q("1:200 pe drawing ko 1:100 pe print karo. Size kya hoga?", ["Aadha", "Double", "Same"], 1,
   "1:100 bada scale hai, har line double lambi dikhegi"),
], "scale", {"label": "1:100", "cm": 6, "dl": ""})

quiz(5, "CLIMATE", ("SUN &", "CLIMATE"), "Building ko garmi se kaise bachaoge?", "Tumhara room kis direction mein hai?", "Next: Brick & masonry quiz", [
 q("India mein garmiyon ki shaam sabse zyada heat kis facade pe?", ["North", "East", "West"], 2,
   "Dopahar baad ka low sun + garam hawa: west facade sabse garam", "compass", {"hl": "W"}),
 q("Horizontal overhang (chajja) sabse effective kis facade pe?", ["South", "East", "West"], 0,
   "South pe sun ooncha hota hai, chhota overhang hi chhaya de deta hai", "sun", {"alt": 70, "oh": 150, "label": "High sun"}),
 q("East/West facade pe low sun ke liye better shading?", ["Horizontal chajja", "Vertical fins / jaali", "Kuch nahi"], 1,
   "Low angle sun horizontal chajja ke neeche se aa jata hai"),
 q("Jaisalmer (hot-dry) mein mote walls aur courtyard kyun?", ["Sasta hai", "Thermal mass + time lag", "Sundar lagta hai"], 1,
   "Moti wall din ki garmi der se andar bhejti hai, raat tak", "wall"),
 q("Kerala (warm-humid) mein design ki sabse badi priority?", ["Thick walls", "Cross ventilation", "Chhoti windows"], 1,
   "Humidity mein hawa ka bahav hi comfort deta hai"),
 q("Chandigarh ki buildings pe brise-soleil kis liye?", ["Decoration", "Sun aur glare control", "Earthquake"], 1,
   "Corbusier ne deep concrete fins se dhoop aur glare control kiya"),
], "sun", {"alt": 60, "oh": 120, "label": ""})

quiz(6, "MASONRY", ("BRICK &", "MASONRY"), "Diwar dekho aur bond pehchaano", "Tumne site pe kaunsa bond sabse zyada dekha?", "Next: Structural forms quiz", [
 q("Is diwar mein ek course headers, ek course stretchers. Kaunsa bond?", ["Flemish", "English", "Stretcher"], 1,
   "English bond: alternate courses of headers aur stretchers", "bond", {"kind": "english"}),
 q("Har course mein header-stretcher alternate. Kaunsa bond?", ["English", "Flemish", "Rat-trap"], 1,
   "Flemish bond: har course mein H-S-H-S", "bond", {"kind": "flemish"}),
 q("Sirf stretchers, half overlap. Ye kis wall ke liye?", ["Half brick (partition)", "1 brick load bearing", "Foundation"], 0,
   "Stretcher bond se sirf half-brick thick wall banti hai", "bond", {"kind": "stretcher"}),
 q("Queen closer kya hota hai?", ["Lambai mein aadhi kati eent", "Chaudai mein aadhi kati eent", "Kona kata hua"], 1,
   "Queen closer: brick ko width mein aadha (lambai ke along) kaatna"),
 q("Modular brick + mortar ka nominal size?", ["190×90×90", "200×100×100", "230×115×75"], 1,
   "190×90×90 brick + 10 mm joint = 200×100×100 module"),
 q("Laurie Baker ka rat-trap bond kya bachata hai?", ["Cement nahi lagta", "Kam eent + andar cavity", "Plaster ka time"], 1,
   "Bricks on edge: ~20-25% kam eent aur cavity se insulation"),
], "bond", {"kind": "english"})

quiz(7, "FORMS", ("STRUCTURAL", "FORMS"), "Shape hi structure hai", "Tumhara favourite structural form kaunsa hai?", "Next: Masters of architecture", [
 q("Arch load ko mainly kis force mein carry karta hai?", ["Tension", "Compression", "Torsion"], 1,
   "Arch ka har hissa dabaav (compression) mein, isliye stone se ban jata hai", "arch", {"kind": "semi"}),
 q("Suspension bridge ke cables kis force mein?", ["Tension", "Compression", "Bending"], 0,
   "Cable sirf kheench (tension) le sakta hai"),
 q("Dome ka neeche wala hissa bahar phailna chahta hai. Kaun rokta hai?", ["Tension ring", "Column", "Window"], 0,
   "Base pe tension ring outward thrust ko pakadti hai", "dome"),
 q("Semicircular vs pointed arch: kiska horizontal thrust kam?", ["Semicircular", "Pointed", "Dono same"], 1,
   "Pointed arch load ko zyada vertical bhejta hai: Gothic ka secret", "arch", {"kind": "pointed"}),
 q("Beamless flat slab mein column ke paas sabse bada khatra?", ["Punching shear", "Rusting", "Sound"], 0,
   "Column slab ko 'punch' kar sakta hai: isliye drops/capitals"),
 q("Patla shell roof itna strong kaise?", ["Mota steel", "Curvature (form)", "Paint"], 1,
   "Curve load ko surface ke andar membrane forces mein baant deta hai"),
], "dome")

quiz(8, "MASTERS", ("THINK LIKE", "THE MASTERS"), "Quote se architect pehchano", "Kaunse architect ki philosophy tumhe sabse sahi lagti hai?", "Next: Byelaws math quiz", [
 q("'Form follows function' kisne kaha?", ["Le Corbusier", "Louis Sullivan", "Frank Gehry"], 1,
   "Louis Sullivan, Chicago school, 1896"),
 q("'Less is more' kiska motto tha?", ["Mies van der Rohe", "Zaha Hadid", "Gaudi"], 0,
   "Mies van der Rohe: minimal, glass aur steel"),
 q("Corbusier ke 5 points mein kaunsa NAHI hai?", ["Pilotis", "Roof garden", "Ornamented facade", "Free plan"], 2,
   "5 points: pilotis, free plan, free facade, ribbon window, roof garden"),
 q("'A house is a machine for living in' kisne likha?", ["Le Corbusier", "Laurie Baker", "Louis Kahn"], 0,
   "Le Corbusier, Vers une architecture (1923)"),
 q("B.V. Doshi ke Sangath ki vaulted roofs pe kya laga hai?", ["Glass", "Toote china tiles ka mosaic", "Steel sheet"], 1,
   "White china mosaic: heat reflect karta hai, waste reuse"),
 q("Louis Kahn ne IIM Ahmedabad mein mainly kaunsa material use kiya?", ["Exposed brick", "Glass curtain", "Timber"], 0,
   "Exposed brick + concrete ties: Kahn ka iconic campus"),
], "arch", {"kind": "semi"})

quiz(9, "BYELAWS", ("BYELAWS", "MATH"), "Plot pe kitna bana sakte ho?", "Tumhare sheher mein FAR kitna hai, pata hai?", "Next: Materials quiz", [
 q("Plot 200 m², FAR 1.5. Maximum total built-up area?", ["150 m²", "300 m²", "400 m²"], 1,
   "Built-up = Plot × FAR = 200 × 1.5 = 300 m²", "plot", {"plot": "Plot 200 m²", "bldg": "FAR 1.5"}),
 q("Usi plot pe ground coverage 60%. Max footprint?", ["60 m²", "120 m²", "160 m²"], 1,
   "200 × 0.6 = 120 m²", "plot", {"plot": "Plot 200 m²", "bldg": "60%"}),
 q("FAR 1.5 aur coverage 50%. Puri FAR use karne ke liye kitne floors?", ["2", "3", "4"], 1,
   "Floors = FAR / coverage = 1.5 / 0.5 = 3"),
 q("Setback ka asli purpose?", ["Parking", "Light, hawa aur fire safety", "Sundar facade"], 1,
   "Buildings ke beech gap = daylight, ventilation, fire access"),
 q("Plot 500 m², FAR 2, coverage 40%. Kitne floors?", ["4", "5", "6"], 1,
   "Built-up 1000 m², footprint 200 m² → 5 floors"),
 q("Density ko planning mein kaise naapte hain?", ["Floors per building", "Dwelling units / hectare", "Roads per km"], 1,
   "DU/ha ya persons/ha: sheher kitna 'bhara' hai"),
], "plot", {"plot": "", "bldg": ""})

quiz(10, "MATERIALS", ("MATERIAL", "SCIENCE"), "Concrete aur steel ki dosti samjho", "Tumhara favourite material kaunsa hai aur kyun?", "Next: Human scale quiz", [
 q("Concrete kis mein strong hai?", ["Compression", "Tension", "Dono equal"], 0,
   "Concrete dabaav sahta hai, kheench mein ~10% hi"),
 q("RCC mein steel kyun daalte hain?", ["Weight badhane", "Tension lene ke liye", "Rang ke liye"], 1,
   "Steel tension leta hai, concrete compression: perfect team"),
 q("M20 concrete ka matlab?", ["20 kg cement", "28 din pe 20 N/mm² strength", "20% water"], 1,
   "Characteristic compressive strength 20 MPa at 28 days"),
 q("Curing kyun zaroori hai?", ["Colour ke liye", "Hydration chalti rahe", "Sukhane ke liye"], 1,
   "Paani se cement ki hydration poori hoti hai → strength"),
 q("Kiska thermal mass sabse zyada?", ["Glass", "Timber", "Concrete"], 2,
   "Heavy, dense materials garmi store karte hain"),
 q("Steel aur concrete saath kaam kyun kar paate hain?", ["Same colour", "Almost same thermal expansion", "Same weight"], 1,
   "Dono ka expansion coefficient lagbhag barabar: crack nahi hote"),
], "footing", {"load": "", "soil": ""})

quiz(11, "HUMAN SCALE", ("HUMAN", "SCALE"), "Insaan ke hisaab se design", "Tumhare ghar ka kaunsa cheez galat size ka hai?", "Next: Indian architecture quiz", [
 q("India mein standard door height?", ["1800 mm", "2100 mm", "2600 mm"], 1, "2100 mm: aadmi + clearance"),
 q("Kitchen counter ki comfortable height?", ["650 mm", "850 mm", "1100 mm"], 1, "~800-900 mm, kohni se thoda neeche"),
 q("Dining table ki height?", ["600 mm", "750 mm", "950 mm"], 1, "~750 mm standard"),
 q("Wheelchair ko 180° ghoomne ke liye clear circle?", ["900 mm", "1200 mm", "1500 mm"], 2, "1500 mm diameter turning space"),
 q("Accessible ramp ki maximum slope?", ["1:5", "1:12", "1:30"], 1, "1:12: har 12 m mein 1 m upar"),
 q("Sofa ki seat height roughly?", ["300 mm", "420 mm", "600 mm"], 1, "~400-450 mm, ghutne ke level"),
], "stair", {"r": "", "tr": ""})

quiz(12, "INDIAN ARCH", ("INDIAN", "ARCHITECTURE"), "Hamari virasat ka science", "Kaunsi Indian building tumhe sabse inspire karti hai?", "Next: Light & acoustics quiz", [
 q("Stepwell (baoli) ka main kaam?", ["Sirf decoration", "Paani store + thanda microclimate", "Fort ka entry"], 1,
   "Gehri seedhiyan paani tak, neeche temperature kam"),
 q("Jaali kya-kya karti hai?", ["Sirf privacy", "Hawa, diffused light aur privacy", "Sirf sundar"], 1,
   "Chhote holes hawa tez karte hain aur glare kam"),
 q("Nagara style temple ka tower kya kehlata hai?", ["Gopuram", "Shikhara", "Mandapa"], 1, "North Indian Nagara = curvilinear shikhara"),
 q("Dravida temples mein garbhagriha ke upar wala tower?", ["Vimana", "Shikhara", "Stupa"], 0, "South Indian: vimana; gateway = gopuram"),
 q("Mughal charbagh kya hai?", ["4 gates wala fort", "Paani ki nehron se 4 hisson mein garden", "4 floor mahal"], 1,
   "Persian paradise garden, Taj Mahal mein bhi"),
 q("Hawa Mahal ke itne jharokhe kyun?", ["Light ke liye bas", "Shahi auratein bina dikhe dekh sakein + hawa", "Defense"], 1,
   "Purdah + cross ventilation: naam hi 'Hawa' Mahal"),
], "dome")

quiz(13, "LIGHT & SOUND", ("LIGHT &", "SOUND"), "Daylight aur acoustics ka dimaag", "Tumhara studio ka light kaisa hai?", "Next: Foundations quiz", [
 q("Art studios mein north light kyun pasand ki jaati hai?", ["Sasti", "Diffused, din bhar consistent", "Garam"], 1,
   "India mein north se direct sun nahi aata: soft light"),
 q("Light source se doori double. Intensity kitni?", ["Aadhi", "Ek-chauthai", "Same"], 1, "Inverse square law: 1/d²"),
 q("Hall mein echo (reverberation) kya badhata hai?", ["Carpet", "Hard reflective surfaces", "Curtains"], 1,
   "Hard surfaces sound reflect karte hain, absorb nahi"),
 q("Auditorium mein concave rear wall ka problem?", ["Sound focus / echo", "Zyada light", "Kuch nahi"], 0,
   "Concave surface sound ko ek point pe focus karti hai"),
 q("Light shelf ka kaam?", ["Books rakhna", "Daylight andar gehri bhejna + shade", "Decoration"], 1,
   "Upar ki surface light ko ceiling pe bounce karti hai"),
 q("Daylight factor kis sky condition pe naapa jaata hai?", ["Clear sunny", "Overcast", "Raat"], 1,
   "Overcast sky standard: direction se independent ratio"),
], "sun", {"alt": 40, "oh": 0, "label": ""})

quiz(14, "FOUNDATION", ("FOUNDATION", "FIRST"), "Jo dikhta nahi, wahi sabse zaroori", "Tumne kabhi site pe foundation banti dekhi hai?", "Next: Roofs & water quiz", [
 q("300 kN column load, soil SBC 150 kN/m². Footing area kitna?", ["1 m²", "2 m²", "4.5 m²"], 1,
   "Area = Load / SBC = 300 / 150 = 2 m²", "footing", {"load": "300 kN", "soil": "SBC 150 kN/m²"}),
 q("Black cotton soil ki problem?", ["Bahut hard", "Swelling aur shrinkage", "Bahut ret"], 1,
   "Geela hone pe phoolti, sookhne pe sikudti: cracks"),
 q("Black cotton soil ke liye common Indian solution?", ["Under-reamed piles", "Kuch nahi", "Sirf PCC"], 0,
   "Bulb wale piles active zone ke neeche anchor karte hain"),
 q("Raft foundation kab use hoti hai?", ["Hard rock pe", "Weak soil / footings overlap", "Sirf garden mein"], 1,
   "Jab alag footings bahut badi ho jaayein, ek slab hi behtar"),
 q("DPC (damp proof course) kahan aur kyun?", ["Roof pe, rain ke liye", "Plinth pe, rising damp rokne", "Window pe"], 1,
   "Zameen ki nami ko diwar mein upar chadhne se rokta hai"),
 q("PCC bed footing ke neeche kyun?", ["Strength ke liye", "Level base + soil-steel contact se bachao", "Colour"], 1,
   "Saaf, level surface; steel ko mitti se door"),
], "footing", {"load": "P", "soil": "SBC"})

quiz(15, "ROOFS", ("ROOFS &", "RAIN"), "Chhat ka engineering", "Tumhare sheher mein kaunsa roof type common hai?", "Next: Architecture styles quiz", [
 q("Ye roof type pehchano:", ["Gable", "Hip", "Shed"], 1, "Hip: chaaron taraf slope", "roof", {"kind": "hip"}),
 q("Ye roof type pehchano:", ["Mansard", "Gable", "Flat"], 0, "Mansard: double slope, attic space milta hai", "roof", {"kind": "mansard"}),
 q("Tez hawa (cyclone area) mein kaunsa roof behtar?", ["Gable", "Hip", "Dono same"], 1, "Hip roof ke sab sides braced + aerodynamic"),
 q("Roof 100 m², rainfall 1000 mm, runoff coeff 0.8. Kitna paani?", ["8,000 L", "80,000 L", "8,00,000 L"], 1,
   "100 × 1 × 0.8 = 80 m³ = 80,000 litres", "rain", {"label": "Roof 100 m²"}),
 q("Chajje ke neeche drip mould / throating ka kaam?", ["Sundar edge", "Paani ko diwar se door girana", "Light"], 1,
   "Groove paani ko diwar pe behne se rokta hai"),
 q("Green roof ke do bade fayde?", ["Sasta + halka", "Kam heat gain + kam runoff", "Zyada light"], 1, "Insulation + paani hold karta hai"),
], "roof", {"kind": "gable"})

quiz(16, "STYLES", ("STYLE", "DETECTIVE"), "Feature dekho, era pehchano", "Kaunsa architectural style tumhara favourite hai?", "Next: Chandigarh planning quiz", [
 q("Raw exposed concrete kis movement ki pehchaan?", ["Baroque", "Brutalism", "Art Nouveau"], 1, "Béton brut = raw concrete → Brutalism"),
 q("Gothic cathedrals ki structural innovation?", ["Flying buttress", "Steel frame", "Dome"], 0, "Bahar se diwar ko support: badi stained glass windows possible"),
 q("Kis classical order ke capital pe scroll (volute) hota hai?", ["Doric", "Ionic", "Corinthian"], 1, "Ionic = scrolls; Corinthian = acanthus leaves"),
 q("Bauhaus school kahan shuru hua?", ["Paris", "Weimar, Germany", "London"], 1, "1919, Walter Gropius, Weimar"),
 q("Deconstructivism se jude architect?", ["Frank Gehry, Zaha Hadid", "Palladio", "Gaudi"], 0, "Fragmented, non-rectilinear forms"),
 q("Art Deco ki pehchaan?", ["Geometric patterns, zigzag", "Raw concrete", "Flying buttress"], 0, "Mumbai ka Marine Drive Art Deco ke liye famous"),
], "arch", {"kind": "pointed"})

quiz(17, "CHANDIGARH", ("CHANDIGARH", "PLANNING"), "Planner ki nazar se sheher", "Tumhare hisaab se Chandigarh ka plan kitna successful hai?", "Next: Construction logic quiz", [
 q("Chandigarh mein V7 roads kis ke liye hain?", ["Heavy traffic", "Pedestrians aur cycles", "Highway"], 1, "V7: green belts mein paidal aur cycle tracks"),
 q("Sector ka shopping street kaunsi V hai?", ["V2", "V4", "V6"], 1, "V4: sector ke andar market street"),
 q("Capitol Complex sheher ke kis hisse mein?", ["South", "North (head)", "Centre"], 1, "City as body: Capitol = sir, uttar mein Shivalik ke paas"),
 q("Ek Chandigarh sector roughly kitna bada?", ["400 × 600 m", "800 × 1200 m", "2 × 3 km"], 1, "~800 m × 1200 m self-contained unit"),
 q("Leisure Valley kis natural feature ke saath banaya gaya?", ["Seasonal stream / nala", "Railway", "Highway"], 0, "Natural drainage line ko green spine bana diya"),
 q("Periphery Control Act ka purpose?", ["Tax", "Sheher ke aas-paas unplanned growth rokna", "Traffic"], 1, "Green belt bachaane ke liye, 1952"),
], "plot", {"plot": "", "bldg": ""})

quiz(18, "CONSTRUCTION", ("SITE", "LOGIC"), "Site pe kya, kyun, kab", "Site visit pe tumne kya seekha?", "Next: Green building quiz", [
 q("Reinforcement pe concrete cover kyun?", ["Weight", "Corrosion + fire protection", "Shape"], 1, "Steel ko nami aur aag se bachata hai"),
 q("Normal slab (span ≤ 4.5 m) ke props kitne din baad hatate hain?", ["1 din", "7 din", "28 din"], 1, "IS 456 guideline: 7 din (OPC)"),
 q("Expansion joint kyun dete hain?", ["Decoration", "Thermal movement ke cracks se bachne", "Paani ke liye"], 1, "Lambi buildings garmi-sardi mein phailti-sikudti hain"),
 q("Concrete mein honeycombing ka main kaaran?", ["Zyada cement", "Poor compaction", "Zyada curing"], 1, "Vibrator na chalana → hawa ke pockets"),
 q("Lap length kya hai?", ["Bar ki total length", "Do bars ka overlap jo force transfer kare", "Slab ki moti"], 1, "Overlap se force ek bar se doosre mein jaata hai"),
 q("Plinth beam ka kaam?", ["Sirf sundar", "Columns ko baandhna + differential settlement rokna", "Paani"], 1, "Ground level pe frame ko tie karta hai"),
], "beam_udl", {"label": "", "span": ""})

quiz(19, "GREEN", ("GREEN", "BUILDING"), "Bina AC thanda ghar?", "Tum apne ghar mein kaunsa green idea lagaoge?", "Next: Naya season jald hi", [
 q("Long axis kis direction mein rakhein (India)?", ["North-South", "East-West", "Farak nahi"], 1, "Lambe facades north-south face karein: kam west sun", "compass", {"hl": "NS"}),
 q("Wind tower (badgir) kaise kaam karta hai?", ["Fan se", "Upar ki hawa pakad ke andar + stack effect", "Paani se"], 1, "Traditional passive cooling: Iran se Rajasthan tak"),
 q("Trombe wall kis climate ke liye?", ["Thanda (sun se heat store)", "Garam humid", "Kahi nahi"], 0, "Glass ke peeche mass wall din mein heat store, raat ko deti hai", "wall"),
 q("Earth-air tunnel kis cheez pe chalta hai?", ["Zameen ke neeche stable temperature", "Solar panel", "Barf"], 0, "Kuch meter neeche saal bhar lagbhag same temperature"),
 q("Low-E glass kya karta hai?", ["Dark karta hai", "Light aane deta hai, heat (IR) reflect", "Toot ta nahi"], 1, "Visible light pass, infrared heat control"),
 q("GRIHA rating kis desh ka system hai?", ["USA", "India", "UK"], 1, "TERI + MNRE ka Indian green rating"),
], "sun", {"alt": 55, "oh": 120, "label": ""})

json.dump(Q, open("/home/claude/q3/bank.json", "w"), indent=1, ensure_ascii=False)
print(len(Q), sum(len(x["qs"]) for x in Q))
