#!/usr/bin/env python3
"""Læsbarhed og læsetid for 7am AI (STYLE.md). Ingen pakker.

Brug:
  python3 .agent/readability.py <filer>          tjek (exit 0 = OK, 1 = noget skal rettes)
  python3 .agent/readability.py --fix <filer>    skriv korrekte læsetider i filerne, og tjek

Filer: udgaver (_posts/, _da/) og biblioteksfiler (_explained/, _explained/da/).
Måler kun brødtekst (ikke front matter, meta-linjer, kildelinjer eller HTML).
Tjekker også mailens felter i `items:` (topic, why, grafik): hvert tal skal stå i historien,
og balancen: højst én hovedhistorie om Anthropic/Claude, og højst 2 Anthropic-leads i 7 udgaver.

Læsetid er et løfte til læseren, så den regnes forsigtigt: 200 ord pr. minut (lidt under
gennemsnittet for faglitteratur, fordi teksten har tal og fagudtryk, og mange læser på deres
andetsprog) og rundes altid OP. Kernen = alt før en evt. `***`; Explained tæller ikke med.
"""
import math
import re
import sys

WPM = 200
MAX_AVG = 16
MAX_SENTENCE = 25
MIN_CORE, MAX_CORE = 5, 7  # hele minutter, rundet op

SENTENCE_END = re.compile(r'(?<=[.!?])\s+(?=[A-ZÆØÅ0-9"“(\[])')
PASSIVE_EN = re.compile(r'\b(?:is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?\w+(?:ed|en)\b', re.I)
FRONT = re.compile(r'\A(---\n.*?\n---\n)', re.S)
TRACK_MIN = re.compile(r'(<span class="track">)([^<]*?min)(</span>)')


def split_front(text):
    m = FRONT.match(text)
    return (m.group(1), text[m.end():]) if m else ('', text)


def clean(block):
    """Returnerer (overskrifter, afsnit) som ren tekst."""
    headings, paragraphs = [], []
    for raw in re.split(r'\n\s*\n', block):
        lines = [l for l in raw.strip().splitlines()
                 if l.strip()
                 and not l.lstrip().startswith(('<p class="item-meta"', '<div class="number"', '{:'))
                 and not re.match(r'\s*(Source|Sources|Kilde|Kilder|Docs|Dokumentation):', l)]
        if not lines:
            continue
        chunk = ' '.join(lines)
        # Mærkater ("The short version", "Why it matters", "Try it:", "1 of 3") er ikke brødtekst.
        chunk = re.sub(r'<(span|b)\b[^>]*>.*?</\1>', ' ', chunk)
        chunk = re.sub(r'\{#[^}]*\}', '', chunk)
        chunk = re.sub(r'<[^>]+>', ' ', chunk)
        chunk = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', chunk)
        chunk = re.sub(r'[`*_>]', '', chunk).strip()
        chunk = re.sub(r'^-\s+', '', chunk)
        if not chunk:
            continue
        if raw.lstrip().startswith('#'):
            headings.append(chunk.lstrip('# ').strip())
        else:
            paragraphs.append(chunk)
    return headings, paragraphs


def words(s):
    return re.findall(r"[\wÆØÅæøå$€%][\w'’.,%$€-]*", s)


def count(block):
    h, p = clean(block)
    return sum(len(words(x)) for x in h + p)


def half_up(n_words):
    """Læsetid for én historie: rundet op til nærmeste halve minut, mindst ½."""
    return max(0.5, math.ceil(n_words / WPM * 2) / 2)


def label(m):
    whole, half = int(m), (m % 1) >= 0.5
    if whole == 0:
        return '½ min'
    return f'{whole}{"½" if half else ""} min'


def stories(core):
    """[(anker, tekst)] for hver ###-historie i kernen."""
    parts = re.split(r'(?m)^(?=###? )', core)
    out = []
    for part in parts:
        if not part.startswith('### '):
            continue
        a = re.search(r'\{#([^}]+)\}', part.splitlines()[0])
        out.append((a.group(1) if a else None, part))
    return out


ITEM_LINE = re.compile(r'(?m)^  - \{.*\}[ \t]*$')
NOT_FACTS = re.compile(r'\b(?:n|min|max)\s*:\s*[\d.]+|anchor:\s*"[^"]*"')
NUMBER = re.compile(r'\d+(?:[.,]\d+)*')
MAX_MAIL_WHY = 25


def topics():
    """Emnerne i mailen (ikonerne i assets/mail-icons), som de står i _data/i18n.yml."""
    import os
    i18n = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_data', 'i18n.yml')
    m = re.search(r'topics:\s*\{(.*?)\}', open(i18n, encoding='utf-8').read())
    return set(re.findall(r'(\w+):', m.group(1))) if m else set()


def check_mail(front, core):
    """Mailens felter i items: topic og why findes, og hvert tal i nøgletal, grafik (tiles, bars,
    steps), why og do står i historiens egen tekst. Grafik må aldrig vise et tal, læseren ikke
    kan finde i historien (STYLE.md "Mailen")."""
    problems = []
    texts = {}
    for anchor, part in stories(core):
        h, p = clean(part)
        texts[anchor] = ' '.join(h + p)
    known = topics()
    for line in ITEM_LINE.findall(front):
        a = re.search(r'anchor:\s*"([^"]+)"', line)
        if not a or a.group(1) not in texts:
            continue
        anchor, story = a.group(1), texts[a.group(1)]
        topic = re.search(r'\btopic:\s*"?(\w+)', line)
        if not topic:
            problems.append(f'#{anchor}: mangler topic (mailens ikon)')
        elif known and topic.group(1) not in known:
            problems.append(f'#{anchor}: ukendt topic "{topic.group(1)}" (brug et af: {", ".join(sorted(known))})')
        why = re.search(r'\bwhy:\s*"([^"]*)"', line)
        if not why:
            problems.append(f'#{anchor}: mangler why (mailens korte "Derfor")')
        elif len(words(why.group(1))) > MAX_MAIL_WHY:
            problems.append(f'#{anchor}: why har {len(words(why.group(1)))} ord (højst {MAX_MAIL_WHY})')
        for n in sorted(set(NUMBER.findall(NOT_FACTS.sub('', line)))):
            if not re.search(r'(?<![\d.,])' + re.escape(n) + r'(?!\d)', story):
                problems.append(f'#{anchor}: tallet {n} i items (nøgletal, grafik, why eller do) står ikke i historiens tekst')
    return problems


# Udgaven skrives af Claude, så Anthropic-historier er en interessekonflikt (INSTRUCTIONS U3).
ANTHROPIC = re.compile(r'\b(?:anthropic|claude|fable|mythos)s?\b|\b(?:opus|sonnet|haiku)\s+\d', re.I)
MAIN_HEADING = re.compile(r'(?m)^### \d+\.\s*(.*)$')
LEAD_WINDOW = 7       # udgaver, inkl. dagens
MAX_ANTHROPIC_LEADS = 2


def main_headings(text):
    return MAIN_HEADING.findall(split_front(text)[1].partition('\n***\n')[0])


MAX_QUICK_WORDS = 60
CATCH_LABEL = re.compile(r'(?m)^(?:The catch|Fangsten|Forbeholdet|Hagen):')
MAX_CAVEAT_STORIES = 2
CAVEAT_START = re.compile(r'(?:Men|Dog|Alligevel|Til gengæld|Der er (?:en hage|et forbehold)|'
                          r'But|However|Still|Yet|That said|There is a catch)\b')


def check_rhythm(front, core):
    """Rytme (STYLE.md "Rytme", Jesper 16/12): ikke alle hovedhistorier med samme vægt, Kort nyt er
    kort, og forbeholdet står i en sætning, ikke under en "Fangsten:"-label."""
    problems = []
    signal = {}
    main = []
    for line in ITEM_LINE.findall(front):
        a = re.search(r'anchor:\s*"([^"]+)"', line)
        s = re.search(r'signal:\s*(\w+)', line)
        if a and s:
            signal[a.group(1)] = s.group(1)
            if re.search(r'\bn:\s*\d', line):
                main.append(s.group(1))
    if len(main) >= 3 and len(set(main)) == 1:
        problems.append(f'alle {len(main)} hovedhistorier har signal "{main[0]}": giv dem forskellig vægt (STYLE.md "Rytme")')
    for anchor, part in stories(core):
        if signal.get(anchor) == 'quick':
            body = re.sub(r'(?s)<p class="short">.*?</p>', '', part.split('\n', 1)[1] if '\n' in part else '')
            n = count(body)
            if n > MAX_QUICK_WORDS:
                problems.append(f'#{anchor} er Kort nyt, men har {n} ord (højst {MAX_QUICK_WORDS}; forkort eller giv den signal worth)')
    if CATCH_LABEL.search(core):
        problems.append('"Fangsten:"/"The catch:" som label: skriv forbeholdet dér, hvor påstanden står (STYLE.md "Rytme")')
    but = [anchor for anchor, part in stories(core) if any(CAVEAT_START.match(p) for p in clean(part)[1])]
    if len(but) > MAX_CAVEAT_STORIES:
        problems.append(f'{len(but)} historier har et afsnit, der starter med forbeholdet ("Men ..."/"But ..."; højst {MAX_CAVEAT_STORIES}): {", ".join(f"#{a}" for a in but)}. '
                        'Byt ikke ordet ud, men flyt forbeholdet hen til påstanden (STYLE.md "Rytme")')
    return problems


def check_balance(path, core):
    """Højst én hovedhistorie om Anthropic/Claude pr. udgave, og Anthropic/Claude som lead
    højst 2 gange i 7 udgaver (de 6 forrige i samme mappe + dagens)."""
    import os
    problems = []
    heads = MAIN_HEADING.findall(core)
    # Emnet står forrest; "Kimi nearly matches Claude Opus" bruger kun Claude som målestok.
    about = [h for h in heads if ANTHROPIC.search(' '.join(h.split()[:3]))]
    if len(about) > 1:
        problems.append(f'{len(about)} hovedhistorier om Anthropic/Claude (højst 1; saml dem i én historie med dele): ' + ' | '.join(h[:50] for h in about))
    if not heads or not ANTHROPIC.search(heads[0]):
        return problems
    folder, name = os.path.split(os.path.abspath(path))
    day = name[:10]
    earlier = sorted(f for f in os.listdir(folder) if re.match(r'\d{4}-\d\d-\d\d-', f) and f[:10] < day)
    leads = 1
    for f in earlier[-(LEAD_WINDOW - 1):]:
        prev = main_headings(open(os.path.join(folder, f), encoding='utf-8').read())
        if prev and ANTHROPIC.search(prev[0]):
            leads += 1
    if leads > MAX_ANTHROPIC_LEADS:
        problems.append(f'lead om Anthropic/Claude {leads} gange i {LEAD_WINDOW} udgaver (højst {MAX_ANTHROPIC_LEADS}): flyt historien ned, og gør den stærkeste anden kandidat til lead')
    return problems


# Dansk genitiv: apostrof kun efter forkortelse, tal eller stort bogstav (EU's, Ai2's, OpenAI's),
# ellers bare s (Coheres, Hugging Faces, Claudes). Ord med punktum (llama.cpp's) er filnavne og ok;
# navne på 2 bogstaver (Go's) beholder apostroffen, fordi "Gos" læses forkert; "Let's" er et engelsk citat.
DA_GENITIVE = re.compile(r"(?<![\w.])(?!Let['’])([A-Za-zÆØÅæøå][\w-]{1,}[a-zæøå])['’]s\b")
EN_LABELS = re.compile(r'<span class="(?:track|signal[^"]*)">(General|Europe|Big deal|Worth knowing|Quick hit)</span>')


def check_danish(text):
    found = []
    plain = re.sub(r'https?://\S+', '', text)
    for word in sorted(set(m.group(1) for m in DA_GENITIVE.finditer(plain))):
        found.append(f'genitiv "{word}\'s": skriv "{word}s" (apostrof kun efter forkortelse, tal eller stort bogstav)')
    for label in sorted(set(EN_LABELS.findall(text))):
        found.append(f'engelsk label "{label}" på den danske side (se INSTRUCTIONS, labels på dansk)')
    return found


def analyse(path, fix):
    text = open(path, encoding='utf-8').read()
    norm = '/' + path.replace('\\', '/')
    danish = '/_da/' in norm or '_explained/da/' in norm
    explainer = '_explained/' in norm
    front, body = split_front(text)
    core, _, after = body.partition('\n***\n')

    problems, notes, fixes = [], [], []
    core_words = count(core)
    new_front, new_core = front, core

    if explainer:
        want = max(1, math.ceil(core_words / WPM))
        have = re.search(r'(?m)^minutes:\s*([\d.]+)', front)
        if not have or float(have.group(1)) != want:
            if fix:
                new_front = re.sub(r'(?m)^minutes:.*$', f'minutes: {want}', front) if have else front.replace('\n---\n', f'\nminutes: {want}\n---\n', 1)
                fixes.append(f'minutes -> {want}')
            else:
                problems.append(f'minutes i front matter skal være {want} (kør med --fix)')
    else:
        want = math.ceil(core_words / WPM)
        have = re.search(r'(?m)^minutes:\s*([\d.]+)', front)
        if not have or float(have.group(1)) != want:
            if fix:
                new_front = re.sub(r'(?m)^minutes:.*$', f'minutes: {want}', new_front)
                fixes.append(f'minutes -> {want}')
            else:
                problems.append(f'minutes i front matter skal være {want} (kør med --fix)')
        if not MIN_CORE <= want <= MAX_CORE:
            problems.append(f'kernens læsetid er {want} min (skal være {MIN_CORE}-{MAX_CORE}; {core_words} ord ved {WPM} ord/min)')
        for bad in re.findall(r'\{#([^a-z}][^}]*)\}', body):
            problems.append(f'anker "#{bad}" skal starte med et lille bogstav (kramdown springer det ellers over)')
        for anchor, part in stories(core):
            m = half_up(count(part))
            meta = TRACK_MIN.findall(part)
            shown = meta[-1][1] if meta else None
            item = re.search(r'(?m)^.*anchor:\s*"' + re.escape(anchor or '') + r'".*$', new_front) if anchor else None
            item_min = re.search(r'\bmin:\s*([\d.]+)', item.group(0)) if item else None
            ok_meta = shown == label(m)
            ok_item = item_min is not None and float(item_min.group(1)) == m
            if ok_meta and ok_item:
                continue
            if fix:
                if meta:
                    last = list(TRACK_MIN.finditer(part))[-1]
                    fixed = part[:last.start()] + last.group(1) + label(m) + last.group(3) + part[last.end():]
                    new_core = new_core.replace(part, fixed, 1)
                if item and item_min:
                    line = item.group(0)
                    new_front = new_front.replace(line, re.sub(r'\bmin:\s*[\d.]+', f'min: {m:g}', line), 1)
                fixes.append(f'#{anchor}: {label(m)}')
            else:
                problems.append(f'læsetid for #{anchor} skal være {label(m)} (står: {shown}, items: {item_min.group(1) if item_min else "mangler"}; kør med --fix)')

        problems += check_mail(new_front, new_core)
        problems += check_balance(path, new_core)
        problems += check_rhythm(new_front, new_core)

    if fix and fixes:
        rebuilt = new_front + new_core + (('\n***\n' + after) if after else '')
        open(path, 'w', encoding='utf-8', newline='\n').write(rebuilt)

    _, paras = clean(core + '\n\n' + after)
    sentences = [s for p in paras for s in SENTENCE_END.split(p) if words(s)]
    lengths = [len(words(s)) for s in sentences]
    avg = sum(lengths) / len(lengths) if lengths else 0
    if avg > MAX_AVG:
        problems.append(f'gennemsnitlig sætningslængde {avg:.1f} ord (højst {MAX_AVG})')
    for s in sentences:
        if len(words(s)) > MAX_SENTENCE:
            problems.append(f'sætning på {len(words(s))} ord (højst {MAX_SENTENCE}): "{s[:90]}..."')
    if '!' in ' '.join(paras):
        problems.append('udråbstegn i teksten')
    if danish:
        problems.extend(check_danish(text))
    like = r'Det er som\b(?! (?:regel|oftest))' if danish else r"It(?:'s| is) like\b"
    likes = len(re.findall(r'\b' + like, text))
    if likes > 0 and not explainer:
        problems.append(f'"{"Det er som" if danish else "It is like"}" står {likes} gange (ingen hverdagssammenligninger i historierne, STYLE.md "Rytme")')
    for p in paras:
        if len([s for s in SENTENCE_END.split(p) if words(s)]) > 3:
            notes.append(f'afsnit med mere end 3 sætninger: "{p[:70]}..."')
    passive = 0 if danish else sum(len(PASSIVE_EN.findall(p)) for p in paras)
    if passive > 3:
        notes.append(f'{passive} mulige passive konstruktioner (foretræk aktiv form)')

    print(f'== {path}')
    print(f'   {"tekst" if explainer else "kerne"}: {core_words} ord = {math.ceil(core_words / WPM)} min (ved {WPM} ord/min, rundet op)')
    print(f'   sætninger: {len(lengths)}, gennemsnit {avg:.1f} ord, længste {max(lengths) if lengths else 0} ord')
    for f in fixes:
        print(f'   skrevet: {f}')
    for n in notes:
        print(f'   bemærk: {n}')
    for p in problems:
        print(f'   RET: {p}')
    print('   OK' if not problems else f'   {len(problems)} ting skal rettes')
    return not problems


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    args = sys.argv[1:]
    fix = '--fix' in args
    files = [a for a in args if a != '--fix']
    if not files:
        print(__doc__)
        sys.exit(1)
    results = [analyse(p, fix) for p in files]
    sys.exit(0 if all(results) else 1)
