"""ArchiStudio voiceover: turns voice/scripts/<name>.txt (Devanagari, one sentence group per line) into WAV files via Sarvam or ElevenLabs.

Runs on GitHub (.github/workflows/voice.yml). Use Actions secrets only for the selected providers. Every character costs credits, so:
- a line that already has a WAV for the same text, voice and pace is never made again
- a run stops before it starts if it needs more than `max_chars_per_run`
"""
import base64, datetime, http.client, io, json, os, re, shutil, subprocess, sys, urllib.error, urllib.request, wave
from casting import asked, for_script, is_special, made, resolve
H = os.path.dirname(os.path.abspath(__file__)); URL = os.environ.get('SARVAM_API', 'https://api.sarvam.ai/text-to-speech')
# Sarvam keys: secrets SARVAM_KEY, SARVAM_KEY_2 ... SARVAM_KEY_60. THE NEWEST (highest number) IS USED FIRST.
# So after adding money anywhere, the owner saves that account's key under the next number and the system moves to it by itself.
# An older key is used only when Sarvam no longer accepts the newer one (deleted or replaced), never because a balance is empty.
_num = lambda n: 1 if n == 'SARVAM_KEY' else int(n.rsplit('_', 1)[1])
KEYS = [os.environ[n].strip() for n in sorted((n for n in os.environ if re.fullmatch(r'SARVAM_KEY(_\d+)?', n) and os.environ[n].strip()), key=_num, reverse=True)]
class Err(Exception): pass
class Empty(Err): pass  # the Sarvam balance is used up

def speak(text, voice, cfg, lang_field='language_code'):
    if not KEYS: raise Err('No SARVAM_KEY secret yet.')
    body = {'text': text, lang_field: 'hi-IN', 'model': cfg['model'], 'speaker': voice, 'pace': cfg['pace'], 'temperature': cfg['temperature'], 'speech_sample_rate': 48000}
    for k in ('pitch', 'loudness'):
        if cfg.get(k) is not None: body[k] = cfg[k]
    r = urllib.request.Request(URL, json.dumps(body).encode(), {'api-subscription-key': KEYS[0], 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=120) as f: return base64.b64decode(''.join(json.load(f)['audios']))
    except urllib.error.HTTPError as e:
        m = e.read().decode('utf8', 'replace')[:300].replace(KEYS[0], '***')
        if e.code in (400, 422) and 'target_language_code' in m and lang_field == 'language_code': return speak(text, voice, cfg, 'target_language_code')
        if e.code in (401, 403) and len(KEYS) > 1: KEYS.pop(0); print(f'::warning::Sarvam did not accept a key ({e.code}), using the next one. {len(KEYS)} left.'); return speak(text, voice, cfg, lang_field)
        if e.code == 402: raise Empty('Sarvam balance khatam. Recharge karo, baaki awaaz apne aap banegi.')
        raise Err(f'Sarvam HTTP {e.code}. Check the speaker and account permissions.')
    except urllib.error.URLError as e: raise Err(f'network: {e.reason}')

# ElevenLabs keys: secrets ELEVENLABS_API_KEY, ELEVENLABS_API_KEY_2 ... _20. Used in this order.
# The whole script is made with one key. The next key is used when a key is replaced or its paid plan has too few credits left.
# Only paid plans make reel voices (scripts named test-... may use the free plan, for listening only): the free plan has no commercial licence and allows one free account per person.
ELEVEN = [os.environ[n].strip() for n in ['ELEVENLABS_API_KEY'] + [f'ELEVENLABS_API_KEY_{i}' for i in range(2, 21)] if os.environ.get(n, '').strip()]
ELEVEN = list(dict.fromkeys(ELEVEN))
EL = 'https://api.elevenlabs.io/v1/'

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def eleven_call(key, path, body=None, accept='application/json'):
    """One request. Error text from the provider is reduced to its short code, headers are never shown."""
    r = urllib.request.Request(EL + path, data=None if body is None else json.dumps(body).encode(), headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': accept})
    try:
        with urllib.request.build_opener(NoRedirect).open(r, timeout=180) as f: data = f.read(12_000_001)
    except urllib.error.HTTPError as e:
        try: d = json.loads(e.read(20000)).get('detail'); d = d if isinstance(d, dict) else {}; code = str(d.get('status') or d.get('code') or '')
        except (ValueError, AttributeError): code = ''
        code = code if re.fullmatch(r'[A-Za-z_]{1,60}', code) else 'no detail'
        x = (Empty if e.code == 402 and 'paid' not in code or 'quota' in code else Err)(f'ElevenLabs {e.code} ({code})'); x.http = e.code; x.code = code; raise x from None
    except (OSError, ValueError, http.client.HTTPException): raise Err('ElevenLabs request did not complete. Check the account before sending again.') from None
    if not data or len(data) > 12_000_000: raise Err('Invalid ElevenLabs response size')
    return data

def eleven_plan(key):
    """(plan name or None when the key may not read it, credits left or None)"""
    try: d = json.loads(eleven_call(key, 'user/subscription')); return str(d.get('tier')), int(d['character_limit']) - int(d['character_count'])
    except Err as e:
        if getattr(e, 'http', 0) in (401, 403) and 'permission' in e.code: return None, None
        raise

def eleven_key(need, test=False):
    """The first key whose paid plan can pay for the whole script."""
    if not ELEVEN: raise Err('Missing GitHub Actions secret ELEVENLABS_API_KEY')
    why = []
    for i, k in enumerate(ELEVEN, 1):
        try: tier, left = eleven_plan(k)
        except Err as e: why.append(f'key {i}: {e}'); continue
        if tier is None:
            if i == 1: print('::warning::ElevenLabs key 1 has no "User: Read" permission, so its plan and balance are not checked.'); return k
            why.append(f'key {i}: needs the "User: Read" permission'); continue
        if tier == 'free' and not test: why.append(f'key {i}: free plan, no commercial licence'); continue
        if left < need: why.append(f'key {i}: {left} credits left, {need} needed'); continue
        print(f'ElevenLabs key {i} of {len(ELEVEN)}, plan {tier}.'); return k
    raise Err('No ElevenLabs key can make this script. ' + '; '.join(why))

def decide(name, raw, cfg):
    """Once for each new special script: ElevenLabs if a paid plan can pay for all of it, otherwise Sarvam for all of it."""
    book = made()
    if asked(raw) or name.startswith('test-'): return
    # scripts first made with Sarvam move to ElevenLabs when credits arrive before their day (config.json, eleven_upgrade)
    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5.5)).date().isoformat()
    if name in book and not (book[name] == 'sarvam' and today <= cfg.get('eleven_upgrade', {}).get(name, '')): return
    pick = 'sarvam'
    if is_special(cfg, name):
        need = sum(len(resolve(l, for_script('# voice: eleven', cfg, name), i)['text']) for i, l in enumerate((l.strip() for l in raw.split('\n') if l.strip() and not l.lstrip().startswith('#')), 1))
        try: eleven_key(need); pick = 'eleven'
        except Err as e: print(f'::notice::{name}: made with Sarvam. {e}')
    book[name] = pick
    with open(os.path.join(H, 'made.json'), 'w', encoding='utf8') as f: json.dump(dict(sorted(book.items())), f, indent=0)

def sounds():
    """Makes the sound effects of sounds.json with ElevenLabs, once each, in order. Stops while enough credits for the voices are left."""
    q = json.load(open(os.path.join(H, 'sounds.json'), encoding='utf8')); d = os.path.join(H, 'out', 'sounds'); os.makedirs(d, exist_ok=True)
    spent = 0
    for x in q['sounds']:
        if not re.fullmatch(r'[a-z0-9_]{2,40}', x['id']): raise Err('bad sound name')
        p = os.path.join(d, x['id'] + '.mp3'); cost = int(x['seconds'] * q['credits_per_second'])
        if os.path.exists(p): continue
        if spent + cost > q['max_credits_per_run']: print(f"{x['id']} and later ones wait for the next run."); break
        try: key = eleven_key(cost + q['keep_for_voices'])
        except Err as e: print(f'::notice::Sounds wait. {e}'); break
        data = eleven_call(key, 'sound-generation?output_format=mp3_44100_128', {'text': x['prompt'], 'duration_seconds': x['seconds'], 'loop': bool(x.get('loop')), 'prompt_influence': x.get('influence', .4), 'model_id': q['model']}, 'audio/mpeg')
        with open(p + '.tmp', 'wb') as f: f.write(data)
        os.replace(p + '.tmp', p); spent += cost; print(x['id'], f'{len(data)//1000} KB, about {cost} credits')
    return 0

def eleven_request(route, key):
    try: data = eleven_call(key, 'text-to-speech/' + route['speaker'] + '?output_format=mp3_44100_128', route['settings']['request'], 'audio/mpeg')
    except Err as e: raise Err(f"{e} for [{route['role']}]") from None
    try:
        pcm = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-xerror', '-f', 'mp3', '-i', 'pipe:0', '-vn', '-ac', '1', '-ar', '48000', '-f', 's16le', 'pipe:1'],
                             input=data, capture_output=True, check=True, timeout=45).stdout
    except (OSError, subprocess.SubprocessError): raise Err('ElevenLabs audio decode failed') from None
    if len(pcm) < 960 or len(pcm) % 2: raise Err('ElevenLabs returned empty or incomplete speech')
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as out: out.setparams((1, 2, 48000, 0, 'NONE', 'not compressed')); out.writeframes(pcm)
    return buf.getvalue()

def check_eleven():
    """Costs nothing. Says which keys work, their plan, and lists Hindi voices to choose from in voice/out/eleven/voices.json."""
    if not ELEVEN: raise Err('No ELEVENLABS_API_KEY secret yet.')
    good = None
    for i, k in enumerate(ELEVEN, 1):
        try:
            tier, left = eleven_plan(k)
            print(f'Key {i} of {len(ELEVEN)}: ' + ('works, may not read its plan' if tier is None else f'plan {tier}, about {round(left, -2)} credits left'))
            good = good or k
        except Err as e: print(f'Key {i} of {len(ELEVEN)}: {e}')
    if not good: return 1
    out = {}
    for name, path in [('models', 'models'), ('mine', 'voices'), ('hi_male_old', 'shared-voices?page_size=60&language=hi&gender=male&age=old'), ('hi_male_mid', 'shared-voices?page_size=100&language=hi&gender=male&age=middle_aged&sort=usage_character_count_1y'),
                       ('hi_male_young', 'shared-voices?page_size=100&language=hi&gender=male&age=young&sort=usage_character_count_1y'), ('hi_female', 'shared-voices?page_size=100&language=hi&gender=female&sort=usage_character_count_1y')]:
        try: d = json.loads(eleven_call(good, path))
        except Err as e: print(name, e); continue
        if name == 'models': out[name] = [{k: m.get(k) for k in ('model_id', 'name', 'can_do_text_to_speech', 'maximum_text_length_per_request', 'model_rates')} for m in d]
        else: out[name] = [{k: v.get(k) for k in ('voice_id', 'name', 'category', 'accent', 'descriptive', 'use_case', 'description', 'usage_character_count_1y', 'cloned_by_count', 'free_users_allowed', 'rate', 'labels', 'preview_url', 'featured') if v.get(k) is not None} for v in d.get('voices', [])]
        print(name, len(out[name]))
    p = os.path.join(H, 'out', 'eleven'); os.makedirs(p, exist_ok=True); json.dump(out, open(os.path.join(p, 'voices.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    return 0


def save_clip(path, data):
    try:
        with wave.open(io.BytesIO(data), 'rb') as w:
            frames = w.getnframes()
            if frames <= 0 or w.getparams()[:3] != (1, 2, 48000) or len(w.readframes(frames)) != frames*2:
                raise Err('Invalid clip. Expected complete mono PCM16 at 48000 Hz.')
    except (wave.Error, EOFError):
        raise Err('Could not decode WAV') from None
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    try:
        with open(tmp, 'wb') as out:
            out.write(data)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    print(os.path.basename(path), f'{frames/48000:.1f} s')


def audition():
    cfg = json.load(open(os.path.join(H, 'config.json'), encoding='utf8')); d = os.path.join(H, 'out', 'cast-audition'); os.makedirs(d, exist_ok=True)
    for a in json.load(open(os.path.join(H, 'audition.json'), encoding='utf8')):
        p = os.path.join(d, a['id'] + '.wav')
        if os.path.exists(p): continue
        try:
            with open(p + '.tmp', 'wb') as f: f.write(speak(a['text'], a['speaker'], {**cfg, **a}))
            os.rename(p + '.tmp', p); print(a['id'], 'made')
        except Empty: raise
        except Err as e: os.path.exists(p + '.tmp') and os.remove(p + '.tmp'); print(a['id'], e)
    return 0

def main(name, voices):
    if not re.fullmatch(r'[a-z0-9-]+', name):
        raise Err('bad script name')
    with open(os.path.join(H, 'config.json'), encoding='utf8') as src:
        cfg = json.load(src)
    with open(os.path.join(H, 'scripts', name + '.txt'), encoding='utf8') as src:
        raw = src.read()
    lines = [l.strip() for l in raw.split('\n') if l.strip() and not l.lstrip().startswith('#')]
    if len(voices) < 2 and voices != 'audition': decide(name, raw, cfg)
    cfg = for_script(raw, cfg, name)
    voices = cfg['audition'] if voices == 'audition' else [voices or cfg['voice']]
    todo = {}
    for speaker in voices:
        if not re.fullmatch(r'[a-z0-9_]+', speaker):
            raise Err('bad voice name')
        for i, line in enumerate(lines, 1):
            try:
                route = resolve(line, {**cfg, 'voice': speaker}, i)
            except ValueError as exc:
                raise Err(str(exc)) from None
            path = os.path.join(H, 'out', name, route['filename'])
            if not os.path.exists(path):
                todo[path] = route
    counts = {p: sum(len(r['text']) for r in todo.values() if r['provider'] == p)
              for p in ('sarvam', 'elevenlabs')}
    print(f'{name}: {len(todo)} new clips, characters {counts}')
    if sum(counts.values()) > cfg['max_chars_per_run']:
        raise Err(f"over the limit of {cfg['max_chars_per_run']} characters for one run")
    # A partially configured dialogue must not bill either provider.
    if counts['sarvam'] and not KEYS:
        raise Err('No SARVAM_KEY secret yet.')
    if counts['elevenlabs']:
        if not shutil.which('ffmpeg'):
            raise Err('FFmpeg is required for ElevenLabs.')
        eleven = eleven_key(counts['elevenlabs'], name.startswith('test-'))
    for path, route in todo.items():
        if route['provider'] == 'elevenlabs':
            data = eleven_request(route, eleven)
        else:
            data = speak(route['text'], route['speaker'], route['settings'])
        save_clip(path, data)
    return 0

def check_keys():
    """One spoken word with every key (a few paise). Says which ones Sarvam accepts, never shows a key."""
    cfg = json.load(open(os.path.join(H, 'config.json'), encoding='utf8')); all_, bad = list(KEYS), 0
    for i, k in enumerate(all_, 1):
        KEYS[:] = [k]
        try: speak('नमस्ते।', cfg['voice'], cfg); print(f'Key {i} of {len(all_)}: works')
        except Err as e: bad = 1; print(f'Key {i} of {len(all_)}: {e}')
    if len(set(all_)) < len(all_): print('The same key is saved more than once.')
    return bad

if __name__ == '__main__':
    try:
        n = os.environ.get('SCRIPT', 'sample')
        if n == 'check-eleven': sys.exit(check_eleven())
        if n == 'sounds': sys.exit(sounds())
        if n == 'check-keys': sys.exit(check_keys())
        if n == 'cast-audition': sys.exit(audition())
        names = sorted(f[:-4] for f in os.listdir(os.path.join(H, 'scripts')) if f.endswith('.txt') and f != 'sample.txt' and not f.startswith('test-')) if n == 'all' else [n]
        bad = 0
        for x in names:
            try: bad = max(bad, main(x, os.environ.get('VOICE', '').strip()))
            except Empty: raise
            except Err as e: print(f'::error::{x}: {e}'); bad = 1  # one bad script must not stop the others
        if n == 'all' and ELEVEN:
            try: sounds()
            except Err as e: print(f'::warning::sounds: {e}')
        sys.exit(bad)
    except Err as e: print('::error::' + str(e)); sys.exit(1)
