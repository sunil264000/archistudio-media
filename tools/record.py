"""Record a scheduled Metricool post everywhere. Usage: python3 tools/record.py <id> "<YYYY-MM-DD HH:MM>" <post_id> <metricool media url>"""
import sys, json, csv, subprocess
i, when, pid, media = sys.argv[1:5]
S = 'state/schedule_ids.json'; s = json.load(open(S)); s[i] = [when, 'Metricool', int(pid)]; json.dump(s, open(S, 'w'), indent=1)
M = 'state/feed_media.json'; m = json.load(open(M)); m[i] = media; json.dump(m, open(M, 'w'), indent=0)
P = 'content/tracker.csv'; rows = list(csv.DictReader(open(P, encoding='utf-8'))); F = list(rows[0].keys())
for r in rows:
    if r['id'] == i:
        r.update(status='scheduled', post_date_ist=when, scheduler='Metricool')
        if f'metricool {pid}' not in r['notes']: r['notes'] = (r['notes'] + '; ' if r['notes'] else '') + f'metricool {pid}'
w = csv.DictWriter(open(P, 'w', encoding='utf-8', newline=''), fieldnames=F); w.writeheader(); w.writerows(rows)
print('recorded', i, when, pid)
