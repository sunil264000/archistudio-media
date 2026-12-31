"""Private auditions only. No automatic provider selection, additional accounts or publishing."""
import os,sys,re,time,json,hashlib,subprocess,zipfile,io
from pathlib import Path
BRANCH='kp-private-listen-31dec'
TRANS=Path('voice/scripts/preview-transport')
TEMP=Path(os.environ.get('RUNNER_TEMP','/tmp'))
def run(*args,**kw):
    return subprocess.run([str(a) for a in args],check=True,**kw)
def send(p):
    run('git','add','-f','--',p)
    run('git','commit','-q','-m','Encrypted review transfer','--',p)
    run('git','push','--quiet','origin','HEAD:refs/heads/'+BRANCH)
def start():
    run('openssl','req','-x509','-newkey','rsa:3072','-nodes','-days','1','-subj','/CN=Temporary receiver','-keyout',TEMP/'once.key','-out',TRANS/'receiver.pem',stderr=subprocess.DEVNULL)
    send(TRANS/'receiver.pem')
    ident=hashlib.sha256((TRANS/'receiver.pem').read_bytes()).hexdigest()
    for _ in range(90):
        time.sleep(6)
        run('git','fetch','--quiet','--depth=2','origin','refs/heads/'+BRANCH)
        raw=subprocess.run(['git','show','FETCH_HEAD:'+str(TRANS/'input.cms')],stderr=subprocess.DEVNULL,stdout=subprocess.PIPE)
        if raw.returncode or len(raw.stdout)>700000:continue
        dec=subprocess.run(['openssl','cms','-decrypt','-binary','-inform','DER','-recip',str(TRANS/'receiver.pem'),'-inkey',str(TEMP/'once.key')],input=raw.stdout,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
        if dec.returncode:continue
        if json.loads(dec.stdout)['receiver']!=ident:continue
        # The response may change only the encrypted input. Never run code from that commit.
        changed=run('git','diff','--name-only','HEAD','FETCH_HEAD',capture_output=True,text=True).stdout.strip().splitlines()
        if changed!=[str(TRANS/'input.cms')]:raise SystemExit('Unexpected payload changes')
        run('git','merge','--ff-only','--quiet','FETCH_HEAD')
        (TEMP/'test.json').write_bytes(dec.stdout)
        return
    raise SystemExit('Timed out waiting for encrypted dialogue')
def seal(name,files,details):
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w',zipfile.ZIP_STORED) as z:
        for filename,blob in files.items():z.writestr(filename,blob)
        z.writestr('report.json',json.dumps(details))
    dest=TRANS/(name+'.cms')
    run('openssl','cms','-encrypt','-binary','-aes-256-gcm','-outform','DER','-out',dest,TRANS/'return.pem',input=b.getvalue())
    send(dest)
def record():
    import voice as api
    from casting import resolve,for_script
    data=json.loads((TEMP/'test.json').read_bytes())
    cfg=json.loads(Path('voice/config.json').read_text())
    state={'done':[],'cause':'','attempted':0,'clips':0}
    def stop(cause):
        state['cause']=cause
        seal('status',{},state)
        print('Private review stopped. Read the encrypted report.')
    key=os.environ.get('ELEVENLABS_API_KEY')
    if not key or len(api.ELEVEN)!=1:return stop('primary account unavailable')
    try:
        plan,remaining=api.eleven_plan(key)
    except api.Err as e:return stop(str(e))
    if remaining is None or not plan:return stop('primary balance not verifiable')
    state.update(remaining=remaining,plan=plan)
    # Stock cast for this private audition. The three main voices remain as chosen.
    defaults={'jawan':'IKne3meq5aSn9XLyUdCD','sir':'onwK4e9ZLuTAKqWW03F9','mistri':'N2lVS1w4EtoT3dr4eOWO',
              'maa':'Xb7hH8MSUJpSbSDYk0k2','nani':'pFZP5JQG7iQjIQuC4Bku','client':'CwhRBWXzGAHq8TQ4Fs17','junior':'TX3LPaxmHKxFdv7VOQHJ'}
    for episode in data['episodes']:
        k=episode['id']
        if not re.fullmatch('kp(?:0[2-9]|[12][0-9]|30)',k):return stop('unexpected id')
        items=episode['lines'];result={}
        if not 1<=len(items)<=16:return stop('unexpected line count')
        routed=for_script('# voice: eleven',cfg,k)
        lines=[resolve(s,routed,n) for n,s in enumerate(items,1)]
        if not all(l['provider']=='elevenlabs' for l in lines):return stop('configuration mismatch')
        kept=episode['kept']
        if any(type(i)!=int or not 1<=i<=len(lines) for i in kept):return stop('invalid cached line')
        requests={}
        for i,line in enumerate(lines,1):
            if i in kept:continue
            req=dict(line['settings']['request'])
            spk=defaults.get(line['role'],line['speaker'])
            if k not in ('kp02','kp22','kp28','kp30') and i!=episode['focus']:
                req.update(model_id='eleven_flash_v2_5',language_code='hi',text=line['spoken'])
            requests[i]=(spk,req)
        need=sum((len(r['text'])+1)//2 if r['model_id']=='eleven_flash_v2_5' else len(r['text']) for _,r in requests.values())
        if need>cfg['max_chars_per_run'] or need>remaining:return stop('insufficient balance for '+k)
        details=dict(id=k,script=episode['digest'],kept=kept,models={})
        for i,(spk,req) in requests.items():
            try:
                state['attempted']+=1
                raw=api.eleven_call(key,'text-to-speech/'+spk+'?output_format=mp3_44100_128',req,'audio/mpeg')
                if not (raw[:3]==b'ID3' or raw[:1]==b'\xff') or len(raw)<900:raise api.Err('Invalid response')
                result[f'{i:02d}.mp3']=raw
                details['models'][i]=req['model_id']
                state['clips']+=1
            except api.Err as e:
                if result:seal(k,result,dict(details,complete=False))
                return stop(k+' line '+str(i)+' '+str(e))
        seal(k,result,dict(details,complete=True))
        state['done'].append(k)
        print('Finished listening cut',len(state['done']),flush=True)
        try:plan,remaining=api.eleven_plan(key)
        except api.Err as e:return stop(str(e))
        if remaining is None:return stop('balance not verifiable')
        state['remaining']=remaining
    stop('complete')
if __name__=='__main__':
    if os.environ.get('GITHUB_REF')!='refs/heads/'+BRANCH:raise SystemExit('Test branch only')
    if sys.argv[1]=='receive':start()
    elif sys.argv[1]=='record':record()
