"""Posting calendar planner. Decides which series goes in each slot so voiced reels last until the next ElevenLabs reset.
Usage: python3 tools/plan.py [days=10]
Prints the next free slots (date, time, kind) that the autopilot should fill, earliest first.

Rules (see MASTER.md section 4b):
- 14:00 every day: Archi Quiz (no voice, unlimited).
- From the anchor date, a repeating 3-day pattern:
    day 0 -> 09:00 Chandigarh Decoded (voiced)
    day 1 -> 20:00 Architecture Explained (voiced)
    day 2 -> 20:00 extra Archi Quiz (no voice)
  That is about 20 voiced reels per 30 days, which matches the ElevenLabs free credits (10,000 chars at about 500 per reel).
- Before the anchor date, any empty 20:00 slot gets an extra quiz.
- A slot already taken in content/tracker.csv (status scheduled or posted) is skipped.
"""
import csv, json, os, sys, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANCHOR = dt.date(2026, 12, 16)
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
days = int(sys.argv[1]) if len(sys.argv) > 1 else 10
TIER = json.load(open(f"{ROOT}/state/plan.json")).get("elevenlabs_tier", "free") if os.path.exists(f"{ROOT}/state/plan.json") else "free"

taken = set()
for r in csv.DictReader(open(f"{ROOT}/content/tracker.csv", encoding="utf-8")):
    if r["status"] in ("scheduled", "posted") and r["post_date_ist"]:
        taken.add(r["post_date_ist"][:16])

now = dt.datetime.now(IST)
out = []
for i in range(days + 1):
    d = now.date() + dt.timedelta(days=i)
    slots = [("14:00", "quiz")]
    if TIER in ("creator", "pro"):
        slots += [("09:00", "cd"), ("17:00", "db"), ("20:00", "ae")]
    elif TIER == "starter":
        # 30k credits/month, reels 15-60 s (~250-700 chars): 2 voiced a day
        slots += [("09:00", "cd") if d.toordinal() % 2 else ("17:00", "db"), ("20:00", "ae")]
    elif d >= ANCHOR:
        k = (d - ANCHOR).days % 3
        slots += [[("09:00", "cd")], [("20:00", "ae")], [("17:00", "db")]][k]
    else:
        slots.append(("20:00", "quiz"))
    for t, kind in sorted(slots):
        stamp = f"{d.isoformat()} {t}"
        when = dt.datetime.fromisoformat(stamp).replace(tzinfo=IST)
        if when <= now + dt.timedelta(minutes=30) or stamp in taken: continue
        out.append((stamp, kind))
for s, k in out: print(s, k)
