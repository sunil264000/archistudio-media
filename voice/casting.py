"""Shared, credential-free line parsing and filenames for Actions and the studio."""
import hashlib
import json
import re


def resolve(line, cfg, index):
    line = line.strip()
    tagged = re.fullmatch(r'\[([a-z]+)\]\s*(.+)', line)
    if line.startswith('[') and not tagged:
        raise ValueError(f'Line {index} has a malformed or empty role')
    if tagged:
        role, text = tagged.groups()
        cast = cfg.get('cast', {})
        if role not in cast:
            raise ValueError(f'Unknown role [{role}] on line {index}')
        settings = {**cfg, **cast[role]}
        speaker = cast[role]['speaker']
    else:
        role, text = 'nakshu', line
        settings = cfg.copy()
        speaker = cfg['voice']
    text = text.strip()
    if not text or text.startswith('['):
        raise ValueError(f'Line {index} needs a single role and spoken text')
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}', speaker):
        raise ValueError(f'Invalid speaker for [{role}]')
    provider = settings.get('provider', 'sarvam')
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
        settings['request'] = request
        identity = [provider, speaker, request, 'mp3_44100_128-to-pcm48k-v1']
        stamp = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:16]
        stem = 'eleven-' + role
    else:
        raise ValueError(f'Unknown provider for [{role}]')
    return dict(role=role, text=text, speaker=speaker, settings=settings,
                provider=provider, filename=f'{stem}-{index:02d}-{stamp}.wav')
