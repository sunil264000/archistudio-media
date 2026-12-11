"""Metricool post info for a Myth vs Fact reel (Instagram reel + YouTube Short).
Usage: python3 tools/mf/mfcap.py <mfNN> <media_url> <YYYY-MM-DDTHH:MM:SS> [cover_url]"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from caption_v2 import v2
i, media, when = sys.argv[1:4]
sp = f"tools/mf/specs/{i}.json"
if not os.path.exists(sp): sp = f"tools/db/specs/{i}.json"  # Drawing Basics silent eps
S = json.load(open(sp)); ep = S["ep"]
SN, CS, LM, LF = S.get("series_name", "Myth vs Fact"), S.get("cap_series", "mf"), S.get("cap_myth", "Myth"), S.get("cap_fact", "Fact")
body = " ".join(S["hook"]) + "\n\n" + f"{SN} • Ep {ep:02d}: {S['title']}\n\n"
for k, m in enumerate(S["myths"], 1):
    body += f"❌ {LM} {k}: {m['myth']}\n✅ {LF}: {m['fact']} ({m['src']})\n\n"
body += S.get("note", "Note: numbers normal conditions ke liye hain; site pe final faisla structural engineer ka.") + "\n\n" + f"{S['ask']} 👇\n\n{S['next']}\nFollow @the.arch_studio_\n\nSources: " + "; ".join(S["sources"])
info = {"autoPublish": True, "draft": False, "descendants": [], "firstCommentText": S["comment"], "hasNotReadNotes": False, "media": [media], "mediaAltText": [],
        "providers": [{"network": "instagram"}, {"network": "youtube"}], "publicationDate": {"dateTime": when, "timezone": "Asia/Calcutta"},
        "shortener": False, "smartLinkData": {"ids": []}, "text": v2(body, CS),
        "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": False},
        "youtubeData": {"title": S["yt_title"][:100], "type": "short", "privacy": "public", "category": "EDUCATION", "madeForKids": False,
                        "isAiGeneratedContent": False, "tags": S["tags"]}}
if len(sys.argv) > 4: info["videoThumbnailUrl"] = sys.argv[4]
print(json.dumps(info, ensure_ascii=False))
