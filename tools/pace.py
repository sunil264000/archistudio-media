"""Series pacing: which series needs reels next. Sunil (2026-12-09): keep every series moving at the same pace;
quizzes had run 2 months ahead while Chandigarh Decoded / Drawing Basics lagged.
Rule: work on series in order of SHORTEST runway (days of scheduled posts left). A series whose runway is more than
MAX_AHEAD days beyond the shortest one is FROZEN (no new reels of it) until the others catch up.
Usage: python3 tools/pace.py            -> table + the order to work in"""
import csv, re, datetime as dt
TARGET, MAX_AHEAD = 21, 14
NAMES = {"cd": "Chandigarh Decoded", "ae": "Architecture Explained", "db": "Drawing Basics", "dd": "Detail Decoded", "q": "Archi Quiz",
         "b30": "Building in 30", "p3d": "Plan to 3D", "mf": "Myth vs Fact"}
VOICED = {"cd", "ae", "db"}
ALWAYS = {"cd"}   # best performer in the data (GROWTH.md 10) + Sunil asked for it: at least 1 Chandigarh reel every run while ideas remain
today = dt.date.today()
S = {k: dict(last=None, sched=0, ideas=0) for k in NAMES}
for r in csv.DictReader(open('content/tracker.csv')):
    m = re.match(r'[a-z]+(?:30|3d)?', r['id']); s = m.group() if m else ''
    if s not in S: continue
    if r['status'] == 'idea': S[s]['ideas'] += 1
    if r['status'] in ('scheduled', 'posted') and r['post_date_ist']:
        d = dt.date.fromisoformat(r['post_date_ist'][:10])
        if d >= today: S[s]['sched'] += 1
        S[s]['last'] = max(S[s]['last'] or d, d)
for s in S: S[s]['run'] = ((S[s]['last'] - today).days if S[s]['last'] else 0)
started = {s for s in S if S[s]['last'] or S[s]['ideas']}
for s in list(S):
    if s not in started and s in ('b30', 'p3d', 'mf'): S[s]['run'] = 0   # new series not started yet
low = min(v['run'] for k, v in S.items() if k in NAMES and k not in ('b30', 'p3d', 'mf'))
order = sorted(S, key=lambda s: S[s]['run'])
print(f"{'series':24} {'runway':>7} {'upcoming':>8} {'ideas':>6}  status")
for s in order:
    v = S[s]; st = "PRIORITY (always)" if s in ALWAYS and v['ideas'] else "FROZEN (too far ahead)" if v['run'] > low + MAX_AHEAD else ("URGENT" if v['run'] < 10 else ("ok" if v['run'] >= TARGET else "needs reels"))
    print(f"{NAMES[s]:24} {v['run']:>5} d {v['sched']:>8} {v['ideas']:>6}  {st}{'  (voiced: needs ElevenLabs)' if s in VOICED else ''}")
work = [s for s in ALWAYS if S[s]['ideas']] + [s for s in order if s not in ALWAYS and S[s]['run'] <= low + MAX_AHEAD and S[s]['run'] < 60]
print("WORK ORDER:", " > ".join(work) or "all series ahead, any")
