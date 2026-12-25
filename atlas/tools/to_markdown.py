#!/usr/bin/env python3
"""Write the atlas as GitHub Markdown: README front page, one file per chapter, TESTS.md.

Reads site/atlas.json (made by tools/site_data.py from atlas.tex) and writes into
the repository folder given as argument:
  README.md                front page: summary and the map of chapters
  chapters/NN-title.md     one file per chapter, an entry per heading
TESTS.md is then rebuilt by that repository's own tools/check.py.

Citations become links straight to the work (doi, arXiv, publisher page), and each
entry ends with its reference list. Text is written one sentence per line, so that
changes show up sentence by sentence in pull requests. Each test carries the status set by
\\status{...} in atlas.tex (met, partly met, not met, untested), checked CHECKED.

Run from atlas/:  python3 -I tools/to_markdown.py ../../limits-of-full-automation

With --read, it writes the chapters into read/ of this repository instead, and puts the
table of contents into this repository's README.md, between the markers
<!-- contents:start --> and <!-- contents:end -->:
                  python3 -I tools/to_markdown.py --read
"""
import html
import json
import os
import re
import subprocess
import sys

CHECKED = '2026-12'
DATA = os.path.join('..', 'site', 'atlas.json')
ABBR = ('et al.', 'e.g.', 'i.e.', 'cf.', 'vs.', 'pp.', 'p.', 'Fig.', 'No.', 'Dr.', 'St.', 'U.S.', 'Mr.', 'Ms.', 'approx.')


def gh_slug(text):
    """GitHub's anchor for a heading."""
    t = text.strip().lower()
    t = ''.join(c for c in t if c.isalnum() or c in ' -_')
    return t.replace(' ', '-')


def file_name(c):
    if c['kind'] == 'introduction':
        return '00-introduction.md'
    t = re.sub(r'[^a-z0-9]+', '-', c['title'].lower()).strip('-')
    t = '-'.join(t.split('-')[:6])
    return f"{c['num']:02d}-{t}.md"


class Conv:
    def __init__(self, D):
        self.D = D
        self.files = {}

    def text(self, s):
        """Escape plain text for Markdown."""
        s = html.unescape(s)
        s = s.replace('\\', '\\\\').replace('*', '\\*').replace('_', '\\_').replace('$', '\\$')
        s = s.replace('<', '&lt;').replace('[', '\\[').replace(']', '\\]')
        return s

    def inline(self, h):
        """Convert the atlas's small HTML (em, strong, i, a, ul/li) to Markdown."""
        out = []
        pos = 0
        for m in re.finditer(r'<a class="ci" href="#" data-k="([^"]*)">(.*?)</a>|<a href="#chapter-(\d+)">(.*?)</a>'
                             r'|</?(em|strong|i|ul|ol|li)>', h):
            out.append(self.text(h[pos:m.start()]))
            pos = m.end()
            if m.group(1) is not None:
                r = self.D['refs'].get(html.unescape(m.group(1)), {})
                label = self.text(re.sub(r'<[^>]+>', '', m.group(2)))
                out.append(f'[{label}]({r["url"]})' if r.get('url') else label)
            elif m.group(3) is not None:
                f = self.files.get(int(m.group(3)))
                out.append(f'[{m.group(4)}]({f})' if f else m.group(4))
            else:
                tag = m.group(0)
                out.append({'<em>': '*', '</em>': '*', '<i>': '*', '</i>': '*', '<strong>': '**', '</strong>': '**',
                            '<ul>': '\n', '</ul>': '\n', '<ol>': '\n', '</ol>': '\n', '<li>': '\n- ', '</li>': ''}[tag])
        out.append(self.text(h[pos:]))
        s = ''.join(out)
        return re.sub(r'[ \t]+', ' ', s).strip()

    @staticmethod
    def lines(s):
        """One sentence per line, outside brackets; never start a line that Markdown would read as a block."""
        out, buf, depth = [], '', 0
        i = 0
        while i < len(s):
            ch = s[i]
            buf += ch
            if ch in '([':
                depth += 1
            elif ch in ')]':
                depth = max(0, depth - 1)
            if ch in '.?!' and depth == 0 and i + 2 < len(s) and s[i + 1] == ' ' and (s[i + 2].isupper() or s[i + 2] in '“‘'):
                if not any(buf.endswith(a) for a in ABBR) and not re.search(r'\b[A-Z]\.$', buf):
                    out.append(buf.strip())
                    buf = ''
                    i += 2
                    continue
            i += 1
        if buf.strip():
            out.append(buf.strip())
        res = []
        for l in out:
            if res and re.match(r'^([-+*>#|]|\d+[.)])\s', l):
                res[-1] += ' ' + l
            else:
                res.append(l)
        return '\n'.join(res)

    def para(self, h):
        s = self.inline(h)
        if '\n- ' in s:  # paragraph with a list: keep list items on their own lines
            head, *items = s.split('\n- ')
            parts = [self.lines(head.strip())] if head.strip() else []
            parts.append('\n'.join('- ' + it.strip() for it in items if it.strip()))
            return '\n\n'.join(parts)
        return self.lines(s)

    def paras(self, a):
        return '\n\n'.join(self.para(p) for p in (a or []))

    def refs(self, keys):
        if not keys:
            return ''
        li = []
        for k in keys:
            r = self.D['refs'].get(k)
            if not r:
                continue
            t = self.text(r['text'])
            li.append(f'- {t} {r["url"]}' if r.get('url') else f'- {t}')
        return f'<details><summary>References ({len(li)})</summary>\n\n' + '\n'.join(li) + '\n\n</details>'


def anchor(a):
    return gh_slug(re.sub(r'<[^>]+>', '', html.unescape(a['title'])))


def write_contents(repo, D, ch, cv, title_of):
    """The table of contents of README.md: every chapter and entry, linked into read/."""
    L = []
    before = [c for c in ch if not c.get('part') and c['kind'] in ('introduction', 'reading')]
    after = [c for c in ch if not c.get('part') and c not in before]
    for c in before:
        L.append(f"**[{cv.text(title_of(c))}](read/{c['file']})**")
        L.append('')
    for p in D['parts']:
        cs = [c for c in ch if c.get('part') == p['id']]
        na = sum(len(c['aspects']) for c in cs)
        L += ['<details>', f"<summary><b>Part {p['id']}. {html.escape(cv.text(p['title']))}</b> · "
              f"{len(cs)} chapter{'s' * (len(cs) != 1)}" + (f", {na} entries" if na else '') + '</summary>', '']
        for c in cs:
            L.append(f"- [{cv.text(title_of(c))}](read/{c['file']})")
            for a in c['aspects']:
                L.append(f"  - [{cv.inline(a['title'])}](read/{c['file']}#{anchor(a)})")
        L += ['', '</details>', '']
    L.append('After the chapters: ' + ' · '.join(f"[{cv.text(title_of(c))}](read/{c['file']})" for c in after))
    rp = os.path.join(repo, 'README.md')
    R = open(rp, encoding='utf-8').read()
    a, b = '<!-- contents:start -->', '<!-- contents:end -->'
    if a not in R or b not in R:
        raise SystemExit(f'README.md has no {a} ... {b} markers')
    i, j = R.index(a) + len(a), R.index(b)
    open(rp, 'w', encoding='utf-8').write(R[:i] + '\n' + '\n'.join(L) + '\n' + R[j:])
    print(f"read/: {len(ch)} files; README contents: {len(D['parts'])} parts, "
          f"{sum(len(c['aspects']) for c in ch)} entries")


def main():
    read = sys.argv[1:] == ['--read']
    if not read and len(sys.argv) != 2:
        raise SystemExit(__doc__)
    repo = os.path.abspath('..' if read else sys.argv[1])
    CH = 'read' if read else 'chapters'
    D = json.load(open(DATA, encoding='utf-8'))
    ch = D['chapters']
    num = 0
    for c in ch:
        if c['kind'] == 'chapter':
            c['num'] = c['n']
            num = c['n']
        elif c['kind'] in ('introduction', 'reading'):
            c['num'] = 0
        else:
            num += 1
            c['num'] = num
    cv = Conv(D)
    for c in ch:
        c['file'] = file_name(c)
        if c['n']:
            cv.files[c['n']] = c['file']
    parts = {p['id']: p['title'] for p in D['parts']}
    os.makedirs(os.path.join(repo, CH), exist_ok=True)
    for f in os.listdir(os.path.join(repo, CH)):
        if f.endswith('.md'):
            os.remove(os.path.join(repo, CH, f))

    def title_of(c):
        if c['n']:
            return f"{c['n']}. {c['title']}"
        if c['kind'] == 'coda':
            return f"Coda: {c['title']}"
        if c['kind'] == 'note':
            return f"Author’s note: {c['title']}"
        return c['title']

    for i, c in enumerate(ch):
        L = [f'# {title_of(c)}', '']
        if c.get('part'):
            L += [f"*Part {c['part']}. {parts[c['part']]}*", '']
            first = next(x for x in ch if x.get('part') == c['part'])
            pin = next((p.get('intro') for p in D['parts'] if p['id'] == c['part']), None)
            if first is c and pin:
                L += ['> ' + cv.paras(pin).replace('\n', '\n> '), '']
        elif c['kind'] == 'note':
            L += ['*Outside the argument: nothing in the chapters rests on this note.*', '']
        if c.get('intro'):
            L += [cv.paras(c['intro']), '']
            if c.get('intro_refs'):
                L += [cv.refs(c['intro_refs']), '']
        if c['aspects']:
            L += ['**Entries**', '']
            L += [f"- [{cv.inline(a['title'])}](#{gh_slug(re.sub(r'<[^>]+>', '', html.unescape(a['title'])))})"
                  for a in c['aspects']] + ['']
        for j, a in enumerate(c['aspects']):
            L += [f"## {cv.inline(a['title'])}", '']
            if a.get('source'):
                L += [f"*Source of the limit: {a['source']}.*", '']
            L += [cv.paras(a['claim']), '']
            if a.get('example'):
                L += ['**Example.** ' + cv.paras(a['example']), '']
            if a.get('tests'):
                q = f" ({cv.inline(a['tests_qual'])})" if a.get('tests_qual') else ''
                L += [f"**{a.get('tests_head', 'Tests: what would show the way open for AI')}**{q}", '']
                for k, t in enumerate(a['tests']):
                    tid = f"{c['n']}.{j + 1}{'abcdefghijkl'[k]}"
                    st = (a.get('status') or [])[k] if k < len(a.get('status') or []) else 'not yet assessed'
                    when = '' if st == 'not yet assessed' else f' · checked {CHECKED}'
                    L.append(f'- **{tid}** · {st}{when} — {cv.inline(t)}')
                L.append('')
                if a.get('tests_note'):
                    L += [cv.paras(a['tests_note']), '']
            if a.get('evidence'):
                L += ['**Research so far.** ' + cv.paras(a['evidence']), '']
            if a.get('refs'):
                L += [cv.refs(a['refs']), '']
        for b in c.get('other', []) + [c[k] for k in ('stands', 'research') if c.get(k)]:
            L += [f"## {b['title']}", '', cv.paras(b['text']), '']
            if b.get('refs'):
                L += [cv.refs(b['refs']), '']
        nav = []
        if i > 0:
            nav.append(f"[← {title_of(ch[i - 1])}]({ch[i - 1]['file']})")
        nav.append('[Contents](../README.md#contents)')
        if i + 1 < len(ch):
            nav.append(f"[{title_of(ch[i + 1])} →]({ch[i + 1]['file']})")
        L += ['---', '', ' · '.join(nav), '']
        txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(L))
        open(os.path.join(repo, CH, c['file']), 'w', encoding='utf-8').write(txt)

    if read:
        write_contents(repo, D, ch, cv, title_of)
        return

    # README
    chapters = [c for c in ch if c['kind'] == 'chapter']
    rows = []
    for p in D['parts']:
        for c in [c for c in chapters if c['part'] == p['id']]:
            nt = sum(len(a.get('tests', [])) for a in c['aspects'])
            asp = '; '.join(f"[{cv.inline(a['title'])}](chapters/{c['file']}#{gh_slug(re.sub(r'<[^>]+>', '', html.unescape(a['title'])))})"
                            for a in c['aspects']) or '*synthesis*'
            rows.append(f"| {p['id']} | [{c['n']}. {cv.text(c['title'])}](chapters/{c['file']}) | {asp} | {nt or ''} |")
    na = sum(len(c['aspects']) for c in chapters)
    nt = sum(len(a.get('tests', [])) for c in chapters for a in c['aspects'])
    sc = {}
    for c in chapters:
        for a in c['aspects']:
            for st in (a.get('status') or []):
                sc[st] = sc.get(st, 0) + 1
    intro, coda, note = ch[0], next(c for c in ch if c['kind'] == 'coda'), next((c for c in ch if c['kind'] == 'note'), None)
    concl = next(c for c in ch if c['kind'] == 'conclusion')
    R = [f"# {D['title'][0].upper() + D['title'][1:]}", '',
         f"*{D['subtitle']}.*", '',
         (f"By {D['author']}" + (f" · <{D['email']}>" if D.get('email') else '') + f" · draft of {D['date']}; the evidence is as it stood in December 2026.") if D.get('author') else f"Draft of {D['date']}.", '',
         '> **Help improve this tracker.** Every limit in the atlas comes with tests of what would show it giving way, '
         'and every test carries its status as research stands. If you know a study that meets a test, shows a status is wrong, '
         'or points to a limit the atlas misses, please [open an issue](../../issues/new) or a pull request '
         '(see [CONTRIBUTING.md](CONTRIBUTING.md))' + (f", or write to <{D['email']}>" if D.get('email') else '') + '. '
         'Evidence against the atlas is as welcome as evidence for it.', '',
         cv.paras(D['abstract']), '',
         '## How to read it', '',
         f"Start with the [Introduction](chapters/{intro['file']}), or go straight to any chapter below.",
         'Each chapter makes one argument, in several *entries*.',
         'Each entry makes one claim about how AI changes work, then gives a real **example**, the **tests** that would show the way open for AI (a met test counts against an entry that says people stay, and for one marked *AI takes over*), and the **research so far** as it stood in December 2026, with the strongest counter-evidence.',
         'Each entry names the source of its limit: structural (holds at any capability), institutional (law, norms, preferences), market (prices, finance, industry structure) or capability (what AI cannot do yet).',
         'Entries marked † rest partly on present capability and may shrink as AI improves.',
         'A test marked † is a threshold of present capability, which a better model could meet on its own; when such a test is not met, the limit holds today, not necessarily tomorrow.',
         'Every citation links to the work itself, and each entry ends with its reference list.', '',
         f"The {nt} tests are collected in [TESTS.md](TESTS.md): it is the list of things to watch.",
         (f"Each test carries its status as of {CHECKED}: {sc.get('met', 0)} met, {sc.get('partly met', 0)} met in part, "
          f"{sc.get('not met', 0)} not met and {sc.get('untested', 0)} untested. "
          "Updating a status, with the evidence for it, is the most useful contribution."), '',
         '## Contents', '',
         f"{len(chapters)} chapters, {na} entries, {nt} tests, {len(D['refs'])} works cited.", '',
         '| Part | Chapter | Entries | Tests |', '|---|---|---|---|'] + rows + ['',
         f"Before the chapters: [Introduction](chapters/{intro['file']}).",
         f"After them: [{cv.text(concl['title'])}](chapters/{concl['file']}) and [Coda: {cv.text(coda['title'])}](chapters/{coda['file']})"
         + (f", and an [author’s note](chapters/{note['file']}) that stands outside the argument." if note else '.'), '',
         'Parts: ' + '; '.join(f"{p['id']}. {cv.text(p['title'])}" for p in D['parts']) + '.', '',
         '## Taking part', '',
         'Evidence moves, so the most useful contributions are evidence:',
         '',
         '- **a status:** a study that meets, partly meets or clearly fails one of the tests;',
         '- **a source:** new evidence or counter-evidence for an entry, especially the strongest case against it;',
         '- **a correction:** a citation that says less, or something else, than the text claims;',
         '- **an entry:** a limit the atlas misses, or one that does not hold.', '',
         'Open an [issue](../../issues/new) if you are unsure, or a pull request if you have the change; [CONTRIBUTING.md](CONTRIBUTING.md) sets out the evidence standard.', '',
         '## About this repository', '',
         f"The atlas is also published as a website, the {D.get('site', 'AI Automation Tracker')}, with a map of all entries, and as a PDF.",
         'Each entry is written as one self-contained Markdown file and assembled into the atlas, the PDF and the website by script, so the website and the PDF always say the same thing.',
         'The chapter files here are generated from those sources; a change proposed here is carried into them by the author.',
         'Licence: the text and data under Creative Commons Attribution 4.0 (CC BY 4.0), the code under the MIT licence; contributions are accepted under the same terms.', '']
    open(os.path.join(repo, 'README.md'), 'w', encoding='utf-8').write('\n'.join(R))
    chk = os.path.join(repo, 'tools', 'check.py')
    if os.path.exists(chk):
        subprocess.run([sys.executable, '-I', chk, '--write'], cwd=repo, check=True)
    print(f'{len(ch)} chapter files, README, {nt} tests')


if __name__ == '__main__':
    main()
