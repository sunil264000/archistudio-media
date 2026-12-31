"""ArchiStudio autopost: publishes the reels in schedule.json on Instagram through Meta's official API.

Runs on GitHub (.github/workflows/autopost.yml). Needs one repository secret, IG_TOKEN. Rules it keeps:
- nothing is posted while config.json says "on": false, or when there is no token
- only on the account named in config.json
- one reel a run, at least `gap_minutes` apart, so a late run never posts a burst
- a reel is written to posted.json as "publishing" before it goes out: after a crash it is never sent twice
"""
import datetime as D, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); IST = D.timezone(D.timedelta(hours=5, minutes=30))
API = os.environ.get('IG_API', 'https://graph.instagram.com/v27.0'); TOKEN = os.environ.get('IG_TOKEN', '').strip()
p = lambda n: os.path.join(H, n)
def load(n, d=None):
    if not os.path.exists(p(n)): return d
    with open(p(n), encoding='utf8') as f: return json.load(f)
def save(n, v):
    with open(p(n), 'w', encoding='utf8') as f: json.dump(v, f, ensure_ascii=False, indent=1); f.write('\n')
class Err(Exception): pass
def call(method, path, **a):
    data = urllib.parse.urlencode(a).encode() if method == 'POST' else None
    url = f'{API}/{path}' + ('?' + urllib.parse.urlencode(a) if a and method == 'GET' else '')
    r = urllib.request.Request(url, data=data, method=method, headers={'Authorization': f'Bearer {TOKEN}'})
    try:
        with urllib.request.urlopen(r, timeout=90) as f: return json.load(f)
    except urllib.error.HTTPError as e:
        try: m = json.load(e)['error']; m = f"{m.get('code')} {m.get('message')}"
        except Exception: m = f'HTTP {e.code}'
        raise Err(m.replace(TOKEN, '***') if TOKEN else m)
    except urllib.error.URLError as e: raise Err(f'network: {e.reason}')

def pick(items, posted, now, cfg):
    """The reel to post now, or None: new reels from the inbox first, then the oldest."""
    done = [x for x in posted.values() if x.get('at')]
    if done and (now - max(D.datetime.fromisoformat(x['at']) for x in done)).total_seconds() < cfg['gap_minutes'] * 60: return None
    # Keep room for each approved release. Library posts can fill free slots only.
    T = lambda x: D.datetime.fromisoformat(x['due']); top = lambda x: bool(x.get('first') or x.get('fixed')); day = now.astimezone(IST).date()
    sent = sum(D.datetime.fromisoformat(x['at']).astimezone(IST).date() == day for x in done)
    left = sum(top(x) and x['id'] not in posted and T(x).astimezone(IST).date() <= day for x in items)
    cap = cfg.get('per_day', 4)
    if day.isoformat() < cfg.get('launch_start', ''): cap = min(cap, 4)
    if day.isoformat() > cfg.get('launch_end', '9999'): cap = min(cap, 5)
    reserved = any(top(x) and x['id'] not in posted and now < T(x) < now + D.timedelta(minutes=cfg['gap_minutes']) for x in items)
    old_ok = sent + left < cap and not reserved
    due = [x for x in items if x['id'] not in posted and T(x) <= now and (top(x) or old_ok)]
    return min(due, key=lambda x: (not top(x), x['due'])) if due else None

def with_cta(caption, cta):
    """Adds the enquiry line before the 'Follow' line, unless the caption already asks for a comment or a DM."""
    low = caption.lower()
    if not cta or 'comment' in low or 'shuru"' in low: return caption
    i = caption.find('Follow @')
    out = caption[:i] + cta + '\n\n' + caption[i:] if i >= 0 else caption + '\n\n' + cta
    return out if len(out) <= 2200 else caption

def editorial_diary(xid, caption):
    """Day 4 onward keeps the single question the owner reviewed."""
    match = re.fullmatch(r'day([0-9]{3})', xid or '')
    return bool(match and 4 <= int(match[1]) <= 100 and re.search(r'\bcomment\b', caption, re.I))

def with_naam(caption, xid, st):
    """Challenge reels ask for the NAAM comment instead of the enquiry line (see stamp.py)."""
    if not st.get('on') or not re.match(st.get('ask_on', '$^'), xid) or re.search(r'\bnaam\b.{0,30}comment|comment.{0,30}\bnaam\b', caption, re.I): return caption, False
    if editorial_diary(xid, caption): return caption, False
    i = caption.find('Follow @'); j = re.search(r'\n+#', caption); i = i if i >= 0 else (j.start() if j else len(caption)); ask = st['ask']
    out = caption[:i].rstrip() + '\n\n' + ask + '\n\n' + caption[i:].lstrip()
    return (out.strip(), True) if len(out) <= 2200 else (caption, False)

def main(now=None, commit=lambda m: None, nap=time.sleep):
    now = now or D.datetime.now(IST); cfg = load('config.json'); posted = load('posted.json', {}); mode = os.environ.get('MODE'); check = mode == 'check'; dry = mode == 'dry'
    if not TOKEN: print('No IG_TOKEN secret yet. Nothing to do.'); return 1 if check else 0
    me = call('GET', 'me', fields='user_id,username'); print('Account:', me.get('username'))
    if me.get('username') != cfg['account']: print('Wrong account, stopping. Expected', cfg['account']); return 1
    if check:
        q = call('GET', f"{me['user_id']}/content_publishing_limit", fields='quota_usage'); print('Token works. Posts used in 24 h:', q); return 0
    if os.environ.get('EVENT') in ('schedule', 'workflow_run') and not 8 <= now.hour < 23: print('Night time, a late start posts nothing.'); return 0
    if not cfg['on'] and not dry: print('Autopost is off in config.json.'); return 0
    items = load('schedule.json')
    x = next((i for i in items if i['id'] not in posted), None) if dry else pick(items, posted, now, cfg)
    if not x: print('Nothing due.'); return 0
    print('Test upload, will NOT be published:' if dry else 'Posting', x['id'], 'due', x['due'])
    st = cfg.get('stamp') or {}; cap, asked = with_naam(x['caption'], x['id'], st if now.date().isoformat() >= st.get('ask_from', '9999') or dry else {})
    import stamp; url, live = stamp.make(x, call, me['username'], cfg, load, save, now, dry)
    a = dict(media_type='REELS', video_url=url, caption=cap if asked else with_cta(cap, cfg.get('cta')), share_to_feed='true', thumb_offset=x.get('thumb_ms', 700))
    if x.get('ai'): a['is_ai_generated'] = 'true'
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'covers', x['id'] + '.jpg')): a['cover_url'] = f"https://raw.githubusercontent.com/sunil264000/archistudio-media/main/autopost/covers/{x['id']}.jpg"
    c = call('POST', f"{me['user_id']}/media", **a)['id']
    for _ in range(40):
        s = call('GET', c, fields='status_code,status')
        if s['status_code'] == 'FINISHED': break
        if s['status_code'] in ('ERROR', 'EXPIRED'): raise Err(f"Instagram could not read the video: {s.get('status')}")
        nap(10)
    else: raise Err('the video was not ready after 7 minutes')
    if dry: print('Instagram accepted the video. Not published.'); return 0
    posted[x['id']] = dict(state='publishing', at=now.isoformat(timespec='seconds')); save('posted.json', posted); commit(f"autopost: {x['id']} going out")
    m = call('POST', f"{me['user_id']}/media_publish", creation_id=c)['id']
    posted[x['id']].update(state='posted', media=m)
    try: posted[x['id']]['link'] = call('GET', m, fields='permalink')['permalink']
    except Err: pass
    live(); save('posted.json', posted); commit(f"autopost: {x['id']} posted"); print('Posted', x['id'], posted[x['id']].get('link', '')); return 0

def git_commit(msg):
    import subprocess as s
    g = lambda *a: s.run(['git', *a], cwd=H, check=True)
    g('add', 'posted.json', *[f for f in ['stamp.json'] if os.path.exists(p(f))]); g('-c', 'user.name=archistudio-autopost', '-c', 'user.email=actions@users.noreply.github.com', 'commit', '-m', msg)
    for i in range(4):
        if s.run(['git', 'push'], cwd=H).returncode == 0: return
        g('pull', '--rebase'); time.sleep(3)
    raise Err('could not save the record, so nothing more is done')

if __name__ == '__main__':
    try: sys.exit(main(commit=git_commit))
    except Err as e: print('::error::' + str(e)); sys.exit(1)
