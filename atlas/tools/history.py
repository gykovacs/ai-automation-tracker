#!/usr/bin/env python3
"""The status history of every test, from the git record of atlas/test_status.json.

  python3 -I tools/history.py     # after build.py: writes site/history.json

Each commit that changed test_status.json is a dated snapshot. A test is followed across snapshots by the start of
its text (test_start), which survives renumbering and renamed entries. For every test of the current atlas the file
lists the date it was first recorded and each change of status since, with the date and the subject of the commit
that made it. Uncommitted changes in the working tree count as of today, labelled "not yet committed".
"""
import datetime
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = os.path.dirname(HERE)
ROOT = os.path.dirname(ATLAS)
PATH = 'atlas/test_status.json'


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True).stdout


def key(x):
    return x['test_start'][:50]


def main():
    log = [l.split(' ', 2) for l in git('log', '--format=%H %ad %s', '--date=short', '--reverse', '--', PATH).splitlines() if l]
    snaps = []
    for h, d, subj in log:
        try:
            snaps.append((d, subj, json.loads(git('show', f'{h}:{PATH}'))))
        except json.JSONDecodeError:
            continue
    now = json.load(open(os.path.join(ATLAS, 'test_status.json'), encoding='utf-8'))
    snaps.append((datetime.date.today().isoformat(), 'not yet committed', now))
    first, last, changes = {}, {}, {}
    for d, subj, arr in snaps:
        for x in arr:
            k = key(x)
            if k not in first:
                first[k] = d
            elif last[k] != x['status']:
                changes.setdefault(k, []).append({'date': d, 'from': last[k], 'to': x['status'], 'why': subj})
            last[k] = x['status']
    out = [{'aspect': x['aspect'].replace('\\dag', '').replace('{}', '').strip(), 'index': x['index'], 'status': x['status'], 'since': first[key(x)],
            'changes': changes.get(key(x), [])} for x in now]
    path = os.path.join(ROOT, 'site', 'history.json')
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump({'snapshots': len(snaps), 'from': snaps[0][0], 'tests': out}, fh, ensure_ascii=False, indent=0)
    n = sum(1 for t in out if t['changes'])
    print(f'{path}: {len(out)} tests, {n} with a recorded change, from {snaps[0][0]} ({len(snaps)} snapshots)')


if __name__ == '__main__':
    main()
