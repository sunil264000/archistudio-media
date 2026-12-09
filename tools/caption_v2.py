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
        "db": "#architecturedrawing #technicaldrawing #architecturestudent #barch #drafting"}
SEND = {"q": "📤 Ye quiz us dost ko SEND karo jo 6/6 ka daava karta hai.",
        "dd": "📤 Us dost ko bhejo jiska ghar ban raha hai, kaam aayega.",
        "cd": "📤 Chandigarh wale dost ko bhejo, dekhte hain usko pata tha?",
        "ae": "📤 Us dost ko bhejo jo architecture ko 'bas design' samajhta hai.",
        "db": "📤 Apne batchmate ko bhejo, jury se pehle kaam aayega."}
SAVE = {"q": "💾 Save karo, NATA/exam se pehle revise karna.", "dd": "💾 Save karo, site pe kaam aayega.",
        "cd": "💾 Save karo, Chandigarh trip pe kaam aayega.", "ae": "💾 Save karo, jury mein kaam aayega.",
        "db": "💾 Save karo, sheet banate waqt kaam aayega."}
def v2(text, s):
    lines = [l for l in text.split("\n")]
    out = []
    for l in lines:
        if l.startswith("#"): continue                                   # old hashtag block
        if "usse tag karo" in l or l.startswith("📤") or l.startswith("💾"): continue
        out.append(l)
    body = "\n".join(out).rstrip()
    # put CTAs before the "Follow" line
    cta = SEND[s] + "\n" + SAVE[s]
    if "Follow @the.arch_studio_" in body:
        i = body.rfind("\n", 0, body.find("Follow @the.arch_studio_"))
        body = body[:i] + "\n" + cta + body[i:]
    else: body += "\n\n" + cta
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body + "\n\n" + TAGS[s]
if __name__ == "__main__":
    print(v2(sys.stdin.read(), sys.argv[1]))
