"""ArchiStudio voiceover: turns voice/scripts/<name>.txt (Devanagari, one sentence group per line) into WAV files via Sarvam or ElevenLabs.

Runs on GitHub (.github/workflows/voice.yml). Use Actions secrets only for the selected providers. Every character costs credits, so:
- a line that already has a WAV for the same text, voice and pace is never made again
- a run stops before it starts if it needs more than `max_chars_per_run`
"""
import base64, http.client, io, json, os, re, shutil, subprocess, sys, urllib.error, urllib.request, wave
from casting import resolve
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

def eleven_request(route, check=False):
    """Send only the selected line to ElevenLabs. Never expose headers or error bodies."""
    key = os.environ.get('ELEVENLABS_API_KEY', '').strip()
    if not key:
        raise Err('Missing GitHub Actions secret ELEVENLABS_API_KEY')
    speaker = route['speaker']
    url = 'https://api.elevenlabs.io/v1/'
    if check:
        url += 'voices/' + speaker
        body = None
    else:
        url += 'text-to-speech/' + speaker + '?output_format=mp3_44100_128'
        body = json.dumps(route['settings']['request']).encode()
    request = urllib.request.Request(url, data=body, headers={
        'xi-api-key': key, 'Content-Type': 'application/json',
        'Accept': 'application/json' if check else 'audio/mpeg'})
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=120) as response:
            data = response.read(12_000_001)
    except urllib.error.HTTPError as exc:
        if exc.code == 402:
            raise Empty('ElevenLabs 402. Check balance. No automatic voice switch.') from None
        raise Err(f"ElevenLabs HTTP {exc.code} for [{route['role']}]. Check key permissions, credits and voice access.") from None
    except (OSError, ValueError, http.client.HTTPException):
        raise Err('ElevenLabs request did not complete. Check the account before resubmitting.') from None
    if not data or len(data) > 12_000_000:
        raise Err('Invalid ElevenLabs response size')
    if check:
        try:
            if json.loads(data).get('voice_id') != speaker:
                raise Err('Unexpected ElevenLabs voice')
        except (ValueError, AttributeError):
            raise Err('Invalid ElevenLabs voice metadata') from None
        return
    # Normalise the provider audio to the existing studio WAV spec.
    try:
        pcm = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-xerror',
                              '-f', 'mp3', '-i', 'pipe:0', '-vn', '-ac', '1',
                              '-ar', '48000', '-f', 's16le', 'pipe:1'],
                             input=data, capture_output=True, check=True, timeout=45).stdout
    except (OSError, subprocess.SubprocessError):
        raise Err('ElevenLabs audio decode failed') from None
    if len(pcm) < 960 or len(pcm) % 2:
        raise Err('ElevenLabs returned empty or incomplete speech')
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as out:
        out.setparams((1, 2, 48000, 0, 'NONE', 'not compressed'))
        out.writeframes(pcm)
    return buf.getvalue()


def check_eleven():
    # Optional read-only check. Requires Voices Read in addition to Text to Speech.
    with open(os.path.join(H, 'config.json'), encoding='utf8') as src:
        cfg = json.load(src)
    for tag, item in cfg['cast'].items():
        if item.get('provider') == 'elevenlabs':
            eleven_request(resolve(f'[{tag}] नमस्ते', cfg, 1), check=True)
            print(f'ElevenLabs [{tag}] voice metadata available. No speech requested.')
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
        lines = [l.strip() for l in src if l.strip() and not l.lstrip().startswith('#')]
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
        if not os.getenv('ELEVENLABS_API_KEY', '').strip():
            raise Err('Missing GitHub Actions secret ELEVENLABS_API_KEY')
        if not shutil.which('ffmpeg'):
            raise Err('FFmpeg is required for ElevenLabs.')
    for path, route in todo.items():
        if route['provider'] == 'elevenlabs':
            data = eleven_request(route)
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
        if n == 'check-keys': sys.exit(check_keys())
        if n == 'cast-audition': sys.exit(audition())
        names = sorted(f[:-4] for f in os.listdir(os.path.join(H, 'scripts')) if f.endswith('.txt') and f != 'sample.txt') if n == 'all' else [n]
        bad = 0
        for x in names:
            try: bad = max(bad, main(x, os.environ.get('VOICE', '').strip()))
            except Empty: raise
            except Err as e: print(f'::error::{x}: {e}'); bad = 1  # one bad script must not stop the others
        sys.exit(bad)
    except Err as e: print('::error::' + str(e)); sys.exit(1)
