"""ArchiStudio on YouTube: sends every reel that is live on Instagram to YouTube Shorts.

Way 1, free: YouTube's own API, with the repository secret YT_KEY (made by tools/yt_login.py on the owner's PC).
  Since 2 Nov 2026 Google no longer locks uploads from unverified projects as private. Limit: 100 uploads a day.
Way 2: Buffer, with the secret BUFFER_KEY, only when there is no YT_KEY (1 Short in 24 hours on its Free plan).
Settings in config.json, "youtube". Record: youtube.json. New reels go first, then the oldest.
A reel is written down before it is sent, so it never goes twice.
"""
import datetime as D, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
import post as P
KEY = os.environ.get('BUFFER_KEY', '').strip(); YT = os.environ.get('YT_KEY', '').strip()
OAUTH = os.environ.get('YT_OAUTH', 'https://oauth2.googleapis.com/token'); GAPI = os.environ.get('YT_API', 'https://www.googleapis.com'); API = os.environ.get('BUFFER_API', 'https://api.buffer.com'); Err = P.Err
def gql(q, v=None):
    r = urllib.request.Request(API, json.dumps({'query': q, 'variables': v or {}}).encode(), {'Authorization': f'Bearer {KEY}', 'Content-Type': 'application/json', 'User-Agent': 'archistudio-autopost'})
    try:
        with urllib.request.urlopen(r, timeout=90) as f: d = json.load(f)
    except urllib.error.HTTPError as e: raise Err(f'Buffer {e.code}: ' + e.read().decode('utf8', 'replace')[:300].replace(KEY, '***'))
    except urllib.error.URLError as e: raise Err(f'network: {e.reason}')
    if d.get('errors'): raise Err('Buffer: ' + '; '.join(str(e.get('message')) for e in d['errors'])[:300])
    return d['data']

def channel(c):
    orgs = gql('{ account { organizations { id } } }')['account']['organizations']; yt = []
    for o in orgs: yt += [x for x in gql('query($i: ChannelsInput!) { channels(input: $i) { id name service } }', {'i': {'organizationId': o['id']}})['channels'] if str(x['service']).lower() == 'youtube']
    print('YouTube channels in Buffer:', [x['name'] for x in yt] or 'none')
    m = [x for x in yt if x['id'] == c.get('channel_id')] or [x for x in yt if 'arch' in x['name'].lower()]
    if len(m) != 1: raise Err('the YouTube channel "The Arch Studio" is not connected in Buffer')
    return m[0]['id']

class Refused(Err): pass
def http(req, timeout=120):
    """(status, headers, body) of a request. Google's error text never contains our keys."""
    try:
        with urllib.request.urlopen(req, timeout=timeout) as f: return f.status, f.headers, f.read()
    except urllib.error.HTTPError as e: return e.code, e.headers, e.read()

def reason(b):
    try: e = json.loads(b); e = e.get('error', e); return (str(e['errors'][0].get('reason')) + ': ' + str(e.get('message')))[:300] if isinstance(e, dict) and e.get('errors') else str(e.get('message', e) if isinstance(e, dict) else e)[:300]
    except Exception: return b[:200].decode('utf8', 'replace')

def yt_token():
    try: k = json.loads(YT); f = {n: k[n] for n in ('client_id', 'client_secret', 'refresh_token')}
    except Exception: raise Err('YT_KEY is not complete: run tools/yt_login.py again and paste all of it')
    c, _, b = http(urllib.request.Request(OAUTH, urllib.parse.urlencode(dict(f, grant_type='refresh_token')).encode()))
    if c != 200: raise Err('YouTube login has ended (' + reason(b)[:80] + '). Run tools/yt_login.py again and replace YT_KEY')
    return json.loads(b)['access_token']

def yt_channel(tok, c):
    st, _, b = http(urllib.request.Request(GAPI + '/youtube/v3/channels?part=snippet&mine=true', headers={'Authorization': 'Bearer ' + tok}))
    if st != 200: raise Err('YouTube: ' + reason(b))
    n = [x['snippet']['title'] for x in json.loads(b).get('items', [])]; print('YouTube channel:', n or 'none')
    if n != [c.get('channel', 'The Arch Studio')]: raise Err(f'wrong YouTube channel {n}: log in again and choose "{c.get("channel", "The Arch Studio")}"')

def yt_upload(tok, video, title, text, tags):
    st, _, data = http(urllib.request.Request(video), 300)
    if st != 200 or len(data) < 10000: raise Refused(f'video file not found ({st})')
    meta = {'snippet': {'title': title, 'description': text, 'tags': tags, 'categoryId': '27', 'defaultLanguage': 'hi', 'defaultAudioLanguage': 'hi'},
            'status': {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False}}
    st, h, b = http(urllib.request.Request(GAPI + '/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', json.dumps(meta).encode(),
        {'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(len(data))}))
    if st != 200 or not h.get('Location'): raise Refused(reason(b))
    st, _, b = http(urllib.request.Request(h['Location'], data, {'Authorization': 'Bearer ' + tok, 'Content-Type': 'video/mp4'}, method='PUT'), 600)
    if st in (200, 201): v = json.loads(b); return v['id'], v.get('status', {}).get('privacyStatus')
    if 400 <= st < 500: raise Refused(reason(b))
    raise Err(f'YouTube answered {st} after the upload. Look in YouTube Studio before trying again.')

def texts(x):
    """Title and description for YouTube: the Instagram-only lines are replaced."""
    cap = x['caption']; lines = cap.split('\n'); head = next(l for l in lines if l.strip()).strip()
    t = (x.get('yt_title') or head).replace('<', '').replace('>', '').strip()
    if len(t) > 90: t = t[:90].rsplit(' ', 1)[0].rstrip(' ,.:') + '...'
    # The launch cuts already contain one editorial or client question.
    launch = bool(re.fullmatch(r'[abcd]\d{3}', x.get('id', ''))) or P.editorial_diary(x.get('id'), cap)
    strip_line = r'follow @' if launch else r'follow @|shuru"|naksha banwana hai'
    keep = [l for l in lines if not re.search(strip_line, l, re.I)]
    body = re.sub(r'\n{3,}', '\n\n', '\n'.join(keep)).strip(); tags = re.findall(r'#\w+', body); body = re.sub(r'\n*(#\w+\s*)+$', '', body).strip()
    if launch:
        d = body
        if '@the.arch_studio_' not in d: d += '\n\nInstagram · @the.arch_studio_'
        if x.get('ai'): d += '\n\n(AI-assisted production)'
    else:
        d = body + '\n\nNaksha ya 3D banwana hai? Instagram par DM karo: @the.arch_studio_\nRoz naya video, Subscribe karo.'
        if x.get('ai'): d += '\n\n(AI awaaz)'
    return t + ' #shorts', (d + '\n\n' + ' '.join(tags)).strip()[:4900]

def pick(items, posted, sent, now, c):
    # The studio calendar resets at midnight in India. Keep the spacing check across midnight.
    day = now.astimezone(P.IST).date()
    recent = [s for s in sent.values() if s.get('state') != 'refused' and D.datetime.fromisoformat(s['at']).astimezone(P.IST).date() == day]
    if len(recent) >= c['per_day']: return None
    ago = lambda t: (now - D.datetime.fromisoformat(t)).total_seconds()
    if any(ago(s['at']) < c.get('gap_minutes', 0) * 60 for s in sent.values()): return None  # also after a refusal: the limit is for the whole channel
    q = [x for x in items if x['id'] in posted and posted[x['id']].get('state') == 'posted' and x['id'] not in c.get('skip', []) and (x['id'] not in sent or (sent[x['id']]['state'] == 'refused' and sent[x['id']].get('tries', 1) < 4 and ago(sent[x['id']]['at']) > 3 * 3600))]
    return min(q, key=lambda x: (not x.get('first'), x['due'])) if q else None

def main(now=None, commit=lambda m: None, nap=time.sleep):
    now = now or D.datetime.now(P.IST); c = P.load('config.json')['youtube']; check = os.environ.get('MODE') in ('check', 'dry')
    if not YT and not KEY: print('YouTube: no YT_KEY secret yet. Nothing to do.'); return 0
    if check and YT: yt_channel(yt_token(), c); print('YouTube key works.'); return 0
    if check: print('Buffer key works, channel', channel(c)); return 0
    if not c['on']: print('YouTube is off in config.json.'); return 0
    sent = P.load('youtube.json', {}); x = pick(P.load('schedule.json'), P.load('posted.json', {}), sent, now, c)
    if not x: print('YouTube: nothing to send now.'); return 0
    if YT: tok = yt_token(); yt_channel(tok, c)
    else: ch = channel(c)
    title, text = texts(x); print('YouTube:', x['id'], '|', title); old = sent.get(x['id'], {})
    sent[x['id']] = dict(state='sending', at=now.isoformat(timespec='seconds'), title=title, tries=old.get('tries', 0) + 1); P.save('youtube.json', sent); commit(f"youtube: {x['id']} going out")
    if YT:
        try: v, seen = yt_upload(tok, x['video'], title, text, [t[1:] for t in re.findall(r'#\w+', text)][:10])
        except Refused as e: sent[x['id']].update(state='refused', why=str(e)); P.save('youtube.json', sent); commit(f"youtube: {x['id']} refused"); raise Err('YouTube refused it: ' + str(e))
        sent[x['id']].update(state='sent', post=v, link=f'https://www.youtube.com/shorts/{v}', privacy=seen); P.save('youtube.json', sent); commit(f"youtube: {x['id']} sent"); print('YouTube:', sent[x['id']]['link'], seen)
        if seen != 'public': print(f'::warning::YouTube made it {seen}, not public')
        return 0
    r = gql('mutation($i: CreatePostInput!) { createPost(input: $i) { __typename ... on PostActionSuccess { post { id status } } ... on MutationError { message } } }',
            {'i': dict(channelId=ch, text=text, schedulingType='automatic', mode='shareNow', needsApproval=False, assets=[{'video': {'url': x['video']}}],
                       metadata={'youtube': dict(title=title, categoryId='27', privacy='public', madeForKids=False)})})['createPost']
    if not r.get('post'):
        sent[x['id']].update(state='refused', why=r.get('message', r.get('__typename'))); P.save('youtube.json', sent); commit(f"youtube: {x['id']} refused"); raise Err('Buffer refused it: ' + str(sent[x['id']]['why']))
    i, st = r['post']['id'], r['post']['status']; sent[x['id']].update(post=i)
    for _ in range(20):
        if st in ('sent', 'error'): break
        nap(15)
        try: st = gql('query($i: PostInput!) { post(input: $i) { status } }', {'i': {'id': i}})['post']['status']
        except Err as e: print('Status not known:', e); st = 'accepted'; break
    sent[x['id']]['state'] = st; P.save('youtube.json', sent); commit(f"youtube: {x['id']} {st}"); print('YouTube:', x['id'], st)
    return 1 if st == 'error' else 0

def git_commit(msg):
    import subprocess
    subprocess.run(['git', 'add', 'youtube.json'], cwd=P.H, check=True); P.git_commit(msg)

if __name__ == '__main__':
    try: sys.exit(main(commit=git_commit))
    except Err as e: print('::error::' + str(e)); sys.exit(1)
