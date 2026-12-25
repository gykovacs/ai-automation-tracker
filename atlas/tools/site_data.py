#!/usr/bin/env python3
"""Build site/atlas.json, the data of the tracker website, from atlas.tex.

The atlas stays the single source: this script reads atlas.tex and the
per-unit reference lists in atlas/refs/ (run tools/chapterbib.py first) and writes
one JSON file with the parts, chapters, aspects (claim, example, tests, evidence,
references), chapter summaries and states of research, plus the title, subtitle
and author line (without the \\thanks note). It also copies the PDFs of the atlas's
versions into site/pdf/ when they exist, so the downloads stay in step.

Per aspect it adds 'chapter' (the label of its chapter), 'weight' (from the atlas's own
ranking in "Which reasons carry the weight", see weights()) and 'summary' (the opening
sentence of its claim, or two when the first is very short, as plain text; see summary()).
Aspects do not point to each other, so there are no links between them.

Run from atlas/:  python3 -I tools/site_data.py
"""
import html
import json
import os
import re
import shutil

TEX = 'atlas.tex'
REFS = 'refs'
OUT = os.path.join('..', 'site', 'atlas.json')
PDF_DIR = os.path.join('..', 'site', 'pdf')
# The downloadable PDF: (source PDF in atlas/, name served on the site, label, one line on what it holds).
DOWNLOADS = [
    ('atlas.pdf', 'someone-has-to-check.pdf', 'The atlas', 'All the entries along the six questions any work must answer, each limit with its example, tests and the research so far.'),
]
WEIGHTS = ['Load-bearing', 'Real but bounded', 'Delaying or warning']
APART = 'Counted apart'

CUT = re.compile(r'^\\(sub)?section(\*?)\{(.*)\}\s*$')
BIBITEM = re.compile(r'\\bibitem\[(.*?)\]\{([^}]+)\}', re.S)


# ---------------------------------------------------------------- references

def clean_tex(s):
    """Light LaTeX-to-text for bibliography entries."""
    s = re.sub(r'\\natexlab\{(.*?)\}', r'\1', s)
    s = re.sub(r'\{\\em\s+(.*?)\}', r'\1', s)
    s = re.sub(r'\\emph\{(.*?)\}', r'\1', s)
    acc = {r'\"o': 'ö', r'\"u': 'ü', r'\"a': 'ä', r"\'e": 'é', r"\'a": 'á', r"\'o": 'ó', r"\'i": 'í',
           r'\H{o}': 'ő', r'\v{L}': 'Ľ', r'\u{g}': 'ğ', r'\c{c}': 'ç', r'\`e': 'è'}
    for a, b in acc.items():
        s = s.replace('{' + a + '}', b).replace(a, b)
    s = s.replace('\\newblock', ' ').replace('\\penalty0', '').replace('~', ' ')
    s = s.replace('\\&', '&').replace('\\%', '%').replace('\\$', '$').replace('\\#', '#').replace('\\_', '_')
    s = s.replace('$\\leq$', '≤').replace('$\\geq$', '≥')
    s = re.sub(r'\\[a-zA-Z]+\s*', '', s)
    s = s.replace('{', '').replace('}', '')
    s = s.replace('``', '“').replace("''", '”').replace('---', '—').replace('--', '–')
    return re.sub(r'\s+', ' ', s).strip()


def read_refs():
    """key -> {cite: short author, year, text, url}."""
    refs = {}
    for f in sorted(os.listdir(REFS)) if os.path.isdir(REFS) else []:  # refs/ exists after chapterbib.py
        if not re.match(r'u\d+\.bbl$', f):
            continue
        body = open(os.path.join(REFS, f), encoding='utf-8').read()
        items = list(BIBITEM.finditer(body))
        for i, m in enumerate(items):
            key = m.group(2).split('@')[0]
            if key in refs:
                continue
            end = items[i + 1].start() if i + 1 < len(items) else body.find('\\end{thebibliography}')
            entry = body[m.end():end]
            label = m.group(1).strip('{}')
            lm = re.match(r'(.*?)\((.*?)\)', label, re.S)
            short, year = (lm.group(1), lm.group(2)) if lm else (label, '')
            url = ''
            dm = re.search(r'\\doi\{([^}]*)\}', entry)
            um = re.search(r'\\url\{([^}]*)\}', entry)
            if dm:
                url = 'https://doi.org/' + dm.group(1)
            elif um:
                url = um.group(1)
            entry = re.sub(r'\\doi\{([^}]*)\}', r'doi:\1', entry)
            entry = re.sub(r'\\url\{([^}]*)\}', r'\1', entry)
            url = url.replace('\\%', '%').replace('\\$', '$').replace('\\&', '&').replace('\\_', '_').replace('\\#', '#')
            refs[key] = {'cite': clean_tex(short), 'year': clean_tex(year), 'text': clean_tex(entry), 'url': url}
    return refs


# ---------------------------------------------------------------- inline text

def inline(s, refs, labels, used):
    """LaTeX paragraph text -> HTML."""
    s = re.sub(r'(?<!\\)%.*', '', s)
    while '\\testwhy{' in s:
        i = s.index('\\testwhy{'); j, depth = i + len('\\testwhy{'), 1
        while depth:
            depth += {'{': 1, '}': -1}.get(s[j], 0); j += 1
        s = s[:i] + ' \\emph{Evidence:} ' + s[i + len('\\testwhy{'):j - 1] + s[j:]
    s = re.sub(r'\\label\{[^}]*\}', '', s)
    s = re.sub(r'\\status\{[^}]*\}\s*', '', s)
    accents = {'"': {'o': 'ö', 'u': 'ü', 'a': 'ä', 'O': 'Ö', 'U': 'Ü', 'A': 'Ä', 'e': 'ë', 'i': 'ï'},
               "'": {'e': 'é', 'a': 'á', 'o': 'ó', 'i': 'í', 'u': 'ú', 'E': 'É'}, '`': {'e': 'è', 'a': 'à'},
               'H': {'o': 'ő', 'u': 'ű'}, 'c': {'c': 'ç'}, 'v': {'s': 'š', 'c': 'č', 'z': 'ž'}, '~': {'n': 'ñ'}}
    s = re.sub(r'\\([\"\'`~]|[Hcv](?=\{))\{?\\?([A-Za-z])\}?', lambda m: accents.get(m.group(1), {}).get(m.group(2), m.group(0)), s)
    holes = []

    def table(m):
        """A booktabs tabular -> an HTML table; the caption becomes the table's own caption."""
        body, cap = m.group(1), (m.group(2) or '').strip()
        rows = []
        for line in re.split(r'\\\\', re.sub(r'\\(top|mid|bottom)rule', '', body)):
            cells = [c.strip() for c in line.split('&')]
            if any(cells) and ''.join(cells).strip():
                rows.append(cells)
        if not rows:
            return ''
        def cell(c):
            c = c.replace('``', '\u201c').replace("''", '\u201d').replace('\\dag\\ ', '† ').replace('\\dag{}', '†').replace('\\dag', '†')
            return html.escape(re.sub(r'\s+', ' ', c).strip())
        th = ''.join(f'<th>{cell(c)}</th>' for c in rows[0])
        trs = ''.join('<tr>' + ''.join(f'<td>{cell(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
        capt = f'<caption>{cell(cap)}</caption>' if cap else ''
        return hole(f'<table class="status">{capt}<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>')


    def hole(x):
        holes.append(x)
        return f'\x00{len(holes) - 1}\x00'

    def cite(m, textual):
        out = []
        for k in [k.strip() for k in m.group(1).split(',') if k.strip()]:
            used.append(k)
            r = refs.get(k, {'cite': k, 'year': '', 'text': k})
            a = (f'{html.escape(r["cite"])} ({html.escape(r["year"])})' if textual
                 else f'{html.escape(r["cite"])}, {html.escape(r["year"])}')
            out.append(f'<a class="ci" href="#" data-k="{html.escape(k)}">{a}</a>')
        return hole(('; ' if not textual else ', ').join(out) if textual else '(' + '; '.join(out) + ')')

    s = re.sub(r'\\begin\{table\}.*?\\begin\{tabular\}\{[^}]*\}(.*?)\\end\{tabular\}'
               r'(?:\s*\\caption\{(.*?)\})?.*?\\end\{table\}', table, s, flags=re.S)
    s = re.sub(r'\\citep\{([^}]*)\}', lambda m: cite(m, False), s)
    s = re.sub(r'\\citet\{([^}]*)\}', lambda m: cite(m, True), s)

    def ref(m):
        lab = m.group(1)
        n = labels.get(lab)
        return hole(f'<a href="#chapter-{n}">{n}</a>' if n else '?')

    s = re.sub(r'\\ref\{([^}]*)\}', ref, s)
    for env, tag in (('itemize', 'ul'), ('enumerate', 'ol')):
        s = s.replace('\\begin{' + env + '}', hole(f'<{tag}>')).replace('\\end{' + env + '}', hole(f'</li></{tag}>'))
    s = re.sub(r'\\item\s', lambda m: hole('</li><li>'), s)
    s = s.replace('\\$', hole('$')).replace('\\%', '%').replace('\\#', '#').replace('\\_', '_')
    s = s.replace('\\textless{}', hole('&lt;'))
    s = s.replace('\\&', hole('&amp;'))
    s = html.escape(s, quote=False)
    math = {r'\varepsilon': 'ε', r'\tau': 'τ', r'\leq': '≤', r'\geq': '≥', r'\times': '×'}

    def m_(m):
        t = m.group(1)
        for a, b in math.items():
            t = t.replace(a, b)
        t = re.sub(r'\\[a-zA-Z]+', '', t).replace('{', '').replace('}', '')
        return f'<i>{t}</i>'

    s = re.sub(r'\$([^$]*)\$', m_, s)
    s = s.replace('\\dag{}', '†').replace('\\dag\\ ', '† ').replace('\\dag', '†').replace('\\H{o}', 'ő')
    s = s.replace('``', '“').replace("''", '”').replace('`', '‘').replace("'", '’')
    s = s.replace('---', '—').replace('--', '–').replace('~', '\u00a0').replace('\\\\', ' ')
    s = s.replace('\\noindent', '').replace('\\ ', ' ')
    s = s.replace('\\testsdone', '')
    s = re.sub(r'\\tests\[([^\]]*)\]\s*', r'<strong>Tests: what would show \1.</strong> ', s)
    s = re.sub(r'\\tests\b\s*', '<strong>Tests: what would show the way open for AI.</strong> ', s)
    s = re.sub(r'\\example\b\s*', '<strong>Example.</strong> ', s)
    s = re.sub(r'\\evidence\b\s*', '<strong>Research so far.</strong> ', s)
    for _ in range(3):
        s = re.sub(r'\\emph\{([^{}]*)\}', r'<em>\1</em>', s)
        s = re.sub(r'\\textbf\{([^{}]*)\}', r'<strong>\1</strong>', s)
        s = re.sub(r'\\textit\{([^{}]*)\}', r'<em>\1</em>', s)
    s = re.sub(r'\\paragraph\{([^{}]*)\}', r'<strong>\1</strong>', s)
    left = re.findall(r'\\[a-zA-Z]+', s)
    if left:
        raise SystemExit(f'unconverted LaTeX {set(left)} in: {s[:200]}')
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub('\x00(\\d+)\x00', lambda m: holes[int(m.group(1))], s)
    s = re.sub(r'<(ul|ol)>\s*</li>', r'<\1>', s)
    return s


def paragraphs(text, refs, labels, used):
    return [inline(p, refs, labels, used) for p in re.split(r'\n\s*\n', text) if p.strip()]


def items(text, refs, labels, used):
    body = re.search(r'\\begin\{itemize\}(.*?)\\end\{itemize\}', text, re.S)
    if not body:
        return [], text
    parts = [p for p in re.split(r'\\item\s', body.group(1)) if p.strip()]
    return [inline(p, refs, labels, used) for p in parts], text[:body.start()] + text[body.end():]


STATUS = re.compile(r'\\status\{([^}]*)\}')


def raw_items(text):
    body = re.search(r'\\begin\{itemize\}(.*?)\\end\{itemize\}', text, re.S)
    return [p for p in re.split(r'\\item\s', body.group(1)) if p.strip()] if body else []


def aspect(title, text, refs, labels):
    """Split an aspect into claim, example, tests and evidence."""
    used = []
    src = re.search(r'\\limitsource(?:\[(\w+)\])?\{([^}]*)\}', text)
    text = re.sub(r'\\limitsource(?:\[\w+\])?\{[^}]*\}', '', text, count=1)
    marks = {k: text.find('\\' + k) for k in ('example', 'tests', 'evidence')}
    order = sorted((v, k) for k, v in marks.items() if v >= 0)
    seg = {'claim': text[:order[0][0]] if order else text}
    for i, (pos, k) in enumerate(order):
        end = order[i + 1][0] if i + 1 < len(order) else len(text)
        seg[k] = text[pos + len(k) + 1:end]
        if k == 'tests' and text[pos + len(k) + 1:pos + len(k) + 2] == '[':
            close = text.index(']', pos)
            seg['tests_head'] = text[pos + len(k) + 2:close]
            seg[k] = text[close + 1:end]
    out = {'title': inline(title, refs, labels, used), 'claim': paragraphs(seg['claim'], refs, labels, used)}
    if 'example' in seg:
        out['example'] = paragraphs(seg['example'], refs, labels, used)
    if 'tests' in seg:
        tests, rest = items(seg['tests'], refs, labels, used)
        out['status'] = [STATUS.sub(r'\1', re.match(r'\s*(\\status\{[^}]*\})?', t).group(0)).strip() or 'not yet assessed'
                         for t in raw_items(seg['tests'])]
        out['tests'] = tests
        out['tests_head'] = 'Tests: what would show ' + seg.get('tests_head', 'the way open for AI')
        r = rest.replace('\\testsdone', '').strip()
        if r.startswith('(') and r.endswith(')') and '\n\n' not in r:
            out['tests_qual'] = inline(r[1:-1], refs, labels, used)
        elif r:
            out['tests_note'] = paragraphs(rest, refs, labels, used)
    if 'evidence' in seg:
        out['evidence'] = paragraphs(seg['evidence'], refs, labels, used)
    out['refs'] = list(dict.fromkeys(used))
    out['dag'] = '†' in out['title']
    if src:
        out['source'] = src.group(2)
        out['ai'] = src.group(1) == 'ai'
    out['cap'] = [t.lstrip().startswith('†') for t in out.get('tests', [])]
    out['_rawtitle'] = title
    out['summary'] = summary(out['claim'])
    return out


SENT = re.compile(r'(.+?[.?!][”’)]?)(?=\s+[A-Z“‘(])', re.S)


def summary(claim, short=90, cap=300):
    """The opening sentence of the claim as plain text (two when the first is under `short` characters)."""
    t = html.unescape(re.sub(r'<[^>]+>', '', claim[0] if claim else ''))
    t = re.sub(r'\s+', ' ', t).strip()
    out, rest = '', t
    while rest and (not out or len(out) < short):
        m = SENT.match(rest)
        s = m.group(1) if m else rest
        out = (out + ' ' + s).strip()
        rest = rest[len(s):].strip()
    if len(out) > cap:
        out = out[:cap].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    return out


# ---------------------------------------------------------------- titles, weights

def braced(s, i):
    """s[i] == '{': return (content, index after the closing brace)."""
    j, depth = i + 1, 1
    while j < len(s) and depth:
        depth += {'{': 1, '}': -1}.get(s[j], 0)
        j += 1
    return s[i + 1:j - 1], j


def emphs(s):
    """Contents of every \\emph{...} in raw LaTeX, nested braces allowed."""
    out, i = [], 0
    while True:
        i = s.find('\\emph{', i)
        if i < 0:
            return out
        c, i = braced(s, i + len('\\emph'))
        out.append(c)


def norm(t):
    """A title in LaTeX or HTML -> a key for case-insensitive exact matching; a trailing dagger is ignored."""
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'\\dag(\{\})?', '', t).replace('†', '')
    t = t.replace('’', "'").replace('‘', "'").replace('``', '"').replace("''", '"').replace('“', '"').replace('”', '"')
    t = t.replace('~', ' ').replace('\\ ', ' ')
    return re.sub(r'\s+', ' ', t).strip().rstrip('.').strip().lower()


def weights(tex, chapters, order):
    """Weight of each aspect from the itemize of "Which reasons carry the weight".

    Each item opens with \\textbf{Name.} and names chapters by \\ref{label} (a range
    \\ref{a}--\\ref{b} covers every chapter between, in the order of the atlas) and
    sometimes single aspects by \\emph{Exact Title}. An aspect gets the weight of the item
    that names it by title; otherwise that of the item naming its chapter. When one chapter
    is named by two items and one of them names only a single aspect of it by title (as
    with "One setting of caution ..."), the other item gives the rest of the chapter.

    The section sits in the chapter that combines the reasons; an item that names it as
    "(this chapter)" speaks of "the single pool of attention and the hurdles that grow with
    activity". Rule: aspects of that chapter whose titles mention "pool" or "grow" take that
    item's weight; its other aspects are "Real but bounded". Chapters named by no item
    (the pay claims and the bets on capability, which the atlas counts apart) get
    "Counted apart". Returns {id(aspect): weight}, a report dict.
    """
    m = re.search(r'\\subsection\*\{Which reasons carry the weight\}(.*?)(?=\\subsection|\\section)', tex, re.S)
    out, report = {}, {}
    if not m:
        print('warning: section "Which reasons carry the weight" not found; no weights')
        return out, report
    sec = m.group(1)
    body = re.search(r'\\begin\{itemize\}(.*?)\\end\{itemize\}', sec, re.S)
    blocks = [b for b in re.split(r'\\item\s', body.group(1)) if b.strip()] if body else []
    by_label = {}
    for c in chapters:
        for lab in c.get('labels', []):
            by_label[lab] = c
    titles = {norm(a['_rawtitle']): (c, a) for c in chapters for a in c['aspects']}
    named = {}       # chapter id -> list of (block index, names an aspect of it by title)
    direct = {}      # aspect id -> block index
    this_ch = []     # block indices that say "(this chapter)"
    names = []
    for bi, b in enumerate(blocks):
        nm = re.match(r'\s*\\textbf\{([^}]*)\}', b)
        name = nm.group(1).strip().rstrip('.') if nm else f'Group {bi + 1}'
        names.append(name)
        labs = []
        for r in re.finditer(r'\\ref\{([^}]*)\}(?:\s*--\s*~?\\ref\{([^}]*)\})?', b):
            a, z = r.group(1), r.group(2)
            if z and a in order and z in order:
                labs += order[order.index(a):order.index(z) + 1]
            else:
                labs += [x for x in (a, z) if x]
        hit_ch = set()
        for e in emphs(b):
            if norm(e) in titles:
                c, a = titles[norm(e)]
                direct[id(a)] = bi
                hit_ch.add(id(c))
        # "Chapter~\ref{x}, \emph{...}": the item points at one aspect of x, even if the title no longer matches
        for r in re.finditer(r'\\ref\{([^}]*)\}\s*,\s*\\emph\{', b):
            c = by_label.get(r.group(1))
            if c is not None:
                hit_ch.add(id(c))
                e, _ = braced(b, r.end() - 1)
                if norm(e) not in titles:
                    print(f'warning: weight item "{name}" names an aspect not found by title: {e}')
        for lab in labs:
            c = by_label.get(lab)
            if c is not None:
                named.setdefault(id(c), []).append((bi, id(c) in hit_ch))
        if '(this chapter)' in b:
            this_ch.append(bi)
    # the chapter that holds the section: the last chapter starting before it
    pos = m.start()
    starts = [(c['_pos'], c) for c in chapters if c.get('_pos') is not None and c['_pos'] < pos]
    home = max(starts, key=lambda x: x[0])[1] if starts else None
    bounded = WEIGHTS.index('Real but bounded') if len(names) > 1 else 0
    if home is not None and this_ch:
        for kw in ('pool', 'grow'):
            if not any(re.search(kw, a['_rawtitle'], re.I) for a in home['aspects'] if id(a) not in direct) \
                    and not (kw == 'pool' and any(id(a) in direct and direct[id(a)] in this_ch for a in home['aspects'])):
                print(f'warning: no aspect title in "{home["title"]}" mentions "{kw}"; name it by \\emph{{title}} in the weight item')
    for c in chapters:
        if c['kind'] != 'chapter':
            continue
        opts = named.get(id(c), [])
        plain_opts = [bi for bi, partial in opts if not partial] or [bi for bi, _ in opts]
        for a in c['aspects']:
            if id(a) in direct:
                w = names[direct[id(a)]]
            elif c is home and this_ch:
                w = names[this_ch[0]] if re.search(r'pool|grow', a['_rawtitle'], re.I) else names[bounded]
            elif plain_opts:
                w = names[plain_opts[0]]
            else:
                w = APART
            out[id(a)] = w
            report[w] = report.get(w, 0) + 1
    return out, report


SITE_NAME = 'AI Automation Tracker'
REPO_URL = 'https://github.com/gykovacs/ai-automation-tracker'   # where readers propose changes   # the site's own name; the atlas's title comes from the tex


def head_fields(tex):
    """Title, subtitle, author name, email and draft date from the preamble."""
    out = {}
    i = tex.find('\\title{')
    if i >= 0:
        t, _ = braced(tex, i + len('\\title'))
        if '\\\\' in t:
            a, b = t.split('\\\\', 1)
        elif ': ' in t:
            a, b = t.split(': ', 1)
        else:
            a, b = t, ''
        out['title'] = re.sub(r'\s+', ' ', a).strip().rstrip(':').strip()
        b = re.sub(r'^\s*\[[^\]]*\]', '', b)
        b = re.sub(r'\\(large|Large|normalsize|small)\b\s*', '', b)
        out['subtitle'] = re.sub(r'\s+', ' ', b).strip()
    i = tex.find('\\author{')
    if i >= 0:
        t, _ = braced(tex, i + len('\\author'))
        thanks = ''
        while '\\thanks{' in t:
            k = t.index('\\thanks{')
            c, j = braced(t, k + len('\\thanks'))
            thanks += ' ' + c
            t = t[:k] + t[j:]
        mail = re.search(r'[\w.+-]+@[\w-]+(\.[\w-]+)+', t + ' ' + thanks)
        t = re.sub(r'\\(texttt|href|url)\{[^}]*\}(\{[^}]*\})?', '', t)
        t = re.sub(r'\\(and|\\)', ',', t)
        t = re.sub(r'[\w.+-]+@[\w-]+(\.[\w-]+)+', '', t)
        t = re.sub(r'\\[a-zA-Z]+', '', t).replace('{', '').replace('}', '')
        out['author'] = re.sub(r'\s+', ' ', t).strip(' ,')
        if mail:
            out['email'] = mail.group(0)
        dm = re.search(r'Draft of ([^.]*)\.', thanks)
        if dm:
            out['date'] = re.sub(r'\s+', ' ', dm.group(1)).strip()
    return out


def copy_pdfs():
    """Copy the atlas's PDFs into site/pdf/ (when present); return the download list for the page."""
    os.makedirs(PDF_DIR, exist_ok=True)
    out = []
    for f, served, name, how in DOWNLOADS:
        dst = os.path.join(PDF_DIR, served)
        ok = os.path.exists(f)
        if ok:
            if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(f) or os.path.getsize(dst) != os.path.getsize(f):
                shutil.copy2(f, dst)
        elif os.path.exists(dst):
            ok = True
        out.append({'file': 'pdf/' + served, 'name': name, 'how': how, 'present': ok,
                    'kb': os.path.getsize(dst) // 1024 if ok else 0})
    return out


# ---------------------------------------------------------------- structure

def build_doc(with_pdfs=True):
    """Parse atlas.tex into the site's data (also used by figures.py)."""
    lines = open(TEX, encoding='utf-8').read().split('\n')
    # the list of updates (build.py writes it between two marker comments) is not part of the text
    ub = next(i for i, l in enumerate(lines) if l.startswith('% UPDATES-BEGIN'))
    ue = next(i for i, l in enumerate(lines) if l.startswith('% UPDATES-END'))
    ulines, lines = lines[ub:ue + 1], lines[:ub] + lines[ue + 1:]
    start = next(i for i, l in enumerate(lines) if l.startswith('\\begin{abstract}'))
    end = next(i for i, l in enumerate(lines) if l.startswith('\\end{document}'))
    abstract_end = next(i for i, l in enumerate(lines) if l.startswith('\\end{abstract}'))
    body = lines[abstract_end + 1:end]
    refs = read_refs()

    # chapter numbers for \ref
    labels, n, last = {}, 0, None
    for l in body:
        m = CUT.match(l.strip())
        if m and not m.group(1) and not m.group(2):
            n += 1
            last = n
        if last and l.strip().startswith('\\label{'):
            for lab in re.findall(r'\\label\{([^}]*)\}', l):
                labels[lab] = last

    skip = re.compile(r'^\\(clearpage|setcounter|tableofcontents|refsontrue|addcontentsline|label|partring)\b')
    ring = ''
    tex = '\n'.join(lines)
    doc = {'site': SITE_NAME, 'repo': REPO_URL, 'title': 'Someone Has to Check', 'subtitle': 'An Atlas of How AI Changes Work',
           'date': '20 December 2026', 'abstract': [], 'chapters': [], 'parts': []}
    doc.update(head_fields(tex))
    offs, o = [], len('\n'.join(lines[:abstract_end + 1])) + 1
    for l in body:
        offs.append(o)
        o += len(l) + 1
    used = []
    doc['updates'] = []
    for l in ulines:
        if l.startswith('\\update{'):
            d, j = braced(l, len('\\update'))
            k, j = braced(l, j)
            t, _ = braced(l, j)
            doc['updates'].append({'date': d, 'kind': k, 'html': inline(t, refs, labels, used)})
    doc['abstract'] = paragraphs('\n'.join(lines[start + 1:abstract_end]), refs, labels, used)

    chapters, cur, sub, buf = [], None, None, []
    part = ''
    number = 0

    def flush():
        text = '\n'.join(buf)
        if cur is None:
            if doc['parts'] and text.strip() and 'intro' not in doc['parts'][-1]:
                doc['parts'][-1]['intro'] = paragraphs(text, refs, labels, used)
            return
        if sub is None:
            u = []
            cur['intro'] = paragraphs(text, refs, labels, u)
            cur['intro_refs'] = list(dict.fromkeys(u))
        elif sub[1]:  # starred: summary or state of research
            u = []
            key = ('stands' if sub[0] == 'Where the chapter stands'
                   else 'research' if sub[0].startswith('State') or sub[0] == 'Where the ideas come from' else None)
            block = {'title': sub[0], 'text': paragraphs(text, refs, labels, u), 'refs': list(dict.fromkeys(u))}
            if key:
                cur[key] = block
            else:
                cur.setdefault('other', []).append(block)
        else:
            cur['aspects'].append(aspect(sub[0], text, refs, labels))

    for li, l in enumerate(body):
        if skip.match(l.strip()):
            if l.strip().startswith('\\partring{'):
                ring = l.strip()[len('\\partring{'):-1]
            if cur is not None and sub is None and l.strip().startswith('\\label{'):
                cur.setdefault('labels', []).extend(re.findall(r'\\label\{([^}]*)\}', l))
            continue
        m = CUT.match(l.strip())
        if m:
            flush()
            buf = []
            is_sub, starred, title = m.groups()
            if is_sub:
                sub = (title, bool(starred))
                continue
            sub = None
            if starred and title.startswith('Part '):
                part = title
                pm = re.match(r'Part ([IVX]+)\. (.*)', title)
                doc['parts'].append({'id': pm.group(1), 'title': pm.group(2), 'ring': ring})
                cur = None
                continue
            if starred:
                slug = ('introduction' if title == 'Introduction' else 'reading' if title == 'How to read the atlas' else 'conclusion' if title in ('Conclusion', 'Where this leads')
                        else 'coda' if title.startswith('Coda') else 'note')
                cur = {'n': None, 'slug': slug, 'title': re.sub(r"^(Coda|Author's note): ", '', title), 'part': '',
                       'kind': slug, 'aspects': []}
                part = ''
            else:
                number += 1
                pm = re.match(r'Part ([IVX]+)\.', part)
                cur = {'n': number, 'slug': f'chapter-{number}', 'title': title,
                       'part': pm.group(1) if pm else '', 'kind': 'chapter', 'aspects': [], '_pos': offs[li]}
            chapters.append(cur)
            continue
        if cur is not None or (part and doc['parts']):
            buf.append(l)
    flush()
    # chapter label, weight and pointers per aspect
    order = [c['labels'][0] for c in chapters if c.get('labels')]
    for c in chapters:
        c['label'] = (c.get('labels') or [''])[0]
    wmap, wcount = weights(tex, chapters, order)
    for c in chapters:
        for a in c['aspects']:
            a['chapter'] = c['label']
            a['weight'] = wmap.get(id(a), APART)
            del a['_rawtitle']
        c.pop('_pos', None)
        c.pop('labels', None)
    doc['weights'] = WEIGHTS + [APART]
    doc['downloads'] = copy_pdfs() if with_pdfs else []
    doc['chapters'] = chapters
    cited = sorted({k for c in chapters for a in c['aspects'] for k in a['refs']}
                   | {k for c in chapters for k in c.get('intro_refs', [])}
                   | {k for c in chapters for b in ('stands', 'research') for k in c.get(b, {}).get('refs', [])}
                   | {k for c in chapters for b in c.get('other', []) for k in b['refs']})
    doc['refs'] = {k: refs[k] for k in cited if k in refs}
    return doc, wcount, [k for k in cited if k not in refs]


def main():
    doc, wcount, missing = build_doc()
    chapters = doc['chapters']
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, separators=(',', ':'))
    na = sum(len(c['aspects']) for c in chapters)
    nt = sum(len(a.get('tests', [])) for c in chapters for a in c['aspects'])
    print(f'{len(chapters)} chapters, {na} aspects, {nt} tests, {len(doc["refs"])} works; '
          f'missing refs: {missing}; {os.path.getsize(OUT)//1024} KB')
    print(f'title: {doc["title"]} / {doc["subtitle"]}; author: {doc.get("author")} {doc.get("email", "")}')
    print('weights:', {w: wcount.get(w, 0) for w in doc['weights']}, ';',
          'pdfs:', [d['file'] for d in doc['downloads'] if d['present']])


if __name__ == '__main__':
    main()
