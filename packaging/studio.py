#!/usr/bin/env python3
"""The Nnethermind desk. No network unless --titles is given; never posts, uploads or spends.

  studio.py score [--titles]     knowledge/raw/*.json -> knowledge/scoreboard.json and SCOREBOARD.md
  studio.py check FILE.md ...    gate a swipe package: sources, quotes, banned words, [VERIFY], the ask
  studio.py brief                the morning brief: numbers, what is stuck, ONE next task

knowledge/raw/ holds three vidIQ answers saved as they came:
  uploads.json  vidiq_user_videos
  posts.json    vidiq_channel_analytics  dimensions=[video], filters='creatorContentType==posts'
  types.json    vidiq_channel_analytics  dimensions=[day, creatorContentType]
  pulled.txt    when they were pulled, like 2026-12-31T10:00:00+00:00
Swipe posts carry normal video IDs but are missing from uploads.json, so only posts.json tells them from Shorts.
"""
import csv, datetime as dt, json, re, statistics as st, sys, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES = ['idea', 'script', 'build', 'review', 'posted', 'dropped']
CUTS = [('20 s cut', 0, 22), ('30 to 40 s cut', 23, 45)]


def load(p):
    return json.loads(Path(p).read_text())


def rows(report):
    names = [c['name'] for c in report['columnHeaders']]
    return [dict(zip(names, r)) for r in report['rows']]


def seconds(d):
    m = re.fullmatch(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', d or '')
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0


def when(v):
    return dt.datetime.fromisoformat(v['publishedAt'].replace('Z', '+00:00'))


def summary(vs):
    n = [v['viewCount'] for v in vs]
    return {'count': len(n), 'median_views': st.median(n) if n else None, 'under_150': sum(x < 150 for x in n)}


def build_score(raw, titles, now):
    """Shorts younger than 36 hours are left out: they have not finished being shown."""
    types = {}
    for r in rows(raw['types']):
        t = types.setdefault(r['creatorContentType'], {'views': 0, 'subscribersGained': 0})
        for k in t:
            t[k] += r.get(k) or 0
    posts = sorted(rows(raw['posts']), key=lambda r: -r['views'])
    ups = [v for v in raw['uploads']['videos'] if v['privacyStatus'] == 'public']
    shorts = sorted((v for v in ups if v['videoType'] == 'short' and when(v) < now - dt.timedelta(hours=36)), key=when)
    band = lambda v: next((n for n, a, b in CUTS if a <= seconds(v['duration']) <= b), 'other')
    crowd = lambda v: sum(abs((when(w) - when(v)).total_seconds()) <= 2700 for w in ups)
    pairs, i = [], 0
    while i < len(shorts) - 1:
        a, b = shorts[i:i + 2]
        if (when(b) - when(a)).total_seconds() < 600 and {band(a), band(b)} == {c[0] for c in CUTS}:
            pairs.append(sorted((a, b), key=lambda v: seconds(v['duration']))); i += 1
        i += 1
    won = lambda ps: {'count': len(ps), 'long_cut_won': sum(l['viewCount'] > c['viewCount'] for c, l in ps)}
    return {
        'pulled': now.isoformat(timespec='minutes'), 'window': [raw['types']['startDate'], raw['types']['endDate']],
        'by_type': types,
        'top_swipes': [{'id': r['video'], 'title': titles.get(r['video'], ''), 'views': r['views'],
                        'engaged': r.get('engagedViews')} for r in posts[:15]],
        'cuts': {n: summary([v for v in shorts if band(v) == n]) for n, _, _ in CUTS},
        'pairs': {'normal days': won([p for p in pairs if crowd(p[0]) <= 4]), 'burst uploads': won([p for p in pairs if crowd(p[0]) > 4])},
        'uploads_close_together': {'up to 4 in 45 min': summary([v for v in shorts if crowd(v) <= 4]),
                                   '5 or more in 45 min': summary([v for v in shorts if crowd(v) >= 5])},
    }


def score_md(s):
    total = sum(t['views'] for t in s['by_type'].values()) or 1
    out = [f"# Scoreboard\n\nPulled {s['pulled']}. Window {s['window'][0]} to {s['window'][1]}. Made by `packaging/studio.py score`; do not edit by hand.",
           '\n## Views by type\n\n| Type | Views | Share | Subs gained |\n|---|---|---|---|']
    for k, t in sorted(s['by_type'].items(), key=lambda x: -x[1]['views']):
        out.append(f"| {k} | {t['views']:,} | {t['views'] / total:.0%} | {t['subscribersGained']} |")
    out.append('\n`posts` are the swipe posts. YouTube credits their subs to another row or none.')
    out.append('\n## Top swipes\n\n| Views | Title | ID |\n|---|---|---|')
    out += [f"| {r['views']:,} | {r['title'] or '(title not looked up)'} | {r['id']} |" for r in s['top_swipes']]
    out.append('\n## Shorts\n\n| Group | Count | Median views | Under 150 views |\n|---|---|---|---|')
    for k, g in {**s['cuts'], **s['uploads_close_together']}.items():
        out.append(f"| {k} | {g['count']} | {g['median_views']} | {g['under_150']} |")
    out.append('\n## A 20 s cut and a 30 to 40 s cut posted within 10 minutes\n')
    out += [f"- {k}: the longer cut won {p['long_cut_won']} of {p['count']}" for k, p in s['pairs'].items()]
    return '\n'.join(out) + '\n'


def lookup(vid):
    q = urllib.parse.quote(f'https://www.youtube.com/shorts/{vid}', safe='')
    with urllib.request.urlopen(f'https://www.youtube.com/oembed?url={q}&format=json', timeout=15) as r:
        return json.load(r)['title']


def cmd_score(root, args):
    k = root / 'knowledge'
    raw = {n: load(k / 'raw' / f'{n}.json') for n in ('uploads', 'posts', 'types')}
    tf = k / 'titles.json'
    titles = load(tf) if tf.exists() else {}
    if '--titles' in args:
        for r in sorted(rows(raw['posts']), key=lambda r: -r['views'])[:15]:
            if r['video'] not in titles:
                try:
                    titles[r['video']] = lookup(r['video'])
                except Exception as e:
                    print(f"title not found for {r['video']}: {e}")
        tf.write_text(json.dumps(titles, indent=1, ensure_ascii=False) + '\n')
    now = dt.datetime.fromisoformat((k / 'raw' / 'pulled.txt').read_text().strip())
    s = build_score(raw, titles, now)
    (k / 'scoreboard.json').write_text(json.dumps(s, indent=1, ensure_ascii=False) + '\n')
    (k / 'SCOREBOARD.md').write_text(score_md(s))
    print(score_md(s))
    return 0


def banned(text, phrases):
    return [p for p in phrases if re.search(rf"\b{re.escape(p)}\b", text.replace('’', "'"), re.I)]


def check_swipe(text, brand):
    """Problems in a swipe package. Slides are table rows: | n | words | source URL | quote |"""
    f, bad = brand['formats']['swipe'], []
    slides = [[c.strip() for c in l.strip().strip('|').split('|')] for l in text.splitlines() if re.match(r'\s*\|\s*\d+\s*\|', l)]
    if len(slides) != f['slides']:
        bad.append(f"{len(slides)} numbered slides, needs {f['slides']}")
    for s in slides:
        if len(s) != 4:
            bad.append(f'slide {s[0]}: needs number, words, source, quote'); continue
        n, words, src, quote = s
        if len(words.split()) > f['max_words_per_slide']:
            bad.append(f'slide {n}: {len(words.split())} words, most is {f["max_words_per_slide"]}')
        if not re.match(r'https?://\S+\.\S+', src):
            bad.append(f'slide {n}: no source link')
        if len(quote.split()) < 5:
            bad.append(f'slide {n}: no quote that proves it')
    field = lambda name: (re.search(rf'^{name}:[ \t]*(.+)$', text, re.M) or [None, ''])[1].strip()
    for name in ('Title', 'Cover', 'Caption', 'Pinned'):
        if not field(name):
            bad.append(f'no {name}: line')
    if f['ask'].lower() not in field('Caption').lower():
        bad.append(f'caption is missing the ask: "{f["ask"]}"')
    seen = '\n'.join([field(n) for n in ('Title', 'Cover', 'Caption', 'Pinned')] + [s[1] for s in slides if len(s) > 1])
    bad += [f'banned phrase: {p}' for p in banned(seen, brand['banned_phrases'])]
    if re.search('[—–]', seen):
        bad.append('long dash in words viewers see')
    if '[VERIFY]' in text:
        bad.append(f"{text.count('[VERIFY]')} [VERIFY] flag still open")
    return bad


def cmd_check(root, args):
    if not args:
        raise SystemExit(__doc__)
    worst = 0
    for a in args:
        bad = check_swipe(Path(a).read_text(), load(root / 'knowledge/brand.json'))
        print(('FAIL  ' if bad else 'PASS  ') + a)
        for b in bad:
            print('   ' + b)
        worst |= bool(bad)
    return worst


def board_problems(board):
    bad = []
    for r in board:
        if r['stage'] not in STAGES:
            bad.append(f"{r['id']}: unknown stage {r['stage']}"); continue
        if r['stage'] in ('script', 'build', 'review') and r['topic_ok'] != 'yes':
            bad.append(f"{r['id']}: in {r['stage']} without his yes on the topic")
        if r['stage'] in ('build', 'review') and r['script_ok'] != 'yes':
            bad.append(f"{r['id']}: in {r['stage']} without his yes on the script")
    return bad


def next_task(root, board, score_age, brand):
    """One task, highest first: broken gates, stale numbers, failing packages, his script yes, his topic yes, empty desk."""
    bad = board_problems(board)
    if bad:
        return 'Fix the board: ' + bad[0]
    if score_age is None or score_age > 3:
        return 'Refresh the numbers: they are ' + ('missing' if score_age is None else f'{score_age} days old')
    live = [r for r in board if r['stage'] not in ('posted', 'dropped')]
    for r in live:
        if r['package'] and r['format'] == 'swipe':
            p = root / r['package']
            bad = check_swipe(p.read_text(), brand) if p.exists() else ['file is missing']
            if bad:
                return f"Fix {r['subject']}: {bad[0]}"
    for stage, col, words in (('script', 'script_ok', 'script'), ('idea', 'topic_ok', 'topic')):
        for r in live:
            if r['stage'] == stage and r[col] != 'yes':
                return f"His yes on the {words}: {r['subject']}"
    for r in live:
        if r['stage'] in ('idea', 'script'):
            return f"Move on {r['subject']}: it has his yes and is waiting at {r['stage']}"
    if live:
        return f"Check the build: {live[0]['subject']}"
    return 'The desk is empty: find three topics with the outlier-scout skill'


def cmd_brief(root, args):
    with open(root / 'queue/board.csv', newline='') as fh:
        board = list(csv.DictReader(fh))
    f = root / 'knowledge/scoreboard.json'
    s = load(f) if f.exists() else None
    age = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(s['pulled'])).days if s else None
    brand = load(root / 'knowledge/brand.json')
    print('BRIEF')
    if s:
        print(f"Numbers: {s['window'][0]} to {s['window'][1]}, {age} days old")
        for k, t in sorted(s['by_type'].items(), key=lambda x: -x[1]['views']):
            print(f"  {k}: {t['views']:,} views")
        print('Top swipes: ' + '; '.join(f"{r['title'] or r['id']} ({r['views']:,})" for r in s['top_swipes'][:3]))
    print('On the desk: ' + (', '.join(f"{n} {k}" for k in STAGES[:4] if (n := sum(r['stage'] == k for r in board))) or 'nothing'))
    for b in board_problems(board):
        print('  PROBLEM ' + b)
    print('NEXT: ' + next_task(root, board, age, brand))
    return 0


if __name__ == '__main__':
    cmds = {'score': cmd_score, 'check': cmd_check, 'brief': cmd_brief}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        raise SystemExit(__doc__)
    sys.exit(cmds[sys.argv[1]](ROOT, sys.argv[2:]))
