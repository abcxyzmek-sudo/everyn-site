#!/usr/bin/env python3
"""Regenerates the <main> of changelog.html from news.json (the same file the in-game /news screen reads).
Run:  python build-news.py        Entries with "live": false are skipped (not shipped yet)."""
import json, re, html, pathlib
here = pathlib.Path(__file__).parent
data = json.loads((here / 'news.json').read_text(encoding='utf-8'))
MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
def md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return re.sub(r'`(.+?)`', r'<code>\1</code>', s)
def date(iso):
    y, m, d = iso.split('-'); return f'{MON[int(m)-1]} {int(d)}, {y}'
posts = []
for e in sorted([x for x in data['entries'] if x.get('live', True)], key=lambda x: (x['date'], x['id']), reverse=True):
    h = f'<article class="post"><div class="pt">{md(e["pt"])}</div><div class="meta"><b>{e["kind"]}</b>{date(e["date"])}</div><h1>{md(e["h1"])}</h1>'
    for s in e['sections']:
        h += f'<h2><span>{s["icon"]}</span>{md(s["heading"])}</h2>'
        if s.get('p'): h += f'<p>{md(s["p"])}</p>'
        if s.get('bullets'): h += '<ul>' + ''.join(f'<li>{md(b)}</li>' for b in s['bullets']) + '</ul>'
    posts.append(h + '<hr></article>')
p = here / 'changelog.html'
t = p.read_text(encoding='utf-8')
t = re.sub(r'(<main style="padding-top:40px">).*?(</main>)', lambda m: m.group(1) + ''.join(posts) + m.group(2), t, flags=re.S)
p.write_text(t, encoding='utf-8')
print(f'changelog.html: {len(posts)} posts')
