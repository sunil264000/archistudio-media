"""Shared, credential-free line parsing and filenames for Actions and the studio."""
import hashlib
import json
import os
import re


TAG = re.compile(r'\[[A-Za-z][A-Za-z ,\'-]{1,60}\]\s*')

def spoken(text):
    """The words only, without acting directions such as [tired] or [soft laugh]. Use it for captions."""
    return re.sub(r'\s+', ' ', TAG.sub('', text)).strip()


def made():
    """Which provider made each script, written by voice.py. A finished script never changes its voices by itself."""
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'made.json'), encoding='utf8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def is_special(cfg, name):
    return any(re.match(x, name) for x in cfg.get('eleven_ids', []))


def asked(raw):
    """'# voice: eleven' or '# voice: sarvam' in a script wins over everything."""
    m = re.search(r'^#\s*voice:\s*(eleven|sarvam)\s*$', raw, re.M)
    return m[1] if m else None


def tier(raw, cfg, name):
    """'eleven' or 'sarvam' for a whole script. voice.py decides for a new special script when it sees the balance."""
    return asked(raw) or made().get(name) or 'sarvam'


def for_script(raw, cfg, name):
    """The settings for one script. Special reels take each role's 'eleven' voice, all others the Sarvam one."""
    special = tier(raw, cfg, name) == 'eleven'; cast = {}
    for role, item in cfg.get('cast', {}).items():
        item = dict(item); best = item.pop('eleven', None); item.pop('who', None)
        cast[role] = {'provider': 'elevenlabs', 'model': cfg['eleven_model'], **best} if special and best else item
    return {**cfg, 'cast': cast, 'tier': 'eleven' if special else 'sarvam'}


def resolve(line, cfg, index):
    line = line.strip()
    if not line.startswith('[') and cfg.get('tier') == 'eleven' and 'narr' in cfg.get('cast', {}):
        line = '[narr] ' + line   # the narrator of a special reel
    tagged = re.fullmatch(r'\[([a-z]+)\]\s*(.+)', line)
    if line.startswith('[') and not tagged:
        raise ValueError(f'Line {index} has a malformed or empty role')
    if tagged:
        role, text = tagged.groups()
        cast = cfg.get('cast', {})
        if role not in cast:
            raise ValueError(f'Unknown role [{role}] on line {index}')
        settings = {**cfg, **cast[role]}
        speaker = cast[role].get('speaker', cfg['voice'])
    else:
        role, text = 'nakshu', line
        settings = cfg.copy()
        speaker = cfg['voice']
    text = text.strip()
    provider = settings.get('provider', 'sarvam')
    if provider == 'sarvam':
        text = spoken(text)       # Sarvam would read the directions aloud
    if not spoken(text) or re.match(r'\[(%s)\]' % '|'.join(cfg.get('cast', {}) or ['-']), text):
        raise ValueError(f'Line {index} needs a single role and spoken text')
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}', speaker):
        raise ValueError(f'Invalid speaker for [{role}]')
    if provider == 'sarvam':
        # Preserve exact filenames for existing single and multi-voice productions.
        parts = [text, speaker, str(settings['model']), str(settings['pace']),
                 str(settings['temperature'])]
        if settings.get('pitch') is not None:
            parts.append(str(settings['pitch']))
        stamp = hashlib.sha1('|'.join(parts).encode()).hexdigest()[:8]
        stem = speaker
    elif provider == 'elevenlabs':
        request = {'text': text, 'model_id': settings['model']}
        if settings.get('voice_settings'):
            request['voice_settings'] = settings['voice_settings']
        if settings.get('seed') is not None:
            request['seed'] = settings['seed']
        settings['request'] = request
        identity = [provider, speaker, request, 'mp3_44100_128-to-pcm48k-v1']
        stamp = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:16]
        stem = 'eleven-' + role
    else:
        raise ValueError(f'Unknown provider for [{role}]')
    return dict(role=role, text=text, spoken=spoken(text), speaker=speaker, settings=settings,
                provider=provider, filename=f'{stem}-{index:02d}-{stamp}.wav')
