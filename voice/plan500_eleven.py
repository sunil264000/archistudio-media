"""One approved PLAN-500 dialogue. Manual dispatch only. No provider fallback."""
import hashlib, json, os, sys
from pathlib import Path
import voice as v
import casting
H = Path(__file__).resolve().parent
CAST = {'nakshu':'JBFqnCBsd6RMkjVDRZzb', 'junior':'TX3LPaxmHKxFdv7VOQHJ',
        'didi':'FGY2WhTYpPnrIDTdsKH5','maa':'EXAVITQu4vr4xnSDxMaL'}
APPROVED={'d025':'8ce20025e09b4a413a301b5f929184d90a0ab2e2371d6c80f9d993767c4e340c'}
def routes(name):
    body=(H/'scripts'/(name+'.txt')).read_text(encoding='utf8').strip()
    if not body.startswith('# voice: eleven\n') or hashlib.sha256(body.split('\n',1)[1].encode()).hexdigest()!=APPROVED[name]:
        raise v.Err('Unapproved script')
    cfg=json.loads((H/'config.json').read_bytes())
    for role,speaker in CAST.items():
        cfg['cast'][role]['eleven']={'speaker':speaker,'model':'eleven_flash_v2_5',
          'voice_settings':{'stability':0.46,'similarity_boost':0.75,'speed':1.04}}
    cfg=casting.for_script(body,cfg,name)
    result=[casting.resolve(line,cfg,i) for i,line in enumerate(body.splitlines()[1:],1)]
    if len(set(r['speaker'] for r in result))!=2 or not all(r['provider']=='elevenlabs' and CAST.get(r['role'])==r['speaker'] for r in result):
        raise v.Err('Invalid route')
    return result
def main():
    k=os.environ.get('SCRIPT','')
    if k not in APPROVED or os.environ.get('GITHUB_REF')!='refs/heads/plan500-eleven-jan1' or os.environ.get('GITHUB_RUN_ATTEMPT')!='1' or v.KEYS:
        raise v.Err('Manual ElevenLabs scope only')
    rows=routes(k)
    folder=H/'out'/k
    if any(folder.glob('eleven-*.wav')): raise v.Err('Check prior take')
    need=sum(len(r['text']) for r in rows)
    if not 0<need<=1500:raise v.Err('Length')
    print('PLAN500',k,'lines',len(rows),'characters',need)
    paid={'starter','creator','pro','scale','business','enterprise','growing_business','independent_publisher','professional'}
    options=[]
    for i,key in enumerate(v.ELEVEN,1):
        try: tier,left=v.eleven_plan(key)
        except v.Err as e:
            print('PLAN500 slot',i,'unavailable',getattr(e,'http',0))
            continue
        kind='paid' if tier in paid else ('free' if tier=='free' else 'unknown')
        print('PLAN500 slot',i,kind,'remaining',left)
        if kind=='paid' and left>=need: options.append((i,key))
    if not options: raise v.Err('No confirmed production balance. No speech requested.')
    i,key=options[0]
    print('PLAN500 selected',i)
    for r in rows:
        data=v.eleven_request(r,key)
        v.save_clip(str(folder/r['filename']),data)
        print('PLAN500 recorded',r['role'])
    print('PLAN500 complete',k,len(rows))
if __name__=='__main__':
    try:main()
    except v.Err as e:
        print('PLAN500 stopped',e)
        sys.exit(1)

