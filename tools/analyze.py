"""Turn raw Metricool + Buffer numbers into the website's data, milestone alerts and content insights.

Input:  state/analytics.json  (written by the cloud run from Metricool getAnalyticsDataByMetrics, see MASTER.md 4e)
        content/tracker.csv, state/runlog.md, state/milestones.json (milestones already celebrated)
Output: site/data/stats.json   (everything the website shows)
        state/milestones.json  (updated)
        prints NEW milestones, one per line as  MILESTONE|<text>  (the run sends these as the phone notification)

Usage: python3 tools/analyze.py
"""
import csv, json, os, re, datetime as dt
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
raw = json.load(open(f"{ROOT}/state/analytics.json"))
num = lambda v: None if v in (None, "") else float(v)

# ---- daily series -------------------------------------------------------------
def daily(rows, names):
    out = []
    for r in rows:
        d = str(r[len(names)]); out.append({"date": f"{d[:4]}-{d[4:6]}-{d[6:8]}", **{n: num(r[i]) for i, n in enumerate(names)}})
    return sorted(out, key=lambda x: x["date"])
ig = daily(raw.get("ig_daily", []), ["followers", "gained", "lost", "reel_views", "reel_reach", "reel_interactions"])
yt = daily(raw.get("yt_daily", []), ["subscribers", "views", "gained", "lost"])
last = lambda s, k: next((x[k] for x in reversed(s) if x.get(k) not in (None, 0.0) or k not in ("followers", "subscribers")), None)
ig_followers = next((x["followers"] for x in reversed(ig) if x["followers"]), None)
yt_subs = next((x["subscribers"] for x in reversed(yt) if x["subscribers"]), None)

# ---- per-video ----------------------------------------------------------------
tracker = list(csv.DictReader(open(f"{ROOT}/content/tracker.csv", encoding="utf-8")))
def match_slug(text):
    m = re.search(r"(Chandigarh Decoded|Archi Quiz|Architecture Explained)\s*(?:•|·|Ep)?\s*Ep\s*(\d+)", text or "")
    if not m: return None
    pre = {"Chandigarh Decoded": "cd", "Archi Quiz": "q", "Architecture Explained": "ae"}[m.group(1)]
    return f"{pre}{int(m.group(2)):02d}"
videos = []
for r in raw.get("ig_reels", []):
    v = dict(platform="Instagram", date=str(r[0])[:16], caption=str(r[1] or "").split("\n")[0][:90], url=r[2],
             views=num(r[3]), likes=num(r[4]), comments=num(r[5]), saves=num(r[6]), shares=num(r[7]), reach=num(r[8]),
             avg_watch=num(r[9]), skip_rate=num(r[10]), slug=match_slug(r[1]))
    videos.append(v)
for r in raw.get("yt_videos", []):
    v = dict(platform="YouTube", date=str(r[0])[:16], caption=str(r[1] or "")[:90], url=r[2], views=num(r[3]),
             avg_watch=num(r[4]), likes=num(r[5]), comments=num(r[6]), shares=num(r[7]), saves=None, slug=match_slug(r[1]))
    videos.append(v)
series_of = {t["id"]: t["series"] for t in tracker}
for v in videos:
    v["series"] = series_of.get(v["slug"], "Other")
    vw = v["views"] or 0
    v["save_rate"] = round(100 * (v["saves"] or 0) / vw, 2) if vw else None
    v["share_rate"] = round(100 * (v["shares"] or 0) / vw, 2) if vw else None
    v["score"] = round((v["saves"] or 0) * 3 + (v["shares"] or 0) * 4 + (v["comments"] or 0) * 2 + (v["likes"] or 0) + vw * 0.02, 1)

# ---- what is working ----------------------------------------------------------
by_series = defaultdict(lambda: {"videos": 0, "views": 0.0, "saves": 0.0, "shares": 0.0, "watch": []})
for v in videos:
    s = by_series[v["series"]]; s["videos"] += 1; s["views"] += v["views"] or 0; s["saves"] += v["saves"] or 0; s["shares"] += v["shares"] or 0
    if v["avg_watch"]: s["watch"].append(v["avg_watch"])
series_table = []
for name, s in by_series.items():
    series_table.append({"series": name, "videos": s["videos"], "avg_views": round(s["views"] / s["videos"]) if s["videos"] else 0,
                         "save_rate": round(100 * s["saves"] / s["views"], 2) if s["views"] else None,
                         "avg_watch": round(sum(s["watch"]) / len(s["watch"]), 1) if s["watch"] else None})
series_table.sort(key=lambda x: (x["save_rate"] or 0), reverse=True)

signals = []
if len(videos) >= 3:
    top = sorted(videos, key=lambda v: v["score"], reverse=True)
    best, worst = top[0], top[-1]
    signals.append(f"Best performer: {best['caption']} ({best['platform']}), score {best['score']}.")
    sk = [v for v in videos if v.get("skip_rate") is not None]
    if sk:
        hi = max(sk, key=lambda v: v["skip_rate"])
        if hi["skip_rate"] > 50: signals.append(f"Weak hook: {hi['caption']} lost {hi['skip_rate']:.0f}% in the first 3 s. Open future reels with a question plus a number.")
    if series_table and series_table[0]["save_rate"]:
        signals.append(f"{series_table[0]['series']} gets the most saves per view ({series_table[0]['save_rate']}%). Give it the next free slot.")
else:
    signals.append("Too few posted reels to compare yet. Insights start after the first 3 reels have 48 hours of data.")

# ---- milestones -----------------------------------------------------------------
LADDER = [100, 250, 500, 1000, 2500, 5000, 10000, 25000, 50000, 100000, 250000, 500000, 1000000]
mpath = f"{ROOT}/state/milestones.json"
done = json.load(open(mpath)) if os.path.exists(mpath) else {}
baseline = not done                      # first run only records where we stand; no flood of old milestones
new = []
def check(key, label, value):
    if value is None: return
    for t in LADDER:
        k = f"{key}:{t}"
        if value >= t and k not in done:
            done[k] = dt.datetime.now(IST).isoformat(timespec="minutes")
            if not baseline: new.append(f"{label} crossed {t:,}! (now {int(value):,})")
check("ig_followers", "Instagram followers", ig_followers)
check("yt_subs", "YouTube subscribers", yt_subs)
for v in videos:
    if v["slug"] and v["views"]: check(f"views:{v['platform']}:{v['slug']}", f"{v['caption'][:40]} on {v['platform']}", v["views"])
json.dump(done, open(mpath, "w"), indent=1)

# ---- pipeline ---------------------------------------------------------------------
status = defaultdict(int)
for t in tracker: status[t["status"]] += 1
upcoming = sorted([t for t in tracker if t["status"] == "scheduled" and t["post_date_ist"]], key=lambda t: t["post_date_ist"])
now_s = dt.datetime.now(IST).strftime("%Y-%m-%d %H:%M")
upcoming = [dict(id=t["id"], series=t["series"], title=t["title"], when=t["post_date_ist"], scheduler=t["scheduler"]) for t in upcoming if t["post_date_ist"] >= now_s][:12]
ideas = [dict(id=t["id"], series=t["series"], title=t["title"], notes=t["topic_notes"]) for t in tracker if t["status"] == "idea"][:12]
runlog = [l[2:].strip() for l in open(f"{ROOT}/state/runlog.md", encoding="utf-8") if l.startswith("- ")][-8:][::-1] if os.path.exists(f"{ROOT}/state/runlog.md") else []
insights_md = open(f"{ROOT}/content/insights.md", encoding="utf-8").read() if os.path.exists(f"{ROOT}/content/insights.md") else ""

stats = dict(
    updated=dt.datetime.now(IST).isoformat(timespec="minutes"), fetched=raw.get("fetched_at"),
    kpis=dict(ig_followers=ig_followers, ig_net=sum((x["gained"] or 0) - (x["lost"] or 0) for x in ig),
              ig_reel_views=sum(x["reel_views"] or 0 for x in ig), yt_subs=yt_subs, yt_views=sum(x["views"] or 0 for x in yt),
              posted=status["posted"], scheduled=status["scheduled"], ready=status["rendered"] + status["audio_ready"], ideas=status["idea"],
              buffer_queue=raw.get("buffer_queue"), el_credits_left=raw.get("elevenlabs_chars_left")),
    ig_daily=ig, yt_daily=yt, videos=sorted(videos, key=lambda v: v["score"], reverse=True), series=series_table,
    signals=signals, insights_md=insights_md, milestones=sorted(done.items(), key=lambda kv: kv[1], reverse=True)[:10],
    upcoming=upcoming, ideas=ideas, runlog=runlog,
    new_milestones=[m for m in new] or [k for k, w in done.items() if False])
celeb_path = f"{ROOT}/state/celebrate.json"
celeb = json.load(open(celeb_path)) if os.path.exists(celeb_path) else []
celeb = [c for c in celeb if dt.datetime.fromisoformat(c["at"]) > dt.datetime.now(IST) - dt.timedelta(hours=48)] + [{"at": dt.datetime.now(IST).isoformat(timespec="minutes"), "text": m} for m in new]
json.dump(celeb, open(celeb_path, "w"), ensure_ascii=False, indent=1)
stats["new_milestones"] = [c["text"] for c in celeb]
os.makedirs(f"{ROOT}/site/data", exist_ok=True)
json.dump(stats, open(f"{ROOT}/site/data/stats.json", "w"), ensure_ascii=False, indent=1)
for m in new: print("MILESTONE|" + m)
print(f"stats ok: {len(videos)} videos, {len(ig)} IG days, {len(new)} new milestones")
