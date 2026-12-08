"""Metricool info JSON for a voiced reel (IG reel + YT short). python3 tools/v3/mcinfo.py <id> <media_url> <YYYY-MM-DDTHH:MM:SS> <dur_s>"""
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
print(json.dumps(info, ensure_ascii=False))
