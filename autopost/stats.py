"""Prints how the last reels did. Reads only. Run by hand: workflow "stats"."""
import json,os,urllib.request,urllib.parse
A='https://graph.instagram.com/v27.0/';T=os.environ['IG_TOKEN'].strip()
def g(p,**q):
    try:
        with urllib.request.urlopen(A+p+'?'+urllib.parse.urlencode({**q,'access_token':T}),timeout=60) as r:return json.load(r)
    except urllib.error.HTTPError as e:
        try:return {'error':json.load(e).get('error',{}).get('message','')[:160]}
        except ValueError:return {'error':str(e.code)}
me=g('me',fields='followers_count,media_count');print('ACCOUNT',me.get('followers_count'),me.get('media_count'))
rows=[];after=None
while len(rows)<150:
    d=g('me/media',fields='id,caption,media_product_type,timestamp,like_count,comments_count',limit=50,**({'after':after} if after else {}))
    rows+=d.get('data',[]);after=d.get('paging',{}).get('cursors',{}).get('after')
    if not after or not d.get('data'):break
for m in rows:
    if m.get('media_product_type')!='REELS':continue
    r=g(m['id']+'/insights',metric='reach,views,likes,comments,shares,saved,ig_reels_avg_watch_time');v={x['name']:x['values'][0]['value'] for x in r.get('data',[])} if 'data' in r else r
    print('REEL',m['timestamp'][:16],'|',json.dumps(v),'|',(m.get('caption') or '').replace('\n',' ')[:85])
