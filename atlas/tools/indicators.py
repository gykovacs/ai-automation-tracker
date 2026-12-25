#!/usr/bin/env python3
"""Indicators: published series that show how fast AI changes work.

  python3 -I tools/indicators.py   # before build.py: checks src/indicators.yaml, writes the table into the
                                   # chapter that holds the markers, and site/indicators.json

src/indicators.yaml lists each series with its cell on the grid, its publisher and its dated points. Only the
publisher's own numbers are used, and every series names what was read. The table sits in a ```latex block of a
chapter between the lines "% indicators:start" and "% indicators:end"; this script rewrites what lies between them,
so the PDF and the site show the same numbers.
"""
import glob
import json
import os
import re

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = os.path.dirname(HERE)
ROOT = os.path.dirname(ATLAS)
SRC = os.path.join(ATLAS, 'src')
QUESTIONS = {'why': 'Why?', 'what': 'What?', 'how': 'How?', 'done': 'Done?', 'who': 'Who?', 'worth': 'Worth it?'}
LEVELS = {'work': 'The work', 'person': 'The person', 'org': 'The organization', 'market': 'The market',
          'economy': 'The economy', 'society': 'Society'}
START, END = '% indicators:start', '% indicators:end'


def tex(s):
    s = str(s)
    for a, b in (('\\', '\\textbackslash{}'), ('&', '\\&'), ('%', '\\%'), ('$', '\\$'), ('#', '\\#'), ('_', '\\_')):
        s = s.replace(a, b)
    return s


MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def num(v, unit):
    if isinstance(v, (int, float)):
        v = f'{v:,.2f}'.rstrip('0').rstrip('.') if abs(v) < 100 else f'{v:,.0f}'
    if unit.startswith('$'):
        return f'${v}'
    return f'{v}{unit}' if unit.startswith('%') else f'{v} {unit}' if unit else f'{v}'


def when(d):
    d = str(d).split('-')
    return f'{MONTHS[int(d[1]) - 1]} {d[0]}' if len(d) > 1 else d[0]


def point(p, unit):
    return f"{num(p['value'], unit)}, {when(p['date'])}"


def main():
    data = yaml.safe_load(open(os.path.join(SRC, 'indicators.yaml'), encoding='utf-8')) or {}
    items, problems = data.get('indicators', []), []
    for it in items:
        for f in ('id', 'title', 'unit', 'cell', 'publisher', 'url', 'points', 'read'):
            if f not in it:
                problems.append(f"{it.get('id', '?')}: no {f}")
        c = it.get('cell', {})
        if c.get('question') not in QUESTIONS or c.get('level') not in LEVELS:
            problems.append(f"{it.get('id')}: unknown cell {c}")
        if len(it.get('points', [])) < 2:
            problems.append(f"{it.get('id')}: fewer than two points")
    if problems:
        raise SystemExit('indicators.yaml: ' + '; '.join(problems))
    rows = []
    for it in items:
        ps = sorted(it['points'], key=lambda p: str(p['date']))
        rows.append(f"{tex(it['title'])}{tex(', ' + it['unit']) if it['unit'].startswith('$') else ''} & "
                    f"{tex(point(ps[0], it['unit']))} & {tex(point(ps[-1], it['unit']))} & {tex(it['publisher'])} \\\\")
    table = '\n'.join([START, r'\begin{table}[h]', r'\centering\small',
                       r'\begin{tabular}{llll}', r'\toprule',
                       r'Indicator & First & Latest & Publisher \\', r'\midrule', *rows, r'\bottomrule',
                       r'\end{tabular}',
                       r'\caption{Indicators: published series of how fast AI changes work, with the first and the '
                       r'latest value each publisher reports. The site draws every point and names the cell of the grid each series measures.}',
                       r'\label{t:indicators}', r'\end{table}', END])
    hits = 0
    for f in glob.glob(os.path.join(SRC, 'chapters', '*.md')):
        s = open(f, encoding='utf-8').read()
        if START in s:
            i, j = s.index(START), s.index(END) + len(END)
            open(f, 'w', encoding='utf-8').write(s[:i] + table + s[j:])
            hits += 1
    with open(os.path.join(ROOT, 'site', 'indicators.json'), 'w', encoding='utf-8') as fh:
        json.dump({'indicators': items}, fh, ensure_ascii=False, indent=1, default=str)
    print(f'indicators: {len(items)} series, {sum(len(i["points"]) for i in items)} points; table written in {hits} chapter(s)')


if __name__ == '__main__':
    main()
