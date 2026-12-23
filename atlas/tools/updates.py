#!/usr/bin/env python3
"""The atlas's list of updates (src/updates.yaml).

    python3 tools/updates.py               write the newest updates into the README
    python3 tools/updates.py --since REF   list the tests whose status changed since a git
                                           commit or tag, ready to add to src/updates.yaml

build.py prints the list in the PDF and site_data.py passes it to the site; this script
runs after site_data.py, because the README takes the chapter numbers from site/atlas.json.
"""
import datetime
import html
import json
import os
import re
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = os.path.dirname(HERE)
ROOT = os.path.dirname(ATLAS)
SRC = os.path.join(ATLAS, 'src', 'updates.yaml')
KINDS = ('Status change', 'New entry', 'New evidence', 'New source', 'Structure', 'Design', 'Release')
README_N = 3


def load():
    """The updates, newest first, checked."""
    ups = yaml.safe_load(open(SRC, encoding='utf-8')) or []
    problems, last = [], None
    for k, u in enumerate(ups, 1):
        d = u.get('date')
        if isinstance(d, str):
            try:
                d = datetime.date.fromisoformat(d)
            except ValueError:
                problems.append(f'update {k}: date {d!r} is not YYYY-MM-DD')
                continue
        if not isinstance(d, datetime.date):
            problems.append(f'update {k}: no date')
            continue
        u['date'] = d
        if u.get('kind') not in KINDS:
            problems.append(f'update {k}: kind must be one of {", ".join(KINDS)}')
        if not str(u.get('text') or '').strip():
            problems.append(f'update {k}: no text')
        if last and d > last:
            problems.append(f'update {k}: the list must run newest first')
        last = d
    if not ups:
        problems.append('src/updates.yaml lists no updates')
    if problems:
        raise SystemExit('src/updates.yaml: ' + '; '.join(problems))
    return ups


def long_date(d):
    return f'{d.day} {d:%B %Y}'


def md_from_html(h):
    """The site's HTML of one update -> Markdown for the README."""
    h = re.sub(r'<em>(.*?)</em>', r'*\1*', h)
    h = re.sub(r'<strong>(.*?)</strong>', r'**\1**', h)
    h = re.sub(r'<[^>]+>', '', h)
    return html.unescape(h)


def readme():
    doc = json.load(open(os.path.join(ROOT, 'site', 'atlas.json'), encoding='utf-8'))
    ups = doc.get('updates') or []
    site = 'https://gykovacs.github.io/ai-automation-tracker/'
    lines = ['<!-- updates:start (written by atlas/tools/updates.py from atlas/src/updates.yaml) -->',
             '### Latest updates', '']
    for u in ups[:README_N]:
        lines.append(f"- **{u['date']}** · {u['kind']}. {md_from_html(u['html'])}")
    if len(ups) > README_N:
        lines += ['', f'All {len(ups)} updates are listed [on the site]({site}) and at the front of the '
                  '[PDF](site/pdf/someone-has-to-check.pdf).']
    block = '\n'.join(lines + ['<!-- updates:end -->'])
    p = os.path.join(ROOT, 'README.md')
    s = open(p, encoding='utf-8').read()
    a, b = s.find('<!-- updates:start'), s.find('<!-- updates:end -->')
    if a < 0 or b < 0:
        raise SystemExit('README.md has no <!-- updates:start --> ... <!-- updates:end --> block')
    s = s[:a] + block + s[b + len('<!-- updates:end -->'):]
    s = re.sub(r'Draft of \d{1,2} [A-Z][a-z]+ \d{4}', 'Draft of ' + doc['date'], s)
    open(p, 'w', encoding='utf-8').write(s)
    print(f'README.md: {min(len(ups), README_N)} of {len(ups)} updates, draft of {doc["date"]}')


def since(ref):
    """Tests whose status differs between REF and the working tree."""
    old = json.loads(subprocess.run(['git', 'show', f'{ref}:atlas/test_status.json'], cwd=ROOT,
                                    capture_output=True, text=True, check=True).stdout)
    new = json.load(open(os.path.join(ATLAS, 'test_status.json'), encoding='utf-8'))
    key = lambda r: (r['aspect'], r['test_start'][:60])
    was = {key(r): r['status'] for r in old}
    changed = [(r, was[key(r)]) for r in new if key(r) in was and was[key(r)] != r['status']]
    added = [r for r in new if key(r) not in was]
    if not changed and not added:
        print(f'No test changed status since {ref}.')
        return
    today = datetime.date.today().isoformat()
    for r, s in changed:
        print(f"- date: {today}\n  kind: Status change\n  text: >-\n    A test of *{r['aspect']}* moved from "
              f"{s} to {r['status']}: {r['test_start'].rstrip()}...\n")
    if added:
        print(f'# {len(added)} tests are new since {ref} (not status changes):')
        for r in added:
            print(f"#   {r['aspect']}: {r['status']}")


if __name__ == '__main__':
    if '--since' in sys.argv:
        since(sys.argv[sys.argv.index('--since') + 1])
    else:
        readme()
