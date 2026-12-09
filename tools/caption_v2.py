"""Caption v2 (growth, 2026-12-09): share + save CTAs, 5 focused hashtags, keyword-first.
Instagram ranks Reels on watch time, sends per reach and likes per reach; sends weigh most for
non-follower reach, saves count more than likes. So every caption asks for a SEND and a SAVE.
  python3 tools/caption_v2.py <series> < old_caption.txt  > new_caption.txt
  series: q | dd | cd | ae | db
"""
import sys, re
TAGS = {"q": "#architecture #architecturestudent #barch #archiquiz #nata",
        "dd": "#civilengineering #construction #constructiondetails #architecturestudent #barch",
        "cd": "#chandigarh #lecorbusier #architecture #urbanplanning #architecturestudent",
        "ae": "#architecture #architecturestudent #civilengineering #construction #barch",
        "db": "#architecturedrawing #technicaldrawing #architecturestudent #barch #drafting",
        "b30": "#architecture #famousbuildings #lecorbusier #architecturestudent #chandigarh",
        "p3d": "#floorplan #2bhk #houseplan #architecturestudent #homedesign",
        "mf": "#civilengineering #construction #constructiontips #architecturestudent #homeconstruction"}
SEND = {"q": "📤 Ye quiz us dost ko SEND karo jo 6/6 ka daava karta hai.",
        "dd": "📤 Us dost ko bhejo jiska ghar ban raha hai, kaam aayega.",
        "cd": "📤 Chandigarh wale dost ko bhejo, dekhte hain usko pata tha?",
        "ae": "📤 Us dost ko bhejo jo architecture ko 'bas design' samajhta hai.",
        "db": "📤 Apne batchmate ko bhejo, jury se pehle kaam aayega.",
        "b30": "📤 Us dost ko bhejo jo is building ke paas se roz guzarta hai.",
        "p3d": "📤 Us dost ko bhejo jo ghar banwane ka soch raha hai.",
        "mf": "📤 Us dost ko bhejo jiska ghar ban raha hai, mistri ki baaton mein na aaye."}
SAVE = {"q": "💾 Save karo, NATA/exam se pehle revise karna.", "dd": "💾 Save karo, site pe kaam aayega.",
        "cd": "💾 Save karo, Chandigarh trip pe kaam aayega.", "ae": "💾 Save karo, jury mein kaam aayega.",
        "db": "💾 Save karo, sheet banate waqt kaam aayega.",
        "b30": "💾 Save karo, trip / jury mein kaam aayega.", "p3d": "💾 Save karo, apna plan banate waqt kaam aayega.",
        "mf": "💾 Save karo, site pe numbers yaad rahenge."}
# Earning (2026-12-09): soft product line on student-focused series. Store: https://the-arch-studio.vercel.app (link in bio).
SHOP = {"q": "📐 Free AutoCAD sample + 1/2/3 BHK drawing bundle: link in bio",
        "db": "📐 Free AutoCAD sample + 1/2/3 BHK drawing bundle: link in bio",
        "dd": "📐 Construction details + BHK working drawings (DXF): link in bio",
        "ae": "📐 Free AutoCAD sample + BHK drawing bundle: link in bio",
        "p3d": "📐 Ye plan DXF mein chahiye? BHK drawing bundle: link in bio"}
def v2(text, s):
    lines = [l for l in text.split("\n")]
    out = []
    for l in lines:
        if l.startswith("#"): continue                                   # old hashtag block
        if "usse tag karo" in l or l.startswith("📤") or l.startswith("💾") or l.startswith("📐"): continue
        out.append(l)
    body = "\n".join(out).rstrip()
    # put CTAs before the "Follow" line
    cta = SEND.get(s, SEND["q"]) + "\n" + SAVE.get(s, SAVE["q"]) + ("\n" + SHOP[s] if s in SHOP else "")
    if "Follow @the.arch_studio_" in body:
        i = body.rfind("\n", 0, body.find("Follow @the.arch_studio_"))
        body = body[:i] + "\n" + cta + body[i:]
    else: body += "\n\n" + cta
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body + "\n\n" + TAGS.get(s, TAGS["ae"])
if __name__ == "__main__":
    print(v2(sys.stdin.read(), sys.argv[1]))
