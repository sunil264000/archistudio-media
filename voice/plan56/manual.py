"""Single manual recording. Never invoke on push, schedule or re-run. No posting."""
import base64, gzip, hashlib, io, json, math, os, re, shutil, subprocess as sp, sys, urllib.request as net, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---- Pins (env se override ho sakte hain; default = plan56 batch) ----
INPUT = os.environ.get('PLAN_INPUT_SHA', '').strip() or 'f0628ba49e9484b4686dc077b6513cc68dc79e72cfea1c24b293c3f295f441a1'
CERT = 'd75093b526e635869d60077b24b585b9a2f43ce21a551bbc310303152a3a2bb6'
CASTING = 'dec3b8195c7d9f5d3b9364e6cf40cc392daf0a34e7b47160b905fbe7e43679d6'
REMOTE = 'refs/heads/plan56-takes-' + (os.environ.get('PLAN_BATCH', '').strip() or 'v1')
SPEAKERS = {'nakshu':'JBFqnCBsd6RMkjVDRZzb','didi':'FGY2WhTYpPnrIDTdsKH5',
            'junior':'TX3LPaxmHKxFdv7VOQHJ','maa':'EXAVITQu4vr4xnSDxMaL'}
SETTINGS = dict(stability=0.46,similarity_boost=0.75,speed=1.04)
MODE = 'eleven_flash_v2_5'
ENDPOINT = 'https://api.elevenlabs.io/v1/'
CAP = int(os.environ.get('PLAN_CAP', '9999'))

# Optional sanity pins (khali chhodo to check skip ho jayega)
EXPECT_SETS = os.environ.get('PLAN_EXPECT_SETS', '').strip()
EXPECT_TOTAL = os.environ.get('PLAN_EXPECT_TOTAL', '').strip()
EXPECT_MIN = os.environ.get('PLAN_MIN_BALANCE', '').strip()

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
        must(re.fullmatch(r'[abcd]\d{3}',k) and text.startswith('# voice: eleven\n') and len(text)<=1500,'Wrong script.')
        profile=for_script(text,cfg,k)
        lines=[resolve(s,profile,i) for i,s in enumerate(text.splitlines()[1:],1)]
        must(len(lines)==8 and len({r['role'] for r in lines})==2,'Invalid cast or cue count.')
        for r in lines:
            must(r['provider']=='elevenlabs' and r['speaker']==SPEAKERS[r['role']] and r['settings']['request']['model_id']==MODE,'Invalid voice route.')
            must(r['spoken']==r['text'] and re.search('[\u0900-\u097f]',r['spoken']),'Review Hindi dialogue.')
            r['reserve']=(1+len(r['text']))//2
            total+=r['reserve']
        batch.append((k,digest(text.split('\n',1)[1].strip().encode()),lines))
    must(len(batch)>=1,'Empty batch.')
    if EXPECT_SETS: must(len(batch)==int(EXPECT_SETS),'Batch size changed.')
    if EXPECT_TOTAL: must(total==int(EXPECT_TOTAL),'Batch estimate changed.')
    return batch,total

class NoRedirect(net.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

class Account:
    def __init__(self,secret,allow_free=True):
        must(bool(secret),'Missing recording account.')
        self.key=secret
        self.allow_free=allow_free
        self.client=net.build_opener(NoRedirect)

    def call(self,path,body=None):
        request=net.Request(ENDPOINT+path,data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None,
            headers={'xi-api-key':self.key,'Content-Type':'application/json','Accept':'audio/mpeg' if body is not None else 'application/json'})
        try:
            with self.client.open(request,timeout=90) as resp:
                data=resp.read(4_000_001)
                must(resp.status==200 and 0<len(data)<=4_000_000,'Invalid provider response.')
                return data,resp.headers.get('character-cost')
        except Exception as exc:
            status=getattr(exc,'code',None)
            raise Hold('Provider HTTP '+str(status) if isinstance(status,int) else 'Provider unavailable or response invalid. No retry.') from None

    def quota(self):
        """No tier/status gate: free ya paid, bas credits bache hon."""
        data=json.loads(self.call('user/subscription')[0])
        plan=str(data.get('tier','')).strip().lower()
        status=str(data.get('status','')).strip().lower()
        paid=plan in PAID_TIERS
        limit=int(data.get('character_limit') or 0)
        used=int(data.get('character_count') or 0)
        remain=max(0,limit-used)
        print(f'[pool] key ...{self.key[-4:]} tier={plan!r} status={status!r} '
              f'limit={limit} used={used} remaining={remain} paid={paid}',flush=True)
        if not paid and not self.allow_free:
            return 'plan',0,paid
        if remain<=0:
            return 'empty',0,paid
        return 'active',remain,paid

    def speak(self,row):
        return self.call('text-to-speech/'+row['speaker']+'?output_format=mp3_44100_128',row['settings']['request'])

class Pool:
    """Multiple ElevenLabs keys: free + paid, paid first, auto rotation."""
    def __init__(self,keys,allow_free=True):
        self.accounts=[Account(k,allow_free) for k in keys]
        self.remaining={}
        self.paid={}

    def refresh(self):
        print(f'[pool] checking {len(self.accounts)} account(s)',flush=True)
        active=[]
        for a in self.accounts:
            try:
                state,left,paid=a.quota()
            except Exception as exc:
                print('[pool] skipping key ...'+a.key[-4:]+': '+str(exc),flush=True)
                continue
            if state=='active':
                self.remaining[a.key]=left
                self.paid[a.key]=paid
                active.append(a)
        self.accounts=active
        self.accounts.sort(key=lambda a:(not self.paid.get(a.key,False), -self.remaining.get(a.key,0)))
        return self.total()

    def total(self):
        return sum(self.remaining.get(a.key,0) for a in self.accounts)

    def pick(self,chars):
        for a in self.accounts:
            if self.remaining.get(a.key,0)>=chars:
                return a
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
def claimed():
    return bool(git('ls-remote','--heads','origin',REMOTE))

class Output:
    def __init__(self,run_id):
        self.folder=HERE/'takes'
        self.run_id=run_id
    def store(self,name,data):
        path=self.folder/name
        with path.open('xb') as f:f.write(data)
        git('add','-f','--',path)
        git('-c','user.name=Studio voice','-c','user.email=actions@users.noreply.github.com','commit','--quiet','-m','Save sealed recording checkpoint [skip ci]','--',path)
        git('push','--quiet','origin','HEAD:'+REMOTE)
    def claim(self):
        must(not claimed() and not self.folder.exists(),'This recording has already started. Check saved progress.')
        self.folder.mkdir()
        self.store('batch.json',json.dumps({'run':self.run_id,'input':INPUT,'revision':os.environ['GITHUB_SHA']},sort_keys=True).encode())
    def save(self,position,rec,clips):
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,'w',compression=zipfile.ZIP_STORED) as pack:
            pack.writestr('receipt.json',json.dumps(rec,sort_keys=True))
            for filename,body in clips.items():pack.writestr(filename,body)
        self.store(f'{position:02d}.cms',seal(buf.getvalue()))

def validate_audio(blob):
    pcm=run(['ffmpeg','-nostdin','-v','error','-xerror','-f','mp3','-i','pipe:0','-vn','-ac','1','-ar','48000','-f','s16le','pipe:1'],blob)
    must(19200<=len(pcm)<=48_000*2*40 and len(pcm)%2==0 and any(pcm),'Audio verification failed.')

def record(batch,est,pool,store):
    balance=pool.refresh()
    must(pool.accounts and balance>=needed(batch),'Recording on hold. Check subscription and credits.')
    spent=0
    store.claim()
    for i,(k,sha,lines) in enumerate(batch,1):
        if i>1:
            current=pool.refresh()
            must(pool.accounts and current>=sum(r['reserve'] for r in lines),'Subscription or credits changed. Stopped.')
            balance=min(current,balance)
        files={};charges=[];finished=False
        try:
            for line in lines:
                # Reserve even the undiscounted character count on the next call.
                # No loop retries a request after it has reached the provider.
                must(spent+len(line['text'])<=CAP and balance>=len(line['text']),'Insufficient headroom. Stopped.')
                account=pool.pick(len(line['text']))
                blob,reported=account.speak(line)
                name=line['filename']+'.mp3'
                files[name]=blob
                validate_audio(blob)
                try: cost=math.ceil(float(reported))
                except (ValueError,TypeError,OverflowError): raise Hold('Missing usage receipt. Stopped.') from None
                must(cost>0,'Invalid charge, manual review needed.')
                charges.append(cost)
                spent+=cost;balance-=cost
                pool.charge(account,cost)
                must(cost<=line['reserve'] and spent<=CAP,'Unexpected usage. Stopped.')
            finished=True
        finally:
            if files:
                store.save(i,{'script':k,'input':INPUT,'sha256':sha,'complete':finished,'costs':charges,
                    'digests':{f:digest(b) for f,b in files.items()}},files)
        print(f'Saved {i}/{len(batch)} encrypted takes.',flush=True)
    store.store('complete.json',json.dumps({'input':INPUT,'sets':len(batch)}).encode())
    return spent

def needed(jobs):
    used=required=0
    for _,_,lines in jobs:
        for row in lines:
            required=max(required,used+len(row['text']))
            used+=row['reserve']
    must(required<=CAP,'Batch exceeds its ceiling.')
    return required

def main():
    e=os.environ
    must(e.get('GITHUB_EVENT_NAME')=='workflow_dispatch' and e.get('GITHUB_REF')=='refs/heads/main' and
         e.get('GITHUB_RUN_ATTEMPT')=='1' and e.get('GITHUB_REPOSITORY')=='sunil264000/archistudio-media','Manual main-branch run only.')
    action=e.get('PLAN_ACTION')
    must(action in ('check','record-56','record'),'Bad input.')
    # Secrets are removed from the environment before any child process is launched.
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
    print(f'Verified {len(jobs)} scripts / {len(jobs)*8} cues / {len(SPEAKERS)} studio voices.',flush=True)
    if EXPECT_MIN: must(needed(jobs)==int(EXPECT_MIN),'Unexpected minimum balance.')
    if e.get('GITHUB_STEP_SUMMARY'):
        with open(e['GITHUB_STEP_SUMMARY'],'a',encoding='utf8') as f:
            print(f'{len(jobs)} reels · {len(jobs)*8} lines · {len(SPEAKERS)} voices. Estimated {est:,} credits. '
                  f'Start with at least {needed(jobs):,}. Hard limit {CAP:,}. No posting.',file=f)
    if claimed():
        git('fetch','--quiet','--no-tags','--depth=1','origin',REMOTE)
        names=set(git('ls-tree','--name-only','FETCH_HEAD:voice/plan56/takes').splitlines())
        expected={'batch.json','complete.json'}|{f'{i:02d}.cms' for i in range(1,len(jobs)+1)}
        must(names==expected,'A previous run has partial progress. No repeat charges. Inspect the saved takes before resuming.')
        print('All sets already exist. No duplicate recording.')
        if e.get('GITHUB_STEP_SUMMARY'):
            with open(e['GITHUB_STEP_SUMMARY'],'a',encoding='utf8') as f: print('Already recorded. No repeat charges.',file=f)
        return
    pool=Pool(keys,allow_free)
    left=pool.refresh()
    if not pool.accounts: result='hold-plan'
    elif left<needed(jobs): result='hold-balance'
    else: result='ready'
    if e.get('GITHUB_OUTPUT'):
        with open(e['GITHUB_OUTPUT'],'a',encoding='utf8') as f: print('result='+result,file=f)
    if action=='check':
        print('Preflight only. No synthesis.')
        return
    must(result=='ready','Recording on hold. Use check for status.')
    record(jobs,est,pool,Output(e['GITHUB_RUN_ID']))
    print(f'Finished {len(jobs)} encrypted recordings. No publishing.')
if __name__=='__main__':
    try:main()
    except Hold as ex:
        print('::error::'+str(ex));sys.exit(1)
    except Exception as ex:
        print('::error::Stopped safely. Review before continuing ('+type(ex).__name__+').');sys.exit(1)
