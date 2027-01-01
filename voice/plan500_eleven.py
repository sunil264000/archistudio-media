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
APPROVED.update({'b032': 'de0bc28522f8315be05881260177c81c213cb656d733659b0910bccd585da0af', 'd032': '1bc0036806f258bc87d9a9fa45a5435502a3789c5e738ba8b84d82893c55d40c', 'c032': 'ca860dc6ff2fc7c453f5e8b902f42300be538363de896f537a6a3b03ea0fda96', 'c033': '102e2f5fbdaab4ba09d8cc2686ab16fe0c5ed6a5e58ca74fa2038e9471d503b3', 'b034': '404fa0b8c7ca4fc2c35b641c456d9e437f86e25b916b77f401e96b62d65c677e', 'd034': '698ede0e2f64f039f22974c0801492685d04e8a646df26ae3dba71c917a9cc95', 'c034': 'f6731a3802bb7c2b4f2d5129686b3f91fb7fe70277e27d1fe9e08fd3c36da6a2', 'b035': '0e2e56e9b8b35699ad7e54f231cea572f4640749ddd8c070d72c7150a6cf2030', 'd035': '74a07f094b1e85f08995e31f5ab674fef59d08c66c70819170efe4b8351036f7', 'c035': '38c7c65e345425a7aed5b5fae8ed6db080bc4c8cdb1a713417f8ce0b7f536986', 'a036': '473d2301222e9cb5adcca3c4df3fab88b672cd31b11700f333a014335544bced', 'd036': 'e5a8ebd18b8e5687033f557b241cc976d03d9e855f5bda463c562f434fd3ad6e', 'c036': '7d60a6593cd2ecff83e2e43121410bcad0d70a0a3037ce83a6cbb78f762db0f1', 'a037': 'ee066324398112168b0256367b5104668c44256ec48e407641b2b1d199957f7e', 'c037': '0496ce658772b9c1bed13acf44b5214996defd90e741eb4d37767f42c6326f0f', 'a038': '385f8e49e3c385dc21fd82348f607d04bed5461cade5b9ddf80edb2b38e232c1', 'd038': 'e15368ca3f6b57ad177acefb212c67c6b8970dcc18487c30cf3bb2896d5e7bfd', 'c038': 'f09e95977cd066ac2826b8783761eea9b88189721bf794d6ce25f44ddb777c80'})
APPROVED.update({'d039': 'fb1fc5edc3f585b2f6650f4d5f03701d45a684b156b47459d784eaa60ccafeaf', 'c039': '5acc99bb966e733a457d78e3a6cc45a85a83ee2ebedf35eb218c84f97d25b072', 'a040': '8d4784eb31cf94a9cc20ef67504c149510d095f00621f7ca0e1ba050dfbb3513', 'c040': 'c784e91249f27eeb0889906933a0c3bd47c352ab2b2f2d0aafb406158ea88942', 'b041': '4c23e0ba2078483b98747140ded95a453ad3e18cb8d9c423b97e20491365ccc7', 'd041': 'f9aec30253d41fa1757b4c6210392244ecc5ebd8572ccb6e9f79ed0ecb6ce5ba', 'c041': 'da2bc4f4dfebcd44622abfcb87738295ae5345bc9a8135c35f8cc429c3adbac5', 'd042': '93fb3c05a58d0743888d00609b27940192a04a38ac977aa12429343b2bc24864', 'c042': '95498e8bd0571a23169ed70643e0c78ab7b26d188e1b42e85001de76ae9c00f7', 'd043': '71d47401358c842773d8935e832cba39f793de4f333a59e9891260799d24850e'})
APPROVED.update({'c043': '0822a47470867627859d683eae7f381aaa23a6a694edd4792774a2a1f659f43f', 'd044': 'bbea07b3513841ac6a920f0a1d5c3d7f4b50494ae50a224c9ba20e74fc80059e', 'c044': '7e8a23b6ede06b0ac8eb54b2b9ecc65a583d8bf6f8892c573ae4a5b777dbdecf', 'd045': 'a526f99fb97ac1e5d17ac9d77b77196e5a73babb765d97b9238220bc4d91e5b1', 'c045': '9da5b8988015a5b41a272d2c7f985c08e456118c68754475d0fbbf868f2f831c', 'd046': 'cb2ac0c90a095f94770cfe57d82fd9dae17b4f99e0089ead0b65d18ba13239c1', 'c046': '670bed685cbaba85767524c497fb197b99b9148b62dc46b9bc3af5abbf52af23', 'a047': 'd15e8f21f39343bc110d9f28443417ef8191df28caa5c2bd2a0ef1a586c807a1', 'c047': '471b171480ffe59129d6fc7a4db582091e2ec168280afc9a730e75b35432ed79', 'b048': '04ecb17160a3d7a96151e7155f03878a995d26355fb71405e4ebe5d74b660301', 'd048': '1590ff6b41e67476d9264bc7bf36246f0282314ba56dbb86c6ae678ac0d1f8f5', 'c048': '9b2a6ec3c252f6f76589f96d98b16c27ef8e1ccb61bf1bc5264f022bc6de2dbe'})
APPROVED.update({'d049': '365b421b26af362ba94083dccd0f88382dbbd3bff6b9c32c333edeb5e2d2bce7', 'c049': '3a0695a718ef9f249fd6d408be5a64d1ccd4c19e6977498401796772608566c3'})
GROUP='feb18'
PENDING=['d049', 'c049']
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
        reserve=sum((len(r['text'])+1)//2 for r in rows)
        if not 0<need<=1500: raise v.Err('Oversized script')
        if left<reserve:
            print('PLAN500 hold before',k,'conservative remainder',left,flush=True)
            break
        for r in rows:
            data=v.eleven_request(r,key)
            v.save_clip(str(H/'out'/k/r['filename']),data)
        print('PLAN500 complete',k,len(rows),need,flush=True)
        left-=reserve
    import time
    time.sleep(22)
    try: print('PLAN500 remaining',v.eleven_plan(key)[1])
    except v.Err: print('PLAN500 balance unavailable')
if __name__=='__main__':
    try:main()
    except v.Err as e:
        print('PLAN500 stopped',e)
        sys.exit(1)
