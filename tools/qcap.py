"""Quiz caption + Metricool info JSON. python3 tools/qcap.py <ep> <media_url> <date YYYY-MM-DDTHH:MM:SS>"""
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..") if "dd" in __file__ or "v3" in __file__ else _o.path.dirname(_o.path.abspath(__file__)))
from caption_v2 import v2 as _v2
import json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b = {e["ep"]: e for e in json.load(open(f"{ROOT}/pipeline/q3/bank.json"))}
def cap(ep):
    e = b[ep]; t = " ".join(e["title"]).replace("  ", " ").title().replace("&", "&")
    import csv
    for r in csv.DictReader(open(f"{ROOT}/content/tracker.csv", encoding="utf-8")):
        if r["id"] == f"q{ep:02d}" and r["title"]: t = r["title"]
    ig = (f"{e['hook']}\n\nArchi Quiz Ep {ep:02d}: {t}\n6 sawaal • har sawaal pe 5 second • explanation saath mein.\n\n"
          "Apna score comment karo: 0-2 / 3-4 / 5-6 🎯\nJo dost 6/6 laa sakta hai, usse tag karo.\n\n"
          "📌 Pehli quiz miss ki? Ep 01 se shuru karo, profile pe pinned hai.\nRoz nayi quiz. Follow @the.arch_studio_\n\n"
          "#architecture #architecturestudent #barch #archiquiz #architecturequiz #civilengineering #designstudent #nata #jeepaper2 #hinglish")
    return t, ig
if __name__ == "__main__":
    ep, media, date = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    t, ig = cap(ep)
    info = {"autoPublish": True, "draft": False, "descendants": [], "firstCommentText": "Score kitna aaya? 0-2 / 3-4 / 5-6 👇", "hasNotReadNotes": False,
            "media": [media], "mediaAltText": [], "videoThumbnailUrl": f"https://raw.githubusercontent.com/sunil264000/archistudio-media/main/v/q{ep:02d}_cover.jpg",
            "providers": [{"network": "instagram"}, {"network": "youtube"}], "publicationDate": {"dateTime": date, "timezone": "Asia/Calcutta"},
            "shortener": False, "smartLinkData": {"ids": []}, "text": ig,
            "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": False},
            "youtubeData": {"title": f"{t.rstrip('?')}? Quiz | Archi Quiz Ep {ep:02d} #shorts", "type": "short", "privacy": "public", "category": "EDUCATION", "madeForKids": False,
                            "isAiGeneratedContent": False, "tags": ["architecture quiz", "architecture student", "b arch", "civil engineering quiz", "nata preparation", "jee paper 2", "architecture hinglish", "archi studio"]}}
    info["text"] = _v2(info["text"], "q")
    print(json.dumps(info, ensure_ascii=False))
