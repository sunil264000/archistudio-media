"""Single manual recording. Never invoke on push, schedule or re-run. No posting."""
import base64, gzip, hashlib, io, json, math, os, re, shutil, subprocess as sp, sys, time, urllib.request as net, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = '0c34df80b9834f40e9fa7dd3615b71e0fd9f694a0b144892b04d6987becf5659'
CERT = '505679afac2fcf295648e92f8606230d1104845fdaf18c629fc30cec95b96bbb'
CASTING = 'dec3b8195c7d9f5d3b9364e6cf40cc392daf0a34e7b47160b905fbe7e43679d6'
def remote(group):return 'refs/heads/plan208-'+group+'-v1'
SPEAKERS = {'nakshu':'JBFqnCBsd6RMkjVDRZzb','didi':'FGY2WhTYpPnrIDTdsKH5',
            'junior':'TX3LPaxmHKxFdv7VOQHJ','maa':'EXAVITQu4vr4xnSDxMaL'}
SETTINGS = dict(stability=0.46,similarity_boost=0.75,speed=1.04)
MODE = 'eleven_flash_v2_5'
ENDPOINT = 'https://api.elevenlabs.io/v1/'
CAP = int(os.environ.get('PLAN_CAP','9999'))

PAID_TIERS = {'starter','creator','pro','scale','business','enterprise',
              'independent_publisher','growing_business'}

class Hold(Exception): pass
def must(cond, why):
    if not cond: raise Hold(why)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def check_sources():
    for f,code in ((HERE/'receiver.pem',CERT),(HERE.parent/'casting.py',CASTING)):
        must(digest(f.read_bytes().replace(b'\r\n',b'\n')) == code, 'Studio dependency changed, stopped.')
def unpack(value):
    check_sources()
    raw=gzip.decompress(base64.b64decode(value,validate=True))
    must(digest(raw)==INPUT,'Unexpected input batch.')
    src=json.loads(raw)
    sys.path.insert(0,str(HERE.parent))
    from casting import for_script, resolve
    cfg={'voice':'unused','eleven_model':MODE,'cast':{r:{'eleven':dict(speaker=s,model=MODE,voice_settings=SETTINGS)} for r,s in SPEAKERS.items()}}
    batch=[]; total=0
    for k,text in src.items():
        must(re.fullmatch(r'(?:[abcd]|day)\d{3}',k) and text.startswith('# voice: eleven\n') and len(text)<=1500,'Wrong script.')
        profile=for_script(text,cfg,k)
        lines=[resolve(s,profile,i) for i,s in enumerate(text.splitlines()[1:],1)]
        must(len(lines) in (4,7,8,9) and len({r['role'] for r in lines})==2,'Invalid cast or cue count.')
        for r in lines:
            must(r['provider']=='elevenlabs' and r['speaker']==SPEAKERS[r['role']] and r['settings']['request']['model_id']==MODE,'Invalid voice route.')
            must(r['spoken']==r['text'] and re.search('[\u0900-\u097f]',r['spoken']),'Review Hindi dialogue.')
            r['reserve']=(1+len(r['text']))//2
            total+=r['reserve']
        batch.append((k,digest(text.split('\n',1)[1].strip().encode()),lines))
    must(len(batch)==208 and total==19329 and sum(len(x[2]) for x in batch)==1023,'Batch size or estimate changed.')
    return batch,total

class NoRedirect(net.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

class Account:
    def __init__(self,secret,allow_free=True):
        must(bool(secret),'Missing recording account.')
        self.key=secret
        self.allow_free=allow_free
        self.client=net.build_opener(NoRedirect)
        self.dead=False

    def call(self,path,body=None,retries=0):
        for attempt in range(retries+1):
            request=net.Request(ENDPOINT+path,data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None,
                headers={'xi-api-key':self.key,'Content-Type':'application/json','Accept':'audio/mpeg' if body is not None else 'application/json'})
            try:
                with self.client.open(request,timeout=90) as resp:
                    data=resp.read(4_000_001)
                    must(resp.status==200 and 0<len(data)<=4_000_000,'Invalid provider response.')
                    return data,resp.headers.get('character-cost')
            except Exception as exc:
                status=getattr(exc,'code',None)
                if status==429 and attempt<retries:
                    wait=4*(attempt+1)
                    print(f'[pool] 429 on ...{self.key[-4:]}, retry in {wait}s',flush=True)
                    time.sleep(wait);continue
                if status in (401,403):self.dead=True
                raise Hold('Provider HTTP '+str(status) if isinstance(status,int) else 'Provider unavailable or response invalid. No retry.') from None

    def quota(self):
        data=json.loads(self.call('user/subscription',retries=3)[0])
        plan=str(data.get('tier','')).strip().lower()
        status=str(data.get('status','')).strip().lower()
        paid=plan in PAID_TIERS
        limit=int(data.get('character_limit') or 0)
        used=int(data.get('character_count') or 0)
        remain=max(0,limit-used)
        print(f'[pool] key ...{self.key[-4:]} tier={plan!r} status={status!r} '
              f'limit={limit} used={used} remaining={remain} paid={paid}',flush=True)
        if not paid and not self.allow_free:return 'plan',0,paid
        if remain<=0:return 'empty',0,paid
        return 'active',remain,paid

    def speak(self,row):
        return self.call('text-to-speech/'+row['speaker']+'?output_format=mp3_44100_128',row['settings']['request'],retries=3)

class Pool:
    def __init__(self,keys,allow_free=True):
        self.accounts=[Account(k,allow_free) for k in keys]
        self.remaining={}
        self.paid={}

    def refresh(self):
        print(f'[pool] checking {len(self.accounts)} account(s)',flush=True)
        active=[]
        for a in self.accounts:
            if a.dead:continue
            try:state,left,paid=a.quota()
            except Exception as exc:
                print('[pool] skipping key ...'+a.key[-4:]+': '+str(exc),flush=True);continue
            if state=='active':
                self.remaining[a.key]=left;self.paid[a.key]=paid;active.append(a)
        self.accounts=active
        self.accounts.sort(key=lambda a:(not self.paid.get(a.key,False),-self.remaining.get(a.key,0)))
        return self.total()

    def total(self):
        return sum(self.remaining.get(a.key,0) for a in self.accounts)

    def pick(self,chars):
        for a in self.accounts:
            if self.remaining.get(a.key,0)>=chars:return a
        self.refresh()
        for a in self.accounts:
            if self.remaining.get(a.key,0)>=chars:return a
        raise Hold('Insufficient headroom. Stopped.')

    def charge(self,a,cost):
        self.remaining[a.key]=max(0,self.remaining.get(a.key,0)-cost)

def run(args, data=None):
    proc=sp.run([str(a) for a in args],input=data,capture_output=True,timeout=120)
    must(proc.returncode==0,'Studio command failed: '+str(args[0]))
    return proc.stdout

def seal(raw):
    return run(['openssl','cms','-encrypt','-binary','-aes-256-gcm','-outform','DER',HERE/'receiver.pem'],raw)

def git(*args):
    return run(['git',*args]).decode().strip()
def claimed(group):
    return bool(git('ls-remote','--heads','origin',remote(group)))

class Output:
    def __init__(self,run_id,group,resume=False):
        self.group=group
        self.folder=HERE/'takes'/group
        self.run_id=run_id
        self.resume=resume
    def store(self,name,data):
        path=self.folder/name
        if path.exists():return
        with path.open('xb') as f:f.write(data)
        git('add','-f','--',path)
        git('-c','user.name=Studio voice','-c','user.email=actions@users.noreply.github.com','commit','--quiet','-m','Save sealed recording checkpoint [skip ci]','--',path)
        git('push','--quiet','origin','HEAD:'+remote(self.group))
    def claim(self):
        if self.resume:
            must(claimed(self.group),'Nothing to resume.')
            git('fetch','--quiet','--no-tags','--depth=1','origin',remote(self.group))
            git('reset','--hard','FETCH_HEAD')
            self.folder.mkdir(parents=True,exist_ok=True)
            return
        must(not claimed(self.group) and not self.folder.exists(),'This recording has already started. Check saved progress.')
        self.folder.mkdir(parents=True)
        self.store('batch.json',json.dumps({'group':self.group,'run':self.run_id,'input':INPUT,'revision':os.environ['GITHUB_SHA']},sort_keys=True).encode())
    def save(self,position,rec,clips):
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,'w',compression=zipfile.ZIP_STORED) as pack:
            pack.writestr('receipt.json',json.dumps(rec,sort_keys=True))
            for filename,body in clips.items():pack.writestr(filename,body)
        self.store(f'{position:03d}.cms',seal(buf.getvalue()))

def validate_audio(blob):
    pcm=run(['ffmpeg','-nostdin','-v','error','-xerror','-f','mp3','-i','pipe:0','-vn','-ac','1','-ar','48000','-f','s16le','pipe:1'],blob)
    must(19200<=len(pcm)<=48_000*2*40 and len(pcm)%2==0 and any(pcm),'Audio verification failed.')

def record(batch,spent,pool,store,start=1):
    part=batch[start-1:]
    pool.refresh()
    must(pool.accounts and pool.total()>=needed(part),'Recording on hold. Check subscription and credits.')
    must(spent+needed(part)<=CAP,"Run budget exceeded.")
    store.claim()
    for i,(k,sha,lines) in enumerate(batch,1):
        if i<start:continue
        if i>start and i%15==0:
            pool.refresh()
            must(pool.accounts and pool.total()>=sum(r['reserve'] for r in lines),'Subscription or credits changed. Stopped.')
        files={};charges=[];finished=False
        try:
            for line in lines:
                must(spent+len(line['text'])<=CAP,'Insufficient headroom. Stopped.')
                account=pool.pick(len(line['text']))
                blob,reported=account.speak(line)
                name=line['filename']+'.mp3'
                files[name]=blob
                validate_audio(blob)
                try: cost=math.ceil(float(reported))
                except (ValueError,TypeError,OverflowError): raise Hold('Missing usage receipt. Stopped.') from None
                must(cost>0,'Invalid charge, manual review needed.')
                charges.append(cost)
                spent+=cost
                pool.charge(account,cost)
                must(cost<=line['reserve'] and spent<=CAP,'Unexpected usage. Stopped.')
            finished=True
        finally:
            if files:
                store.save(i,{'script':k,'input':INPUT,'sha256':sha,'complete':finished,'costs':charges,
                    'digests':{f:digest(b) for f,b in files.items()}},files)
        print(f'Saved {i}/{len(batch)} encrypted takes.',flush=True)
    store.store('complete.json',json.dumps({'input':INPUT,'sets':len(batch),'group':store.group}).encode())
    return spent

def needed(jobs):
    used=required=0
    for _,_,lines in jobs:
        for row in lines:
            required=max(required,used+len(row['text']))
            used+=row['reserve']
    must(required<=CAP,'Batch exceeds its ceiling.')
    return required

GROUPS={'a19':(0,19,3007),'b66':(19,85,6629),'bc123':(85,208,9693)}
MODES={'record-19':('a19',),'record-85':('a19','b66'),'record-123':('bc123',)}
def pieces(jobs,group):
    start,end,cost=GROUPS[group]
    part=jobs[start:end]
    must(len(part)==end-start and sum(r['reserve'] for _,_,lines in part for r in lines)==cost,'Batch selection changed.')
    return part
def existing(group):
    if not claimed(group):return 'empty',0
    ref=remote(group)
    git('fetch','--quiet','--no-tags','--depth=1','origin',ref)
    folder='FETCH_HEAD:voice/plan208/takes/'+group
    names=set(git('ls-tree','--name-only',folder).splitlines())
    n=GROUPS[group][1]-GROUPS[group][0]
    cms=sorted(int(x[:-4]) for x in names if x.endswith('.cms'))
    last=cms[-1] if cms else 0
    expected={'batch.json','complete.json'}|{f'{i:03d}.cms' for i in range(1,n+1)}
    if names==expected:
        receipt=json.loads(git('show',folder+'/complete.json'))
        return ('complete' if receipt=={'input':INPUT,'sets':n,'group':group} else 'partial'),last
    return 'partial',last
def remaining(action,states):
    return [group for group in MODES[action] if states[group]!='complete']
def output(result):
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'],'a',encoding='utf8') as f: print('result='+result,file=f)
def report(message):
    print(message,flush=True)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a',encoding='utf8') as f: print(message+'\n',file=f)
def main():
    e=os.environ
    must(e.get('GITHUB_EVENT_NAME')=='workflow_dispatch' and e.get('GITHUB_REF')=='refs/heads/main' and
         e.get('GITHUB_RUN_ATTEMPT')=='1' and e.get('GITHUB_REPOSITORY')=='sunil264000/archistudio-media','Manual main-branch run only.')
    action=e.get('PLAN_ACTION')
    must(action=='check' or action in MODES,'Bad input.')
    payload=e.pop('PLAN_INPUT','')
    single=e.pop('RECORDING_ACCOUNT','').strip()
    pool_raw=e.pop('RECORDING_POOL','')
    allow_free=e.pop('ALLOW_FREE_TIER','true').strip().lower() in ('1','true','yes','on')
    keys=[]
    for k in [x.strip() for x in pool_raw.splitlines()]+([single] if single else []):
        if k and k not in keys: keys.append(k)
    print(f'Loaded {len(keys)} key(s); allow_free={allow_free}',flush=True)
    for k in keys: print(f'[pool] key ...{k[-4:]} len={len(k)}',flush=True)
    jobs,est=unpack(payload)
    must(len(seal(b'studio validation'))>64 and shutil.which('ffmpeg'),'Missing audio or sealing runtime.')
    report('Verified 208 scripts / 1023 cues / 4 studio voices. Recording only. No posting.')
    chunks={g:pieces(jobs,g) for g in GROUPS}
    states={};counts={}
    for g in GROUPS:
        s,c=existing(g);states[g]=s;counts[g]=c
    for mode in MODES:
        todo=remaining(mode,states)
        part=[k for g in todo for k in chunks[g]]
        if not part:report(mode+' already saved.');continue
        if any(states[g]=='partial' for g in todo):
            report(mode+' has partial output ('+', '.join(f'{g}:{counts[g]} saved' for g in todo if states[g]=='partial')+'). Will resume.')
            continue
        cost=sum(GROUPS[g][2] for g in todo)
        report(f'{mode} / {len(part)} remaining / estimate {cost} / minimum available {needed(part)}.')
    if action!='check':
        todo=remaining(action,states)
        if not todo:
            output('complete');report('Already recorded. No new speech requested.');return
        batch=[k for g in todo for k in chunks[g]]
    pool=Pool(keys,allow_free)
    left=pool.refresh()
    state='active' if pool.accounts else 'plan'
    threshold=needed(batch) if action!='check' else max((needed([k for g in remaining(m,states) for k in chunks[g]]) for m in MODES),default=0)
    result='hold-plan' if state!='active' else ('hold-balance' if left<threshold else 'ready')
    if action=='check':
        output(result)
        if state=='active':
            for mode in MODES:
                todo=remaining(mode,states)
                if todo and all(states[g]=='empty' for g in todo):
                    report(mode+(' ready.' if left>=needed([k for g in todo for k in chunks[g]]) else ' needs more included credits.'))
        report('Preflight only. No synthesis.');return
    if result!='ready':output(result)
    must(result=='ready','Recording on hold. Use check for eligibility.')
    spent=0
    for group in todo:
        start=counts[group]+1 if states[group]=='partial' else 1
        store=Output(e['GITHUB_RUN_ID'],group,resume=(states[group]=='partial'))
        spent=record(chunks[group],spent,pool,store,start)
        must(spent<=CAP,'Stop at limit.')
    output('saved')
    report(f'Encrypted recordings saved. Total rounded receipts {spent}. No publishing.')
if __name__=='__main__':
    try:main()
    except Hold as ex:
        print('::error::'+str(ex));sys.exit(1)
    except Exception as ex:
        print('::error::Stopped safely. Review before continuing ('+type(ex).__name__+').');sys.exit(1)
