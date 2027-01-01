"""One approved PLAN-500 dialogue. Manual dispatch only. No provider fallback."""
import hashlib, json, os, sys
from pathlib import Path
import voice as v
import casting
H = Path(__file__).resolve().parent
CAST = {'nakshu':'JBFqnCBsd6RMkjVDRZzb', 'junior':'TX3LPaxmHKxFdv7VOQHJ',
        'didi':'FGY2WhTYpPnrIDTdsKH5','maa':'EXAVITQu4vr4xnSDxMaL'}
APPROVED={'d025':'8ce20025e09b4a413a301b5f929184d90a0ab2e2371d6c80f9d993767c4e340c'}
APPROVED.update({'c026': '2c957b869329e61ebb54104f2c0f501389ffcacbc04d34a48a2d166bcd7245c5', 'b027': 'ae91a0704bcdd357c928535dd78e3ee2fe0cece377a99956043bcf66d499d831', 'c027': 'a3090c2f55e8caab826354cc9265c5efa5af05d7ec74d509d76062d8a353bdf0', 'd027': '1ab5dd78d630b847c55bf098fd5142bfca8ae916aca5e98dea97dc596d68565d', 'a028': '2fd1a7078f38c209a952ae5767ab088b4654fad8784fe6d23134b2fbf44f419e', 'b028': '66685def11c0cef6d9b3941763c0b425fad9501d12b824adf985f953b6cb6c7d', 'c028': '19362089d1a9078536015e12468c1b3810178fa55b166b5f53543a547535b942', 'd028': 'c4e44e60a76746f7b05dfb920bf9f105b356e5d200ea20844cd5d930f4a0411c', 'a029': 'cbb657bfbaa756c403457aad9594920ed78370200ab9c3b70657616596669a6d', 'c029': 'bef17e8f61097599ee53c898b082e75b0a993bfd4ca4079aa61a682ca55116d8', 'd029': 'c1066a9ccf502eaefdc3f02ffbdc3d29ffb0ce0c936b961e31f06ac1d105dbdd', 'b030': '77402a4887835e81d26eb90d78ab98dc41fc8c08e7822bffdc6c9505d1ecc9d0', 'd030': 'bf32a4fee0da0ce47b9b126255702d4403feeaafb29436b79c88f44c0ae25f28', 'c030': 'e30dea317e1d4358a364dae09c0287c278688d0dcc5a87fa7a5dce69132b5edb', 'd031': '89549e2918bc5629841580551979a81a01974d8cf10221ef845ecf8e22bfaf2d', 'c031': 'ea82b6af639d589e862a29532a930a185510b3ce34038684bce23d9abea2bc52'})
GROUP='jan26'
PENDING=['c026', 'b027', 'c027', 'd027', 'a028', 'b028', 'c028', 'd028', 'a029', 'c029', 'd029', 'b030', 'd030', 'c030', 'd031', 'c031']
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
    if os.environ.get('SCRIPT')!=GROUP or os.environ.get('GITHUB_REF')!='refs/heads/plan500-eleven-jan1' or os.environ.get('GITHUB_RUN_ATTEMPT')!='1' or v.KEYS:
        raise v.Err('Manual ElevenLabs batch only')
    if len(v.ELEVEN)!=1 or not os.getenv('ELEVENLABS_API_KEY_4'):
        raise v.Err('One assigned account required')
    key=v.ELEVEN[0]
    jobs={k:routes(k) for k in PENDING}
    if any(any((H/'out'/k).glob('*.wav')) for k in jobs):
        raise v.Err('Take exists. Stop before charging.')
    tier,left=v.eleven_plan(key)
    print('PLAN500 initial balance',left,flush=True)
    if not tier or left is None:raise v.Err('No balance information')
    for k,rows in jobs.items():
        need=sum(len(r['text']) for r in rows)
        if not 0<need<=1500 or left<need:raise v.Err('Stop before next script. No rollover.')
        for r in rows:
            data=v.eleven_request(r,key)
            v.save_clip(str(H/'out'/k/r['filename']),data)
        print('PLAN500 complete',k,len(rows),need,flush=True)
        left-=need
    try: print('PLAN500 remaining',v.eleven_plan(key)[1])
    except v.Err: print('PLAN500 balance unavailable')
if __name__=='__main__':
    try:main()
    except v.Err as e:
        print('PLAN500 stopped',e)
        sys.exit(1)
