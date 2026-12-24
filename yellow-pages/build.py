#!/usr/bin/env python3
"""Builds listings.json for the yellow pages from the registry.

Run from anywhere: python3 yellow-pages/build.py
Reads registry/communities/*.md and registry/candidates.md, then applies
curation.json (heading, cost, one-line description and exclusions, keyed by the
community's name). A new row works without a curation entry: it gets a
description from the first quote in its notes and lands in Business networks,
and this script lists it so someone can file it properly.
Needs PyYAML.
"""
import glob, json, re, sys
from datetime import date
from pathlib import Path
import yaml

HERE = Path(__file__).parent
ROOT = HERE.parent
CUR = json.loads((HERE / 'curation.json').read_text())
SECTIONS = {'Alberta (CA-AB)': 'ab', 'Ontario (CA-ON)': 'on', 'British Columbia (CA-BC)': 'bc',
            'United States (US)': 'us', 'National and multi-province': 'ca', 'Campus (tertiary)': ''}
AREAS = [
    ('dc', r'Washington,? DC|DMV|Virginia|Maryland|\bDC\b'),
    ('ny', r'New York|Brooklyn|Bronx|Queens|Long Island|Westchester|Manhattan|Staten|, NY'),
    ('sf', r'San Francisco|Bay Area|Oakland|San Jose|Silicon Valley|Alameda|Campbell|Marin|San Mateo|Berkeley|East Bay|Santa Clara|Sonoma|Palo Alto|Northern California|Walnut Creek|Los Altos'),
    ('ut', r'Utah|Salt Lake|Lehi|Provo'),
    ('wa', r'Seattle|Washington(?!,? DC)|Bellevue|Redmond|Tacoma|Puget|Olympia|Pacific Northwest|, WA'),
    ('ma', r'Boston|Massachusetts|New England|Rhode Island'),
    ('tx', r'Austin|Texas'),
    ('co', r'Denver|Boulder|Colorado|, CO\b'),
    ('nc', r'Raleigh|Durham|North Carolina|Triangle|, NC'),
    ('la', r'Los Angeles|Pasadena|Long Beach|Southern California|Calabasas|Culver City|Burbank|San Fernando|\bLA\b'),
    ('il', r'Chicago|Illinois'),
    ('ga', r'Atlanta|Georgia\b|Gwinnett'),
]
NAMES = {'ab': 'Alberta', 'on': 'Ontario', 'bc': 'British Columbia', 'ca': 'Canada', 'us': 'United States'}


def areas(region, sec):
    base = SECTIONS[sec]
    got = [a for a, code in (('ab', 'CA-AB'), ('on', 'CA-ON'), ('bc', 'CA-BC')) if code in region]
    if got or base in ('ab', 'on', 'bc'):
        return list(dict.fromkeys(([base] if base and base != 'us' else []) + got))
    if base == 'ca' or region.strip() == 'CA':
        return ['ca']
    hits = sorted((m.start(), k) for k, p in AREAS if (m := re.search(p, region)))
    out = [k for _, k in hits]
    if 'Georgetown' in region and 'ga' in out: out.remove('ga')
    if not out or re.search(r'national|online\b.*global', region): out.append('us')
    return out


def place(region, area, name):
    m = re.search(r'\((.*)\)', region)
    t = m.group(1) if m else ''
    t = re.split(r';| per | \(|: |, outside|\bdirectory lists ', t)[0].strip()
    if not t or t.startswith('directory') or re.match(r'(says|provincial|province-wide|nationwide)', t):
        city = re.search(r'\b(Toronto|Ottawa|Vancouver|Calgary|Edmonton)\b', name)
        return city[1] if city else NAMES.get(area[0], '') if area else ''
    return t[0].upper() + t[1:]


def quote(note):
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', note).replace('**', '')
    for q in re.findall(r'["“]([^"“”]{25,600})["”]', t):
        if len(q.split()) < 7 or not re.match(r'[A-Za-z#]', q): continue
        q = q.strip().rstrip(',;')
        if len(q) > 190:
            ends = [m.end() for m in re.finditer(r'[.!?](?= )', q[:190])]
            q = q[:ends[-1]] if ends and ends[-1] > 60 else q[:180].rsplit(' ', 1)[0].rstrip(',;:—–- ') + '…'
        return '“' + q[0].upper() + q[1:] + '”'
    return ''


def candidates():
    sec, rows = None, []
    for l in (ROOT / 'registry/candidates.md').read_text().splitlines():
        if l.startswith('#'): sec = l.strip('# ')
        elif sec in SECTIONS and l.startswith('| ') and not l.startswith('| Name'):
            p = [x.strip().replace('\\|', '|') for x in re.split(r'(?<!\\)\|', l.strip().strip('|'))]
            rows.append((sec, p))
    out, skipped, uncurated = [], [], []
    for sec, p in rows:
        name, url, region, _, on = p[:5]
        note = ' | '.join(p[5:])
        c = CUR.get(name, {})
        if c.get('skip'):
            skipped.append((name, c['skip'])); continue
        if name not in CUR: uncurated.append(name)
        url = url.split(' ')[0] if url.startswith('http') else ''
        lead = bool(re.match(r'\W*lead\b', note, re.I) or re.search(r'\blead only\b', note[:200], re.I)
                    or not url or c.get('unchecked'))
        a = c.get('area') or areas(region, sec)
        e = {'n': name, 'h': 'cam' if sec.startswith('Campus') else c.get('heading', 'biz'),
             'a': a, 'p': c.get('place') or place(region, a, name), 'd': on}
        if url and not c.get('nolink'): e['u'] = url
        if lead:
            e['l'] = 0
        else:
            e['l'] = 1; e['t'] = c.get('line') or quote(note)
            if c.get('cost'): e['c'], e['ct'] = c['cost']
        if re.search(r'Tertiary: volunteer-run|run entirely by volunteers', note): e['v'] = 1
        out.append(e)
    return out, skipped, uncurated


# Records filed in full: heading, short line, cost label
FULL = {
    'com-0001': ('tec', 'A Calgary nonprofit for mid-career women in tech. It has closed.'),
    'com-0002': ('tec', 'A global community for women technologists, dissolved in April 2024.'),
    'com-0003': ('led', 'A private members club for professional women, with meetups in flagship cities. Membership is by application.'),
    'com-0004': ('tec', 'Brunches, walks, workshops and meetups for women in tech around Vancouver.'),
    'com-0005': ('fnd', 'Founder meetups and sessions centring women of colour, with a yearly gathering during Web Summit Vancouver.'),
    'com-0006': ('tec', 'Women in software and computing in Toronto and Vancouver, carrying on from the Women Who Code chapters.'),
    'com-0007': ('fnd', 'Members pool funds for zero-interest loans to ventures led by women and non-binary people.'),
    'com-0008': ('led', 'Small peer circles, speaker events and a free network for women in Toronto.'),
    'com-0009': ('sci', 'Leadership programs for women in science, engineering, trades and technology across Canada.'),
    'com-0010': ('tec', 'Women in tech meetups in cities across Canada and the US, with a free talent pool and a paid membership.'),
}
COST = {'com-0003': ('p', 'US$21/month, billed yearly, + US$50 to start'), 'com-0007': ('p', 'CAD $92/month'),
        'com-0008': ('f', 'Free to join'), 'com-0009': ('p', 'Pay per program'), 'com-0010': ('m', 'Free, or CAD $29/month')}


def records():
    out = []
    for f in sorted(glob.glob(str(ROOT / 'registry/communities/*.md'))):
        _, fm, body = Path(f).read_text().split('---\n', 2)
        r = yaml.safe_load(fm)
        if r.get('merged_into'): continue
        i = r['id']
        spill = re.search(r'## The spill\n(.*?)\n## ', body, re.S).group(1).strip()
        spill = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', spill)
        spill = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', spill).replace('**', '').replace('`', '')
        reg = {'CA-AB': 'ab', 'CA-ON': 'on', 'CA-BC': 'bc', 'CA': 'ca', 'US': 'us', 'global': 'us'}
        a = [reg[x] for x in r['regions'] if x in reg]
        text = ' '.join(r.get('cities') or [])
        a += [k for k, p in AREAS if re.search(p, text) and k not in a]
        h, line = FULL.get(i, ('biz', ''))
        c = COST.get(i, ('u', ''))
        out.append({'n': r['name'], 'id': i, 'h': h, 'a': a, 'l': 2, 'u': r['url'], 't': line, 'c': c[0], 'ct': c[1],
                    'p': ', '.join((r.get('cities') or [])) or 'Worldwide', 'd': str(r['last_verified']), 'st': r['status'],
                    'o': [[o['type'], o['claim'], o['delivered'], o.get('note', '')] for o in r.get('offers') or []],
                    'sp': re.split(r'\n\s*\n', spill), 'v': int(i in ('com-0004', 'com-0005', 'com-0006'))})
        if i not in FULL: print('no FULL entry for', i)
    return out


# Closed groups with an official closing statement that aren't filed as records yet
CLOSED = [
    {'n': 'Canada Learning Code regional chapters', 'h': 'tec', 'a': ['ab', 'on', 'bc'], 'p': 'Alberta, Ontario and BC', 'l': 1, 'st': 'dead',
     'd': '2026-12-06', 'u': 'https://www.canadalearningcode.ca/end-chapter-new-chapter/',
     't': 'All regional chapters closed in December 2024. The national organization continues.'},
    {'n': 'Technolgap', 'h': 'tec', 'a': ['on'], 'p': 'Ottawa', 'l': 1, 'st': 'dead', 'd': '2026-12-07', 'u': 'https://technolgap.org/',
     't': 'Started as a student community for women in tech in Ottawa. Its site says it is formally concluding its operations.'},
]


def main():
    cand, skipped, uncurated = candidates()
    rows = records() + cand + CLOSED
    rows.sort(key=lambda e: re.sub(r'^(the |#)', '', e['n'].lower()))
    (HERE / 'listings.json').write_text('[\n' + ',\n'.join(json.dumps(e, ensure_ascii=False) for e in rows) + '\n]\n')
    lv = [sum(e['l'] == k for e in rows) for k in (2, 1, 0)]
    print(f'{len(rows)} listings: {lv[0]} full records, {lv[1]} first look, {lv[2]} not checked')
    for n, w in skipped: print('left out:', n, '-', w)
    if uncurated: print(len(uncurated), 'rows with no curation entry:', *uncurated, sep='\n  ')
    for e in rows:
        if e['l'] and not e['t']: print('no description:', e['n'])


main()
