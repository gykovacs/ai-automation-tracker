#!/usr/bin/env python3
"""Signals: news filed against the atlas (signals/*.yaml, see signals/README.md).

    python3 tools/signals.py     check every signal against the atlas and write site/signals.json

Run after site_data.py: the chapters, entries and test ids come from site/atlas.json.
A signal never changes a test's status.
"""
import datetime
import glob
import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SIGDIR = os.path.join(ROOT, 'signals')
ENTRIES = os.path.join(ROOT, 'atlas', 'src', 'entries')
SOURCES = ('primary', 'news', 'vendor')
KINDS = ('deployment', 'incident', 'regulation', 'court', 'labour', 'market', 'product', 'research')
SECTORS = ('software', 'finance', 'health', 'law', 'public', 'education', 'media', 'customer-service',
           'logistics', 'science', 'general')
DIRECTIONS = ('giving-way', 'holding')
CONSEQUENCES = {21: 'Jobs and pay', 22: 'Capability'}


def norm(s):
    return re.sub(r'[^a-z0-9]', '', re.sub(r'<[^>]+>', '', s).replace('†', '').replace('’', "'").lower())


# Chapters that read the atlas as a whole take no signals.
NOSIG = ('How the limits act together', 'What the grid shows')


def atlas_index():
    doc = json.load(open(os.path.join(ROOT, 'site', 'atlas.json'), encoding='utf-8'))
    ids = {}
    for f in os.listdir(ENTRIES):
        t = re.search(r'^title:\s*(.*)$', open(os.path.join(ENTRIES, f), encoding='utf-8').read(), re.M).group(1)
        ids[norm(re.sub(r'\\dag|[{}]', '', t))] = f[:-3]
    chapters, entries, tests = {}, {}, set()
    for c in doc['chapters']:
        if c.get('kind') != 'chapter':
            continue
        chapters[c['n']] = c
        for j, a in enumerate(c.get('aspects') or []):
            eid = ids[norm(a['title'])]
            entries[eid] = {'chapter': c['n'], 'title': re.sub(r'<[^>]+>', '', a['title']).replace('†', '').strip(),
                            'href': f"#{c['slug']}/a{j + 1}"}
            for k in range(len(a.get('tests') or [])):
                tests.add(f"{c['n']}.{j + 1}{'abcdefghijkl'[k]}")
    return doc, chapters, entries, tests


def main():
    doc, chapters, entries, tests = atlas_index()
    out, problems, seen = [], [], set()
    for path in sorted(glob.glob(os.path.join(SIGDIR, '*.yaml'))):
        if os.path.basename(path) == 'sources.yaml':  # the list of sources, not signals
            continue
        for k, s in enumerate(yaml.safe_load(open(path, encoding='utf-8')) or [], 1):
            where = f'{os.path.basename(path)} #{k}'
            bad = lambda m: problems.append(f'{where}: {m}')
            d = s.get('date')
            if isinstance(d, str):
                try:
                    d = datetime.date.fromisoformat(d)
                except ValueError:
                    d = None
            if not isinstance(d, datetime.date):
                bad('date must be YYYY-MM-DD')
                continue
            for f, allowed in (('source', SOURCES), ('kind', KINDS), ('sector', SECTORS), ('direction', DIRECTIONS)):
                if s.get(f) not in allowed:
                    bad(f'{f} must be one of {", ".join(allowed)}')
            for f in ('title', 'outlet', 'url', 'summary', 'why'):
                if not str(s.get(f) or '').strip():
                    bad(f'no {f}')
            if s.get('url') in seen:
                bad('the same url is filed twice')
            seen.add(s.get('url'))
            chs = s.get('chapters') or []
            if len(chs) > 2:
                bad('at most two chapters')
            for n in chs:
                if n not in chapters or re.sub(r'<[^>]+>', '', chapters[n]['title']) in NOSIG:
                    bad(f'chapter {n} takes no signals')
            e = s.get('entry')
            if e and e not in entries:
                bad(f'unknown entry {e}')
            elif e and entries[e]['chapter'] not in chs:
                bad(f'entry {e} is in chapter {entries[e]["chapter"]}, not in {chs}')
            t = s.get('test')
            if t and t not in tests:
                bad(f'unknown test {t}')
            elif t and (not e or not t.startswith(f"{entries[e]['chapter']}.")):
                bad(f'test {t} must belong to the entry it is filed with')
            if chs:
                c0 = chapters.get(chs[0], {})
                q = 'C' if chs[0] in CONSEQUENCES else c0.get('part', 'U')
            else:
                q = 'U'
            out.append({'date': d.isoformat(), 'title': s['title'], 'outlet': s['outlet'], 'url': s['url'],
                        'source': s['source'], 'kind': s['kind'], 'sector': s['sector'], 'direction': s['direction'],
                        'summary': ' '.join(str(s['summary']).split()), 'why': ' '.join(str(s['why']).split()),
                        'question': q,
                        'chapters': [{'n': n, 'title': CONSEQUENCES.get(n) or chapters[n]['title'],
                                      'href': '#' + chapters[n]['slug']} for n in chs if n in chapters],
                        'entry': {'id': e, **entries[e]} if e in entries else None, 'test': t or None})
    if problems:
        print(f'{len(problems)} problems in signals/')
        for p in problems:
            print('  ', p)
        raise SystemExit(1)
    out.sort(key=lambda s: s['date'], reverse=True)
    groups = [{'id': p['id'], 'title': p['title'], 'ring': p.get('ring', '')} for p in doc['parts'] if p.get('ring')]
    groups += [{'id': 'C', 'title': 'Consequences: jobs, pay and capability', 'ring': ''},
               {'id': 'U', 'title': 'Unfiled: fits no chapter yet', 'ring': ''}]
    res = {'updated': out[0]['date'] if out else None, 'groups': groups, 'signals': out}
    with open(os.path.join(ROOT, 'site', 'signals.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, ensure_ascii=False, separators=(',', ':'))
    n = {d: sum(1 for s in out if s['direction'] == d) for d in DIRECTIONS}
    print(f'site/signals.json: {len(out)} signals ({n["giving-way"]} giving way, {n["holding"]} holding), '
          f'{sum(1 for s in out if s["question"] == "U")} unfiled')


if __name__ == '__main__':
    main()
