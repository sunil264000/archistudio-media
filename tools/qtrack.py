import csv,sys,json
P='content/tracker.csv'
rows=list(csv.DictReader(open(P,encoding='utf-8'))); F=list(rows[0].keys())
ids={r['id']:r for r in rows}
b=json.load(open('pipeline/q3/bank.json'))
for e in range(23,121):
    i=f'q{e}'
    import os
    if not os.path.exists(f'v/{i}.mp4'): continue
    if i not in ids:
        t=' '.join(next(x for x in b if x["ep"]==e)['title']).replace('  ',' ').title()
        r={k:'' for k in F}; r.update(id=i,series='Archi Quiz',ep=str(e),title=t,voiced='no'); rows.append(r); ids[i]=r
    r=ids[i]
    if r['status'] in ('scheduled','posted'): continue
    r['status']='rendered'; r['video_url']=f'https://raw.githubusercontent.com/sunil264000/archistudio-media/main/v/{i}.mp4'
    if 'rendered 2026-12-09' not in r['notes']: r['notes']=(r['notes']+'; ' if r['notes'] else '')+'rendered 2026-12-09, not queued'
w=csv.DictWriter(open(P,'w',encoding='utf-8',newline=''),fieldnames=F); w.writeheader(); w.writerows(rows)
print('ok')
