"""The small corner tag on Instagram reels: "Din 12/100", the follower count, and the names of people who asked for it.

Names: Instagram gives no app the names of new followers. It does give the names of people who comment. So a person who
writes "NAAM" under a reel appears in the corner of one of the next reels, once. Nobody is shown who did not ask.
The stamped copy lives on the branch "stamped", which holds one file at a time. YouTube always gets the clean original.
If anything here fails, the original reel goes out. Settings: config.json, "stamp".
"""
import datetime as D, hashlib, json, os, re, subprocess as S, tempfile, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); REPO = 'sunil264000/archistudio-media'
PAPER, INK, HOT = (243, 236, 221, 238), (38, 48, 79, 255), (190, 118, 10, 255)
BAD = re.compile(r'sex|porn|xxx|fuck|chut|lund|randi|gand|bhos|madar|nude|escort|bet|casino|crypto|hack|loan', re.I)
key = lambda u: hashlib.sha256(('archi|' + u.lower()).encode()).hexdigest()[:16]  # the repo is public: no names are stored

def wants(text): return bool(re.search(r'(?<![a-z])(naam|नाम)(?![a-z])', text or '', re.I))
def names(call, me, c, done, now):
    """Up to c['names'] people who wrote NAAM under a recent reel and were not shown yet, the earliest first."""
    out = []
    for m in call('GET', 'me/media', fields='id,comments_count,timestamp', limit='15').get('data', []):
        if not m.get('comments_count'): continue
        for x in call('GET', m['id'] + '/comments', fields='username,text,timestamp', limit='50').get('data', []):
            u = x.get('username') or ''
            if wants(x.get('text')) and re.fullmatch(r'[A-Za-z0-9._]{2,30}', u) and not BAD.search(u) and u.lower() != me.lower(): out.append((x.get('timestamp', ''), u))
    seen, r = set(done), []
    for _, u in sorted(out):
        if key(u) not in seen: seen.add(key(u)); r.append(u)
    return r[:c.get('names', 4)]

def din(now, c):
    n = (now.date() - D.date.fromisoformat(c['day_one'])).days + 1
    return n if 1 <= n <= c.get('days', 100) else None
nice = lambda n: f'{n:,}'

def tag(path, parts, k=2):
    """One paper label. parts = [(text, 'ink' or 'hot')]"""
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(os.path.join(H, 'fonts', 'Inter.ttf'), 30 * k)
    try: f.set_variation_by_axes([14, 700] if len(f.get_variation_axes()) > 1 else [700])
    except Exception: pass
    w = [f.getlength(t) for t, _ in parts]; W, T = int(sum(w)) + 44 * k, 58 * k
    im = Image.new('RGBA', (W + 8 * k, T + 8 * k)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((3 * k, 4 * k, W + 3 * k, T + 4 * k), 15 * k, fill=(20, 22, 34, 90)); d.rounded_rectangle((0, 0, W, T), 15 * k, fill=PAPER)
    x = 22 * k
    for (t, c), n in zip(parts, w): d.text((x, T / 2), t, font=f, fill=HOT if c == 'hot' else INK, anchor='lm'); x += n
    im.resize((im.width // k, im.height // k), Image.LANCZOS).save(path)

def labels(day, followers, grown, who):
    first = [(f'Din {day}/100', 'ink')] if day else [('Archi Studio', 'ink')]
    if followers: first += [('  ·  ', 'hot'), (f'{nice(followers)} saathi', 'ink')] + ([(f'  +{nice(grown)}', 'hot')] if grown > 0 else [])
    return [first] + [[('Saath hain  ', 'ink'), ('@' + u, 'hot')] for u in who]

def draw(src, dst, labs, dur):
    """The labels follow each other in the top left corner, between second 1 and the last half second."""
    d = tempfile.mkdtemp(); a = 1.0; b = max(a + 2, dur - .6); n = len(labs); st = (b - a) / n; cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src]; g = []; last = '0:v'
    for i, l in enumerate(labs):
        p = os.path.join(d, f'{i}.png'); tag(p, l); cmd += ['-loop', '1', '-framerate', '30', '-t', f'{dur:.2f}', '-i', p]; s, e = a + i * st, a + (i + 1) * st
        g.append(f'[{i + 1}:v]format=rgba,fade=in:st={s:.2f}:d=0.25:alpha=1,fade=out:st={e - .25:.2f}:d=0.25:alpha=1[t{i}]'); g.append(f"[{last}][t{i}]overlay=48:150:enable='between(t,{s:.2f},{e:.2f})':eof_action=pass[v{i}]"); last = f'v{i}'
    S.run(cmd + ['-filter_complex', ';'.join(g), '-map', f'[{last}]', '-map', '0:a?', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'copy', dst], check=True, timeout=420)

def host(f, name):
    d = tempfile.mkdtemp(); g = lambda *a, **k: S.run(['git', '-C', d, *a], check=True, capture_output=True, text=True, **k); import shutil
    h = S.run(['git', 'config', '--get-regexp', r'^http\..*extraheader$'], cwd=H, capture_output=True, text=True).stdout.strip()
    g('init', '-q', '-b', 'stamped'); shutil.copy(f, os.path.join(d, name)); g('add', '.')
    g('-c', 'user.name=archistudio-autopost', '-c', 'user.email=actions@users.noreply.github.com', 'commit', '-qm', 'reel with its corner tag')
    if h: k, v = h.split(' ', 1); g('config', k, v)
    g('push', '-qf', f'https://github.com/{REPO}', 'stamped'); return f'https://raw.githubusercontent.com/{REPO}/stamped/{name}'

def make(x, call, me, cfg, load, save, now, dry=False):
    """(video url, function to call once the reel is really live)."""
    c = cfg.get('stamp') or {}; keep = (x['video'], lambda: None)
    if not c.get('on') or x.get('stamp') is False or now.date() < D.date.fromisoformat(c['day_one']) and not dry: return keep
    try:
        log = load('stamp.json', {'followers': {}, 'shown': []}); n = int(call('GET', 'me', fields='followers_count').get('followers_count') or 0); today = now.date().isoformat()
        before = [v for k, v in sorted(log['followers'].items()) if k < today]; grown = n - before[-1] if before else 0
        try: who = names(call, me, c, log['shown'], now)
        except Exception as e: print('Comments could not be read:', e); who = []
        labs = labels(din(now, c), n, grown, who); t = tempfile.mkdtemp(); src, dst = os.path.join(t, 'a.mp4'), os.path.join(t, 'b.mp4')
        with urllib.request.urlopen(x['video'], timeout=180) as r, open(src, 'wb') as f: f.write(r.read())
        dur = float(S.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True, check=True).stdout)
        draw(src, dst, labs, dur); url = host(dst, f"{x['id']}-{now:%m%d%H%M}.mp4"); print(f'Corner tag: day {din(now, c)}, {n} followers, {len(who)} names')
        def live():
            log['followers'].setdefault(today, n); log['shown'] += [key(u) for u in who]; save('stamp.json', log)
        return url, live
    except Exception as e: print(f'::warning::No corner tag this time ({type(e).__name__}: {str(e)[:200]}). The original goes out.'); return keep
