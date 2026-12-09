"""Rebuild the reels feed (GitHub Pages, branch gh-pages).
Video for each reel = Metricool permanent media URL from state/feed_media.json (add new ids after scheduling:
the createScheduledPost result's data.media[0]). Fallback = GitHub raw v/<id>.mp4.
Usage: python3 tools/feed/build.py   (run from repo root; pushes gh-pages)"""
import csv,json,os,re,subprocess,shutil,tempfile
from PIL import Image
M=json.load(open('state/feed_media.json'))
caps=json.load(open('state/captions_v3.json')) if os.path.exists('state/captions_v3.json') else {}
QH={f"q{e['ep']:02d}":e.get('hook','') for e in json.load(open('pipeline/q3/bank.json'))}
LIVE=json.load(open('state/feed_live.json')) if os.path.exists('state/feed_live.json') else {}
W=tempfile.mkdtemp(); os.makedirs(f'{W}/t')
reels=[];ideas=[]
for x in csv.DictReader(open('content/tracker.csv')):
    i=x['id']
    if i=='trailer': continue
    s=re.match(r'[a-z]+(?:30|3d)?',i).group()
    if x['status']=='idea': ideas.append(dict(id=i,s=s,t=x['title'])); continue
    if x['status'] not in('scheduled','posted') or i not in M: continue
    d=dict(id=i,s=s,ep=int(x['ep']),t=x['title'],when=x['post_date_ist'],v=M[i])
    if os.path.exists(f'v/{i}.mp4'): d['g']=f'https://raw.githubusercontent.com/sunil264000/archistudio-media/main/v/{i}.mp4'
    if i in caps: d['hook']=caps[i]['ig'].split('\n')[0]
    elif i in QH: d['hook']=QH[i]
    if i in LIVE: d.update(LIVE[i])
    src=f'v/{i}_cover.jpg' if os.path.exists(f'v/{i}_cover.jpg') else None
    if not src and os.path.exists(f'v/{i}_edl.json'):
        imgs=[q['img'] for q in json.load(open(f'v/{i}_edl.json'))['plates']]
        pk=next((m for m in imgs if m.startswith('r3_')),imgs[0]); f=pk[3:] if pk.startswith('r3_') else pk
        src=f'r3d/{f}.jpg' if os.path.exists(f'r3d/{f}.jpg') else None
    if src:
        im=Image.open(src).convert('RGB'); w,h=im.size; tw=int(h*9/16)
        if w>tw: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
        im.resize((360,640)).save(f'{W}/t/{i}.jpg',quality=72)
    reels.append(d)
import datetime
json.dump(dict(reels=reels,ideas=ideas,updated=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')),open(f'{W}/feed.json','w'),ensure_ascii=False,separators=(',',':'))
shutil.copy('tools/feed/index.html',W); open(f'{W}/.nojekyll','w').close()
if os.path.isdir('store'): shutil.copytree('store', f'{W}/store', dirs_exist_ok=True)   # bundle landing page (keep on every rebuild)
url=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip()
for c in (['git','init','-q','-b','gh-pages'],['git','add','-A'],['git','-c','user.name=archistudio-bot','-c','user.email=bot@localhost','commit','-qm','feed update'],['git','push','-qf',url,'gh-pages']):
    subprocess.run(c,cwd=W,check=True)
print('feed:',len(reels),'reels -> https://sunil264000.github.io/archistudio-media/')
