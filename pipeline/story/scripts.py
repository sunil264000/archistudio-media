import json
# each line: (roman subtitle, devanagari/hinglish for TTS, highlight words)
S = {}
S["cd02"] = dict(series="CHANDIGARH DECODED", ep=2, title="Pehla plan kiska tha?", lines=[
 ("Chandigarh ka pehla plan, Le Corbusier ne nahi banaya tha.", "चंडीगढ़ का पहला plan, Le Corbusier ने नहीं बनाया था।", ["nahi"]),
 ("1950 mein ye kaam mila American planner Albert Mayer ko.", "उन्नीस सौ पचास में ये काम मिला American planner, Albert Mayer को।", ["Albert", "Mayer"]),
 ("Saath the Polish architect, Matthew Nowicki.", "साथ थे Polish architect, Matthew Nowicki।", ["Matthew", "Nowicki."]),
 ("Unka plan tha fan-shaped... patte jaisa phaila hua,", "उनका plan था fan-shaped... पत्ते जैसा फैला हुआ,", ["fan-shaped..."]),
 ("curved sadkein aur superblocks, do nadiyon ke beech.", "curved सड़कें, और superblocks, दो नदियों के बीच।", ["superblocks,"]),
 ("Par 1950 mein Nowicki ek plane crash mein chal base.", "पर उन्नीस सौ पचास में, Nowicki एक plane crash में चल बसे।", ["plane", "crash"]),
 ("Mayer ne project chhod diya.", "Mayer ने project छोड़ दिया।", []),
 ("1951 mein aaye Le Corbusier.", "उन्नीस सौ इक्यावन में आए Le Corbusier।", ["Le", "Corbusier."]),
 ("Unhone Capitol aur City Centre jaise bade hisse rakhe,", "उन्होंने Capitol, और City Centre जैसे बड़े हिस्से रखे,", ["Capitol"]),
 ("par curves ko seedha kar diya... grid.", "पर curves को सीधा कर दिया... grid।", ["grid."]),
 ("Aaj ke sectors isi badlaav ka nateeja hain.", "आज के sectors, इसी बदलाव का नतीजा हैं।", ["sectors"]),
 ("Agle episode mein: Chandigarh ek insaan ka shareer kyun hai? Follow karo.", "अगले episode में... चंडीगढ़ एक इंसान का शरीर क्यों है? Follow करो।", ["shareer", "Follow"]),
])
S["cd03"] = dict(series="CHANDIGARH DECODED", ep=3, title="Sheher = insaan ka shareer", lines=[
 ("Chandigarh ka naksha dhyaan se dekho... ye ek insaan hai.", "चंडीगढ़ का नक्शा ध्यान से देखो... ये एक इंसान है।", ["insaan"]),
 ("Le Corbusier ne sheher ko ek shareer ki tarah socha.", "Le Corbusier ने शहर को एक शरीर की तरह सोचा।", ["shareer"]),
 ("Sabse upar, Capitol Complex... ye hai sir.", "सबसे ऊपर, Capitol Complex... ये है सिर।", ["sir."]),
 ("Beech mein Sector 17, City Centre... ye hai dil.", "बीच में Sector सत्रह, City Centre... ये है दिल।", ["dil."]),
 ("Leisure Valley aur saare greens... ye hain phephde.", "Leisure Valley, और सारे greens... ये हैं फेफड़े।", ["phephde."]),
 ("University aur cultural institutions... dimaag.", "University, और cultural institutions... दिमाग।", ["dimaag."]),
 ("Industrial Area... pet.", "Industrial Area... पेट।", ["pet."]),
 ("Aur 7 tarah ki sadkein, 7Vs... ye hain nasein, jo poore shareer mein khoon pahunchati hain.", "और सात तरह की सड़कें, यानी seven Vs... ये हैं नसें, जो पूरे शरीर में खून पहुँचाती हैं।", ["nasein,"]),
 ("Isiliye yahan har cheez apni jagah pe hai.", "इसीलिए यहाँ हर चीज़ अपनी जगह पे है।", []),
 ("Tum shareer ke kis hisse mein rehte ho? Comment karo, aur follow karo.", "तुम शरीर के किस हिस्से में रहते हो? Comment करो, और follow करो।", ["Comment", "follow"]),
])
S["cd04"] = dict(series="CHANDIGARH DECODED", ep=4, title="Ek sector, ek chhota sheher", lines=[
 ("Chandigarh ka har sector, apne aap mein ek chhota sheher hai.", "चंडीगढ़ का हर sector, अपने आप में एक छोटा शहर है।", ["chhota", "sheher"]),
 ("Size: lagbhag 800 meter by 1200 meter.", "Size... लगभग आठ सौ meter, बाय बारह सौ meter।", ["800", "1200"]),
 ("Kyun? Taaki school, market aur park, das minute ki paidal doori pe hon.", "क्यों? ताकि school, market और park, दस minute की पैदल दूरी पे हों।", ["das", "minute"]),
 ("Sector introvert hai: koi ghar bahar ki tez sadak pe nahi khulta.", "Sector introvert है... कोई घर बाहर की तेज़ सड़क पे नहीं खुलता।", ["introvert"]),
 ("Gaadi andar sirf chaar jagah se aa sakti hai.", "गाड़ी अंदर सिर्फ़ चार जगह से आ सकती है।", ["chaar"]),
 ("Beech se shopping street guzarti hai, aur green belt sector ko cheerti hai.", "बीच से shopping street गुज़रती है, और green belt sector को चीरती है।", ["green", "belt"]),
 ("Population plan thi: 3,000 se 20,000 tak.", "Population plan थी... तीन हज़ार से बीस हज़ार तक।", ["3,000", "20,000"]),
 ("Isi ek module ko copy karke poora sheher bana.", "इसी एक module को copy करके, पूरा शहर बना।", ["module"]),
 ("Next: Sector 13 kahan gaya? Follow karo.", "Next... Sector तेरह कहाँ गया? Follow करो।", ["13", "Follow"]),
])
S["cd05"] = dict(series="CHANDIGARH DECODED", ep=5, title="Sector 13 kahan gaya?", lines=[
 ("Chandigarh mein Sector 12 hai, 14 hai... par 13?", "चंडीगढ़ में Sector बारह है, चौदह है... पर तेरह?", ["13?"]),
 ("Dashkon tak, Sector 13 tha hi nahi.", "दशकों तक, Sector तेरह था ही नहीं।", ["nahi."]),
 ("Sabse famous kahani: 13 ko unlucky maana gaya, isliye chhod diya.", "सबसे famous कहानी... तेरह को unlucky माना गया, इसलिए छोड़ दिया।", ["unlucky"]),
 ("Par kuch reports kehti hain, 13 ke liye sahi jagah hi nahi bachi thi.", "पर कुछ reports कहती हैं, तेरह के लिए सही जगह ही नहीं बची थी।", ["jagah"]),
 ("Aur ek mazedaar pattern: aamne-saamne ke sectors ka total 13 ya uska multiple. Jaise 2 aur 11.", "और एक मज़ेदार pattern... आमने-सामने के sectors का total, तेरह या उसका multiple। जैसे दो और ग्यारह।", ["13", "2", "11."]),
 ("Phir aaya saal 2020.", "फिर आया साल दो हज़ार बीस।", ["2020."]),
 ("Mani Majra ko officially naam mila: Sector 13.", "मनी माजरा को officially नाम मिला... Sector तेरह।", ["Sector", "13."]),
 ("Yaani Sector 13 ab hai... bas grid ke bahar.", "यानी Sector तेरह अब है... बस grid के बाहर।", ["grid"]),
 ("Tumhe kaunsi kahani sach lagti hai? Comment karo.", "तुम्हें कौन सी कहानी सच लगती है? Comment करो।", ["Comment"]),
])
S["cd06"] = dict(series="CHANDIGARH DECODED", ep=6, title="V1 se V7: sadkon ki rank", lines=[
 ("Chandigarh mein sadkon ki bhi rank hoti hai.", "चंडीगढ़ में सड़कों की भी rank होती है।", ["rank"]),
 ("Le Corbusier ne banaye 7 Vs: saat tarah ki sadkein.", "Le Corbusier ने बनाए seven Vs... सात तरह की सड़कें।", ["7", "Vs:"]),
 ("V1: doosre shehron se jodne wali fast sadkein.", "V one... दूसरे शहरों से जोड़ने वाली fast सड़कें।", ["V1:"]),
 ("V2: badi avenues, jaise Madhya Marg.", "V two... बड़ी avenues, जैसे मध्य मार्ग।", ["V2:"]),
 ("V3: sectors ke chaaron taraf fast traffic. Inpe koi ghar nahi khulta.", "V three... sectors के चारों तरफ़ fast traffic। इनपे कोई घर नहीं खुलता।", ["V3:"]),
 ("V4: sector ke beech se shopping street.", "V four... sector के बीच से shopping street।", ["V4:"]),
 ("V5: sector ke andar ghoomti sadak.", "V five... sector के अंदर घूमती सड़क।", ["V5:"]),
 ("V6: seedha ghar ke darwaze tak.", "V six... सीधा घर के दरवाज़े तक।", ["V6:"]),
 ("Aur V7: green belt mein paidal aur cycle ke raaste.", "और V seven... green belt में पैदल और cycle के रास्ते।", ["V7:"]),
 ("Baad mein cycle track ke liye V8 bhi juda.", "बाद में cycle track के लिए, V eight भी जुड़ा।", ["V8"]),
 ("Aaj tum kaunsi V pe chale? Comment karo.", "आज तुम कौन सी V पे चले? Comment करो।", ["Comment"]),
])
S["cd07"] = dict(series="CHANDIGARH DECODED", ep=7, title="Sukhna insaan ne banayi", lines=[
 ("Chandigarh ki sabse famous jheel... natural nahi hai.", "चंडीगढ़ की सबसे famous झील... natural नहीं है।", ["natural", "nahi"]),
 ("1958 mein Shivalik se aane wali barsaati nadi, Sukhna Choe, ko dam kiya gaya.", "उन्नीस सौ अट्ठावन में, शिवालिक से आने वाली बरसाती नदी, सुखना चो, को dam किया गया।", ["1958", "dam"]),
 ("Plan kiya Le Corbusier aur Chief Engineer P L Varma ne.", "Plan किया Le Corbusier, और Chief Engineer P L वर्मा ने।", ["Le", "Corbusier"]),
 ("Size: lagbhag 3 square kilometre.", "Size... लगभग तीन square kilometre।", ["3"]),
 ("Corbusier ki shart: motorboat nahi, dam ke upar gaadi nahi. Sirf sukoon.", "Corbusier की शर्त... motorboat नहीं, dam के ऊपर गाड़ी नहीं। सिर्फ़ सुकून।", ["sukoon."]),
 ("Par dikkat aayi: silt. Pahadon se mitti lake mein bharne lagi.", "पर दिक्कत आई... silt। पहाड़ों से मिट्टी lake में भरने लगी।", ["silt."]),
 ("1974 mein choe ka raasta mod diya gaya.", "उन्नीस सौ चौहत्तर में, चो का रास्ता मोड़ दिया गया।", ["1974"]),
 ("Phir bhi 2016 tak, paani wala hissa lagbhag 1.3 square km reh gaya.", "फिर भी दो हज़ार सोलह तक, पानी वाला हिस्सा लगभग एक दशमलव तीन square kilometre रह गया।", ["1.3"]),
 ("Sukhna ko bachane ke liye tum kya karoge? Comment karo.", "सुखना को बचाने के लिए तुम क्या करोगे? Comment करो।", ["Comment"]),
])
S["ae01"] = dict(series="ARCHITECTURE EXPLAINED", ep=1, title="Load path", lines=[
 ("Building khadi kaise rehti hai? Load ka raasta follow karo.", "Building खड़ी कैसे रहती है? Load का रास्ता follow करो।", ["Load"]),
 ("Tum, furniture, sab ka wazan pehle slab pe aata hai.", "तुम, furniture, सब का वज़न, पहले slab पे आता है।", ["slab"]),
 ("Slab ye load beams ko deta hai.", "Slab ये load, beams को देता है।", ["beams"]),
 ("Beams load columns ko dete hain.", "Beams, load columns को देते हैं।", ["columns"]),
 ("Columns use neeche footing tak le jaate hain.", "Columns उसे नीचे footing तक ले जाते हैं।", ["footing"]),
 ("Aur footing load ko mitti mein phaila deti hai.", "और footing, load को मिट्टी में फैला देती है।", ["mitti"]),
 ("Isko kehte hain: load path.", "इसको कहते हैं... load path।", ["load", "path."]),
 ("Ek bhi kadi kamzor, to poori building khatre mein.", "एक भी कड़ी कमज़ोर, तो पूरी building ख़तरे में।", ["khatre"]),
 ("Isiliye bina engineer ke column hatana, sabse badi galti hai.", "इसीलिए बिना engineer के column हटाना, सबसे बड़ी गलती है।", ["galti"]),
 ("Next: beam gehre kyun hote hain? Follow karo.", "Next... beam गहरे क्यों होते हैं? Follow करो।", ["Follow"]),
])
S["ae02"] = dict(series="ARCHITECTURE EXPLAINED", ep=2, title="Beam gehra kyun?", lines=[
 ("Beam hamesha gehra kyun hota hai, chauda kyun nahi?", "Beam हमेशा गहरा क्यों होता है, चौड़ा क्यों नहीं?", ["gehra"]),
 ("Raaz hai ek formula: I = b d³ / 12.", "राज़ है एक formula... I बराबर b, d cube, by बारह।", ["I", "="]),
 ("b hai chaudai, d hai gehrai.", "b है चौड़ाई, d है गहराई।", ["b", "d"]),
 ("Chaudai double karo: stiffness sirf double.", "चौड़ाई double करो... stiffness सिर्फ़ double।", ["double."]),
 ("Gehrai double karo: stiffness aath guna!", "गहराई double करो... stiffness आठ गुना!", ["aath", "guna!"]),
 ("Isiliye utne hi concrete mein, gehra beam kam jhukta hai.", "इसीलिए उतने ही concrete में, गहरा beam कम झुकता है।", ["kam"]),
 ("Ek scale ko flat rakh ke dabao, jhuk jaayega. Khada karke dabao, nahi jhukega.", "एक scale को flat रख के दबाओ, झुक जाएगा। खड़ा करके दबाओ, नहीं झुकेगा।", ["Khada"]),
 ("Try karo aur comment mein batao!", "Try करो, और comment में बताओ!", ["comment"]),
])
S["ae03"] = dict(series="ARCHITECTURE EXPLAINED", ep=3, title="Cantilever ka steel", lines=[
 ("Balcony mein steel neeche daala... aur crack aa gaya. Kyun?", "Balcony में steel नीचे डाला... और crack आ गया। क्यों?", ["crack"]),
 ("Normal beam neeche ki taraf jhukta hai, tension neeche hoti hai.", "Normal beam नीचे की तरफ़ झुकता है, tension नीचे होती है।", ["neeche"]),
 ("Par cantilever ek taraf se bandha hai, aur upar se khinchta hai.", "पर cantilever एक तरफ़ से बँधा है, और ऊपर से खिंचता है।", ["upar"]),
 ("Isliye cantilever mein main steel upar, top mein lagta hai.", "इसलिए cantilever में main steel ऊपर, top में लगता है।", ["top"]),
 ("Aur use support ke andar tak achhe se anchor karna padta hai.", "और उसे support के अंदर तक, अच्छे से anchor करना पड़ता है।", ["anchor"]),
 ("Site pe ye galti hoti hai, isliye architect ko pata hona chahiye.", "Site पे ये गलती होती है, इसलिए architect को पता होना चाहिए।", ["architect"]),
 ("Next: seedhi ka formula. Follow karo.", "Next... सीढ़ी का formula। Follow करो।", ["Follow"]),
])
S["ae04"] = dict(series="ARCHITECTURE EXPLAINED", ep=4, title="Seedhi ka formula", lines=[
 ("Kuch seedhiyan chadhte hi thaka deti hain. Galti design ki hai.", "कुछ सीढ़ियाँ चढ़ते ही थका देती हैं। गलती design की है।", ["design"]),
 ("Formula: 2 riser + 1 tread, lagbhag 600 se 630 mm.", "Formula... दो riser, plus एक tread, लगभग छह सौ से छह सौ तीस mm।", ["600", "630"]),
 ("Ye hamare ek normal kadam ke barabar hai.", "ये हमारे एक normal क़दम के बराबर है।", ["kadam"]),
 ("Riser 150, tread 300: 2 × 150 + 300 = 600. Perfect.", "Riser डेढ़ सौ, tread तीन सौ... दो गुना डेढ़ सौ, plus तीन सौ, छह सौ। Perfect।", ["Perfect."]),
 ("Riser 200, tread 200? 600 to aaya, par seedhi bahut steep.", "Riser दो सौ, tread दो सौ? छह सौ तो आया, पर सीढ़ी बहुत steep।", ["steep."]),
 ("Isiliye NBC residential mein riser max 190 mm, tread min 250 mm.", "इसीलिए NBC, residential में riser maximum एक सौ नब्बे mm, और tread कम से कम दो सौ पचास mm देता है।", ["190", "250"]),
 ("Apne ghar ki seedhi naapo aur comment karo!", "अपने घर की सीढ़ी नापो, और comment करो!", ["comment"]),
])
S["ae05"] = dict(series="ARCHITECTURE EXPLAINED", ep=5, title="Brick bonds", lines=[
 ("Diwar mein eentein random nahi lagti. Pattern hota hai: bond.", "दीवार में ईंटें random नहीं लगतीं। Pattern होता है... bond।", ["bond."]),
 ("English bond: ek course headers, agla course stretchers.", "English bond... एक course headers, अगला course stretchers।", ["English"]),
 ("Load bearing walls ke liye sabse strong maana jaata hai.", "Load bearing walls के लिए, सबसे strong माना जाता है।", ["strong"]),
 ("Flemish bond: har course mein header aur stretcher baari baari.", "Flemish bond... हर course में header और stretcher, बारी बारी।", ["Flemish"]),
 ("Bahar se zyada sundar dikhta hai.", "बाहर से ज़्यादा सुंदर दिखता है।", ["sundar"]),
 ("Stretcher bond: sirf lambi side. Half brick partition ke liye.", "Stretcher bond... सिर्फ़ लंबी side। Half brick partition के लिए।", ["Stretcher"]),
 ("Aur Laurie Baker ka rat-trap bond: kam eent, andar cavity, behtar insulation.", "और Laurie Baker का rat-trap bond... कम ईंट, अंदर cavity, बेहतर insulation।", ["rat-trap"]),
 ("Tumhare ghar mein kaunsa bond hai? Comment karo.", "तुम्हारे घर में कौन सा bond है? Comment करो।", ["Comment"]),
])

S["cd08"] = dict(series="CHANDIGARH DECODED", ep=8, title="Rock Garden ki kahani", lines=[
 ("Chandigarh ka ek garden, poora kachre se bana hai.", "चंडीगढ़ का एक garden... पूरा कचरे से बना है।", ["kachre"]),
 ("1957 mein road inspector Nek Chand ne chupke se kaam shuru kiya.", "उन्नीस सौ सत्तावन में, road inspector नेक चंद ने चुपके से काम शुरू किया।", ["Nek", "Chand"]),
 ("Toote tiles, choodiyan, sink, plug... sab shehar ka kachra.", "टूटे tiles, चूड़ियाँ, sink, plug... सब शहर का कचरा।", ["kachra."]),
 ("Jagah thi forest buffer, jahan kuch bhi banana mana tha.", "जगह थी forest buffer... जहाँ कुछ भी बनाना मना था।", ["mana"]),
 ("Aur 18 saal tak kisi ko pata nahi chala.", "और अठारह साल तक, किसी को पता नहीं चला।", ["18", "saal"]),
 ("1975 mein pakda gaya, tab tak ye 12 acre ka ho chuka tha.", "उन्नीस सौ पचहत्तर में पकड़ा गया... तब तक ये बारह acre का हो चुका था।", ["12", "acre"]),
 ("Todne ki baat hui, par logon ne saath diya. 1976 mein public ke liye khula.", "तोड़ने की बात हुई, पर लोगों ने साथ दिया। उन्नीस सौ छिहत्तर में public के लिए खुला।", ["1976"]),
 ("Aaj ye lagbhag 40 acre mein hai, hazaaron sculptures ke saath.", "आज ये लगभग चालीस acre में है, हज़ारों sculptures के साथ।", ["40", "acre"]),
 ("Kachra bhi material hai, agar designer ki nazar ho.", "कचरा भी material है... अगर designer की नज़र हो।", ["material"]),
])
S["cd09"] = dict(series="CHANDIGARH DECODED", ep=9, title="Capitol Complex UNESCO", lines=[
 ("Chandigarh ki ek jagah, duniya ki heritage list mein hai.", "चंडीगढ़ की एक जगह, दुनिया की heritage list में है।", ["heritage"]),
 ("Sector 1, Capitol Complex. Sheher ka sir, Shivalik ke saamne.", "Sector एक... Capitol Complex। शहर का सिर, शिवालिक के सामने।", ["sir,"]),
 ("Teen buildings: High Court, Secretariat aur Vidhan Sabha.", "तीन buildings... High Court, Secretariat, और विधान सभा।", ["Teen"]),
 ("Saath mein Open Hand, Tower of Shadows aur Geometric Hill.", "साथ में Open Hand, Tower of Shadows, और Geometric Hill।", ["Open", "Hand,"]),
 ("Open Hand ka sandesh: dene ke liye khula, lene ke liye khula.", "Open Hand का संदेश... देने के लिए खुला, लेने के लिए खुला।", ["khula,"]),
 ("Upar ka dhaatu ka haath hawa ke saath ghoomta hai.", "ऊपर का धातु का हाथ, हवा के साथ घूमता है।", ["ghoomta"]),
 ("Raw concrete, bade sunshades, aur dhoop se bachne wala design.", "Raw concrete, बड़े sunshades, और धूप से बचने वाला design।", ["Raw", "concrete,"]),
 ("2016 mein UNESCO ne ise World Heritage Site banaya.", "दो हज़ार सोलह में, UNESCO ने इसे World Heritage Site बनाया।", ["UNESCO", "2016"]),
 ("Next: Sector 17, sheher ka dil. Follow karo.", "Next... Sector सत्रह, शहर का दिल। Follow करो।", ["17,", "Follow"]),
])
S["cd10"] = dict(series="CHANDIGARH DECODED", ep=10, title="Sector 17 pedestrian paradise", lines=[
 ("Chandigarh ke beech ek jagah, jahan gaadi allowed nahi.", "चंडीगढ़ के बीच एक जगह... जहाँ गाड़ी allowed नहीं।", ["gaadi", "nahi."]),
 ("Sector 17, City Centre. Plan mein ye sheher ka dil hai.", "Sector सत्रह, City Centre। Plan में ये शहर का दिल है।", ["dil"]),
 ("Le Corbusier ne ise kaha: pedestrians ka paradise.", "Le Corbusier ने इसे कहा... pedestrians का paradise।", ["paradise."]),
 ("Badi sadkein iske bahar ghoomti hain, andar sirf paidal.", "बड़ी सड़कें इसके बाहर घूमती हैं... अंदर सिर्फ़ पैदल।", ["paidal."]),
 ("Chaaron taraf concrete blocks, beech mein khula plaza.", "चारों तरफ़ concrete blocks... बीच में खुला plaza।", ["plaza."]),
 ("Corridors ki chhaya dhoop rokti hai, hawa chalti rehti hai.", "Corridors की छाया धूप रोकती है, हवा चलती रहती है।", ["chhaya"]),
 ("Gaadiyan bahar parking mein, plaza sirf logon ke liye.", "गाड़ियाँ बाहर parking में... plaza सिर्फ़ लोगों के लिए।", ["logon"]),
 ("Shopping, offices, cinema aur bus stand, sab paas paas.", "Shopping, offices, cinema और bus stand... सब पास पास।", ["paas"]),
 ("Sector 17 mein tumhari favourite jagah? Comment karo.", "Sector सत्रह में तुम्हारी favourite जगह? Comment करो।", ["Comment"]),
])
S["ae06"] = dict(series="ARCHITECTURE EXPLAINED", ep=6, title="Lintel ka kaam", lines=[
 ("Har darwaze aur khidki ke upar, ek chhupa hua beam hota hai.", "हर दरवाज़े और खिड़की के ऊपर, एक छुपा हुआ beam होता है।", ["beam"]),
 ("Naam hai lintel.", "नाम है... lintel।", ["lintel."]),
 ("Opening ke upar ki eentein khud hawa mein nahi ruk sakti.", "Opening के ऊपर की ईंटें, खुद हवा में नहीं रुक सकतीं।", ["hawa"]),
 ("Lintel ye load uthata hai, aur dono taraf ki diwar pe daal deta hai.", "Lintel ये load उठाता है, और दोनों तरफ़ की दीवार पे डाल देता है।", ["dono", "taraf"]),
 ("Bearing: har side kam se kam 150 mm, ya lintel ki depth, jo zyada ho.", "Bearing... हर side कम से कम डेढ़ सौ mm, या lintel की depth, जो ज़्यादा हो।", ["150", "mm,"]),
 ("Ab twist: diwar ka load 60 degree ke triangle mein aata hai.", "अब twist... दीवार का load, साठ degree के triangle में आता है।", ["60", "triangle"]),
 ("Baaki load arching action se bagal ki diwar le leti hai.", "बाकी load, arching action से बगल की दीवार ले लेती है।", ["arching"]),
 ("Isliye lintel sirf triangle ka weight design karta hai.", "इसलिए lintel सिर्फ़ triangle का weight design करता है।", ["triangle"]),
 ("Next: chhajja kitna bahar nikle? Follow karo.", "Next... छज्जा कितना बाहर निकले? Follow करो।", ["chhajja", "Follow"]),
])
S["ae07"] = dict(series="ARCHITECTURE EXPLAINED", ep=7, title="Chhajja ka formula", lines=[
 ("Chhajja kitna bahar nikle, ye guess nahi, geometry hai.", "छज्जा कितना बाहर निकले... ये guess नहीं, geometry है।", ["geometry"]),
 ("Garmi mein sooraj upar hota hai, sardi mein neeche.", "गर्मी में सूरज ऊपर होता है, सर्दी में नीचे।", ["upar", "neeche."]),
 ("Sahi chhajja garmi ki dhoop rokta hai, sardi ki dhoop andar aane deta hai.", "सही छज्जा गर्मी की धूप रोकता है... सर्दी की धूप अंदर आने देता है।", ["rokta", "andar"]),
 ("Formula: projection = khidki ki height, divide by tan of sun angle.", "Formula... projection बराबर, खिड़की की height, divide by tan of sun angle।", ["tan"]),
 ("1.5 meter khidki, sun angle 60 degree.", "डेढ़ meter खिड़की... sun angle साठ degree।", ["1.5", "60"]),
 ("1.5 divide by 1.73: lagbhag 0.87 meter ka chhajja.", "डेढ़ divide by एक दशमलव सात तीन... लगभग शून्य दशमलव आठ सात meter का छज्जा।", ["0.87"]),
 ("South facade pe ye sabse achha kaam karta hai.", "South facade पे ये सबसे अच्छा काम करता है।", ["South"]),
 ("East aur west pe sooraj neecha aata hai, wahan vertical fins lagao.", "East और west पे सूरज नीचा आता है... वहाँ vertical fins लगाओ।", ["vertical", "fins"]),
 ("Next: diwar mein seelan kyun? Follow karo.", "Next... दीवार में सीलन क्यों? Follow करो।", ["seelan", "Follow"]),
])
S["ae08"] = dict(series="ARCHITECTURE EXPLAINED", ep=8, title="DPC aur seelan", lines=[
 ("Neeche wali diwar pe seelan aur paint ukhad raha hai? Wajah zameen hai.", "नीचे वाली दीवार पे सीलन, और paint उखड़ रहा है? वजह ज़मीन है।", ["seelan", "zameen"]),
 ("Mitti ka paani capillary action se eenton mein upar chadhta hai.", "मिट्टी का पानी, capillary action से ईंटों में ऊपर चढ़ता है।", ["capillary"]),
 ("Isse rokne ke liye: DPC, damp proof course.", "इसे रोकने के लिए... DPC, damp proof course।", ["DPC,"]),
 ("Plinth level pe, poori diwar ke across ek waterproof layer.", "Plinth level पे, पूरी दीवार के across, एक waterproof layer।", ["Plinth"]),
 ("Aksar 40 mm concrete, waterproofing compound ke saath, upar bitumen.", "अक्सर चालीस mm concrete, waterproofing compound के साथ... ऊपर bitumen।", ["40", "mm"]),
 ("Ye layer continuous honi chahiye, kahin se tooti nahi.", "ये layer continuous होनी चाहिए... कहीं से टूटी नहीं।", ["continuous"]),
 ("Ek gap, aur paani wahin se upar aa jayega.", "एक gap, और पानी वहीं से ऊपर आ जाएगा।", ["gap,"]),
 ("Aur plaster DPC ke upar se neeche tak na jaaye, warna paani bypass kar lega.", "और plaster, DPC के ऊपर से नीचे तक न जाए... वरना पानी bypass कर लेगा।", ["bypass"]),
 ("Next: building mein gap kyun chhodte hain? Follow karo.", "Next... building में gap क्यों छोड़ते हैं? Follow करो।", ["gap", "Follow"]),
])
S["ae09"] = dict(series="ARCHITECTURE EXPLAINED", ep=9, title="Expansion joint", lines=[
 ("Lambi building ke beech, jaan boojh ke ek gap chhoda jaata hai.", "लंबी building के बीच, जान बूझ के एक gap छोड़ा जाता है।", ["gap"]),
 ("Kyunki concrete garmi mein phailta hai, sardi mein sikudta hai.", "क्योंकि concrete गर्मी में फैलता है, सर्दी में सिकुड़ता है।", ["phailta", "sikudta"]),
 ("Roko, to wo crack bana ke apni jagah khud bana lega.", "रोको, तो वो crack बना के, अपनी जगह खुद बना लेगा।", ["crack"]),
 ("IS 456: aam taur pe 45 meter se lambi building mein expansion joint.", "IS चार सौ छप्पन... आम तौर पे पैंतालीस meter से लंबी building में expansion joint।", ["45", "meter"]),
 ("Joint superstructure ko poori height mein do hisson mein kaat deta hai.", "Joint, superstructure को पूरी height में दो हिस्सों में काट देता है।", ["poori", "height"]),
 ("Gap mein filler, upar sealant, taaki paani andar na aaye.", "Gap में filler, ऊपर sealant... ताकि पानी अंदर न आए।", ["sealant,"]),
 ("Ab dono hisse aaram se phail aur sikud sakte hain.", "अब दोनों हिस्से, आराम से फैल और सिकुड़ सकते हैं।", ["aaram"]),
 ("Crack ab problem nahi, design ka hissa hai.", "Crack अब problem नहीं... design का हिस्सा है।", ["design"]),
 ("Tumne kabhi building mein ye joint dekha? Comment karo.", "तुमने कभी building में ये joint देखा? Comment करो।", ["Comment"]),
])

json.dump(S, open("/home/claude/story/scripts.json", "w"), ensure_ascii=False, indent=1)
for k, v in S.items():
    txt = "\n\n".join(l[1] for l in v["lines"]); print(k, len(txt))
print(sum(len("\n\n".join(l[1] for l in v["lines"])) for v in S.values()))

# ===== Batch 3 (Starter plan, 2026-12-08): varied lengths 15-45 s =====
S["db01"] = dict(series="DRAWING BASICS", ep=1, title="Floor plan kya hota hai?", lines=[
 ("Floor plan ek photo nahi hai... ye ek cut hai.", "[intrigued] Floor plan एक photo नहीं है... ये एक cut है।", ["cut"]),
 ("Socho, building ko lagbhag 1.2 meter ki height pe aadha kaat diya.", "सोचो, building को लगभग एक point दो meter की height पे, आड़ा काट दिया।", ["1.2", "meter"]),
 ("Upar ka hissa hatao, aur seedha upar se neeche dekho.", "ऊपर का हिस्सा हटाओ, और सीधा ऊपर से नीचे देखो।", ["upar"]),
 ("Jo diwarein kati, wo moti line mein dikhti hain.", "जो दीवारें कटीं, वो मोटी line में दिखती हैं।", ["moti"]),
 ("Darwaze, khidkiyan, furniture... sab apni asli jagah pe.", "दरवाज़े, खिड़कियाँ, furniture... सब अपनी असली जगह पे।", ["furniture..."]),
 ("Plan batata hai: kamra kahan, kitna bada, aur aana-jaana kaise.", "Plan बताता है: कमरा कहाँ, कितना बड़ा, और आना जाना कैसे।", ["kitna", "bada,"]),
 ("Kal: section. Building ko khada kaatenge. Follow karo.", "[warm] कल: section... building को खड़ा काटेंगे। Follow करो।", ["section."]),
])
S["db02"] = dict(series="DRAWING BASICS", ep=2, title="Section: kaato aur dekho", lines=[
 ("Plan upar se dikhata hai. Section... andar se.", "[intrigued] Plan ऊपर से दिखाता है। Section... अंदर से।", ["andar"]),
 ("Building ko upar se neeche tak, khada kaat do.", "Building को ऊपर से नीचे तक, खड़ा काट दो।", ["khada"]),
 ("Plan pe ek line hoti hai: A-A. Wahi cut ka raasta hai.", "Plan पे एक line होती है: A A... वही cut का रास्ता है।", ["A-A."]),
 ("Teer batata hai, tum kis taraf dekh rahe ho.", "तीर बताता है, तुम किस तरफ़ देख रहे हो।", ["Teer"]),
 ("Jo kata: slab, diwar, beam... moti line aur hatch.", "जो कटा: slab, दीवार, beam... मोटी line और hatch।", ["hatch."]),
 ("Jo peeche dikh raha hai, wo patli line mein.", "जो पीछे दिख रहा है, वो पतली line में।", ["patli"]),
 ("Section se milti hain heights, floor levels, seedhi aur roof.", "Section से मिलती हैं heights, floor levels, सीढ़ी और roof।", ["heights,"]),
 ("Plan batata hai kitna chauda. Section batata hai kitna ooncha.", "Plan बताता है कितना चौड़ा। Section बताता है... कितना ऊँचा।", ["ooncha."]),
 ("Kal: elevation, building ka chehra. Follow karo.", "[warm] कल: elevation... building का चेहरा। Follow करो।", ["elevation,"]),
])
S["db03"] = dict(series="DRAWING BASICS", ep=3, title="Elevation: building ka chehra", lines=[
 ("Elevation matlab building ka chehra... seedha saamne se.", "[intrigued] Elevation मतलब building का चेहरा... सीधा सामने से।", ["chehra..."]),
 ("Koi perspective nahi. Door ki cheez chhoti nahi hoti.", "कोई perspective नहीं। दूर की चीज़ छोटी नहीं होती।", ["perspective."]),
 ("Har cheez asli naap mein, scale ke saath.", "हर चीज़ असली नाप में, scale के साथ।", ["scale"]),
 ("Front, rear, left, right: chaar elevation, chaar chehre.", "Front, rear, left, right... चार elevation, चार चेहरे।", ["chaar"]),
 ("Kal: line weights ka raaz. Follow karo.", "[warm] कल: line weights का राज़। Follow करो।", ["raaz."]),
])
S["db04"] = dict(series="DRAWING BASICS", ep=4, title="Line weights ka raaz", lines=[
 ("Ek hi drawing... par lines alag-alag moti kyun?", "[curious] एक ही drawing... पर lines अलग अलग मोटी क्यों?", ["moti"]),
 ("Kyunki motai batati hai: kya kata, kya sirf dikh raha.", "क्योंकि मोटाई बताती है: क्या कटा, क्या सिर्फ़ दिख रहा।", ["motai"]),
 ("Sabse moti line: jo cut hua. Diwarein, slab.", "सबसे मोटी line: जो cut हुआ। दीवारें, slab।", ["cut"]),
 ("Medium line: jo cut ke peeche dikh raha hai.", "Medium line: जो cut के पीछे दिख रहा है।", ["Medium"]),
 ("Patli line: dimensions aur hatching.", "पतली line: dimensions और hatching।", ["Patli"]),
 ("Dashed line: jo chhupa hai ya upar hai. Jaise beam, ya loft.", "Dashed line: जो छुपा है, या ऊपर है। जैसे beam, या loft।", ["Dashed"]),
 ("Sab ek jaisi? Drawing flat ho jaati hai, padhi nahi jaati.", "सब एक जैसी? Drawing flat हो जाती है... पढ़ी नहीं जाती।", ["flat"]),
 ("Agli sheet pe try karo, fark khud dikhega. Follow karo.", "[warm] अगली sheet पे try करो, फ़र्क खुद दिखेगा। Follow करो।", ["fark"]),
])
S["db05"] = dict(series="DRAWING BASICS", ep=5, title="1:100 ka matlab", lines=[
 ("1:100 ka matlab? Drawing ka 1 cm, asli mein 1 meter.", "[curious] एक बटा सौ का मतलब? Drawing का एक centimetre, असली में एक meter।", ["1", "meter."]),
 ("10 meter lambi diwar? Paper pe sirf 10 cm.", "दस meter लंबी दीवार? Paper पे सिर्फ़ दस centimetre।", ["10", "cm."]),
 ("Plan aksar 1:100 ya 1:50. Detail 1:10 ya 1:5.", "Plan अक्सर एक बटा सौ, या एक बटा पचास। Detail... एक बटा दस, या एक बटा पाँच।", ["Detail"]),
 ("Save karo, jury mein kaam aayega.", "[warm] Save करो... jury में काम आएगा।", ["Save"]),
])
S["ae10"] = dict(series="ARCHITECTURE EXPLAINED", ep=10, title="Rani ki Vav: ulta mandir", lines=[
 ("Gujarat mein ek mandir hai... jo zameen ke andar, ulta bana hai.", "[intrigued] Gujarat में एक मंदिर है... जो ज़मीन के अंदर, उल्टा बना है।", ["ulta"]),
 ("Ye hai Rani ki Vav, Patan mein. Ek stepwell.", "ये है रानी की वाव, पाटन में। एक stepwell।", ["Rani", "Vav,"]),
 ("11vi sadi mein ek raja ki yaad mein bani. Shrey jaata hai Rani Udayamati ko.", "ग्यारहवीं सदी में, एक राजा की याद में बनी। श्रेय जाता है रानी उदयमती को।", ["Udayamati."]),
 ("Design ek ulte mandir jaisa, kyunki paani ko pavitra maana gaya.", "Design एक उल्टे मंदिर जैसा... क्योंकि पानी को पवित्र माना गया।", ["pavitra"]),
 ("Saat levels mein seedhiyan neeche utarti hain, paani tak.", "सात levels में सीढ़ियाँ नीचे उतरती हैं... पानी तक।", ["Saat"]),
 ("Diwaron pe 500 se zyada badi murtiyan, aur hazaar se zyada chhoti.", "दीवारों पे पाँच सौ से ज़्यादा बड़ी मूर्तियाँ, और हज़ार से ज़्यादा छोटी।", ["500"]),
 ("Neeche dhoop nahi pahunchti, isliye wahan thandak rehti thi.", "नीचे धूप नहीं पहुँचती... इसलिए वहाँ ठंडक रहती थी।", ["thandak"]),
 ("Phir Saraswati ki baadh ne ise mitti mein dabaa diya... aur isi ne ise sadiyon tak bachaaya.", "फिर सरस्वती की बाढ़ ने इसे मिट्टी में दबा दिया... और इसी ने इसे सदियों तक बचाया।", ["bachaaya."]),
 ("2014 mein ye UNESCO World Heritage Site bani.", "दो हज़ार चौदह में ये UNESCO World Heritage Site बनी।", ["UNESCO"]),
 ("Aur haan, sau rupaye ke naye note pe bhi yahi hai. Check karo!", "[excited] और हाँ... सौ रुपये के नए note पे भी यही है। Check करो!", ["note"]),
 ("Comment karo: aur kaunsa stepwell jaante ho?", "[warm] Comment करो: और कौन सा stepwell जानते हो?", ["stepwell"]),
])
S["ae11"] = dict(series="ARCHITECTURE EXPLAINED", ep=11, title="Jaali ka jaadu", lines=[
 ("Ek patthar ki diwar, jisse roshni aati hai, hawa aati hai... par nazar nahi.", "[intrigued] एक पत्थर की दीवार, जिससे रोशनी आती है, हवा आती है... पर नज़र नहीं।", ["nazar"]),
 ("Ye hai jaali.", "ये है... जाली।", ["jaali."]),
 ("Tez dhoop chhote chhedon se guzar ke, naram roshni ban jaati hai. Glare kam.", "तेज़ धूप छोटे छेदों से गुज़र के, नरम रोशनी बन जाती है। Glare कम।", ["Glare"]),
 ("Hawa aati rehti hai, kamra band hote hue bhi saans leta hai.", "हवा आती रहती है... कमरा बंद होते हुए भी साँस लेता है।", ["saans"]),
 ("Andar wala bahar dekh sakta hai, bahar wala andar nahi. Privacy.", "अंदर वाला बाहर देख सकता है, बाहर वाला अंदर नहीं। Privacy।", ["Privacy."]),
 ("Ahmedabad ki Sidi Saiyyed masjid ki ped wali jaali, solahvi sadi ki hai.", "अहमदाबाद की सीदी सैयद मस्जिद की पेड़ वाली जाली... सोलहवीं सदी की है।", ["Sidi", "Saiyyed"]),
 ("Aaj bhi architects brick jaali aur concrete screen use karte hain.", "आज भी architects, brick जाली और concrete screen use करते हैं।", ["brick"]),
 ("Garam desh ki purani technology... aaj bhi kaam ki.", "गरम देश की पुरानी technology... आज भी काम की।", ["purani"]),
 ("Comment karo: tumhare sheher mein jaali kahan dekhi?", "[warm] Comment करो: तुम्हारे शहर में जाली कहाँ देखी?", ["jaali"]),
])

# ===== Chandigarh Decoded batch A (Ep 11-20), 2026-12-08 =====
S["cd11"] = dict(series="CHANDIGARH DECODED", ep=11, title="Open Hand: 50 ton ka ghoomta haath", lines=[
 ("Chandigarh ka symbol ek haath hai... jo hawa ke saath ghoomta hai.", "[intrigued] चंडीगढ़ का symbol एक हाथ है... जो हवा के साथ घूमता है।", ["ghoomta"]),
 ("Ye hai Open Hand. Capitol Complex, Sector 1.", "ये है Open Hand। Capitol Complex, Sector एक।", ["Open", "Hand."]),
 ("Poora monument 26 meter ooncha hai.", "पूरा monument छब्बीस meter ऊँचा है।", ["26"]),
 ("Upar ka dhaatu ka haath 14 meter ka... aur lagbhag 50 ton bhaari.", "ऊपर का धातु का हाथ चौदह meter का... और लगभग पचास टन भारी।", ["50", "ton"]),
 ("Phir bhi ise hawa mein ghoomne ke liye design kiya gaya, weather vane ki tarah.", "फिर भी इसे हवा में घूमने के लिए design किया गया... weather vane की तरह।", ["weather", "vane"]),
 ("Sandesh: dene ke liye khula haath, lene ke liye khula haath.", "संदेश: देने के लिए खुला हाथ... लेने के लिए खुला हाथ।", ["dene", "lene"]),
 ("Aaj ye Chandigarh ka official emblem hai.", "आज ये चंडीगढ़ का official emblem है।", ["emblem"]),
 ("Agli baar jaao, to dekhna haath kis taraf ghooma hai. Comment karo, dekha hai?", "[warm] अगली बार जाओ, तो देखना हाथ किस तरफ़ घूमा है। Comment करो, देखा है?", ["dekhna"]),
])
S["cd12"] = dict(series="CHANDIGARH DECODED", ep=12, title="Vidhan Sabha pe cooling tower?", lines=[
 ("Chandigarh ki Vidhan Sabha ki chhat pe... cooling tower jaisa kya hai?", "[intrigued] चंडीगढ़ की विधान सभा की छत पे... cooling tower जैसा क्या है?", ["cooling", "tower"]),
 ("Ye hai Palace of Assembly. Le Corbusier ka design, 1962 mein poora hua.", "ये है Palace of Assembly। Le Corbusier का design, उन्नीस सौ बासठ में पूरा हुआ।", ["1962"]),
 ("Andar hai gol assembly chamber... aur uske upar ye hyperbolic tower.", "अंदर है गोल assembly chamber... और उसके ऊपर ये hyperbolic tower।", ["hyperbolic"]),
 ("Iski shape power plants ke cooling towers se inspired maani jaati hai.", "इसकी shape, power plants के cooling towers से inspired मानी जाती है।", ["inspired"]),
 ("Upar skylight hai, aur roshni seedha chamber mein utarti hai.", "ऊपर skylight है... और रोशनी सीधा chamber में उतरती है।", ["skylight"]),
 ("Saamne bada portico, jiski chhat kinaron pe upar mudi hai.", "सामने बड़ा portico... जिसकी छत किनारों पे ऊपर मुड़ी है।", ["portico"]),
 ("Aur entrance pe enamel ka ek darwaza... lagbhag 25 feet ka, Paris se aaya.", "और entrance पे enamel का एक दरवाज़ा... लगभग पच्चीस feet का, Paris से आया।", ["Paris"]),
 ("Nehru ne kaha: symbols aap khud banaiye. To us pe hain nadi, ped, bail aur kachhue.", "नेहरू ने कहा: symbols आप खुद बनाइए। तो उस पे हैं नदी, पेड़, बैल और कछुए।", ["Nehru"]),
 ("2016 mein ye UNESCO World Heritage ka hissa bana.", "दो हज़ार सोलह में ये UNESCO World Heritage का हिस्सा बना।", ["UNESCO"]),
 ("Comment karo: is darwaze pe tum kaunsa symbol banate?", "[warm] Comment करो: इस दरवाज़े पे तुम कौन सा symbol बनाते?", ["symbol"]),
])
S["cd13"] = dict(series="CHANDIGARH DECODED", ep=13, title="High Court: do chhaton ka raaz", lines=[
 ("Chandigarh ka High Court... do chhaton wali building hai.", "[intrigued] चंडीगढ़ का High Court... दो छतों वाली building है।", ["do", "chhaton"]),
 ("Capitol Complex ki ye pehli building thi. January 1955 se court yahan chal raha hai.", "Capitol Complex की ये पहली building थी। जनवरी उन्नीस सौ पचपन से court यहाँ चल रहा है।", ["1955"]),
 ("Neeche offices ki chhat, aur upar ek alag chhat... chhatri jaisi.", "नीचे offices की छत, और ऊपर एक अलग छत... छतरी जैसी।", ["chhatri"]),
 ("Upar wali chhat dhoop rokti hai, aur beech ke gap se hawa guzarti hai.", "ऊपर वाली छत धूप रोकती है... और बीच के gap से हवा गुज़रती है।", ["hawa"]),
 ("Is chhatri ke neeche arches ki ek lambi line hai.", "इस छतरी के नीचे, arches की एक लंबी line है।", ["arches"]),
 ("Aur entrance pe teen vishaal pillars: laal, peela aur hara.", "और entrance पे तीन विशाल pillars: लाल, पीला और हरा।", ["laal,", "peela", "hara."]),
 ("Ye judges ke liye ek oonchi, alag entrance hai.", "ये judges के लिए एक ऊँची, अलग entrance है।", ["judges"]),
 ("Garam Punjab ke liye, Le Corbusier ka climate ka jawab.", "गरम पंजाब के लिए... Le Corbusier का climate का जवाब।", ["climate"]),
 ("Next: 254 meter lambi Secretariat. Follow karo.", "[warm] Next: दो सौ चौवन meter लंबी Secretariat। Follow करो।", ["254"]),
])
S["cd14"] = dict(series="CHANDIGARH DECODED", ep=14, title="254 meter ki building", lines=[
 ("Chandigarh ki ek building... 254 meter lambi hai.", "[intrigued] चंडीगढ़ की एक building... दो सौ चौवन meter लंबी है।", ["254"]),
 ("Ye hai Secretariat. 1953 mein bani.", "ये है Secretariat। उन्नीस सौ तिरपन में बनी।", ["Secretariat."]),
 ("42 meter oonchi, aath manzilein.", "बयालीस meter ऊँची, आठ मंज़िलें।", ["42"]),
 ("Asal mein ye chhe blocks hain, jo expansion joints se jude hain.", "असल में ये छह blocks हैं... जो expansion joints से जुड़े हैं।", ["expansion"]),
 ("Facade pe brise-soleil: concrete ke sun-breakers jo dhoop rokte hain.", "Facade पे brise soleil: concrete के sun breakers, जो धूप रोकते हैं।", ["brise-soleil:"]),
 ("Aur bahar ek bada ramp, jo upar tak le jaata hai.", "और बाहर एक बड़ा ramp... जो ऊपर तक ले जाता है।", ["ramp,"]),
 ("Punjab aur Haryana, dono ke Chief Secretary isi building mein baithte hain.", "पंजाब और हरियाणा... दोनों के Chief Secretary इसी building में बैठते हैं।", ["dono"]),
 ("Comment karo: itni lambi building aur kahan dekhi hai?", "[warm] Comment करो: इतनी लंबी building और कहाँ देखी है?", ["lambi"]),
])
S["cd15"] = dict(series="CHANDIGARH DECODED", ep=15, title="Tower of Shadows", lines=[
 ("Chandigarh mein ek tower hai... jisme direct dhoop andar nahi aati.", "[intrigued] चंडीगढ़ में एक tower है... जिसमें direct धूप अंदर नहीं आती।", ["dhoop"]),
 ("Naam: Tower of Shadows. Teen taraf sun-breakers.", "नाम: Tower of Shadows। तीन तरफ़ sun breakers।", ["Shadows."]),
 ("Uttar wali side khuli hai, kyunki wahan se suraj aata hi nahi.", "उत्तर वाली side खुली है... क्योंकि वहाँ से सूरज आता ही नहीं।", ["Uttar"]),
 ("Yahi formula Le Corbusier ne poore Capitol mein lagaya.", "यही formula, Le Corbusier ने पूरे Capitol में लगाया।", ["formula"]),
 ("Save karo. Sun-shading ka sabse simple lesson.", "[warm] Save करो। Sun shading का सबसे simple lesson।", ["Save"]),
])
S["cd16"] = dict(series="CHANDIGARH DECODED", ep=16, title="Nakli pahadi aur adhoora memorial", lines=[
 ("Capitol Complex mein ek pahadi hai... jo asli nahi hai.", "[intrigued] Capitol Complex में एक पहाड़ी है... जो असली नहीं है।", ["asli"]),
 ("Ye hai Geometric Hill. Mitti se banaya gaya teela.", "ये है Geometric Hill। मिट्टी से बनाया गया टीला।", ["Geometric"]),
 ("Neeche concrete relief: din aur raat ke santulan ka diagram.", "नीचे concrete relief: दिन और रात के संतुलन का diagram।", ["din", "raat"]),
 ("Le Corbusier maante the, yahi rhythm insaan ki activity chalata hai.", "Le Corbusier मानते थे... यही rhythm इंसान की activity चलाता है।", ["rhythm"]),
 ("Paas hi Martyrs' Memorial: Punjab ke batwaare ke shaheedon ki yaad.", "पास ही Martyrs Memorial: पंजाब के बँटवारे के शहीदों की याद।", ["Martyrs'"]),
 ("Ek square enclosure, jiska ek hissa lamba ramp ban jaata hai.", "एक square enclosure, जिसका एक हिस्सा लंबा ramp बन जाता है।", ["ramp"]),
 ("Ye 1956 mein shuru hue... par kabhi poore nahi ho paaye.", "ये उन्नीस सौ छप्पन में शुरू हुए... पर कभी पूरे नहीं हो पाए।", ["1956"]),
 ("Comment karo: Capitol ka tour kiya hai?", "[warm] Comment करो: Capitol का tour किया है?", ["tour"]),
])
S["cd17"] = dict(series="CHANDIGARH DECODED", ep=17, title="Kabaad se crore tak: Chandigarh chair", lines=[
 ("Chandigarh ke sarkari daftar ki ek kursi... ab crore mein bikti hai.", "[intrigued] चंडीगढ़ के सरकारी दफ़्तर की एक कुर्सी... अब crore में बिकती है।", ["crore"]),
 ("Ye furniture Pierre Jeanneret aur unki team ne 1950s mein banaya.", "ये furniture Pierre Jeanneret और उनकी team ने उन्नीस सौ पचास के दशक में बनाया।", ["Jeanneret"]),
 ("Teak ki lakdi, cane ki bunai, aur bilkul seedha design.", "Teak की लकड़ी, cane की बुनाई... और बिल्कुल सीधा design।", ["Teak"]),
 ("80s aur 90s mein ise purana samajh ke kabaad mein nikaal diya gaya.", "अस्सी और नब्बे के दशक में, इसे पुराना समझ के कबाड़ में निकाल दिया गया।", ["kabaad"]),
 ("Phir ye duniya ke auction houses mein pahunchi.", "फिर ये दुनिया के auction houses में पहुँची।", ["auction"]),
 ("Panjab University ki ek jodi kursi... Chicago mein 1 crore 14 lakh mein biki.", "[excited] Panjab University की एक जोड़ी कुर्सी... Chicago में एक crore चौदह लाख में बिकी।", ["1", "crore", "14"]),
 ("2011 mein sarkar ne inke bechne pe rok lagayi... par auctions ab bhi hote hain.", "दो हज़ार ग्यारह में सरकार ने इनके बेचने पे रोक लगाई... पर auctions अब भी होते हैं।", ["2011"]),
 ("Jo design aaj kabaad lagta hai... kal heritage ban sakta hai.", "जो design आज कबाड़ लगता है... कल heritage बन सकता है।", ["heritage"]),
 ("Comment karo: tumne aisi kursi kahin dekhi hai?", "[warm] Comment करो: तुमने ऐसी कुर्सी कहीं देखी है?", ["kursi"]),
])
S["cd18"] = dict(series="CHANDIGARH DECODED", ep=18, title="Statue lagana mana hai", lines=[
 ("Chandigarh ke parks mein netaon ke statues kyun nahi dikhte?", "[curious] चंडीगढ़ के parks में नेताओं के statues क्यों नहीं दिखते?", ["statues"]),
 ("Le Corbusier ne sheher ke liye ek rule book chhodi: Edict of Chandigarh.", "Le Corbusier ने शहर के लिए एक rule book छोड़ी: Edict of Chandigarh।", ["Edict"]),
 ("Usme likha hai: personal statues ka zamana ja chuka hai.", "उसमें लिखा है: personal statues का ज़माना जा चुका है।", ["zamana"]),
 ("Sheher ya parks mein koi personal statue nahi lagega. Yaad ke liye bas bronze plaques.", "शहर या parks में कोई personal statue नहीं लगेगा। याद के लिए बस bronze plaques।", ["plaques."]),
 ("Sheher khud monument hai. Follow karo.", "[warm] शहर खुद monument है। Follow करो।", ["monument"]),
])
S["cd19"] = dict(series="CHANDIGARH DECODED", ep=19, title="Sheher ki invisible deewar", lines=[
 ("Chandigarh ke chaaron taraf ek invisible deewar hai.", "[intrigued] चंडीगढ़ के चारों तरफ़ एक invisible दीवार है।", ["invisible"]),
 ("Naam: Periphery Control Act, 1952.", "नाम: Periphery Control Act, उन्नीस सौ बावन।", ["1952."]),
 ("Sheher ke aas-paas ek bada belt, jahan bina ijazat construction mana tha.", "शहर के आस पास एक बड़ा belt, जहाँ बिना इजाज़त construction मना था।", ["mana"]),
 ("Maqsad: kheti, hariyali aur gaon, sheher ke saath bache rahein.", "मकसद: खेती, हरियाली और गाँव... शहर के साथ बचे रहें।", ["hariyali"]),
 ("Par aaj Mohali aur Panchkula ke saath poori tricity ban gayi.", "पर आज, मोहाली और पंचकूला के साथ पूरी tricity बन गई।", ["tricity"]),
 ("Comment karo: ye rule sahi tha ya galat?", "[warm] Comment करो: ये rule सही था या ग़लत?", ["sahi"]),
])
S["cd20"] = dict(series="CHANDIGARH DECODED", ep=20, title="Asia ka sabse bada rose garden", lines=[
 ("Asia ka sabse bada rose garden... Chandigarh mein hai.", "[intrigued] Asia का सबसे बड़ा rose garden... चंडीगढ़ में है।", ["Asia"]),
 ("Zakir Hussain Rose Garden, Sector 16.", "ज़ाकिर हुसैन Rose Garden, Sector सोलह।", ["Sector", "16."]),
 ("1967 mein bana, Dr M.S. Randhawa ki guidance mein... Chandigarh ke pehle chief commissioner.", "उन्नीस सौ सड़सठ में बना, Doctor M S रंधावा की guidance में... चंडीगढ़ के पहले chief commissioner।", ["1967"]),
 ("Lagbhag 30 acre mein phaila hua.", "लगभग तीस acre में फैला हुआ।", ["30", "acre"]),
 ("Aur yahan 50 hazaar se zyada gulab ke paudhe hain.", "और यहाँ पचास हज़ार से ज़्यादा गुलाब के पौधे हैं।", ["50", "hazaar"]),
 ("Har saal yahan Rose Festival hota hai.", "हर साल यहाँ Rose Festival होता है।", ["Festival"]),
 ("Comment karo: Rose Festival gaye ho kabhi?", "[warm] Comment करो: Rose Festival गए हो कभी?", ["Rose"]),
])

# ===== 2026-12-10 autopilot: ae12, ae13 =====
S["ae12"] = dict(series="ARCHITECTURE EXPLAINED", ep=12, title="Konark: patthar ki ghadi", lines=[
 ("Ek mandir, jiske pahiye... ghadi ka kaam karte hain.", "[intrigued] एक मंदिर, जिसके पहिये... घड़ी का काम करते हैं।", ["ghadi"]),
 ("Ye hai Konark ka Sun Temple, Odisha mein.", "ये है कोणार्क का Sun Temple, ओडिशा में।", ["Konark"]),
 ("Lagbhag 1250 mein, raja Narasimhadeva pehle ne banwaya.", "लगभग बारह सौ पचास में, राजा नरसिंहदेव प्रथम ने बनवाया।", ["1250"]),
 ("Poora mandir Surya ka rath hai: 24 pahiye, 7 ghode.", "पूरा मंदिर सूर्य का रथ है: चौबीस पहिये, सात घोड़े।", ["24", "7"]),
 ("Har pahiye mein 8 bade spoke, aur 8 chhote.", "हर पहिये में आठ बड़े spoke, और आठ छोटे।", ["8"]),
 ("Spoke ki parchhai dekho... aur samay padho, lagbhag minute tak.", "Spoke की परछाई देखो... और समय पढ़ो, लगभग minute तक।", ["parchhai"]),
 ("Mandir poorab ki taraf hai. Subah ki pehli kiran seedhe entrance pe.", "मंदिर पूरब की तरफ़ है। सुबह की पहली किरण सीधे entrance पे।", ["poorab"]),
 ("1984 mein ye UNESCO World Heritage Site bana.", "उन्नीस सौ चौरासी में ये UNESCO World Heritage Site बना।", ["UNESCO"]),
 ("Aur das rupaye ke naye note pe bhi Konark hai. Check karo!", "[excited] और दस रुपये के नए note पे भी कोणार्क है। Check करो!", ["note"]),
])
S["ae13"] = dict(series="ARCHITECTURE EXPLAINED", ep=13, title="Laurie Baker: kam kharch, zyada design", lines=[
 ("Kam paise mein sundar ghar? Ek architect ne ye kar ke dikhaya.", "[curious] कम पैसे में सुंदर घर? एक architect ने ये कर के दिखाया।", ["sundar"]),
 ("Laurie Baker. England mein paida hue, Kerala mein bas gaye.", "Laurie Baker। England में पैदा हुए, Kerala में बस गए।", ["Laurie", "Baker."]),
 ("Log unhe kehte the: architecture ke Gandhi.", "लोग उन्हें कहते थे: architecture के गांधी।", ["Gandhi."]),
 ("Pehla trick: rat-trap bond. Eent khadi lagao, beech mein khali jagah.", "पहला trick: rat-trap bond। ईंट खड़ी लगाओ, बीच में खाली जगह।", ["rat-trap"]),
 ("Lagbhag 25 se 30 percent material bachta hai, aur khali jagah garmi rokti hai.", "लगभग पच्चीस से तीस percent material बचता है... और खाली जगह गर्मी रोकती है।", ["30"]),
 ("Doosra: filler slab. Chhat ke concrete mein purani khaprail tiles.", "दूसरा: filler slab। छत के concrete में पुरानी खपरैल tiles।", ["filler"]),
 ("Concrete kam, steel kam, kharcha kam.", "Concrete कम, steel कम, खर्चा कम।", ["kharcha"]),
 ("Teesra: brick jaali. Hawa bhi, roshni bhi.", "तीसरा: brick जाली। हवा भी, रोशनी भी।", ["jaali."]),
 ("Comment karo: apne ghar mein kaunsa trick lagaoge?", "[warm] Comment करो: अपने घर में कौनसा trick लगाओगे?", ["trick"]),
])
S["cd21"] = dict(series="CHANDIGARH DECODED", ep=21, title="Modulor: Le Corbusier ka naap", lines=[
 ("Chandigarh ke Capitol ki buildings... ek 6 foot ke aadmi se naapi gayi hain.", "[intrigued] Chandigarh के Capitol की buildings... एक छह foot के आदमी से नापी गई हैं।", ["6", "foot"]),
 ("Le Corbusier ne is naap ko naam diya: Modulor.", "Le Corbusier ने इस नाप को नाम दिया: Modulor।", ["Modulor."]),
 ("Pehle height thi 1.75 meter... ek aam French aadmi.", "पहले height थी एक point सात पाँच meter... एक आम French आदमी।", ["1.75"]),
 ("Phir 1946 mein 1.83... kyunki English jasoosi novels mein handsome policewale hamesha 6 foot ke hote the!", "फिर उन्नीस सौ छियालीस में एक point आठ तीन... क्योंकि English जासूसी novels में handsome policewale हमेशा छह foot के होते थे!", ["1.83...", "policewale"]),
 ("Haath upar: 2.26 meter. Naabhi tak: 1.13... theek aadha.", "हाथ ऊपर: दो point दो छह meter। नाभि तक: एक point एक तीन... ठीक आधा।", ["2.26", "aadha."]),
 ("Inke beech golden ratio, lagbhag 1.618, se do scale bane: red aur blue.", "[excited] इनके बीच golden ratio, लगभग एक point छह एक आठ, से दो scale बने: red और blue।", ["golden", "ratio,"]),
 ("Capitol Complex mein ye naap lage... aur Modulor man, concrete mein ukera gaya hai.", "Capitol Complex में ये नाप लगे... और Modulor man, concrete में उकेरा गया है।", ["concrete"]),
 ("Einstein ne kaha tha: ye bure ko mushkil, aur achhe ko aasaan banata hai.", "Einstein ने कहा था: ये बुरे को मुश्किल, और अच्छे को आसान बनाता है।", ["Einstein", "aasaan"]),
 ("Comment karo: tumhari height kitni hai? Modulor se match hoti hai?", "[warm] Comment करो: तुम्हारी height कितनी है? Modulor से match होती है?", ["height"]),
])
S["db06"] = dict(series="DRAWING BASICS", ep=6, title="Dimensioning ke 5 rules", lines=[
 ("Drawing pe galat dimension... matlab site pe galat deewar.", "[intrigued] Drawing पे गलत dimension... मतलब site पे गलत दीवार।", ["galat", "deewar."]),
 ("Pehla rule: dimension hamesha millimetre mein. Sheet pe ek baar likh do: all dimensions in mm.", "पहला rule: dimension हमेशा millimetre में। Sheet पे एक बार लिख दो: all dimensions in mm।", ["millimetre", "mm."]),
 ("Doosra: extension line, object se thoda gap chhod ke shuru... aur dimension line se thoda aage.", "दूसरा: extension line, object से थोड़ा gap छोड़ के शुरू... और dimension line से थोड़ा आगे।", ["gap", "aage."]),
 ("Teesra: architecture mein line ke sire pe, aksar 45 degree ka chhota tick.", "तीसरा: architecture में line के सिरे पे, अक्सर पैंतालीस degree का छोटा tick।", ["45", "tick."]),
 ("Chautha: number, line ke upar beech mein... aur neeche ya right se padha jaaye.", "चौथा: number, line के ऊपर बीच में... और नीचे या right से पढ़ा जाए।", ["upar", "right"]),
 ("Paanchva: andar kamron ki chain, bahar overall. Jodo, to total milna chahiye.", "पाँचवाँ: अंदर कमरों की chain, बाहर overall। जोड़ो, तो total मिलना चाहिए।", ["chain,", "overall."]),
 ("Save karo... agli sheet pe kaam aayega.", "[warm] Save करो... अगली sheet पे काम आएगा।", ["Save"]),
])
S["db07"] = dict(series="DRAWING BASICS", ep=7, title="Door aur window plan mein kaise", lines=[
 ("Plan mein darwaza... ek line aur ek arc. Arc bhool gaye, to darwaza almari se takrayega!", "[intrigued] Plan में दरवाज़ा... एक line और एक arc। Arc भूल गए, तो दरवाज़ा अलमारी से टकराएगा!", ["arc.", "almari"]),
 ("Line hai darwaze ka palla. Aur kabza wahan, jahan line deewar se milti hai.", "Line है दरवाज़े का पल्ला। और कब्ज़ा वहाँ, जहाँ line दीवार से मिलती है।", ["palla.", "kabza"]),
 ("Arc batata hai darwaza kidhar khulega... aur kitni jagah gherega. Wahan furniture mat rakho.", "Arc बताता है दरवाज़ा किधर खुलेगा... और कितनी जगह घेरेगा। वहाँ furniture मत रखो।", ["kidhar", "furniture"]),
 ("Sliding door: koi arc nahi. Do lines, ek doosre ke saath, aur ek arrow.", "Sliding door: कोई arc नहीं। दो lines, एक दूसरे के साथ, और एक arrow।", ["Sliding", "arrow."]),
 ("Window: deewar mein patli lines. Plan khidki ki height pe kata hai, isliye glass aur sill dikhte hain.", "Window: दीवार में पतली lines। Plan खिड़की की height पे कटा है, इसलिए glass और sill दिखते हैं।", ["Window:", "sill"]),
 ("Har opening pe tag: D1, W1. Size aur detail... schedule mein.", "हर opening पे tag: D1, W1। Size और detail... schedule में।", ["tag:", "schedule"]),
 ("Comment karo: tumhare kamre ka darwaza andar khulta hai ya bahar?", "[warm] Comment करो: तुम्हारे कमरे का दरवाज़ा अंदर खुलता है या बाहर?", ["andar", "bahar?"]),
])
S["cd22"] = dict(series="CHANDIGARH DECODED", ep=22, title="Sector = 800 x 1200 m ka gaon", lines=[
 ("Chandigarh ka har sector... 800 meter chauda, 1200 meter lamba. Ek poora chhota sheher.", "[intrigued] Chandigarh का हर sector... आठ सौ meter चौड़ा, बारह सौ meter लंबा। एक पूरा छोटा शहर।", ["800", "1200"]),
 ("Le Corbusier ka idea: dukaan, school, mandir-gurudwara... sab sector ke andar.", "Le Corbusier का idea: दुकान, school, मंदिर-गुरुद्वारा... सब sector के अंदर।", ["andar."]),
 ("Bahar tez sadkein, V3, sector ko gherti hain... par kisi ghar ka darwaza un par nahi khulta.", "बाहर तेज़ सड़कें, V3, sector को घेरती हैं... पर किसी घर का दरवाज़ा उन पर नहीं खुलता।", ["V3,", "darwaza"]),
 ("Gaadi andar aa sakti hai sirf chaar jagah se... har side se ek.", "गाड़ी अंदर आ सकती है सिर्फ़ चार जगह से... हर side से एक।", ["chaar"]),
 ("Lambaai mein, beech se ek hari patti chalti hai... jahan gaadi mana hai.", "लंबाई में, बीच से एक हरी पट्टी चलती है... जहाँ गाड़ी मना है।", ["hari", "patti"]),
 ("Aur chaudaai mein, ek bazaar street... sector ki dukaanein yahin.", "और चौड़ाई में, एक bazaar street... sector की दुकानें यहीं।", ["bazaar"]),
 ("Maqsad: rozmarra ka kaam paidal, aur tez traffic bahar hi rahe.", "[excited] मकसद: रोज़मर्रा का काम पैदल, और तेज़ traffic बाहर ही रहे।", ["paidal,", "bahar"]),
 ("Comment karo: tum kaunse sector mein rehte ho, ya rahe ho?", "[warm] Comment करो: तुम कौनसे sector में रहते हो, या रहे हो?", ["sector"]),
])
S["db08"] = dict(series="DRAWING BASICS", ep=8, title="Staircase plan mein kaise dikhate", lines=[
 ("Plan mein seedhi beech mein kati hui dikhti hai... ye galti nahi, rule hai.", "[intrigued] Plan में सीढ़ी बीच में कटी हुई दिखती है... ये गलती नहीं, rule है।", ["kati", "rule"]),
 ("Plan lagbhag khidki ki height pe kaata jaata hai... saadhe chaar feet ke aas paas.", "Plan लगभग खिड़की की height पे काटा जाता है... साढ़े चार feet के आस पास।", ["khidki", "feet"]),
 ("Seedhi bhi wahin kat-ti hai. Us cut ko dikhati hai ek tirchhi break line.", "सीढ़ी भी वहीं कटती है। उस cut को दिखाती है एक तिरछी break line।", ["tirchhi", "break"]),
 ("Break line ke upar wala hissa... ya to chhod do, ya halki dashed lines mein dikhao.", "Break line के ऊपर वाला हिस्सा... या तो छोड़ दो, या हल्की dashed lines में दिखाओ।", ["dashed"]),
 ("Ab arrow: chadhne ki direction batata hai. Saath mein likho UP.", "अब arrow: चढ़ने की direction बताता है। साथ में लिखो UP।", ["arrow:", "UP."]),
 ("Har step ki line ek tread hai. Steps pe number likho, to ginti saaf.", "हर step की line एक tread है। Steps पे number लिखो, तो गिनती साफ़।", ["tread", "number"]),
 ("Upar wali floor ke plan mein, wahi seedhi DN arrow ke saath aati hai.", "ऊपर वाली floor के plan में, वही सीढ़ी DN arrow के साथ आती है।", ["DN"]),
 ("Save karo... agli sheet pe kaam aayega.", "[warm] Save करो... अगली sheet पे काम आएगा।", ["Save"]),
])
S["db09"] = dict(series="DRAWING BASICS", ep=9, title="Site plan vs floor plan", lines=[
 ("Site plan aur floor plan same nahi hain... galat sheet lagayi, to jury turant pakad legi.", "[intrigued] Site plan और floor plan same नहीं हैं... गलत sheet लगाई, तो jury तुरंत पकड़ लेगी।", ["same", "jury"]),
 ("Floor plan: building ke andar. Kamre, deewarein, darwaze, sab detail mein.", "Floor plan: building के अंदर। कमरे, दीवारें, दरवाज़े, सब detail में।", ["andar."]),
 ("Site plan: poora plot, upar se. Building yahan sirf ek outline hai.", "Site plan: पूरा plot, ऊपर से। Building यहाँ सिर्फ़ एक outline है।", ["plot,", "outline"]),
 ("Saath mein plot ki boundary... aur boundary se building ki doori, yaani setback.", "साथ में plot की boundary... और boundary से building की दूरी, यानी setback।", ["boundary", "setback."]),
 ("North arrow zaroori, aur saamne wali sadak ka naam bhi.", "North arrow ज़रूरी, और सामने वाली सड़क का नाम भी।", ["North", "sadak"]),
 ("Isliye site plan ka scale chhota hota hai... aksar 1:200 ya 1:500.", "इसलिए site plan का scale छोटा होता है... अक्सर one is to two hundred, या one is to five hundred।", ["chhota", "1:500."]),
 ("Ek line mein: floor plan andar ka, site plan bahar ka.", "[excited] एक line में: floor plan अंदर का, site plan बाहर का।", ["andar", "bahar"]),
 ("Save karo... pehli submission mein kaam aayega.", "[warm] Save करो... पहली submission में काम आएगा।", ["Save"]),
])
S["cd23"] = dict(series="CHANDIGARH DECODED", ep=23, title="Sector 22: sabse pehla sector", lines=[
 ("Chandigarh mein sabse pehle bana sector... 1 nahi, 17 nahi... Sector 22.", "[intrigued] Chandigarh में सबसे पहले बना sector... एक नहीं, सत्रह नहीं... Sector बाईस।", ["pehle", "22."]),
 ("Jab naya sheher banna shuru hua, sabse pehle yahi hissa khada hua.", "जब नया शहर बनना शुरू हुआ, सबसे पहले यही हिस्सा खड़ा हुआ।", ["pehle"]),
 ("Iska design kiya Jane Drew ne... Le Corbusier ki team ki British architect.", "इसका design किया Jane Drew ने... Le Corbusier की team की British architect।", ["Jane", "Drew"]),
 ("Aur yahan ke ghar design kiye unke saathi, Maxwell Fry ne.", "और यहाँ के घर design किए उनके साथी, Maxwell Fry ने।", ["Maxwell", "Fry"]),
 ("Isi sector mein bana sheher ka pehla cinema: Kiran. Kaam shuru hua 1950s ki shuruaat mein.", "इसी sector में बना शहर का पहला cinema: Kiran। काम शुरू हुआ उन्नीस सौ पचास के दशक की शुरुआत में।", ["Kiran.", "1950s"]),
 ("Aaj usse tod kar multiplex banane ki maang aayi... par heritage committee ne mana kar diya.", "आज उसे तोड़ कर multiplex बनाने की माँग आई... पर heritage committee ने मना कर दिया।", ["heritage"]),
 ("Matlab Chandigarh ka pehla din dekhna ho... to Sector 22 jao.", "[excited] मतलब Chandigarh का पहला दिन देखना हो... तो Sector बाईस जाओ।", ["pehla", "din"]),
 ("Comment karo: Sector 22 ki kaunsi jagah tumhe yaad hai?", "[warm] Comment करो: Sector बाईस की कौनसी जगह तुम्हें याद है?", ["22"]),
])
S["db10"] = dict(series="DRAWING BASICS", ep=10, title="Detailing kya hota hai?", lines=[
 ("Mistri poochhta hai: ye khidki lagegi kaise? Plan mein iska jawab hai hi nahi.", "[intrigued] मिस्त्री पूछता है: ये खिड़की लगेगी कैसे? Plan में इसका जवाब है ही नहीं।", ["kaise?", "nahi."]),
 ("Jawab hai detail drawing: ek chhote hisse ka bada, zoom kiya hua drawing.", "जवाब है detail drawing: एक छोटे हिस्से का बड़ा, zoom किया हुआ drawing।", ["detail", "zoom"]),
 ("Plan banta hai 1:100 ya 1:50 pe. Detail 1:10, 1:5... kabhi 1:1 bhi.", "Plan बनता है एक बटा सौ, या एक बटा पचास पे। Detail... एक बटा दस, एक बटा पाँच... कभी एक बटा एक भी।", ["1:5...", "1:1"]),
 ("1:5 ka matlab: 1:100 wale plan se poora bees guna bada.", "एक बटा पाँच का मतलब: एक बटा सौ वाले plan से पूरा बीस गुना बड़ा।", ["bees", "guna"]),
 ("Detail batata hai: kaunsa material, kitna mota, aur do cheezein aapas mein kaise judti hain.", "Detail बताता है: कौनसा material, कितना मोटा, और दो चीज़ें आपस में कैसे जुड़ती हैं।", ["material,", "judti"]),
 ("Plan pe ek chhota circle aur number... batata hai detail kis sheet pe hai.", "Plan पे एक छोटा circle और number... बताता है detail किस sheet पे है।", ["circle", "sheet"]),
 ("Yaad rakho: plan batata hai kya... detail batata hai kaise.", "[excited] याद रखो: plan बताता है क्या... detail बताता है कैसे।", ["kya...", "kaise."]),
 ("Save karo... agla episode: wall section padhna.", "[warm] Save करो... अगला episode: wall section पढ़ना।", ["Save"]),
])
S["db11"] = dict(series="DRAWING BASICS", ep=11, title="Wall section kaise padhein", lines=[
 ("Ek deewar ko upar se neeche tak kaato... poore ghar ki kahani dikh jaati hai.", "[intrigued] एक दीवार को ऊपर से नीचे तक काटो... पूरे घर की कहानी दिख जाती है।", ["kaato...", "kahani"]),
 ("Ye hai wall section: neev se parapet tak, ek hi drawing mein.", "ये है wall section: नींव से parapet तक, एक ही drawing में।", ["wall", "section:"]),
 ("Sabse neeche footing: building ka load mitti par failata hai.", "सबसे नीचे footing: building का load मिट्टी पर फैलाता है।", ["footing:"]),
 ("Phir plinth: model bye-laws ke hisaab se, sadak ke level se kam se kam 45 centimeter upar.", "फिर plinth: model bye-laws के हिसाब से, सड़क के level से कम से कम पैंतालीस centimeter ऊपर।", ["plinth:", "45"]),
 ("Plinth pe DPC: ek patli waterproof layer, jo zameen ki seelan ko deewar mein chadhne nahi deti.", "Plinth पे DPC: एक पतली waterproof layer, जो ज़मीन की सीलन को दीवार में चढ़ने नहीं देती।", ["DPC:", "seelan"]),
 ("Khidki ke neeche sill, upar lintel... aur bahar chhajja, jo dhoop aur baarish rokta hai.", "खिड़की के नीचे sill, ऊपर lintel... और बाहर छज्जा, जो धूप और बारिश रोकता है।", ["lintel...", "chhajja,"]),
 ("Sabse upar slab... aur chalne wali chhat pe lagbhag ek meter ka parapet.", "सबसे ऊपर slab... और चलने वाली छत पे लगभग एक meter का parapet।", ["slab...", "parapet."]),
 ("Save karo... agli sheet pe kaam aayega.", "[warm] Save करो... अगली sheet पे काम आएगा।", ["Save"]),
])
S["cd24"] = dict(series="CHANDIGARH DECODED", ep=24, title="Leisure Valley: 8 km hari patti", lines=[
 ("Chandigarh ke beech ek kati-phati, sookhi ghaati thi... Le Corbusier ne use bharwaya nahi.", "[intrigued] Chandigarh के बीच एक कटी-फटी, सूखी घाटी थी... Le Corbusier ने उसे भरवाया नहीं।", ["ghaati", "nahi."]),
 ("Ye ek mausami nadi ki ghaati thi: baarish mein paani, baaki saal sookhi.", "ये एक मौसमी नदी की घाटी थी: बारिश में पानी, बाकी साल सूखी।", ["mausami", "nadi"]),
 ("Unhone ise waise hi rakha... aur bana diya ek lamba park: Leisure Valley.", "उन्होंने इसे वैसे ही रखा... और बना दिया एक लंबा park: Leisure Valley।", ["Leisure", "Valley."]),
 ("Lambai: 8 kilometer se zyada. Sector 1 se shuru, Sector 53 tak.", "लंबाई: आठ kilometer से ज़्यादा। Sector एक से शुरू, Sector तिरपन तक।", ["8", "53"]),
 ("Raste mein ek ke baad ek garden: Rajendra Park, Rose Garden, Terrace Garden.", "रास्ते में एक के बाद एक garden: Rajendra Park, Rose Garden, Terrace Garden।", ["Rose", "Garden,"]),
 ("Isiliye ise kehte hain: Chandigarh ke phephde.", "इसीलिए इसे कहते हैं: Chandigarh के फेफड़े।", ["phephde."]),
 ("Lesson: zameen ki kamzori ko chhupao mat... use design bana do.", "[excited] Lesson: ज़मीन की कमज़ोरी को छुपाओ मत... उसे design बना दो।", ["kamzori", "design"]),
 ("Comment karo: Leisure Valley ka tumhara favourite garden kaunsa?", "[warm] Comment करो: Leisure Valley का तुम्हारा favourite garden कौनसा?", ["favourite"]),
])
S["db12"] = dict(series="DRAWING BASICS", ep=12, title="Hatching: material ka code", lines=[
 ("Section mein hatching nahi kiya... to brick aur concrete ek jaise dikhte hain.", "[intrigued] Section में hatching नहीं किया... तो brick और concrete एक जैसे दिखते हैं।", ["hatching", "jaise"]),
 ("Hatching ek code hai: har material ka apna pattern, bina ek bhi shabd likhe.", "Hatching एक code है: हर material का अपना pattern, बिना एक भी शब्द लिखे।", ["code", "pattern,"]),
 ("Brick: 45 degree ki tirchhi lines.", "Brick: पैंतालीस degree की तिरछी lines।", ["Brick:", "45"]),
 ("Concrete: dots aur chhote triangles... jaise ret aur gitti.", "Concrete: dots और छोटे triangles... जैसे रेत और गिट्टी।", ["Concrete:", "triangles..."]),
 ("Insulation: ek lehraati zigzag line. Aur patla steel: poora kaala.", "Insulation: एक लहराती zigzag line। और पतला steel: पूरा काला।", ["zigzag", "kaala."]),
 ("Rule number one: hatch sirf wahi karo jo cut hua hai... door dikhne wali cheez nahi.", "Rule number one: hatch सिर्फ वही करो जो cut हुआ है... दूर दिखने वाली चीज़ नहीं।", ["cut", "nahi."]),
 ("IS 962 bhi kehta hai: hatching ki doori aur disha poori sheet mein ek jaisi rakho.", "[excited] I S नौ सौ बासठ भी कहता है: hatching की दूरी और दिशा पूरी sheet में एक जैसी रखो।", ["962", "disha"]),
 ("Save karo... agla episode: title block aur sheet layout.", "[warm] Save करो... अगला episode: title block और sheet layout।", ["Save"]),
])
S["db13"] = dict(series="DRAWING BASICS", ep=13, title="Title block aur sheet layout", lines=[
 ("Drawing perfect ho... par title block na ho, to sheet adhoori hai.", "[intrigued] Drawing perfect हो... पर title block ना हो, तो sheet अधूरी है।", ["title", "adhoori"]),
 ("Shuru karo sheet size se: A1 hai 594 by 841 millimeter, aur A2 uska aadha.", "शुरू करो sheet size से: A1 है पाँच सौ चौरानवे by आठ सौ इकतालीस millimeter, और A2 उसका आधा।", ["A1", "aadha."]),
 ("Phir border: left mein 20 millimeter, baaki teen taraf 10.", "फिर border: left में बीस millimeter, बाकी तीन तरफ दस।", ["20", "10."]),
 ("Left wala zyada kyun? Wahan sheet file hoti hai, punch lagte hain.", "Left वाला ज़्यादा क्यों? वहाँ sheet file होती है, punch लगते हैं।", ["file", "punch"]),
 ("Aur title block hamesha neeche, right kone mein. IS 10711 yahi kehta hai.", "और title block हमेशा नीचे, right कोने में। I S दस हज़ार सात सौ ग्यारह यही कहता है।", ["neeche,", "right"]),
 ("Ismein likho: drawing ka naam, drawing number, aur scale.", "इसमें लिखो: drawing का नाम, drawing number, और scale।", ["naam,", "scale."]),
 ("Fold karne ke baad bhi title block upar dikhta hai... ek nazar mein pata, kaunsi sheet hai.", "[excited] Fold करने के बाद भी title block ऊपर दिखता है... एक नज़र में पता, कौनसी sheet है।", ["Fold", "nazar"]),
 ("Save karo... agla episode: plan se 3D sochna.", "[warm] Save करो... अगला episode: plan से 3D सोचना।", ["Save"]),
])
S["cd25"] = dict(series="CHANDIGARH DECODED", ep=25, title="Sector 17: sheher ka dil, bina car", lines=[
 ("Chandigarh ke bilkul beech ek bazaar hai... jahan car le jaana mana hai.", "[intrigued] Chandigarh के बिल्कुल बीच एक बाज़ार है... जहाँ car ले जाना मना है।", ["beech", "mana"]),
 ("Sector 17, City Centre. Plan mein ise ek bada pedestrian plaza banaya gaya, Europe ke piazza jaisa.", "Sector सत्रह, City Centre। Plan में इसे एक बड़ा pedestrian plaza बनाया गया, Europe के piazza जैसा।", ["17,", "piazza"]),
 ("Gaadiyan bahar, parking kinaare par... aur beech mein sirf log.", "गाड़ियाँ बाहर, parking किनारे पर... और बीच में सिर्फ लोग।", ["bahar,", "log."]),
 ("Chaaron taraf concrete ki buildings: neeche dukaanein, upar offices aur banks.", "चारों तरफ concrete की buildings: नीचे दुकानें, ऊपर offices और banks।", ["dukaanein,", "offices"]),
 ("Dukaanon ke aage chhaya wala arcade: dhoop ho ya baarish, shopping chalti rahe.", "दुकानों के आगे छाया वाला arcade: धूप हो या बारिश, shopping चलती रहे।", ["arcade:", "baarish,"]),
 ("Beech mein pedon ke jhund aur fountain... shaam ko poora sheher yahin milta hai.", "बीच में पेड़ों के झुंड और fountain... शाम को पूरा शहर यहीं मिलता है।", ["fountain...", "sheher"]),
 ("Lesson: sheher ka dil gaadiyon ke liye nahi, logon ke liye design karo.", "[excited] Lesson: शहर का दिल गाड़ियों के लिए नहीं, लोगों के लिए design करो।", ["gaadiyon", "logon"]),
 ("Comment karo: Sector 17 mein tumhari favourite jagah kaunsi?", "[warm] Comment करो: Sector सत्रह में तुम्हारी favourite जगह कौनसी?", ["favourite"]),
])
S["db14"] = dict(series="DRAWING BASICS", ep=14, title="Plan se 3D sochna", lines=[
 ("Plan dekh ke ghar imagine nahi hota? Kyunki plan mein oonchai hoti hi nahi.", "[intrigued] Plan देख के घर imagine नहीं होता? क्योंकि plan में ऊँचाई होती ही नहीं।", ["imagine", "oonchai"]),
 ("Plan ek horizontal cut hai: floor se lagbhag 4 feet upar ghar ko kaato, aur upar se dekho.", "Plan एक horizontal cut है: floor से लगभग चार feet ऊपर घर को काटो, और ऊपर से देखो।", ["horizontal", "4"]),
 ("Isliye plan sirf lambai aur chaudai batata hai.", "इसीलिए plan सिर्फ लंबाई और चौड़ाई बताता है।", ["lambai", "chaudai"]),
 ("Oonchai chahiye? Section dekho: ghar ko khade cut se kaato.", "ऊँचाई चाहिए? Section देखो: घर को खड़े cut से काटो।", ["Section", "khade"]),
 ("Aur elevation: bahar se ek taraf ka seedha chehra.", "और elevation: बाहर से एक तरफ का सीधा चेहरा।", ["elevation:", "chehra."]),
 ("Teeno ko jodo: plan se lambai-chaudai, section se oonchai... aur dimaag mein 3D ban jaata hai.", "[excited] तीनों को जोड़ो: plan से लंबाई-चौड़ाई, section से ऊँचाई... और दिमाग में 3D बन जाता है।", ["jodo:", "3D"]),
 ("Rule: ek hi cheez ki oonchai section aur elevation mein same honi chahiye.", "Rule: एक ही चीज़ की ऊँचाई section और elevation में same होनी चाहिए।", ["Rule:", "same"]),
 ("Save karo... agla episode: bubble diagram se design shuru.", "[warm] Save करो... अगला episode: bubble diagram से design शुरू।", ["Save", "bubble"]),
])
S["cd26"] = dict(series="CHANDIGARH DECODED", ep=26, title="Neelam theatre: awaaz ka ghar", lines=[
 ("1950s. Sector 17. Ek cinema jiski deewaron pe awaaz ki lehrein bani hain.", "[intrigued] उन्नीस सौ पचास का दशक। Sector सत्रह। एक cinema, जिसकी दीवारों पे आवाज़ की लहरें बनी हैं।", ["1950s.", "lehrein"]),
 ("Ye hai Neelam theatre: naye Chandigarh ke pehle teen cinema halls mein se ek.", "ये है Neelam theatre: नए Chandigarh के पहले तीन cinema halls में से एक।", ["Neelam", "teen"]),
 ("Design kiya Aditya Prakash ne, Le Corbusier aur Pierre Jeanneret ki team ke Indian architect.", "Design किया Aditya Prakash ने, Le Corbusier और Pierre Jeanneret की team के Indian architect।", ["Aditya", "Prakash"]),
 ("Bahar se ek seedha brick ka dabba: do badi deewarein, bina khidki ke.", "बाहर से एक सीधा brick का डब्बा: दो बड़ी दीवारें, बिना खिड़की के।", ["brick", "khidki"]),
 ("Upar ek curve... jo andar hall ki acoustic curve ko hi bahar tak le aata hai.", "ऊपर एक curve... जो अंदर hall की acoustic curve को ही बाहर तक ले आता है।", ["curve...", "acoustic"]),
 ("Andar deewaron pe metal ke bade tukde, sound waves ki shape mein, aur tiles ki dhaariyan.", "अंदर दीवारों पे metal के बड़े टुकड़े, sound waves की shape में, और tiles की धारियाँ।", ["metal", "waves"]),
 ("Matlab building khud bata rahi hai: ye awaaz ka ghar hai.", "[excited] मतलब building खुद बता रही है: ये आवाज़ का घर है।", ["awaaz"]),
 ("Comment karo: Neelam mein kabhi film dekhi hai?", "[warm] Comment करो: Neelam में कभी film देखी है?", ["film"]),
])
S["cd27"] = dict(series="CHANDIGARH DECODED", ep=27, title="Government Museum: partition ka khazana", lines=[
 ("1948. Lahore museum ka khazana do hisson mein baanta gaya: 60% Pakistan, 40% India.", "[intrigued] उन्नीस सौ अड़तालीस। Lahore museum का ख़ज़ाना दो हिस्सों में बाँटा गया: साठ percent Pakistan, चालीस India।", ["1948.", "khazana"]),
 ("India ke hisse ki 627 Gandhara murtiyan aakhir Chandigarh pahunchi.", "India के हिस्से की छह सौ सत्ताईस Gandhara मूर्तियाँ आख़िर Chandigarh पहुँचीं।", ["627", "Gandhara"]),
 ("Par pehle Amritsar, phir Shimla... lagbhag 20 saal tak koi pakka ghar nahi.", "पर पहले Amritsar, फिर Shimla... लगभग बीस साल तक कोई पक्का घर नहीं।", ["20", "ghar"]),
 ("1968 mein mila: Government Museum, Sector 10. Design Le Corbusier ka, unke sirf teen museums mein se ek.", "उन्नीस सौ अड़सठ में मिला: Government Museum, Sector दस। Design Le Corbusier का, उनके सिर्फ़ तीन museums में से एक।", ["1968", "teen"]),
 ("Building patle pillars pe uthi hai, neeche khuli jagah.", "Building पतले pillars पे उठी है, नीचे खुली जगह।", ["pillars", "khuli"]),
 ("Floors ko jodta hai ek lamba ramp: chalte chalte ek floor se doosre floor.", "Floors को जोड़ता है एक लंबा ramp: चलते चलते एक floor से दूसरे floor।", ["ramp:", "chalte"]),
 ("Roshni chhat ke paas se aati hai, louvers ke saath, taaki murtiyon pe seedhi dhoop na pade.", "रोशनी छत के पास से आती है, louvers के साथ, ताकि मूर्तियों पे सीधी धूप न पड़े।", ["Roshni", "dhoop"]),
 ("Matlab partition se bacha khazana, aur uske liye Corbusier ka banaya ghar.", "[excited] मतलब partition से बचा ख़ज़ाना, और उसके लिए Corbusier का बनाया घर।", ["khazana,", "ghar."]),
 ("Comment karo: Sector 10 ka museum dekha hai?", "[warm] Comment करो: Sector दस का museum देखा है?", ["dekha"]),
])
S["db15"] = dict(series="DRAWING BASICS", ep=15, title="Bubble diagram se design", lines=[
 ("Plan seedha draw mat karo. Pehle gol gol bubbles banao.", "[intrigued] Plan सीधा draw मत करो। पहले गोल गोल bubbles बनाओ।", ["mat", "bubbles"]),
 ("Ise kehte hain bubble diagram: har room ek circle, bina scale ke.", "इसे कहते हैं bubble diagram: हर room एक circle, बिना scale के।", ["bubble", "scale"]),
 ("Bada room, bada bubble. Store ya toilet, chhota bubble.", "बड़ा room, बड़ा bubble। Store या toilet, छोटा bubble।", ["bada", "chhota"]),
 ("Phir zones: public, private aur service. Living ek taraf, bedrooms doosri taraf.", "फिर zones: public, private और service। Living एक तरफ, bedrooms दूसरी तरफ।", ["zones:", "private"]),
 ("Jo rooms saath chahiye, unhe moti line se jodo, jaise kitchen aur dining.", "जो rooms साथ चाहिए, उन्हें मोटी line से जोड़ो, जैसे kitchen और dining।", ["moti", "kitchen"]),
 ("Aur arrows se raasta: entrance se kaun kahan jaayega.", "और arrows से रास्ता: entrance से कौन कहाँ जाएगा।", ["arrows", "entrance"]),
 ("Bubbles sahi baith gaye? Ab unhe rooms mein badlo... plan apne aap banne lagta hai.", "[excited] Bubbles सही बैठ गए? अब उन्हें rooms में बदलो... plan अपने आप बनने लगता है।", ["rooms", "plan"]),
 ("Save karo... agla episode: north arrow aur orientation.", "[warm] Save करो... अगला episode: north arrow और orientation।", ["Save", "north"]),
])
S["db16"] = dict(series="DRAWING BASICS", ep=16, title="North arrow: ek chhota arrow, badi baat", lines=[
 ("Plan sundar bana... par north arrow nahi? Toh plan adhoora hai.", "[intrigued] Plan सुंदर बना... पर north arrow नहीं? तो plan अधूरा है।", ["north", "adhoora"]),
 ("North arrow batata hai: site pe asli north kis taraf hai.", "North arrow बताता है: site पे असली north किस तरफ है।", ["asli", "north"]),
 ("Har plan pe lagao: floor plan, site plan, roof plan. Aur ho sake toh north sheet ke upar ki taraf.", "हर plan पे लगाओ: floor plan, site plan, roof plan। और हो सके तो north sheet के ऊपर की तरफ।", ["Har", "upar"]),
 ("Building tedhi ho toh do north: plan north drawing ke liye, true north asli disha.", "Building टेढ़ी हो तो दो north: plan north drawing के लिए, true north असली दिशा।", ["plan", "true"]),
 ("Kyun zaroori? Isi se pata chalta hai dhoop kis deewar pe padegi.", "क्यों ज़रूरी? इसी से पता चलता है धूप किस दीवार पे पड़ेगी।", ["dhoop", "deewar"]),
 ("India mein north wall pe seedhi dhoop lagbhag nahi aati: soft, thandi roshni.", "India में north wall पे सीधी धूप लगभग नहीं आती: soft, ठंडी रोशनी।", ["north", "thandi"]),
 ("East aur west pe sabse zyada dhoop: wahan chhoti khidkiyan aur shading.", "East और west पे सबसे ज़्यादा धूप: वहाँ छोटी खिड़कियाँ और shading।", ["East", "west"]),
 ("Ek chhota sa arrow... aur poore ghar ki garmi ka faisla.", "[excited] एक छोटा सा arrow... और पूरे घर की गर्मी का फ़ैसला।", ["arrow...", "garmi"]),
 ("Save karo... agla episode: roof plan aur terrace slope.", "[warm] Save करो... अगला episode: roof plan और terrace slope।", ["Save", "roof"]),
])
S["ae15"] = dict(series="ARCHITECTURE EXPLAINED", ep=15, title="IIM Ahmedabad: eent ko arch chahiye", lines=[
 ("Louis Kahn ne eent se poocha: tum kya banna chahti ho? Jawab mila: arch.", "[intrigued] Louis Kahn ने ईंट से पूछा: तुम क्या बनना चाहती हो? जवाब मिला: arch।", ["eent", "arch."]),
 ("IIM Ahmedabad: 1962 se kaam shuru, poora campus local laal eent ka.", "IIM Ahmedabad: उन्नीस सौ बासठ से काम शुरू, पूरा campus local लाल ईंट का।", ["1962", "laal"]),
 ("Par arch neeche se bahar ki taraf dhakka deta hai.", "पर arch नीचे से बाहर की तरफ धक्का देता है।", ["dhakka"]),
 ("Isliye Kahn ne arch ke neeche concrete ki patti daali: tie beam. Eent dabaav sambhalti hai, concrete khinchaav.", "इसलिए Kahn ने arch के नीचे concrete की पट्टी डाली: tie beam। ईंट दबाव संभालती है, concrete खिंचाव।", ["tie", "khinchaav."]),
 ("Aur moti deewarein, gehre openings: dhoop bahar, andar chhaon aur hawa.", "और मोटी दीवारें, गहरे openings: धूप बाहर, अंदर छाँव और हवा।", ["chhaon", "hawa."]),
 ("Comment karo: tumhare college mein arch hai?", "[warm] Comment करो: तुम्हारे college में arch है?", ["arch"]),
])
S["ae14"] = dict(series="ARCHITECTURE EXPLAINED", ep=14, title="Aangan: ghar ka natural AC", lines=[
 ("Aangan ke upar sheet daal di... aur ghar pehle se zyada garam ho gaya?", "[intrigued] आँगन के ऊपर sheet डाल दी... और घर पहले से ज़्यादा गरम हो गया?", ["sheet", "garam"]),
 ("Kyunki aangan sirf khuli jagah nahi, ghar ka natural AC hai.", "क्योंकि आँगन सिर्फ खुली जगह नहीं, घर का natural AC है।", ["natural", "AC"]),
 ("Din mein garam hawa halki hokar aangan se upar nikalti hai, aur kamron se hawa kheench leti hai. Ise kehte hain stack effect.", "दिन में गरम हवा हल्की होकर आँगन से ऊपर निकलती है, और कमरों से हवा खींच लेती है। इसे कहते हैं stack effect।", ["upar", "stack"]),
 ("Raat ko ulta: thandi hawa aangan mein neeche jama hoti hai, aur kamron tak pahunchti hai.", "रात को उल्टा: ठंडी हवा आँगन में नीचे जमा होती है, और कमरों तक पहुँचती है।", ["Raat", "thandi"]),
 ("Oonchi deewarein aangan ko chhaon deti hain. Isliye gehra, patla aangan thanda rehta hai.", "ऊँची दीवारें आँगन को छाँव देती हैं। इसीलिए गहरा, पतला आँगन ठंडा रहता है।", ["chhaon", "gehra,"]),
 ("Jaisalmer ki haveliyon mein do aangan: ek chhota, chhaon wala... aur ek bada, dhoop wala, jo garam hawa upar bhej kar poore ghar mein hawa chalata hai.", "Jaisalmer की हवेलियों में दो आँगन: एक छोटा, छाँव वाला... और एक बड़ा, धूप वाला, जो गरम हवा ऊपर भेज कर पूरे घर में हवा चलाता है।", ["do", "aangan:"]),
 ("Lesson: aangan dhakna hai to ventilator chhodo, warna wahi aangan garmi ka jaal ban jaata hai.", "[excited] Lesson: आँगन ढकना है तो ventilator छोड़ो, वरना वही आँगन गर्मी का जाल बन जाता है।", ["ventilator", "jaal"]),
 ("Comment karo: tumhare ghar mein aangan hai?", "[warm] Comment करो: तुम्हारे घर में आँगन है?", ["aangan"]),
])
# --- prepared 2026-12-11 02:30 IST by worker, NOT voiced yet (EL reserve until ~2027-01-08) ---
S["cd28"] = dict(series="CHANDIGARH DECODED", ep=28, title="College of Art: Lahore se Chandigarh", lines=[
 ("Jungle Book wale Rudyard Kipling ke pita ne jo art school shuru kiya... uska ek hissa aaj Chandigarh mein hai.", "[intrigued] Jungle Book वाले Rudyard Kipling के पिता ने जो art school शुरू किया... उसका एक हिस्सा आज Chandigarh में है।", ["Kipling", "Chandigarh"]),
 ("1875, Lahore: Mayo School of Art. Pehle principal: Lockwood Kipling.", "अठारह सौ पचहत्तर, Lahore: Mayo School of Art। पहले principal: Lockwood Kipling।", ["1875,", "Kipling."]),
 ("1947 mein Lahore Pakistan chala gaya, aur school wahin reh gaya.", "उन्नीस सौ सैंतालीस में Lahore Pakistan चला गया, और school वहीं रह गया।", ["1947", "wahin"]),
 ("Toh 16 August 1951 ko Shimla mein naya art school shuru hua, Mayo School ke model pe.", "तो सोलह August उन्नीस सौ इक्यावन को Shimla में नया art school शुरू हुआ, Mayo School के model पे।", ["Shimla", "naya"]),
 ("1962 mein ye Chandigarh aaya: Sector 10, Government Museum ke bilkul bagal mein.", "उन्नीस सौ बासठ में ये Chandigarh आया: Sector दस, Government Museum के बिल्कुल बगल में।", ["1962", "bagal"]),
 ("Le Corbusier ne museum aur college ko ek saath, ek cultural complex ki tarah socha.", "Le Corbusier ने museum और college को एक साथ, एक cultural complex की तरह सोचा।", ["cultural", "complex"]),
 ("Andar bade studios, aur natural roshni: painter ke liye sabse zaroori cheez.", "अंदर बड़े studios, और natural रोशनी: painter के लिए सबसे ज़रूरी चीज़।", ["studios,", "roshni:"]),
 ("Lahore se Shimla, Shimla se Chandigarh: ek art school ka 87 saal ka safar.", "[excited] Lahore से Shimla, Shimla से Chandigarh: एक art school का सत्तासी साल का सफ़र।", ["87", "safar."]),
 ("Comment karo: is college ke kisi artist ko jaante ho?", "[warm] Comment करो: इस college के किसी artist को जानते हो?", ["artist"]),
])
S["db17"] = dict(series="DRAWING BASICS", ep=17, title="Roof plan aur terrace slope", lines=[
 ("Chhat pe paani ruk gaya? Galti roof plan mein hui thi.", "[intrigued] छत पे पानी रुक गया? गलती roof plan में हुई थी।", ["paani", "roof"]),
 ("Roof plan matlab building ko upar se dekhna: chhat, parapet, tanki, seedhi ka mumty.", "Roof plan मतलब building को ऊपर से देखना: छत, parapet, टंकी, सीढ़ी का mumty।", ["upar", "parapet,"]),
 ("Flat chhat dikhti flat hai... par hoti nahi. Usme halka slope hota hai.", "Flat छत दिखती flat है... पर होती नहीं। उसमें हल्का slope होता है।", ["flat", "slope"]),
 ("Kam se kam lagbhag 1 in 100: yaani har metre pe 1 centimetre neeche.", "कम से कम लगभग one in hundred: यानी हर metre पे एक centimetre नीचे।", ["100:", "centimetre"]),
 ("Plan pe ye slope arrows se dikhate hain: arrow paani ki disha mein, seedha outlet ki taraf.", "Plan पे ये slope arrows से दिखाते हैं: arrow पानी की दिशा में, सीधा outlet की तरफ़।", ["arrows", "outlet"]),
 ("Outlet pe rainwater pipe. Thumb rule: lagbhag har 40 square metre chhat pe ek 100 mm ka pipe.", "Outlet पे rainwater pipe। Thumb rule: लगभग हर चालीस square metre छत पे एक सौ mm का pipe।", ["40", "pipe."]),
 ("Aur kam se kam do outlets: ek band ho jaaye, toh doosra kaam kare.", "और कम से कम दो outlets: एक बंद हो जाए, तो दूसरा काम करे।", ["do", "doosra"]),
 ("Arrows sahi, outlets sahi... toh chhat pe ek boond nahi rukegi.", "[excited] Arrows सही, outlets सही... तो छत पे एक बूँद नहीं रुकेगी।", ["sahi...", "boond"]),
 ("Save karo... agla episode: levels, plus zero zero ka matlab.", "[warm] Save करो... अगला episode: levels, plus zero zero का मतलब।", ["Save", "levels,"]),
])
S["ae16"] = dict(series="ARCHITECTURE EXPLAINED", ep=16, title="Lotus Temple: 27 petals ka structure", lines=[
 ("Lotus Temple marble ka nahi hai. Har petal concrete ka hai, marble sirf upar ki chaadar.", "[intrigued] Lotus Temple marble का नहीं है। हर petal concrete का है, marble सिर्फ़ ऊपर की चादर।", ["concrete", "chaadar."]),
 ("27 petals, teen teen ke group mein: aur building ke nau side, nau darwaze.", "सत्ताईस petals, तीन तीन के group में: और building के नौ side, नौ दरवाज़े।", ["27", "nau"]),
 ("Har petal ek curved shell hai. Curve hi uski taakat hai, jaise ande ka chhilka.", "हर petal एक curved shell है। Curve ही उसकी ताकत है, जैसे अंडे का छिलका।", ["curved", "ande"]),
 ("Ye shells site pe hi dhaali gayi, aur andar se bina plaster ke chhod di gayi.", "ये shells site पे ही ढाली गईं, और अंदर से बिना plaster के छोड़ दी गईं।", ["dhaali", "plaster"]),
 ("Bahar Greece ke Pentelic marble ki safed chaadar chadhi.", "बाहर Greece के Pentelic marble की सफ़ेद चादर चढ़ी।", ["Greece", "safed"]),
 ("Aur thandak bina AC: neeche basement ke openings se hawa andar, upar ke opening se garam hawa bahar. Chimney jaisa.", "और ठंडक बिना AC: नीचे basement के openings से हवा अंदर, ऊपर के opening से गरम हवा बाहर। Chimney जैसा।", ["AC:", "Chimney"]),
 ("Chaaron taraf nau pool: patte, taaki phool paani pe tairta lage.", "चारों तरफ़ नौ pool: पत्ते, ताकि फूल पानी पे तैरता लगे।", ["pool:", "tairta"]),
 ("Matlab phool ki shape sirf sundar nahi: curve se taakat, khulepan se hawa.", "[excited] मतलब फूल की shape सिर्फ़ सुंदर नहीं: curve से ताकत, खुलेपन से हवा।", ["taakat,", "hawa."]),
 ("Comment karo: Lotus Temple andar se dekha hai?", "[warm] Comment करो: Lotus Temple अंदर से देखा है?", ["andar"]),
])
# --- prepared 2026-12-11 (worker run 2), NOT voiced yet (EL reserve until ~2027-01-08) ---
S["cd29"] = dict(series="CHANDIGARH DECODED", ep=29, title="Le Corbusier Centre: jahan sheher bana", lines=[
 ("Poora Chandigarh ek chhote se daftar mein design hua tha... aur wo daftar aaj bhi khada hai.", "[intrigued] पूरा Chandigarh एक छोटे से दफ़्तर में design हुआ था... और वो दफ़्तर आज भी खड़ा है।", ["daftar", "khada"]),
 ("Sector 19 ka Old Architects' Office: yahin Le Corbusier aur unki team ne sheher ke plan banaye.", "Sector उन्नीस का Old Architects' Office: यहीं Le Corbusier और उनकी team ने शहर के plan बनाए।", ["19", "plan"]),
 ("1965 tak yahi kaam chala, phir planning department Sector 9 ke Secretariat chala gaya.", "उन्नीस सौ पैंसठ तक यही काम चला, फिर planning department Sector नौ के Secretariat चला गया।", ["1965", "Secretariat"]),
 ("Building Pierre Jeanneret ki design: porch pe concrete ka khula shell, dhalwaan chhat pe pehle se bane beam.", "Building Pierre Jeanneret की design: porch पे concrete का खुला shell, ढलवाँ छत पे पहले से बने beam।", ["shell,", "beam."]),
 ("Farsh pe brick tiles, darwazon pe jute ke panel: sasta, local, naya experiment.", "फ़र्श पे brick tiles, दरवाज़ों पे jute के panel: सस्ता, local, नया experiment।", ["jute", "sasta,"]),
 ("Aur bina machine ke aaram: tez dhoop bahar, naram roshni andar, hawa aar paar.", "और बिना machine के आराम: तेज़ धूप बाहर, नरम रोशनी अंदर, हवा आर पार।", ["dhoop", "hawa"]),
 ("6 October 2008, Corbusier ke janamdin pe, ye ban gaya Le Corbusier Centre: sketches, photos, aur unki apni table aur kursi.", "छह October दो हज़ार आठ, Corbusier के जन्मदिन पे, ये बन गया Le Corbusier Centre: sketches, photos, और उनकी अपनी table और कुर्सी।", ["janamdin", "kursi."]),
 ("Jis office se ek poora sheher nikla... wahan entry aaj bhi free hai.", "[excited] जिस office से एक पूरा शहर निकला... वहाँ entry आज भी free है।", ["sheher", "free"]),
 ("Comment karo: Le Corbusier Centre gaye ho?", "[warm] Comment करो: Le Corbusier Centre गए हो?", ["gaye"]),
])
S["db18"] = dict(series="DRAWING BASICS", ep=18, title="Levels: +0.00 ka matlab", lines=[
 ("Drawing pe plus zero zero likha hai... par ye zameen nahi hai.", "[intrigued] Drawing पे plus zero zero लिखा है... पर ये ज़मीन नहीं है।", ["zero", "zameen"]),
 ("Building ki har height ek hi reference se naapte hain. Ise kehte hain datum.", "Building की हर height एक ही reference से नापते हैं। इसे कहते हैं datum।", ["reference", "datum."]),
 ("Aksar ground floor ka finished floor level, yaani FFL, hi plus zero zero hota hai.", "अक्सर ground floor का finished floor level, यानी FFL, ही plus zero zero होता है।", ["FFL,", "zero"]),
 ("Toh bahar ki road minus mein aati hai: jaise minus 0.45, yaani 45 centimetre neeche.", "तो बाहर की road minus में आती है: जैसे minus zero point four five, यानी पैंतालीस centimetre नीचे।", ["minus", "45"]),
 ("Model bye-laws mein plinth kam se kam 45 centimetre: taaki baarish ka paani ghar mein na ghuse.", "Model bye-laws में plinth कम से कम पैंतालीस centimetre: ताकि बारिश का पानी घर में न घुसे।", ["45", "paani"]),
 ("Dhyan do: FFL tiles ke upar hai. Slab uske thoda neeche, beech mein tiles aur masala.", "ध्यान दो: FFL tiles के ऊपर है। Slab उसके थोड़ा नीचे, बीच में tiles और मसाला।", ["tiles", "neeche,"]),
 ("Upar ki manzil? Floor to floor height jodo: jaise plus 3.30.", "ऊपर की मंज़िल? Floor to floor height जोड़ो: जैसे plus three point three zero।", ["manzil?", "3.30."]),
 ("Section mein level ek chhote nishan ke saath, plan mein ek box mein likhte hain.", "Section में level एक छोटे निशान के साथ, plan में एक box में लिखते हैं।", ["nishan", "box"]),
 ("Ek reference, saari heights usi se... site pe koi confusion nahi.", "[excited] एक reference, सारी heights उसी से... site पे कोई confusion नहीं।", ["Ek", "confusion"]),
 ("Save karo... agla episode: furniture plan, sahi size.", "[warm] Save करो... अगला episode: furniture plan, सही size।", ["Save", "furniture"]),
])
S["ae17"] = dict(series="ARCHITECTURE EXPLAINED", ep=17, title="Aranya: adhoora ghar, poora idea", lines=[
 ("Is architect ne jaan boojh ke poora ghar nahi banaya... aur isi kaam ko duniya bhar mein inaam mila.", "[intrigued] इस architect ने जान बूझ के पूरा घर नहीं बनाया... और इसी काम को दुनिया भर में इनाम मिला।", ["nahi", "inaam"]),
 ("Indore, 1980s: B.V. Doshi ka Aranya, garib aur middle class parivaron ke liye.", "Indore, उन्नीस सौ अस्सी का दशक: B.V. Doshi का Aranya, गरीब और middle class परिवारों के लिए।", ["Indore,", "Aranya,"]),
 ("Sabse garib parivaar ko mila: ek plot, ek pakka plinth, toilet wala service core, aur bas ek kamra.", "सबसे गरीब परिवार को मिला: एक plot, एक पक्का plinth, toilet वाला service core, और बस एक कमरा।", ["plinth,", "kamra."]),
 ("Baaki ghar? Parivaar khud banaye, jab paisa aaye. Kamra, phir doosra, phir upar ki manzil.", "बाकी घर? परिवार खुद बनाए, जब पैसा आए। कमरा, फिर दूसरा, फिर ऊपर की मंज़िल।", ["khud", "manzil."]),
 ("Plinth aur core pehle se sahi, toh ghar kitna bhi badhe, paani aur drainage theek rahe.", "Plinth और core पहले से सही, तो घर कितना भी बढ़े, पानी और drainage ठीक रहे।", ["sahi,", "badhe,"]),
 ("Gharon ke beech aangan aur patli galiyan: bachche khelein, padosi milein.", "घरों के बीच आँगन और पतली गलियाँ: बच्चे खेलें, पड़ोसी मिलें।", ["aangan", "galiyan:"]),
 ("Aaj 6,500 se zyada ghar, aur 80,000 se zyada log.", "आज साढ़े छह हज़ार से ज़्यादा घर, और अस्सी हज़ार से ज़्यादा लोग।", ["6,500", "80,000"]),
 ("Aga Khan Award mila, aur 2018 mein Doshi bane Pritzker jeetne wale pehle Indian.", "Aga Khan Award मिला, और दो हज़ार अठारह में Doshi बने Pritzker जीतने वाले पहले Indian।", ["Pritzker", "pehle"]),
 ("Design ghar nahi tha... design tha ghar ke badhne ka tareeka.", "[excited] Design घर नहीं था... design था घर के बढ़ने का तरीका।", ["badhne", "tareeka."]),
 ("Comment karo: tumhara ghar bhi dheere dheere bana?", "[warm] Comment करो: तुम्हारा घर भी धीरे धीरे बना?", ["dheere"]),
])
