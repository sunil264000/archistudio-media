"""Merge live post links + stats from Metricool into state/feed_live.json, then (optionally) rebuild the feed.

The agent pulls two Metricool tables with getAnalyticsDataByMetrics (brandId 8653064, from = 30 days ago, to = now)
and saves the raw `rows` arrays to a JSON file:
  {"ig": rows of [IGRE02, IGRE03, IGRE06, IGRE23, IGRE10, IGRE07, IGRE12, IGRE21],   # time, caption, url, views, likes, comments, saves, shares
   "yt": rows of [YTVP02, YTVP17, YTVP05, YTVP06, YTVP09, YTVP11, YTVP12],          # time, title, url, views, likes, comments, shares
   "err": {"<id>": ["youtube"]},                                                      # optional: providers with status ERROR
   "posts": <getScheduledPosts data for the last 3 days>}                             # optional, best: has PUBLISHED publicUrl + ERROR
Usage: python3 tools/feed/live_update.py /tmp/live.json [--build]
Reels are matched by the series name + episode number in the caption / title, so no ids are needed."""
import json, re, sys, csv, os, subprocess
SER = [("chandigarh decoded", "cd"), ("archi quiz", "q"), ("architecture explained", "ae"), ("drawing basics", "db"), ("detail decoded", "dd"), ("building in 30", "b30"), ("plan to 3d", "p3d"), ("myth vs fact", "mf"), ("plot to plan", "pp"), ("ek plot 4 chehre", "es"), ("ghar ka naksha", "gn")]
# Reels whose captions carry no "<series> Ep NN" (viral swings vs, bundle promos): caption/title prefix -> id, in state/feed_hooks.json
HOOKS = json.load(open('state/feed_hooks.json')) if os.path.exists('state/feed_hooks.json') else {}
def rid(text):
    t = (text or "").lower()
    for pre, i in HOOKS.items():
        if t.startswith(pre.lower()): return i
    for name, p in SER:
        if name in t:
            m = re.search(name + r"[^0-9]{0,12}?ep\s*0*(\d+)", t)
            if m: return f"{p}{int(m.group(1)):02d}"
    return None
def num(v):
    try: return int(float(v))
    except (TypeError, ValueError): return None
src = json.load(open(sys.argv[1]))
P = 'state/feed_live.json'; live = json.load(open(P)) if os.path.exists(P) else {}
seen = set()
for r in src.get("ig", []):
    i = rid(r[1])
    if not i: continue
    e = live.setdefault(i, {}); e.setdefault("live", {})["instagram"] = r[2]
    st = {k: num(v) for k, v in zip(("views", "likes", "comments", "saves", "shares"), r[3:8]) if num(v) is not None}
    if st: e["stats"] = st
    seen.add(i)
for r in src.get("yt", []):
    i = rid(r[1])
    if not i: continue
    e = live.setdefault(i, {}); e.setdefault("live", {})["youtube"] = r[2]
    if e.get("err") and "youtube" in e["err"]: e["err"].remove("youtube")
    yst = {k: num(v) for k, v in zip(("yt_views", "yt_likes", "yt_comments", "yt_shares"), r[3:7]) if num(v) is not None}
    if yst: e.setdefault("stats", {}).update(yst)
    seen.add(i)
# "posts": raw getScheduledPosts data (it also returns PUBLISHED posts with publicUrl, so this is the most real-time source)
for p in src.get("posts", []):
    i = rid(p.get("text", "")) or rid((p.get("youtubeData") or {}).get("title", ""))
    if not i: continue
    for pr in p.get("providers", []):
        net, stt = pr.get("network"), pr.get("status")
        if stt == "PUBLISHED" and pr.get("publicUrl") and net in ("instagram", "youtube"):
            e = live.setdefault(i, {}); e.setdefault("live", {})[net] = pr["publicUrl"]; seen.add(i)
            if e.get("err") and net in e["err"]: e["err"].remove(net)
        elif stt == "ERROR" and net in ("instagram", "youtube") and not (live.get(i, {}).get("live", {}).get(net)):
            e = live.setdefault(i, {}); e["err"] = sorted(set(e.get("err", [])) | {net})
for i, provs in (src.get("err") or {}).items():
    e = live.setdefault(i, {}); e["err"] = sorted(set(e.get("err", [])) | set(provs))
for e in live.values():
    if "err" in e and not e["err"]: del e["err"]
    s = e.get("stats")
    if s and "yt_views" in s and "views" in s: s["views_total"] = s["views"] + s["yt_views"]
json.dump(live, open(P, "w"), indent=1, ensure_ascii=False)
# mark tracker rows as posted
rows = list(csv.DictReader(open('content/tracker.csv'))); fields = rows[0].keys() if rows else []
ch = 0
for x in rows:
    if x['id'] in seen and x['status'] == 'scheduled': x['status'] = 'posted'; ch += 1
if ch:
    w = csv.DictWriter(open('content/tracker.csv', 'w', newline=''), fieldnames=fields); w.writeheader(); w.writerows(rows)
print(f"live: {len(seen)} reels matched, {ch} marked posted")
if "--build" in sys.argv: subprocess.run(["python3", "tools/feed/build.py"], check=True)
