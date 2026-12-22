#!/usr/bin/env python3
"""Delingsbillede (og:image) til én udgave: 1200x630 PNG, under 1 MB.

Brug: python3 .agent/og-image.py _posts/<dato>-<slug>.md _da/<dato>-<slug>.md
Skriver assets/og/<dato>.png (engelsk) og assets/og/da/<dato>.png (dansk). _layouts/default.html
bruger billedet på udgavesiden, når filen findes; ellers assets/og.png.

Dato og læsetid øverst, tyk streg, overskriften stort og lead-historiens nøgletal (items, n: 1) med
forklaring på en linje nederst, hvis den har et. Samme udtryk som siden (DESIGN.md).
Al tekst kommer fra udgavens egen front matter; scriptet skriver aldrig noget nyt.
Kræver Pillow. Skrifterne ligger i .agent/fonts (OFL).
"""
import os
import re
import sys
from datetime import date

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG, INK, MIST = '#FFFFFF', '#14171A', '#51585F'
PAD = 80
LINE_Y = 140
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FONTS = os.path.join(ROOT, '.agent', 'fonts')
DAYS = {'en': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
        'da': ['Mandag', 'Tirsdag', 'Onsdag', 'Torsdag', 'Fredag', 'Lørdag', 'Søndag']}
MONTHS = {'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          'da': ['januar', 'februar', 'marts', 'april', 'maj', 'juni', 'juli', 'august', 'september', 'oktober', 'november', 'december']}


def grotesk(size, weight):
    f = ImageFont.truetype(os.path.join(FONTS, 'SchibstedGrotesk.ttf'), size)
    f.set_variation_by_axes([weight])
    return f


def yaml_str(front, key, text=None):
    """Værdien af key: "..." (YAML med dobbelte anførselstegn) i front eller i en items-linje."""
    m = re.search(r'(?:^|[\s{,])' + key + r':\s*"((?:[^"\\]|\\.)*)"', text if text is not None else front, re.M)
    return m.group(1).replace('\\"', '"').replace('\\\\', '\\') if m else ''


def read_issue(path):
    text = open(path, encoding='utf-8').read()
    front = re.match(r'---\n(.*?)\n---\n', text, re.S).group(1)
    lead = re.search(r'(?m)^\s*- \{\s*n:\s*1\s*,.*$', front)
    lead = lead.group(0) if lead else ''
    minutes = re.search(r'(?m)^minutes:\s*([\d.]+)', front)
    day = date.fromisoformat(re.search(r'(\d{4}-\d{2}-\d{2})', os.path.basename(path)).group(1))
    return {
        'title': yaml_str(front, 'title'),
        'number': yaml_str(front, 'number', lead),
        'label': yaml_str(front, 'number_label', lead),
        'minutes': minutes.group(1).rstrip('0').rstrip('.') if minutes and '.' in minutes.group(1) else (minutes.group(1) if minutes else ''),
        'day': day,
    }


def wrap(text, font, width):
    """Ombryder ved mellemrum. Et ord, der er bredere end width, giver None (skalér ned)."""
    lines, line = [], ''
    for word in text.split():
        trial = (line + ' ' + word).strip()
        if font.getlength(trial) <= width:
            line = trial
        elif not line or font.getlength(word) > width:
            return None
        else:
            lines.append(line)
            line = word
    lines.append(line)
    return lines


def fit(text, make_font, sizes, width, max_lines):
    """Største skriftstørrelse, hvor teksten kan stå på højst max_lines linjer uden at beskære ord."""
    for size in sizes:
        font = make_font(size)
        lines = wrap(text, font, width)
        if lines and len(lines) <= max_lines:
            return font, size, lines
    font = make_font(sizes[-1])
    return font, sizes[-1], wrap(text, font, width) or [text]


def render(issue, lang, out):
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((PAD, 104), '7am AI', font=grotesk(56, 800), fill=INK, anchor='ls')
    day, month = issue['day'].day, MONTHS[lang][issue['day'].month - 1]
    meta = DAYS[lang][issue['day'].weekday()] + (f' {day}. {month}' if lang == 'da' else f', {month} {day}')
    if issue['minutes']:
        meta += f', {issue["minutes"].replace(".", ",") if lang == "da" else issue["minutes"]} min'
    d.text((W - PAD, 104), meta, font=grotesk(30, 600), fill=MIST, anchor='rs')
    d.rectangle((PAD, LINE_Y, W - PAD, LINE_Y + 5), fill=INK)
    text_w = W - 2 * PAD

    bottom = H - 56
    fact = f'{issue["number"]}  {issue["label"]}'.strip() if issue['number'] else ''
    if fact:
        ff, fs, fl = fit(fact, lambda s: grotesk(s, 600), range(32, 23, -2), text_w, 2)
        y = bottom - len(fl) * int(fs * 1.3)
        d.line((PAD, y - 24, W - PAD, y - 24), fill='#D9DDE2', width=2)
        bottom = y - 24
        for line in fl:
            d.text((PAD, y), line, font=ff, fill=MIST, anchor='lt')
            y += int(fs * 1.3)

    top = LINE_Y + 44
    for ts in range(84, 39, -4):
        tf = grotesk(ts, 700)
        tl = wrap(issue['title'], tf, text_w)
        if tl and top + len(tl) * int(ts * 1.12) <= bottom - 20:
            break
    y = top
    for line in tl or [issue['title']]:
        d.text((PAD - 2, y), line, font=tf, fill=INK, anchor='lt')
        y += int(ts * 1.12)

    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    if size >= 1_000_000:
        sys.exit(f'{out}: {size} bytes, skal være under 1 MB')
    print(f'{out}: {size} bytes')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    for path in sys.argv[1:]:
        norm = path.replace('\\', '/')
        lang = 'da' if '/_da/' in '/' + norm else 'en'
        issue = read_issue(path)
        name = issue['day'].isoformat() + '.png'
        render(issue, lang, os.path.join(ROOT, 'assets', 'og', *(['da'] if lang == 'da' else []), name))
