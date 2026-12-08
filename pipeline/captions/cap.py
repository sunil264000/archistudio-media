import json, os
b = {q['ep']: q for q in json.load(open('/home/claude/q3/bank.json'))}
TAGS_Q = "#architecture #architecturestudent #barch #archiquiz #architecturequiz #civilengineering #designstudent #nata #jeepaper2 #hinglish"
TAGS_C = "#chandigarh #chandigarhcity #lecorbusier #citybeautiful #urbanplanning #architecture #tricity #chandigarhdiaries #mohali #panchkula"
TAGS_A = "#architecture #architecturestudent #barch #civilengineering #structure #construction #buildingconstruction #designstudent #hinglish #learnarchitecture"
NOTE = "\n\n(Visuals and voice made with digital tools incl. AI voice. Facts checked from published sources.)"
out = {}
hooks_q = {1:"GK nahi, dimaag ka test. Architect jaisa socho 🧠",2:"Sirf 10% log ye 6 sawaal sahi karte hain. Tum?",3:"Seedhi galat bani to poori building fail. Test do 👇",4:"Scale samajh aaya? Ye 6 sawaal bata denge.",5:"Sun ko samjho, AC ka bill aadha. Quiz time ☀️",6:"Eent ka pattern pehchano. 6/6 kaun karega?",7:"Arch, truss, dome... force kahan jaata hai?",8:"Masters ki tarah socho. Ye quiz asaan nahi hai.",9:"FAR, ground coverage... byelaws ka maths. Calculator band 🧮",10:"Concrete, steel, timber: kaun kis mein strong?",11:"Door, stair, counter... insaan ka naap. Test karo.",12:"Baoli se jaali tak: Indian architecture ka dimaag.",13:"Light aur sound: designer ka chhupa hathiyaar.",14:"Building ki jaan neeche hoti hai. Foundation quiz.",15:"Roof pehchano, paani ka raasta samjho 🌧️",16:"Style detective: building dekh ke movement batao.",17:"Chandigarh ka plan kitna jaante ho? Proof do 👇",18:"Site pe ye galti = crack. 6 sawaal, 5 sec each.",19:"Green building sirf paudhe nahi hai. Test karo 🌱"}
for ep, q in b.items():
    name = f"Archi Quiz Ep{ep:02d} {q['short'].title()}"
    out[name] = f"""{hooks_q.get(ep,'')}

Archi Quiz Ep {ep:02d}: {' '.join(q['title']).title()}
6 sawaal • har sawaal pe 5 second • explanation saath mein.

Apna score comment karo: 0-2 / 3-4 / 5-6 🎯
Jo dost 6/6 laa sakta hai, usse tag karo.

📌 Pehli quiz miss ki? Ep 01 se shuru karo, profile pe pinned hai.
Roz nayi quiz. Follow @strugglingarchistudent

{TAGS_Q}"""
S = json.load(open('/home/claude/story/scripts.json'))
S['cd01'] = {'title':'Chandigarh kyun bana','lines':[['1947. Punjab ka capital Lahore, Pakistan chala gaya. Ab kya?']]}
cdq = {"cd01":"Tum Chandigarh ke kaunse sector mein rehte ho?","cd02":"Mayer ka fan-shape plan banta to Chandigarh kaisa hota? Comment karo.","cd03":"Tum Chandigarh ke kaunse 'organ' mein rehte ho? 😄","cd04":"Tumhare sector ki market kitni door hai? Minutes mein batao.","cd05":"Tumhe kya lagta hai: superstition ya planning?","cd06":"Tumhare ghar ke saamne kaunsi V-road hai?","cd07":"Sukhna pe last baar kab gaye the?","cd08":"Rock Garden mein tumhara favourite sculpture kaunsa hai?","cd09":"Open Hand ka matlab tumhare liye kya hai?","cd10":"Sector 17 plaza mein tumhari favourite jagah?"}
aeq = {"ae01":"Next kaunsa structure decode karein? Comment karo.","ae02":"Ghar mein beam dekho: depth zyada hai ya width?","ae03":"Kabhi balcony mein crack dekha hai?","ae04":"Tumhare ghar ki seedhi ka riser kitna hai? Naap ke batao 📏","ae05":"Tumhari diwar mein kaunsa bond hai? Photo socho, naam batao.","ae06":"Kabhi khidki ke upar diagonal crack dekha hai?","ae07":"Tumhari khidki ke chhajje ki projection kitni hai? Naap ke batao 📏","ae08":"Ghar mein seelan kahan aati hai: neeche ya upar?","ae09":"Kabhi kisi building ya flyover mein ye joint dekha hai?"}
for k, v in S.items():
    n = int(k[2:]); series = "Chandigarh Decoded" if k.startswith("cd") else "Architecture Explained"
    first = "Chandigarh Decoded Ep 01 (Chandigarh kyun bana)" if k.startswith("cd") else "Architecture Explained Ep 01 (Load path)"
    prev = f"\n⏪ Pichla episode: Ep {n-1:02d}." if n > 1 else ""
    hook = v['lines'][0][0]
    cred = "\nImagery: Esri, Maxar, Earthstar Geographics." if k.startswith("cd") else ""
    if k in ("cd07", "cd09"): cred += "\nPhoto: Palace of Assembly by UnpetitproleX, CC BY-SA 4.0 (Wikimedia Commons)."
    out[f"{series} Ep{n:02d} {v['title']}"] = f"""{hook}

{series} • Ep {n:02d}: {v['title']}

💬 {(cdq|aeq)[k]}{prev}
📌 Shuru se samajhna hai? {first} dekho, profile pe pinned.
Next episode kal. Follow @strugglingarchistudent{cred}

{TAGS_C if k.startswith('cd') else TAGS_A}{NOTE}"""
json.dump(out, open('captions.json','w'), ensure_ascii=False, indent=1)
print(len(out)); print(list(out.values())[-1])
