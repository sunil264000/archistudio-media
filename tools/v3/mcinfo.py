"""Metricool info JSON for a voiced reel (IG reel + YT short). python3 tools/v3/mcinfo.py <id> <media_url> <YYYY-MM-DDTHH:MM:SS> <dur_s>"""
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..") if "dd" in __file__ or "v3" in __file__ else _o.path.dirname(_o.path.abspath(__file__)))
from caption_v2 import v2 as _v2
import json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
k, media, date, dur = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
c = json.load(open(f"{ROOT}/state/captions_v3.json"))[k]
info = {"autoPublish": True, "draft": False, "descendants": [], "firstCommentText": c["first_comment"], "hasNotReadNotes": False,
        "media": [media], "mediaAltText": [], "videoCoverMilliseconds": int(dur * 1000 - 80),
        "providers": [{"network": "instagram"}, {"network": "youtube"}], "publicationDate": {"dateTime": date, "timezone": "Asia/Calcutta"},
        "shortener": False, "smartLinkData": {"ids": []}, "text": c["ig"],
        "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True},
        "youtubeData": {"title": c["yt_title"], "type": "short", "privacy": "public", "category": "EDUCATION", "madeForKids": False,
                        "isAiGeneratedContent": False, "tags": c["yt_tags"]}}
info["text"] = _v2(info["text"], __import__("re").match(r"[a-z]+", sys.argv[1]).group())
print(json.dumps(info, ensure_ascii=False))
