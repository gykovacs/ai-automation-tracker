"""Shared code for the Markdown sources of the atlas (atlas/src/).

The atlas is written in Markdown: one file per entry (src/entries/), one per chapter and part
(src/chapters/, src/part-*.md), plus the front and back matter. tools/build.py assembles them, along an outline,
into atlas.tex, which the rest of the tool chain reads.

This module holds the two inline converters (LaTeX -> Markdown for the one-time migration,
Markdown -> LaTeX for every build) and the reader for the source files.

Markdown conventions (see src/README.md):
  *text*            emphasis                        \\emph{text}
  **text**          bold                            \\textbf{text}
  [@a; @b]          parenthetical citation          \\citep{a,b}
  @a                textual citation                \\citet{a}
  [[entry-id]]     pointer to an entry (only outside entry files): its title in italics, followed by "(Chapter n)" when
                    the entry sits in another chapter of this outline
  [[entry-id|-]]   the same pointer without the chapter number
  [[entry-id|ch]]  "Chapter n, *title*", for use in parentheses
  [[ch:label]]      the number of a chapter (write "Chapter [[ch:goals]]")
  †                 the dagger that marks a present-capability threshold
  a no-break space  ~ in LaTeX (written as such in the files)
  $...$             mathematics, passed through
  \\command{...}     any other LaTeX command, passed through unchanged
"""
import os
import re

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ESSAY = os.path.dirname(HERE)
SRC = os.path.join(ESSAY, 'src')
STATUSES = ('met', 'partly met', 'not met', 'untested')
NBSP = '\u00a0'


# ---------------------------------------------------------------- small helpers

def braced(s, i):
    """s[i] == '{': return (content, index after the closing brace)."""
    assert s[i] == '{', (s[i:i + 40])
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError('unbalanced braces: ' + s[i:i + 80])


def slug(title, limit=60):
    t = title.replace('\\dag', '').replace('†', '')
    t = re.sub(r'\\[a-zA-Z]+', '', t).lower()
    t = t.replace("'", '').replace('’', '')
    words = re.findall(r'[a-z0-9]+', t)
    out = ''
    for w in words:
        if len(out) + len(w) + 1 > limit and out:
            break
        out = f'{out}-{w}' if out else w
    return out


def norm_title(t):
    """Key for matching a title written in LaTeX or Markdown."""
    t = t.replace('\\dag', '').replace('†', '').replace('~', ' ').replace(NBSP, ' ')
    t = t.replace("``", '"').replace("''", '"').replace('“', '"').replace('”', '"').replace('`', "'").replace('‘', "'").replace('’', "'")
    return re.sub(r'\s+', ' ', t).strip().rstrip('.').lower()


# ---------------------------------------------------------------- LaTeX -> Markdown

def tex2md(s, titles=None, chap_of=None, here=None):
    """Convert a LaTeX text chunk to Markdown.

    titles: norm_title -> aspect id; chap_of: aspect id -> chapter label; here: chapter label of
    the text. \\emph{T} naming an aspect becomes [[id]] (absorbing a following
    " (Chapter~\\ref{c})" when c is that aspect's chapter) or [[id|-]].
    """
    titles = titles or {}
    labels_of = {k: (v if isinstance(v, (set, list, tuple)) else {v}) for k, v in (chap_of or {}).items()}
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        m = re.match(r'Chapter~\\ref\{([^}]*)\}, \\emph\{', s[i:])
        if m:
            arg, k = braced(s, i + len(m.group(0)) - 1)
            aid = titles.get(norm_title(arg))
            if aid and m.group(1) in labels_of.get(aid, ()):
                out.append(f'[[{aid}|ch]]')
                i = k
                continue
        if c == '\\':
            m = re.match(r'\\([a-zA-Z]+)\*?', s[i:])
            if not m:                       # \%, \&, \ , \\ ...
                nxt = s[i + 1] if i + 1 < n else ''
                if nxt in '%&_#':
                    out.append(nxt)
                elif nxt == '$':
                    out.append('\\$')
                else:
                    out.append(s[i:i + 2])
                i += 2
                continue
            name, j = m.group(1), i + len(m.group(0))
            if name in ('emph', 'textbf') and j < n and s[j] == '{':
                arg, k = braced(s, j)
                if name == 'emph':
                    key = norm_title(arg)
                    if key in titles:
                        aid = titles[key]
                        m2 = re.match(r' \(Chapter~\\ref\{([^}]*)\}\)', s[k:])
                        if m2 and m2.group(1) in labels_of.get(aid, ()):
                            out.append(f'[[{aid}]]')
                            i = k + len(m2.group(0))
                            continue
                        if here in labels_of.get(aid, ()):
                            out.append(f'[[{aid}]]')    # same chapter: no number either way
                        else:
                            out.append(f'[[{aid}|-]]')
                        i = k
                        continue
                    out.append('*' + tex2md(arg, titles, chap_of, here) + '*')
                else:
                    out.append('**' + tex2md(arg, titles, chap_of, here) + '**')
                i = k
                continue
            if name in ('citep', 'citet') and j < n and s[j] == '{':
                arg, k = braced(s, j)
                keys = [x.strip() for x in arg.split(',')]
                if name == 'citep':
                    out.append('[' + '; '.join('@' + x for x in keys) + ']')
                elif len(keys) == 1:
                    out.append('@' + keys[0])
                else:
                    out.append(s[i:k])
                i = k
                continue
            if name == 'ref' and j < n and s[j] == '{':
                arg, k = braced(s, j)
                if arg.startswith(('ch:', 'sec:')):
                    out.append(f'[[{arg}]]')
                else:
                    out.append(s[i:k])
                i = k
                continue
            if name == 'dag':
                if s[j:j + 2] == '\\ ':
                    out.append('† ')
                    i = j + 2
                elif s[j:j + 2] == '{}':
                    out.append('†')
                    i = j + 2
                else:
                    out.append('†')
                    i = j
                continue
            # any other command: copy it with its brace arguments untouched
            k = j
            while k < n and s[k] == '{':
                _, k = braced(s, k)
            out.append(s[i:k])
            i = k
            continue
        if c == '$':                       # math: copy through
            k = s.index('$', i + 1)
            out.append(s[i:k + 1])
            i = k + 1
            continue
        if s.startswith('``', i):
            out.append('“'); i += 2; continue
        if s.startswith("''", i):
            out.append('”'); i += 2; continue
        if c == '`':
            out.append('‘'); i += 1; continue
        if s.startswith('---', i):
            out.append('—'); i += 3; continue
        if s.startswith('--', i):
            out.append('–'); i += 2; continue
        if c == '~':
            out.append(NBSP); i += 1; continue
        if c == '*':
            out.append('\\*'); i += 1; continue
        out.append(c)
        i += 1
    return ''.join(out)


# ---------------------------------------------------------------- Markdown -> LaTeX

class Ctx:
    """What a pointer needs to know: aspect titles and where each aspect sits in this outline."""
    def __init__(self, titles=None, chap_of=None, here=None, problems=None):
        self.titles = titles or {}       # aspect id -> title (Markdown)
        self.chap_of = chap_of or {}     # aspect id -> chapter label in this outline
        self.here = here
        self.problems = problems if problems is not None else []


def md2tex(s, ctx=None):
    ctx = ctx or Ctx()
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c == '\\':                    # LaTeX command or Markdown escape: copy through
            if s.startswith('\\*', i):
                out.append('*'); i += 2; continue
            m = re.match(r'\\([a-zA-Z]+\*?|.)', s[i:])
            name, j = m.group(1), i + len(m.group(0))
            k = j
            if name.isalpha() or name.endswith('*'):
                while k < n and s[k] == '{':
                    _, k = braced(s, k)
            out.append(s[i:k])
            i = k
            continue
        if c == '$':
            k = s.index('$', i + 1)
            out.append(s[i:k + 1]); i = k + 1; continue
        if s.startswith('[[', i):
            k = s.index(']]', i)
            ref = s[i + 2:k]
            i = k + 2
            if ref.startswith(('ch:', 'sec:')):
                out.append('\\ref{%s}' % ref)
                continue
            aid, _, flag = ref.partition('|')
            if aid not in ctx.titles:
                ctx.problems.append(f'unknown pointer [[{ref}]]')
                out.append('\\emph{%s}' % aid)
                continue
            where = ctx.chap_of.get(aid)
            if flag == 'ch':
                if not where:
                    ctx.problems.append(f'pointer [[{ref}]]: aspect is in no chapter')
                out.append('Chapter~\\ref{%s}, \\emph{%s}' % (where, md2tex(ctx.titles[aid], ctx)))
                continue
            out.append('\\emph{%s}' % md2tex(ctx.titles[aid], ctx))
            if flag != '-' and where and where != ctx.here:
                out.append(' (Chapter~\\ref{%s})' % where)
            continue
        m = re.match(r'\[(@[^\]]+)\]', s[i:])
        if m and all(re.fullmatch(r'@[\w:.\-+]+', x.strip()) for x in m.group(1).split(';')):
            keys = [x.strip()[1:] for x in m.group(1).split(';')]
            out.append('\\citep{%s}' % ','.join(keys))
            i += len(m.group(0))
            continue
        m = re.match(r'@([A-Za-z][\w:\-+]*[\w])', s[i:])
        if m and (i == 0 or not re.match(r'[\w.]', s[i - 1])):
            out.append('\\citet{%s}' % m.group(1))
            i += len(m.group(0))
            continue
        if s.startswith('**', i):
            k = s.index('**', i + 2)
            out.append('\\textbf{%s}' % md2tex(s[i + 2:k], ctx)); i = k + 2; continue
        if c == '*':
            k = i + 1
            while True:                  # find the closing star, skipping escaped ones
                k = s.index('*', k)
                if s[k - 1] != '\\':
                    break
                k += 1
            out.append('\\emph{%s}' % md2tex(s[i + 1:k], ctx)); i = k + 1; continue
        rep = {'%': '\\%', '&': '\\&', '_': '\\_', '#': '\\#', NBSP: '~', '“': '``', '”': "''",
               '‘': '`', '–': '--', '—': '---'}
        if c == '†':
            if s[i + 1:i + 2] == ' ':
                out.append('\\dag\\ '); i += 2
            elif re.match(r'[A-Za-z]', s[i + 1:i + 2]):
                out.append('\\dag{}'); i += 1
            else:
                out.append('\\dag'); i += 1
            continue
        out.append(rep.get(c, c))
        i += 1
    return ''.join(out)


# ---------------------------------------------------------------- source files

def read_md(path):
    """-> (front matter dict, body text)."""
    s = open(path, encoding='utf-8').read()
    if s.startswith('---\n'):
        k = s.index('\n---\n', 4)
        return yaml.safe_load(s[4:k]) or {}, s[k + 5:]
    return {}, s


def write_md(path, front, body):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        if front:
            f.write('---\n')
            f.write(yaml.safe_dump(front, allow_unicode=True, sort_keys=False, width=100000))
            f.write('---\n')
        f.write(body.rstrip('\n') + '\n')


def sections(body):
    """Split a body at '## ' headings -> [(heading or None, text)]."""
    out, head, buf = [], None, []
    for line in body.split('\n'):
        if line.startswith('## '):
            out.append((head, '\n'.join(buf).strip('\n')))
            head, buf = line[3:].strip(), []
        else:
            buf.append(line)
    out.append((head, '\n'.join(buf).strip('\n')))
    return [(h, t) for h, t in out if h is not None or t.strip()]


def blocks(text):
    """Paragraph-level blocks of a text: ('p', text), ('list', [items]), ('raw', latex),
    ('comment', text)."""
    out, lines, i = [], text.split('\n'), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith('```latex'):
            j = i + 1
            while not lines[j].startswith('```'):
                j += 1
            out.append(('raw', '\n'.join(lines[i + 1:j])))
            i = j + 1
            continue
        if line.startswith('<!--'):
            j = i
            while '-->' not in lines[j]:
                j += 1
            out.append(('comment', '\n'.join(lines[i:j + 1])[4:].rsplit('-->', 1)[0].strip()))
            i = j + 1
            continue
        if line.startswith('- '):
            items = []
            while i < len(lines) and (lines[i].startswith('- ') or lines[i].startswith('  ')):
                if lines[i].startswith('- '):
                    items.append(lines[i][2:])
                else:
                    items[-1] += '\n' + lines[i][2:]
                i += 1
            out.append(('list', items))
            continue
        j = i
        while j < len(lines) and lines[j].strip() and not lines[j].startswith(('- ', '```', '<!--')):
            j += 1
        out.append(('p', ' '.join(l.strip() for l in lines[i:j])))
        i = j
    return out


def blocks2tex(text, ctx):
    parts, kinds = [], []
    for kind, val in blocks(text):
        kinds.append(kind)
        if kind == 'p':
            parts.append(md2tex(val, ctx))
        elif kind == 'raw':
            parts.append(val)
        elif kind == 'comment':
            parts.append('\n'.join('% ' + l if not l.startswith('%') else l for l in val.split('\n')))
        elif kind == 'list':
            parts.append('\\begin{itemize}\n' + '\n'.join('  \\item ' + md2tex(it.replace('\n', ' '), ctx)
                                                       for it in val) + '\n\\end{itemize}')
    out = ''
    for k, p in enumerate(parts):          # a list continues the paragraph around it
        if k:
            out += '\n' if 'list' in (kinds[k], kinds[k - 1]) else '\n\n'
        out += p
    return out


TEST_RE = re.compile(r'^(\d+)\. \*\*(met|partly met|not met|untested)\*\* ?(.*)$')


def parse_tests(text):
    """The '## Tests' section of an aspect -> (tests, text after the list).
    Each test: {status, text, evidence, basis, note, sources}. Note is an internal remark, written
    to the LaTeX as a comment."""
    tests, after, cur, field = [], [], None, None
    lines = text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]
        m = TEST_RE.match(line)
        if m:
            cur = {'status': m.group(2), 'text': m.group(3), 'evidence': '', 'basis': '', 'note': '',
                   'sources': []}
            tests.append(cur)
            field = 'text'
        elif cur is not None and line.startswith('   ') and line.strip():
            st = line.strip()
            fm = re.match(r'- (Evidence|Basis|Sources|Note): ?(.*)$', st)
            if fm:
                field = fm.group(1).lower()
                if field == 'sources':
                    cur['sources'] = [x.strip().lstrip('@') for x in fm.group(2).split(',') if x.strip()]
                else:
                    cur[field] = fm.group(2)
            elif field in ('text', 'evidence', 'basis', 'note'):
                cur[field] += ' ' + st
        elif not line.strip():
            pass
        else:
            cur = None
            after.append(line)
        i += 1
    return tests, '\n'.join(after).strip()
