"""ArchiStudio on YouTube: sends every reel that is live on Instagram to YouTube Shorts, through Buffer.

Why Buffer: YouTube locks videos as private when an API project that Google has not audited uploads them. Buffer is audited.
Needs the repository secret BUFFER_KEY. Settings in config.json, "youtube". Record: youtube.json.
Buffer sends 1 Short in 24 hours on the Free plan and 15 on a paid plan with a verified e-mail: "per_day" must match the plan.
New reels from the inbox go first, then the oldest. A reel is written down before it is sent, so it never goes twice.
"""
import datetime as D, json, os, re, sys, time, urllib.error, urllib.request
import post as P
KEY = os.environ.get('BUFFER_KEY', '').strip(); API = os.environ.get('BUFFER_API', 'https://api.buffer.com'); Err = P.Err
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

def texts(x):
    """Title and description for YouTube: the Instagram-only lines are replaced."""
    cap = x['caption']; lines = cap.split('\n'); head = next(l for l in lines if l.strip()).strip()
    t = (x.get('yt_title') or head).replace('<', '').replace('>', '').strip()
    if len(t) > 90: t = t[:90].rsplit(' ', 1)[0].rstrip(' ,.:') + '...'
    keep = [l for l in lines if not re.search(r'follow @|shuru"|naksha banwana hai', l, re.I)]
    body = re.sub(r'\n{3,}', '\n\n', '\n'.join(keep)).strip(); tags = re.findall(r'#\w+', body); body = re.sub(r'\n*(#\w+\s*)+$', '', body).strip()
    d = body + '\n\nNaksha ya 3D banwana hai? Instagram par DM karo: @the.arch_studio_\nRoz naya video, Subscribe karo.'
    if x.get('ai'): d += '\n\n(AI awaaz)'
    return t + ' #shorts', (d + '\n\n' + ' '.join(tags)).strip()[:4900]

def pick(items, posted, sent, now, c):
    recent = [s for s in sent.values() if s.get('state') != 'refused' and (now - D.datetime.fromisoformat(s['at'])).total_seconds() < 86460]
    if len(recent) >= c['per_day']: return None
    q = [x for x in items if x['id'] in posted and posted[x['id']].get('state') == 'posted' and x['id'] not in c.get('skip', []) and (x['id'] not in sent or (sent[x['id']]['state'] == 'refused' and sent[x['id']].get('tries', 1) < 4))]
    return min(q, key=lambda x: (not x.get('first'), x['due'])) if q else None

def main(now=None, commit=lambda m: None, nap=time.sleep):
    now = now or D.datetime.now(P.IST); c = P.load('config.json')['youtube']; check = os.environ.get('MODE') in ('check', 'dry')
    if not KEY: print('YouTube: no BUFFER_KEY secret yet. Nothing to do.'); return 0
    if check: print('Buffer key works, channel', channel(c)); return 0
    if not c['on']: print('YouTube is off in config.json.'); return 0
    sent = P.load('youtube.json', {}); x = pick(P.load('schedule.json'), P.load('posted.json', {}), sent, now, c)
    if not x: print('YouTube: nothing to send now.'); return 0
    ch = channel(c); title, text = texts(x); print('YouTube:', x['id'], '|', title); old = sent.get(x['id'], {})
    sent[x['id']] = dict(state='sending', at=now.isoformat(timespec='seconds'), title=title, tries=old.get('tries', 0) + 1); P.save('youtube.json', sent); commit(f"youtube: {x['id']} going out")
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
