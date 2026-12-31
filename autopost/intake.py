"""ArchiStudio intake: takes finished reels from inbox/, checks them and puts them in the posting schedule.

A reel is two files with the same name: inbox/<id>.mp4 and inbox/<id>.json (format: inbox/README.md).
It is scheduled only when "approved" is true: the owner has watched the finished video and said yes.
`python3 intake.py check <file.json>` only checks. Without arguments it processes the whole inbox.
"""
import datetime as D, json, os, re, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); IN = os.path.join(R, 'inbox')
IST = D.timezone(D.timedelta(hours=5, minutes=30)); RAW = 'https://raw.githubusercontent.com/sunil264000/archistudio-media/main/v/'
BANNED = [(r'licen[sc]ed engineer|registered architect', 'claims a licensed engineer or registered architect'), (r'NBC\s*2016', 'cites NBC 2016, which was withdrawn'),
          (r'sunil\s*kumar', 'has the owner\'s name'), (r'strugglingarchi', 'has the old handle'), (r'(?<!\d)[6-9]\d{4}[\s-]?\d{5}(?!\d)', 'has a phone number'),
          (r'guarantee|100% safe', 'makes a guarantee')]
def load(p, d):
    if not os.path.exists(p): return d
    with open(p, encoding='utf8') as f: return json.load(f)
def probe(p):
    o = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True)
    if o.returncode: raise ValueError('ffprobe cannot read it')
    return json.loads(o.stdout)
def loud(p):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    i = re.findall(r'I:\s+(-?[\d.]+) LUFS', o); k = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)
    return (float(i[-1]) if i else None), (float(k[-1]) if k else None)

def check(j, mp4, known, taken, now):
    """Returns (problems that stop the reel, notes)."""
    bad, note = [], []; i = str(j.get('id', ''))
    if not re.fullmatch(r'[a-z0-9]{3,20}', i): bad.append('id: 3 to 20 small letters and numbers, e.g. day004')
    if i in known: bad.append(f'id {i} is already used')
    cap = j.get('caption') or ''
    if not cap.strip(): bad.append('caption is empty')
    if len(j.get('yt_title') or '') > 90: bad.append('"yt_title" is over 90 characters')
    if len(cap) > 2150: bad.append(f'caption is {len(cap)} characters, limit 2150')
    if len(re.findall(r'#\w+', cap)) > 8: bad.append('more than 8 hashtags')
    text = cap + '\n' + str(j.get('yt_title', '')) + '\n' + str(j.get('transcript', '')) + '\n' + str(j.get('screen_text', ''))
    bad += ['text ' + m for r, m in BANNED if re.search(r, text, re.I)]
    if not j.get('transcript') and not j.get('screen_text'): bad.append('give "transcript" (voice) or "screen_text" (words on screen)')
    if not isinstance(j.get('ai'), bool): bad.append('"ai" must be true or false (true for an AI voice or AI pictures)')
    if j.get('has_facts', True) and not j.get('sources'): bad.append('no sources: list the links, or set "has_facts": false')
    if j.get('approved') is not True: bad.append('not approved yet: the owner has to watch it, then set "approved": true')
    if not isinstance(j.get('cover_ms', 700), int): bad.append('"cover_ms" must be a whole number')
    due = None
    try:
        due = D.datetime.fromisoformat(str(j['due'])).replace(tzinfo=IST)
        if due < now - D.timedelta(hours=3): bad.append(f'due {j["due"]} is in the past')
        if any(abs((due - t).total_seconds()) < 55 * 60 for t in taken): bad.append(f'another new reel is within 55 minutes of {j["due"]}')
    except (KeyError, ValueError): bad.append('"due" must look like 2027-01-04T20:00 (India time)')
    if not os.path.exists(mp4): return bad + [f'{os.path.basename(mp4)} is missing'], note, due
    size = os.path.getsize(mp4) / 1e6
    if size > 95: bad.append(f'{size:.0f} MB, limit 95')
    try: p = probe(mp4)
    except ValueError as e: return bad + [str(e)], note, due
    v = next((s for s in p['streams'] if s['codec_type'] == 'video'), None); a = next((s for s in p['streams'] if s['codec_type'] == 'audio'), None); d = float(p['format']['duration'])
    if not v: return bad + ['no video in the file'], note, due
    n, m = map(int, v['r_frame_rate'].split('/')); fps = n / (m or 1)
    if (v['width'], v['height']) != (1080, 1920): bad.append(f"size {v['width']}x{v['height']}, needs 1080x1920")
    if v['codec_name'] != 'h264' or v.get('pix_fmt') not in ('yuv420p', 'yuvj420p'): bad.append(f"needs H.264 yuv420p, has {v['codec_name']} {v.get('pix_fmt')}")
    if not 23 <= fps <= 60: bad.append(f'{fps:.1f} frames a second, needs 23 to 60')
    if not 5 <= d <= 90: bad.append(f'{d:.0f} seconds long, needs 5 to 90')
    if not a or a['codec_name'] != 'aac': bad.append('needs AAC sound')
    else:
        l, k = loud(mp4)
        if l is None or l < -40: bad.append('the sound is silent')
        elif not -18 <= l <= -11: note.append(f'loudness {l:.1f} LUFS, aim for -14')
        if k is not None and k > 0: note.append(f'sound peak {k:.1f} dB, keep under -1')
    note.append(f'{d:.1f} s, {size:.1f} MB, {fps:.0f} fps')
    return bad, note, due

def main(now=None):
    now = now or D.datetime.now(IST); sp = os.path.join(H, 'schedule.json'); sch = load(sp, []); posted = load(os.path.join(H, 'posted.json'), {})
    known = {x['id'] for x in sch} | set(posted); v = os.path.join(R, 'v'); out, fail = [], 0
    names = sorted(f for f in os.listdir(IN) if f.endswith('.json'))
    for f in names:
        jp = os.path.join(IN, f)
        try: j = load(jp, {})
        except ValueError as e: out.append(f'- **{f}: NOT scheduled.** The file is not valid JSON ({e})'); fail += 1; continue
        stem = f[:-5]; mp4 = os.path.join(IN, stem + '.mp4')
        taken = [D.datetime.fromisoformat(x['due']) for x in sch if x['id'] not in posted and x.get('first')]
        bad, note, due = check(j, mp4, known, taken, now)
        if j.get('id') != stem: bad.append('the file name and the id must be the same')
        if stem not in known and subprocess.run(['git', 'ls-files', f'v/{stem}.mp4'], cwd=R, capture_output=True, text=True).stdout.strip(): bad.append(f'v/{stem}.mp4 exists, choose another id')
        if bad: fail += 1; out.append(f'- **{stem}: NOT scheduled.** ' + '; '.join(bad)); continue
        os.makedirs(v, exist_ok=True); shutil.move(mp4, os.path.join(v, stem + '.mp4')); os.remove(jp)
        sch.append(dict(id=stem, due=due.isoformat(), video=RAW + stem + '.mp4', caption=j['caption'], ai=j['ai'], thumb_ms=j.get('cover_ms', 700), first=True, yt_title=j.get('yt_title', ''), series=j.get('series', ''), sources=j.get('sources', [])))
        known.add(stem); out.append(f'- {stem}: scheduled for {due:%d %b %Y, %H:%M}. ' + '; '.join(note))
    if out:
        sch.sort(key=lambda x: x['due'])
        with open(sp, 'w', encoding='utf8') as fh: json.dump(sch, fh, ensure_ascii=False, indent=1); fh.write('\n')
        with open(os.path.join(IN, 'REPORT.md'), 'w', encoding='utf8') as fh: fh.write(f'# Last intake, {now:%d %b %Y %H:%M} IST\n\n' + '\n'.join(out) + '\n')
    print('\n'.join(out) or 'Inbox is empty.'); return 1 if fail else 0

if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'check':
        p = sys.argv[2]; j = load(p, {}); sch = load(os.path.join(H, 'schedule.json'), []); posted = load(os.path.join(H, 'posted.json'), {})
        b, n, _ = check(j, p[:-5] + '.mp4', {x['id'] for x in sch} | set(posted), [D.datetime.fromisoformat(x['due']) for x in sch if x['id'] not in posted and x.get('first')], D.datetime.now(IST))
        print('OK' if not b else 'FIX:\n- ' + '\n- '.join(b)); print('\n'.join(n)); sys.exit(1 if b else 0)
    sys.exit(main())
