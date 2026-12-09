"""Metricool post info for a Detail Decoded reel.
Usage: python3 tools/dd/ddcap.py <ddNN> <media_url> <YYYY-MM-DDTHH:MM:SS> [cover_ms]"""
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..") if "dd" in __file__ or "v3" in __file__ else _o.path.dirname(_o.path.abspath(__file__)))
from caption_v2 import v2 as _v2
import sys, json, os
i, media, when = sys.argv[1], sys.argv[2], sys.argv[3]
S = json.load(open(f"tools/dd/specs/{i}.json"))
ep = S["ep"]; t1, t2 = S["title"]
title = f"{t1.rstrip(':')} {t2.title()}"
facts = [l["label"] for l in S["layers"] if l.get("label")]
src = S.get("sources", [])
text = (f"{S['hook']}\n\nDetail Decoded • Ep {ep:02d}: {t1} {t2.title()}\n\n" +
        "Layer by layer:\n" + "\n".join(f"▫️ {f}" for f in facts[::-1]) +
        f"\n\n{S['end'][0].rstrip(',')} {S['end'][1]}.\n\n💾 Save karo, site pe kaam aayega.\n{S['next']}\nFollow @the.arch_studio_\n\n"
        "Sources: " + "; ".join(src) + "\n\n#architecture #civilengineering #construction #buildingconstruction #architecturestudent #barch #constructiondetails #hinglish #detaildecoded")
info = {"autoPublish": True, "draft": False, "descendants": [], "firstCommentText": S.get("comment", "Agla detail kaunsa decode karun? Comment karo 👇"),
        "hasNotReadNotes": False, "media": [media], "mediaAltText": [], "providers": [{"network": "instagram"}, {"network": "youtube"}],
        "publicationDate": {"dateTime": when, "timezone": "Asia/Calcutta"}, "shortener": False, "smartLinkData": {"ids": []}, "text": text,
        "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": False},
        "youtubeData": {"title": f"{title} | Detail Decoded Ep {ep:02d} #shorts"[:100], "type": "short", "privacy": "public", "category": "EDUCATION",
                        "madeForKids": False, "isAiGeneratedContent": False,
                        "tags": ["construction detail", "civil engineering", "architecture student", "building construction", "b arch", "hinglish", "archi studio"]}}
if len(sys.argv) > 4: info["videoCoverMilliseconds"] = int(sys.argv[4])
info["text"] = _v2(info["text"], "dd")
print(json.dumps(info, ensure_ascii=False))
