#!/usr/bin/env python3
"""Tjekker ugeudgaven mod de udgaver, den peger på. Brug: python3 .agent/weekly-check.py <ÅÅÅÅ-MM-DD (søndag)>
Exit 0 = OK, 1 = fejl. Kræver PyYAML."""
import datetime as dt
import glob
import re
import sys

import yaml

if len(sys.argv) != 2:
    sys.exit(__doc__)
sys.stdout.reconfigure(encoding='utf-8')
DAY = sys.argv[1]
FILES = {'en': f'_weekly/{DAY}.md', 'da': f'_weekly/da/{DAY}.md'}
ISSUES = {'en': '_posts', 'da': '_da'}
RELATIVE = {
    'en': r'\b(yesterday|today|tomorrow|this week|last week|next week|on (Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day)\b',
    'da': r'\b(i går|i dag|i morgen|i denne uge|i sidste uge|i næste uge|i (man|tirs|ons|tors|fre|lør|søn)dags)\b',
}
MONTHS = {
    'en': 'january february march april may june july august september october november december'.split(),
    'da': 'januar februar marts april maj juni juli august september oktober november december'.split(),
}
NUM = re.compile(r'\d[\d.,]*\d|\d')
errors = []


def err(lang, msg):
    errors.append(f'{lang}: {msg}')


def iso(v):
    return v.strftime('%Y-%m-%d') if hasattr(v, 'strftime') else str(v)[:10]


def story(lang, day, anchor):
    """Historiens rå tekst i udgaven (fra dens overskrift til den næste), eller None."""
    for f in glob.glob(f'{ISSUES[lang]}/{day}-*.md'):
        parts = re.split(r'^(?=###? )', open(f, encoding='utf-8').read(), flags=re.M)
        for p in parts:
            if p.startswith('### ') and f'{{#{anchor}}}' in p.split('\n', 1)[0]:
                return p
    return None


def check_when(lang, where, when, original):
    """Datoen skal stå i historien (eller være dagen efter en UTC-tid, omregnet til dansk) og ligge efter udsendelsen."""
    have = set(NUM.findall(original))
    names = MONTHS[lang]
    m = re.search(r'(\d{1,2})\.? (' + '|'.join(names) + r')\b', when, re.I)
    if not m:
        return err(lang, f'{where}: "{when}" har ingen dato som "18 January" / "18. januar"')
    day, month = int(m[1]), names.index(m[2].lower()) + 1
    sunday = dt.date.fromisoformat(DAY)
    try:
        date = dt.date(sunday.year, month, day)
        if date <= sunday:
            date = dt.date(sunday.year + 1, month, day)
    except ValueError:
        return err(lang, f'{where}: "{when}" er ikke en rigtig dato')
    if (date - sunday).days > 300:
        err(lang, f'{where}: "{when}" er ikke efter {DAY}')

    def stands(x):
        return re.search(rf'\b{x.day}\.? {names[x.month - 1]}\b', original, re.I)

    if not stands(date) and not ('UTC' in original and stands(date - dt.timedelta(1))):
        err(lang, f'{where}: datoen "{when}" står ikke i den oprindelige historie')
    for n in NUM.findall(when.replace(m[0], '')):
        if n not in have:
            err(lang, f'{where}: tallet {n} i "{when}" står ikke i den oprindelige historie')


def check_text(lang, where, text, original):
    if not text:
        return
    if re.search(RELATIVE[lang], text, re.I):
        err(lang, f'{where}: relativ tid i "{text}"')
    for s in re.split(r'(?<=[.!?])\s+', text):
        if len(s.split()) > 25:
            err(lang, f'{where}: sætning over 25 ord')
    have = set(NUM.findall(original or ''))
    for n in NUM.findall(text):
        if n not in have:
            err(lang, f'{where}: tallet {n} står ikke i den oprindelige historie')


shape = {}
for lang, path in FILES.items():
    try:
        raw = open(path, encoding='utf-8').read()
    except FileNotFoundError:
        err(lang, f'{path} mangler')
        continue
    if chr(0x2013) in raw or chr(0x2014) in raw:
        err(lang, 'em eller en dash')
    if re.search(r'^control:\s*pending', raw, re.M):
        err(lang, 'control: pending står der stadig')
    d = yaml.safe_load(raw.split('---')[1])
    start, end = iso(d['from']), iso(d['to'])
    sunday = dt.date.fromisoformat(DAY)
    if sunday.isoweekday() != 7 or end != str(sunday - dt.timedelta(1)) or start != str(sunday - dt.timedelta(7)):
        err(lang, f'perioden {start} til {end} er ikke de syv dage før søndag {DAY}')
    if iso(d['date']) != DAY:
        err(lang, f'date er {iso(d["date"])}, ikke {DAY}')
    seen = [f'{int(start[8:])} {int(end[8:])}']

    def look(where, ref):
        day = iso(ref.get('date', ''))
        if not start <= day <= end:
            err(lang, f'{where}: {day} ligger uden for ugen')
        src = story(lang, day, ref.get('anchor'))
        if src is None:
            err(lang, f'{where}: {day}#{ref.get("anchor")} findes ikke')
        seen.append(src or '')
        return src or ''

    stories = d.get('stories') or []
    if not 1 <= len(stories) <= 5:
        err(lang, f'{len(stories)} historier (1-5)')
    anthropic = 0
    for i, s in enumerate(stories, 1):
        w = f'historie {i}'
        src = look(w, s)
        if not s.get('status'):
            err(lang, f'{w}: status mangler')
        if bool(s.get('text')) == bool(s.get('days')):
            err(lang, f'{w}: skal have enten text eller days')
        days = s.get('days') or []
        if days and len({iso(x['date']) for x in days}) < 2:
            err(lang, f'{w}: days kræver mindst to forskellige dage')
        for x in days:
            check_text(lang, f'{w}, {iso(x["date"])}', x.get('text'), look(w, x))
        if s.get('only') and not any(s['only'] in u for u in re.findall(r'\]\((https?://[^)]+)\)', src)):
            err(lang, f'{w}: only "{s["only"]}" passer ikke på nogen kilde')
        for key in ('title', 'text'):
            check_text(lang, f'{w}, {key}', s.get(key), src)
        check_text(lang, f'{w}, status', re.sub(r'(as of|pr\.) \d+\.? \w+', '', s.get('status') or ''), src)
        head = s.get('title') or src.split('\n', 1)[0]
        anthropic += bool(re.search(r'Anthropic|Claude', head))
    if anthropic > 1:
        err(lang, f'{anthropic} historier om Anthropic/Claude (højst 1)')
    for key, limit in (('tools', 3), ('coming', 4), ('also', 5)):
        rows = d.get(key) or []
        if len(rows) > limit:
            err(lang, f'{key}: {len(rows)} (højst {limit})')
        for i, r in enumerate(rows, 1):
            w = f'{key} {i}'
            src = look(w, r)
            for field in ('name', 'text', 'title', 'note'):
                check_text(lang, f'{w}, {field}', r.get(field), src)
            if key == 'coming':
                check_when(lang, w, str(r.get('when') or ''), src)
    for key in ('title', 'summary'):
        if not d.get(key):
            err(lang, f'{key} mangler')
        check_text(lang, key, d.get(key), '\n'.join(seen))
    shape[lang] = [[(iso(x['date']), x['anchor'], len(x.get('days') or [])) for x in d.get(k) or []]
                   for k in ('stories', 'tools', 'coming', 'also')]

if len(shape) == 2 and shape['en'] != shape['da']:
    err('en/da', 'de to sprog har ikke samme historier i samme rækkefølge')
print('\n'.join(errors) if errors else 'OK')
sys.exit(bool(errors))
