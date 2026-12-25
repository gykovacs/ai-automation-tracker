"""Assemble the Markdown sources (src/) into atlas.tex and test_status.json.

  python3 tools/build.py              # writes atlas/atlas.tex and atlas/test_status.json
  python3 tools/build.py --out DIR    # writes them to DIR instead

src/outline.yaml lists the files in order; a chapter file includes an entry with a line
{{entry <id>}}, and the entry files are in src/entries/. test_status.json is read by tally.py,
site_data.py and the Markdown export. Problems (unknown pointers, entries used twice or never,
malformed tests, an entry that refers to another) are listed, and the build fails if there are any.
"""
import json
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from updates import load as load_updates, long_date  # noqa: E402
from srclib import (SRC, ESSAY, STATUSES, Ctx, md2tex, read_md, blocks2tex,  # noqa: E402
                    parse_tests, sections)

ASPECT_RE = re.compile(r'^\{\{entry ([a-z0-9-]+)\}\}\s*$')


def load_aspects():
    out = {}
    d = os.path.join(SRC, 'entries')
    for f in sorted(os.listdir(d)):
        if f.endswith('.md'):
            front, body = read_md(os.path.join(d, f))
            if front.get('id') != f[:-3]:
                raise SystemExit(f'{f}: id in front matter must equal the file name')
            for m in re.finditer(r'\[\[[^\]]*\]\]', body):
                raise SystemExit(f'{f}: entries must not refer to other entries or chapters: "{m.group(0)}"')
            out[front['id']] = (front, body)
    return out


def plain_tex(s):
    return re.sub(r'\s+', ' ', s).strip()


def aspect_tex(aid, front, body, ctx, records, chapter_title):
    secs = dict((h, t) for h, t in sections(body))
    for h in secs:
        if h not in (None, 'Example', 'Tests', 'Research so far'):
            ctx.problems.append(f'{aid}: unexpected heading "## {h}"')
    title = md2tex(front['title'], ctx)
    out = ['\\subsection{%s}' % title]
    stmt = blocks2tex(secs.get(None, ''), ctx)
    if front.get('source'):
        if front['source'] not in ('structural', 'institutional', 'market', 'capability'):
            ctx.problems.append(f'{aid}: unknown source "{front["source"]}"')
        if front.get('claim') not in (None, 'ai', 'people'):
            ctx.problems.append(f'{aid}: unknown claim "{front["claim"]}"')
        stmt = '\\limitsource%s{%s}' % ('[ai]' if front.get('claim') == 'ai' else '', front['source']) + stmt
    out.append(stmt)
    if 'Example' in secs:
        out.append('\\example ' + blocks2tex(secs['Example'], ctx))
    tests, after = parse_tests(secs.get('Tests', ''))
    if not tests:
        ctx.problems.append(f'{aid}: no tests')
    head = '\\tests' + ('[%s]' % front['tests_heading'] if front.get('tests_heading') else '')
    items = []
    for k, t in enumerate(tests, 1):
        if t['status'] not in STATUSES:
            ctx.problems.append(f'{aid} test {k}: unknown status')
        ttex = md2tex(t['text'].strip(), ctx)
        item = '  \\item \\status{%s}%s' % (t['status'], ttex)
        if t['note'].strip():
            item += '\n    %% ' + t['note'].strip()
        why_tex = md2tex(t['evidence'].strip(), ctx) if t['evidence'].strip() else ''
        if t['status'] != 'untested':
            if why_tex:
                item += '\n    \\testwhy{%s} %% testref' % why_tex
            elif t['sources']:
                item += '\n    \\citep{%s} %% testref' % ','.join(t['sources'])
            else:
                ctx.problems.append(f'{aid} test {k}: status "{t["status"]}" needs Evidence or Sources')
        items.append(item)
        start = re.sub(r'^\\dag\\ ', '', plain_tex(ttex))[:60]
        rec = {'chapter': chapter_title, 'aspect': title, 'index': k, 'test_start': start,
               'status': t['status'], 'reason': t['basis'].strip(), 'keys': t['sources']}
        if why_tex:
            rec['why_tex'] = why_tex
        records.append(rec)
    tl = head + '\n\\begin{itemize}\n' + '\n'.join(items) + '\n\\end{itemize}\n'
    if after:
        tl += blocks2tex(after, ctx) + '\n'
    tl += '\\testsdone'
    out.append(tl)
    out.append('\\evidence ' + blocks2tex(secs.get('Research so far', ''), ctx))
    return '\n'.join(out[:2]) + '\n\n' + '\n\n'.join(out[2:])


def body_parts(body):
    """Chapter body -> [('text', md) | ('aspect', id) | ('head', title, numbered)]."""
    out, buf = [], []

    def flush():
        if '\n'.join(buf).strip():
            out.append(('text', '\n'.join(buf).strip('\n')))
        buf.clear()
    for line in body.split('\n'):
        m = ASPECT_RE.match(line)
        if m:
            flush()
            out.append(('aspect', m.group(1)))
        elif line.startswith('## '):
            flush()
            t = line[3:].strip()
            numbered = t.endswith('{numbered}')
            out.append(('head', t[:-len('{numbered}')].strip() if numbered else t, numbered))
        else:
            buf.append(line)
    flush()
    return out


def build(aspects, outdir):
    odir = SRC
    ol = yaml.safe_load(open(os.path.join(odir, 'outline.yaml'), encoding='utf-8'))
    files = [(rel,) + read_md(os.path.join(odir, rel)) for rel in ol['files']]
    titles = {aid: f['title'] for aid, (f, _) in aspects.items()}
    chap_of, used = {}, {}
    problems = []
    for rel, front, body in files:
        for p in body_parts(body):
            if p[0] == 'aspect':
                if p[1] not in aspects:
                    problems.append(f'{rel}: unknown entry {p[1]}')
                    continue
                if p[1] in used:
                    problems.append(f'{rel}: entry {p[1]} already used in {used[p[1]]}')
                used[p[1]] = rel
                if front.get('labels'):
                    chap_of[p[1]] = front['labels'][0]
    for aid in (aspects if ol.get('aspects', 'all') == 'all' else []):
        if aid not in used:
            problems.append(f'entry {aid} is in no file of the outline')
    ctx = Ctx(titles, chap_of, problems=problems)
    records, secs = [], []
    for rel, front, body in files:
        ctx.here = (front.get('labels') or [None])[0]
        title = md2tex(front['title'], ctx)
        kind = front.get('kind')
        if kind == 'chapter':
            head = '\\section{%s}\n' % title + ''.join('\\label{%s}' % l for l in front.get('labels', [])) + '\n'
        elif kind == 'part':
            ring = '\\partring{%s}\n' % md2tex(front['ring'], ctx) if front.get('ring') else '\\partring{}\n'
            head = ring + '\\section*{%s}\n\\addcontentsline{toc}{part}{%s}\n' % (title, title)
        elif kind == 'plain':
            head = '\\section*{%s}\n' % title
        elif kind == 'unnumbered':
            head = '\\section*{%s}\n\\addcontentsline{toc}{section}{%s}\n' % (title, title)
        else:
            problems.append(f'{rel}: kind must be chapter, part, unnumbered or plain')
            continue
        chunks = []
        for p in body_parts(body):
            if p[0] == 'text':
                chunks.append(blocks2tex(p[1], ctx))
            elif p[0] == 'aspect' and p[1] in aspects:
                f, b = aspects[p[1]]
                chunks.append(aspect_tex(p[1], f, b, ctx, records, title))
            elif p[0] == 'head':
                chunks.append('\\subsection%s{%s}' % ('' if p[2] else '*', md2tex(p[1], ctx)))
        secs.append(head + '\n' + '\n\n'.join(chunks))
    tmpl = open(os.path.join(odir, ol['template']), encoding='utf-8').read()
    _, abody = read_md(os.path.join(odir, ol['abstract']))
    ups, ctx.here = load_updates(), None
    utex = ('% UPDATES-BEGIN (src/updates.yaml; site_data.py reads this block)\n'
            "\\section*{What's new}\n\\addcontentsline{toc}{section}{What's new}\n"
            '\\noindent Changes to the atlas, newest first. A change of status matters most, because'
            ' that is where the atlas meets the evidence.\n\n\\begin{updates}\n'
            + ''.join('\\update{%s}{%s}{%s}\n' % (long_date(u['date']), md2tex(u['kind'], ctx),
                                                   md2tex(' '.join(str(u['text']).split()), ctx)) for u in ups)
            + '\\end{updates}\n\\clearpage\n% UPDATES-END\n')
    tex = (tmpl.replace('%%ABSTRACT%%', blocks2tex(abody, ctx)).replace('%%DATE%%', long_date(ups[0]['date']))
           .replace('%%UPDATES%%', utex).replace('%%BODY%%', '\n\n\n'.join(secs)))
    tex = '% GENERATED by tools/build.py from src/ -- edit the Markdown sources, not this file.\n' + tex
    if problems:
        print(f'{len(problems)} problems')
        for x in problems:
            print('  ', x)
        raise SystemExit(1)
    path = os.path.join(outdir, ol['output'])
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(tex)
    print(f'{path}: {len(files)} files, {len(used)} entries, {len(records)} tests')
    return records


def main(argv):
    outdir = ESSAY
    if '--out' in argv:
        outdir = argv[argv.index('--out') + 1]
    recs = build(load_aspects(), outdir)
    with open(os.path.join(outdir, 'test_status.json'), 'w', encoding='utf-8') as fh:
        json.dump(recs, fh, ensure_ascii=False, indent=1)
        fh.write('\n')


if __name__ == '__main__':
    main(sys.argv[1:])
