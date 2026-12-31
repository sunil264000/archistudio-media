"""ArchiStudio voiceover: turns voice/scripts/<name>.txt (Devanagari, one sentence group per line) into WAV files with Sarvam Bulbul.

Runs on GitHub (.github/workflows/voice.yml). Needs one repository secret, SARVAM_KEY. Every character costs credits, so:
- a line that already has a WAV for the same text, voice and pace is never made again
- a run stops before it starts if it needs more than `max_chars_per_run`
"""
import base64, hashlib, json, os, re, sys, urllib.error, urllib.request, wave
H = os.path.dirname(os.path.abspath(__file__)); URL = os.environ.get('SARVAM_API', 'https://api.sarvam.ai/text-to-speech')
# Sarvam keys: secrets SARVAM_KEY, SARVAM_KEY_2 ... SARVAM_KEY_60. THE NEWEST (highest number) IS USED FIRST.
# So after adding money anywhere, the owner saves that account's key under the next number and the system moves to it by itself.
# An older key is used only when Sarvam no longer accepts the newer one (deleted or replaced), never because a balance is empty.
_num = lambda n: 1 if n == 'SARVAM_KEY' else int(n.rsplit('_', 1)[1])
KEYS = [os.environ[n].strip() for n in sorted((n for n in os.environ if re.fullmatch(r'SARVAM_KEY(_\d+)?', n) and os.environ[n].strip()), key=_num, reverse=True)]
class Err(Exception): pass
class Empty(Err): pass  # the Sarvam balance is used up

def speak(text, voice, cfg, lang_field='language_code'):
    body = {'text': text, lang_field: 'hi-IN', 'model': cfg['model'], 'speaker': voice, 'pace': cfg['pace'], 'temperature': cfg['temperature'], 'speech_sample_rate': 48000}
    r = urllib.request.Request(URL, json.dumps(body).encode(), {'api-subscription-key': KEYS[0], 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=120) as f: return base64.b64decode(''.join(json.load(f)['audios']))
    except urllib.error.HTTPError as e:
        m = e.read().decode('utf8', 'replace')[:300].replace(KEYS[0], '***')
        if e.code in (400, 422) and 'target_language_code' in m and lang_field == 'language_code': return speak(text, voice, cfg, 'target_language_code')
        if e.code in (401, 403) and len(KEYS) > 1: KEYS.pop(0); print(f'::warning::Sarvam did not accept a key ({e.code}), using the next one. {len(KEYS)} left.'); return speak(text, voice, cfg, lang_field)
        if e.code == 402: raise Empty('Sarvam balance khatam. Recharge karo, baaki awaaz apne aap banegi.')
        raise Err(f'Sarvam {e.code}: {m}')
    except urllib.error.URLError as e: raise Err(f'network: {e.reason}')

def main(name, voices):
    if not KEYS: print('::error::No SARVAM_KEY secret yet.'); return 1
    if not re.fullmatch(r'[a-z0-9-]+', name): raise Err('bad script name')
    cfg = json.load(open(os.path.join(H, 'config.json'), encoding='utf8'))
    lines = [l.strip() for l in open(os.path.join(H, 'scripts', name + '.txt'), encoding='utf8') if l.strip() and not l.startswith('#')]
    voices = cfg['audition'] if voices == 'audition' else [voices or cfg['voice']]
    if not voices[0]: raise Err('no voice chosen yet: run with "audition" first')
    todo = []
    for v in voices:
        if not re.fullmatch(r'[a-z0-9_]+', v): raise Err('bad voice name')
        for i, t in enumerate(lines, 1):
            h = hashlib.sha1(f"{t}|{v}|{cfg['model']}|{cfg['pace']}|{cfg['temperature']}".encode()).hexdigest()[:8]
            p = os.path.join(H, 'out', name, f'{v}-{i:02d}-{h}.wav')
            if not os.path.exists(p): todo.append((t, v, p))
    n = sum(len(t) for t, _, _ in todo); print(f'{len(todo)} clips to make, {n} characters, about Rs {n * cfg["rs_per_1000_chars"] / 1000:.2f}')
    if n > cfg['max_chars_per_run']: raise Err(f"over the limit of {cfg['max_chars_per_run']} characters for one run")
    for t, v, p in todo:
        a = speak(t, v, cfg); os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'wb') as f: f.write(a)
        with wave.open(p) as w: print(os.path.basename(p), f'{w.getnframes() / w.getframerate():.1f} s')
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
        if n == 'check-keys': sys.exit(check_keys())
        names = sorted(f[:-4] for f in os.listdir(os.path.join(H, 'scripts')) if f.endswith('.txt') and f != 'sample.txt') if n == 'all' else [n]
        bad = 0
        for x in names:
            try: bad = max(bad, main(x, os.environ.get('VOICE', '').strip()))
            except Empty: raise
            except Err as e: print(f'::error::{x}: {e}'); bad = 1  # one bad script must not stop the others
        sys.exit(bad)
    except Err as e: print('::error::' + str(e)); sys.exit(1)
