"""Write fig/figures.tex: the TikZ figures of the PDF, drawn from the same data as the site.

  python3 -I tools/figures.py        # run after build.py, before pdflatex

It parses atlas.tex with site_data.build_doc(), so the figures and the site show the same
statuses, sources and weights. The preamble reads fig/figures.tex if it exists and defines:

  \\atlasmap              full-page map: every entry a hexagon, striped by the status of its tests
  \\testledger            every test as one square, a row per chapter, grouped by part
  \\coverart              a band of all entries as hexagons, for the title page
  \\axesgrid              every entry by question (row) and level (column), coloured by trend (src/axes.yaml)
  \\partfig@<I..VII>      the ledger rows of one part, for its opening page
  \\chapfig@<n>           one row per entry of chapter n, one square per test
  \\entryglyph@<n>.<k>    the striped hexagon of entry k of chapter n, for its heading
  \\entrymarks@<n>.<k>    the test squares of that entry, for its source line
  \\tally@<status>        the number of tests with that status

Colours come from the template (stmet, stpart, stnot, stunt, stuntl, ink, soft, rulec).
"""
import html
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_data  # noqa: E402
import axes  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fig', 'figures.tex')
STK = ['met', 'partly met', 'not met', 'untested']
FILL = {'met': 'fill=stmet', 'partly met': 'fill=stpart', 'not met': 'fill=stnot',
        'untested': 'fill=stunt, pattern=north east lines, pattern color=stuntl'}
ORD = {s: i for i, s in enumerate(STK)}
WSCALE = {'Load-bearing': 1, 'Real but bounded': .86, 'Delaying or warning': .74, 'Counted apart': .64}


def tex(s):
    """HTML title from atlas.json -> TeX text."""
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('†', '').strip()
    s = re.sub(r'([&%$#_{}])', r'\\\1', s)
    return s.replace('’', "'").replace('‘', '`').replace('–', '--').replace('—', '---')


def hatch(clip, x0, y0, x1, y1, step=.075):
    """An untested fill: the light tone with 45-degree lines, drawn as lines (not a TikZ pattern, which
    converts to one image tile per cell in SVG)."""
    segs, k = [], x0 - (y1 - y0)
    while k < x1:
        segs.append(f'({f(k)},{f(y0)}) -- ({f(k + y1 - y0)},{f(y1)})')
        k += step
    return (f'\\begin{{scope}}\\clip {clip};\\path[fill=stunt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});'
            f'\\draw[stuntl, line width=.3pt] {" ".join(segs)};\\end{{scope}}')


def nohyph(s):
    """Each word in an \\mbox, so narrow labels break between words only."""
    return ' '.join('\\mbox{%s}' % w for w in s.split())


def f(x):
    return f'{x:.3f}'.rstrip('0').rstrip('.')


def hexpath(cx, cy, r):
    pts = [(cx + r * math.cos(math.radians(60 * k - 90)), cy + r * math.sin(math.radians(60 * k - 90))) for k in range(6)]
    return ' -- '.join(f'({f(x)},{f(y)})' for x, y in pts) + ' -- cycle'


def hexagon(a, cx, cy, r, outline='hexline', lw=.35, badge=True):
    """One entry: a hexagon split into vertical stripes, one per test, in status order."""
    st = sorted(a['status'], key=lambda s: ORD.get(s, 3))
    path = hexpath(cx, cy, r)
    w = math.sqrt(3) * r
    out = ['\\begin{scope}', f'\\clip {path};']
    if not st:
        out.append(hatch(path, cx - w / 2, cy - r, cx + w / 2, cy + r, r * .3))
    x = cx - w / 2
    for s in STK:
        k = st.count(s)
        if not k:
            continue
        dx = w * k / len(st)
        rect = f'({f(x)},{f(cy - r)}) rectangle ({f(x + dx)},{f(cy + r)})'
        out.append(hatch(rect, x, cy - r, x + dx, cy + r, r * .3) if s == 'untested' else f'\\path[{FILL[s]}] {rect};')
        x += dx
    # a thin paper-coloured gap between stripes
    cum = 0
    for s in STK[:-1]:
        cum += st.count(s)
        if 0 < cum < len(st):
            xx = cx - w / 2 + w * cum / len(st)
            out.append(f'\\draw[paper, line width=.5pt] ({f(xx)},{f(cy - r)}) -- ({f(xx)},{f(cy + r)});')
    out.append('\\end{scope}')
    out.append(f'\\draw[{outline}, line width={lw}pt, line join=round] {path};')
    if a.get('dag') and badge:
        out.append(f'\\node[circle, fill=paper, draw=ink, line width=.3pt, inner sep=0pt, minimum size={f(r * .62)}cm, '
                   f'font=\\sffamily\\fontsize{{{f(r * 9)}}}{{{f(r * 9)}}}\\selectfont] at ({f(cx + r * .62)},{f(cy + r * .62)}) {{\\dag}};')
    return '\n'.join(out)


def squares(a_tests, x0, y0, s=.2, gap=.055, sort=True):
    """One square per test, left to right; a capability test (dagger) has a dot in its centre."""
    tl = sorted(a_tests, key=lambda t: (ORD.get(t[0], 3), not t[1])) if sort else a_tests
    out = []
    for i, (st, cap) in enumerate(tl):
        x = x0 + i * (s + gap)
        rect = f'[rounded corners=.6pt] ({f(x)},{f(y0)}) rectangle ({f(x + s)},{f(y0 + s)})'
        out.append(hatch(rect, x, y0, x + s, y0 + s, s * .3) if st == 'untested' else f'\\path[{FILL[st]}] {rect};')
        if cap:
            out.append(f'\\fill[{"ink" if st == "untested" else "dotc"}] ({f(x + s / 2)},{f(y0 + s / 2)}) circle ({f(s * .17)});')
    return out


def tests_of(a):
    return list(zip(a['status'], a.get('cap') or [False] * len(a['status'])))


def spiral(n):
    dirs = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]
    out = [(0, 0)]
    k = 1
    while len(out) < n:
        ring, q, r = [], -k, k
        for i in range(6):
            for _ in range(k):
                ring.append((q, r))
                q += dirs[i][0]
                r += dirs[i][1]
        m = min(n - len(out), len(ring))
        if m == len(ring):
            out += ring
        else:
            used = set()
            for i in range(m):
                x = round(i * len(ring) / m) % len(ring)
                while x in used:
                    x = (x + 1) % len(ring)
                used.add(x)
                out.append(ring[x])
        k += 1
    return out[:n]


def cluster(items, r):
    """Hex cells of a chapter, as offsets from the cluster's top-left corner; returns cells, width, height."""
    hw = math.sqrt(3) * r
    cells = [(hw * (q + rr / 2), -1.5 * r * rr) for q, rr in spiral(len(items))]
    xs, ys = [c[0] for c in cells], [c[1] for c in cells]
    x0, y1 = min(xs) - hw / 2, max(ys) + r
    return [(x - x0, y - y1) for x, y in cells], max(xs) + hw / 2 - x0, y1 - (min(ys) - r)


def groups(doc):
    """Parts grouped by ring, in order: [(ring or None, [parts])]. Consecutive parts without a ring form one group."""
    out = []
    for p in doc['parts']:
        ring = p.get('ring') or None
        if out and out[-1][0] == ring:
            out[-1][1].append(p)
        else:
            out.append((ring, [p]))
    return out


def atlas_map(doc):
    """A band per ring, its name above; in a band, parts flow left to right, each a heading over its chapters' clusters."""
    r, gapx, gapp, width, slot0 = .3, .3, .5, 17.2, 2.4
    out = ['\\begin{tikzpicture}[x=1cm, y=1cm]']
    y = 0
    for ring, parts in groups(doc):
        blocks = []
        for p in parts:
            chs = [c for c in doc['chapters'] if c['part'] == p['id'] and c['aspects']]
            if not chs:
                continue
            cl = []
            for c in chs:
                cells, w, h = cluster(c['aspects'], r)
                cl.append((c, cells, max(w, slot0), w, h))
            cw = sum(sl for _, _, sl, _, _ in cl) + gapx * (len(cl) - 1)
            hw = .2 * len(p['id']) + .155 * len(p['title']) + .3   # rough width of the heading
            blocks.append((p, cl, max(cw, hw), max(h for *_, h in cl)))
        if not blocks:
            continue
        if ring:
            chs = [c for p in parts for c in doc['chapters'] if c['part'] == p['id']]
            n_e = sum(len(c['aspects']) for c in chs)
            n_t = sum(len(a['status']) for c in chs for a in c['aspects'])
            out.append(f'\\node[anchor=north west, inner sep=0pt] at (0,{f(y)}) {{{{\\rmfamily\\itshape\\large\\color{{ink}} {tex(ring)}}}'
                       f'\\quad{{\\sffamily\\scriptsize\\color{{soft}}\\MakeUppercase{{{n_e} entries\\enspace{n_t} tests}}}}}};')
            y -= .75
        x, lineh, top, hy = 0, 0, y, .5
        for p, cl, bw, h in blocks:
            if x > 0 and x + bw > width:
                top -= lineh
                x, lineh = 0, 0
            out.append(f'\\node[anchor=north west, inner sep=0pt, font=\\sffamily\\footnotesize] at ({f(x)},{f(top)}) '
                       f'{{{{\\bfseries\\color{{accent}}{p["id"]}}}\\enspace{{\\color{{ink}}{nohyph(tex(p["title"]))}}}}};')
            cx0 = x
            for c, cells, slot, w, ch in cl:
                ox = cx0 + (slot - w) / 2
                for a, (hx, hyy) in zip(c['aspects'], cells):
                    out.append(hexagon(a, ox + hx, top - hy + hyy, r * .94 * WSCALE.get(a.get('weight'), .64)))
                out.append(f'\\node[anchor=north, text width={f(slot)}cm, align=center, inner sep=0pt, font=\\sffamily\\scriptsize, '
                           f'text=soft] at ({f(cx0 + slot / 2)},{f(top - hy - ch - .14)}) {{{{\\bfseries\\color{{ink}}{c["n"]}}}\\enspace {nohyph(tex(c["title"]))}}};')
                cx0 += slot + gapx
            lineh = max(lineh, hy + h + 1.45)
            x += bw + gapp
        y = top - lineh
        out.append(f'\\draw[rulec, line width=.4pt] (0,{f(y + .25)}) -- ({f(width)},{f(y + .25)});')
        y -= .3
    out.append('\\end{tikzpicture}')
    return '\n'.join(out)


def ledger_rows(chs, s=.2, gap=.055, labw=7.2, rowh=.36, numw=.55):
    out, y = [], 0
    for c in chs:
        tl = [t for a in c['aspects'] for t in tests_of(a)]
        out.append(f'\\node[anchor=base west, inner sep=0pt, font=\\sffamily\\footnotesize, text=ink] at (0,{f(y + .04)}) {{\\bfseries {c["n"]}}};')
        out.append(f'\\node[anchor=base west, inner sep=0pt, font=\\sffamily\\footnotesize, text=ink] at ({f(numw)},{f(y + .04)}) {{{tex(c["title"])}}};')
        out += squares(tl, labw, y, s, gap)
        out.append(f'\\node[anchor=base west, inner sep=0pt, font=\\sffamily\\scriptsize, text=soft] at ({f(labw + len(tl) * (s + gap) + .1)},{f(y + .04)}) {{{len(tl)}}};')
        y -= rowh
    return out, y


def test_ledger(doc):
    out = ['\\begin{tikzpicture}[x=1cm, y=1cm]']
    y = 0
    for p in doc['parts']:
        chs = [c for c in doc['chapters'] if c['part'] == p['id'] and c['aspects']]
        if not chs:
            continue
        out.append(f'\\node[anchor=base west, inner sep=0pt, font=\\sffamily\\scriptsize\\bfseries, text=accent] at (0,{f(y)}) '
                   f'{{\\MakeUppercase{{Part {p["id"]}}}\\quad\\textcolor{{soft}}{{\\mdseries {tex(p["title"])}}}}};')
        y -= .42
        rows, dy = ledger_rows(chs)
        out.append(f'\\begin{{scope}}[shift={{(0,{f(y)})}}]')
        out += rows
        out.append('\\end{scope}')
        y += dy - .22
    out.append('\\end{tikzpicture}')
    return '\n'.join(out)


def part_fig(doc, pid):
    chs = [c for c in doc['chapters'] if c['part'] == pid and c['aspects']]
    if not chs:
        return ''
    rows, _ = ledger_rows(chs)
    return '\\begin{tikzpicture}[x=1cm, y=1cm]\n' + '\n'.join(rows) + '\n\\end{tikzpicture}'


def chap_fig(c):
    """One row per entry: its glyph, its title, one square per test (in the atlas's order: a, b, c...)."""
    out = ['\\begin{tikzpicture}[x=1cm, y=1cm]']
    y, labw = 0, 9.4
    for j, a in enumerate(c['aspects']):
        out.append(hexagon(a, .17, y + .1, .17, lw=.3, badge=False))
        out.append(f'\\node[anchor=base west, inner sep=0pt, font=\\sffamily\\footnotesize, text=soft] at (.55,{f(y + .03)}) '
                   f'{{{c["n"]}.{j + 1}}};')
        dag = '\\,\\dag' if a.get('dag') else ''
        out.append(f'\\node[anchor=base west, inner sep=0pt, font=\\sffamily\\footnotesize, text=ink, text width={f(labw - 1.6)}cm] '
                   f'at (1.3,{f(y + .03)}) {{{tex(a["title"])}{dag}}};')
        tl = tests_of(a)
        for k, (st, cap) in enumerate(tl):
            x = labw + k * .62
            out += squares([(st, cap)], x, y, .2, 0, sort=False)
            out.append(f'\\node[anchor=base west, inner sep=0pt, font=\\sffamily\\scriptsize, text=soft] at ({f(x + .27)},{f(y + .03)}) {{{"abcdefgh"[k]}}};')
        lines = 1 + max(0, len(a['title']) - 4) // 52   # titles wrap after about 52 to 56 characters in this width
        y -= .46 + (lines - 1) * .34
    out.append('\\end{tikzpicture}')
    return '\n'.join(out)


def cover(doc):
    """All entries in reading order, in a honeycomb band."""
    items = [a for c in doc['chapters'] for a in c['aspects']]
    r, cols = .36, 19
    hw = math.sqrt(3) * r
    out = ['\\begin{tikzpicture}[x=1cm, y=1cm]']
    for i, a in enumerate(items):
        row, col = divmod(i, cols)
        cx = col * hw + (hw / 2 if row % 2 else 0)
        out.append(hexagon(a, cx, -row * 1.5 * r, r * .93, lw=.3, badge=False))
    out.append('\\end{tikzpicture}')
    return '\n'.join(out)


TRFILL = {'grows': 'trgrows', 'fixed': 'trfixed', 'falls': 'trfalls'}
TRTEXT = {'grows': 'trgtext', 'fixed': 'trftext', 'falls': 'trltext'}
TRGLYPH = {'grows': '$\\uparrow$', 'fixed': '$\\rightarrow$', 'falls': '$\\downarrow$'}


def axes_grid(doc, mode='trend'):
    """The six questions as rows and the six levels as columns; each entry a hexagon coloured by its trend, or
    (mode='status') split into one stripe per test, coloured by status, as on the old map."""
    E = [e for e in axes.load(doc) if e['type'] == 'need']
    r, labw, colw, top = .26, 3.55, 2.2, 0
    hw = math.sqrt(3) * r
    width = labw + colw * len(axes.LEVELS)
    out = ['\\begin{tikzpicture}[x=1cm, y=1cm]']
    # column heads: a circle that grows with scope, the level's name and a gloss
    for k, (lid, name, gloss) in enumerate(axes.LEVELS):
        cx = labw + colw * (k + .5)
        out.append(f'\\draw[soft, line width=.5pt] ({f(cx)},{f(top - .32)}) circle ({f(.06 + .032 * k)});')
        out.append(f'\\node[anchor=north, inner sep=0pt, align=center, text width={f(colw)}cm, font=\\sffamily] at ({f(cx)},{f(top - .62)}) '
                   f'{{{{\\bfseries\\fontsize{{7.6}}{{9}}\\selectfont\\color{{ink}}{nohyph(tex(name))}}}\\\\[1pt]{{\\fontsize{{6.5}}{{7.5}}\\selectfont\\color{{soft}}{nohyph(tex(gloss))}}}}};')
    y = top - 2.35
    order = {'grows': 0, 'fixed': 1, 'falls': 2}
    for qid, label, sub, ring in axes.ROWS:
        cells = {lid: sorted([e for e in E if e['q6'] == qid and e['level6'] == lid], key=lambda e: (order[e['trend']], e['n']))
                 for lid, _, _ in axes.LEVELS}
        def rows_of(n):
            if n <= 4:
                return [n] if n else []
            per = math.ceil(n / 2)
            return [per, n - per]
        hmax = max([2 * r + 1.5 * r * (len(rows_of(len(v))) - 1) for v in cells.values()] + [0])
        bh = max(hmax + .6, 2.05)
        out.append(f'\\path[fill=tint, rounded corners=4pt] (0,{f(y)}) rectangle ({f(width)},{f(y - bh)});')
        out.append(f'\\node[anchor=north west, inner sep=0pt, text width={f(labw - .4)}cm, align=flush left] at (.25,{f(y - .22)}) '
                   f'{{{{\\sffamily\\bfseries\\fontsize{{5.5}}{{7}}\\selectfont\\color{{soft}}\\MakeUppercase{{{tex(ring)}}}}}\\\\[1pt]'
                   f'{{\\rmfamily\\fontsize{{15}}{{17}}\\selectfont\\color{{ink}}{tex(label)}}}\\\\[2pt]'
                   f'{{\\rmfamily\\fontsize{{8}}{{9.5}}\\selectfont\\color{{soft}}{nohyph(tex(sub))}}}}};')
        cy0 = y - bh / 2
        for k, (lid, _, _) in enumerate(axes.LEVELS):
            items = cells[lid]
            if not items:
                continue
            rr = rows_of(len(items))
            h = 2 * r + 1.5 * r * (len(rr) - 1)
            cx = labw + colw * (k + .5)
            i = 0
            for ri, m in enumerate(rr):
                yy = cy0 + h / 2 - r - 1.5 * r * ri
                x0 = cx - hw * (m - 1) / 2 + ((hw / 4 if ri else -hw / 4) if len(rr) > 1 else 0)  # offset rows interlock
                for j in range(m):
                    e = items[i]; i += 1
                    xx = x0 + hw * j
                    lb = e.get('weight') == 'Load-bearing'
                    if mode == 'status':
                        out.append(hexagon(e, xx, yy, r * .97, outline='ink' if lb else 'hexline', lw=.8 if lb else .35))
                        continue
                    out.append(f'\\path[fill={TRFILL[e["trend"]]}, draw={"ink" if lb else "paper"}, line width={".7" if lb else ".5"}pt, '
                               f'line join=round] {hexpath(xx, yy, r * .97)};')
                    out.append(f'\\node[inner sep=0pt, text={TRTEXT[e["trend"]]}, font=\\sffamily\\fontsize{{7}}{{7}}\\selectfont] '
                               f'at ({f(xx)},{f(yy - .01)}) {{{TRGLYPH[e["trend"]]}}};')
        y -= bh + .14
    if mode == 'status':
        out.append('\\end{tikzpicture}')
        return '\n'.join(out)
    # the key
    y -= .2
    x = labw
    for t, label in (('grows', 'grows with AI activity'), ('fixed', 'fixed'), ('falls', 'falls: AI takes over, or will')):
        n = sum(e['trend'] == t for e in E)
        out.append(f'\\path[fill={TRFILL[t]}, draw=paper, line width=.5pt] {hexpath(x, y - .02, r * .97)};')
        out.append(f'\\node[inner sep=0pt, text={TRTEXT[t]}, font=\\sffamily\\fontsize{{6}}{{6}}\\selectfont] at ({f(x)},{f(y - .03)}) {{{TRGLYPH[t]}}};')
        out.append(f'\\node[anchor=west, inner sep=0pt, font=\\sffamily\\scriptsize, text=ink] at ({f(x + .32)},{f(y - .02)}) '
                   f'{{\\textbf{{{n}}} {label}}};')
        x += {'grows': 3.7, 'fixed': 1.9, 'falls': 4.4}[t]
    out.append(f'\\path[fill=trfixed, draw=ink, line width=.7pt] {hexpath(x, y - .02, r * .97)};')
    out.append(f'\\node[anchor=west, inner sep=0pt, font=\\sffamily\\scriptsize, text=ink] at ({f(x + .32)},{f(y - .02)}) {{dark outline: load-bearing}};')
    out.append('\\end{tikzpicture}')
    return '\n'.join(out)


def grid_table(doc, rows):
    """The six questions (rows) by six levels (columns) as a table: in each cell its needs, each with a
    trend badge, its number and title, and a strip of one square per test coloured by status. A bold
    title marks a load-bearing entry."""
    E = [e for e in axes.load(doc) if e['type'] == 'need']
    order = {'grows': 0, 'fixed': 1, 'falls': 2}
    SQ = {'met': 'stmet', 'partly met': 'stpart', 'not met': 'stnot', 'untested': 'stunt'}
    def item(e):
        lb = e.get('weight') == 'Load-bearing'
        st = sorted(e['status'], key=lambda s: ORD.get(s, 3))
        strip = ''.join(f'\\gsq{{{SQ[s]}}}' for s in st)
        title = ('\\bfseries ' if lb else '') + tex(e['title']) + ('\\,\\dag' if e.get('dag') else '')
        return (f'\\gitem{{{TRFILL[e["trend"]]}}}{{{TRTEXT[e["trend"]]}}}{{{TRGLYPH[e["trend"]]}}}'
                f'{{{e["n"]}}}{{{title}}}{{{strip}}}')
    head = ' & '.join(f'\\ghead{{{tex(name)}}}{{{tex(gloss)}}}' for _, name, gloss in axes.LEVELS)
    out = ['\\begin{gridtable}', f'& {head}\\\\', '\\gtop']
    for qid, label, sub, ring in [r for r in axes.ROWS if r[0] in rows]:
        cells = []
        for lid, _, _ in axes.LEVELS:
            items = sorted([e for e in E if e['q6'] == qid and e['level6'] == lid], key=lambda e: (order[e['trend']], e['n']))
            cells.append(''.join(item(e) for e in items) if items else '\\gempty')
        out.append(f'\\glabel{{{tex(ring)}}}{{{tex(label)}}}{{{tex(sub)}}} & ' + ' & '.join(cells) + '\\\\\\gmid')
    out.append('\\end{gridtable}')
    return '\n'.join(out)


GRIDMACROS = r'''% The grid as a table (tools/figures.py, grid_table): six questions by six levels.
\newlength{\gridcol}\newlength{\gridwidth}\setlength{\gridwidth}{17cm}
\newenvironment{gridtable}{\noindent\sffamily\fontsize{6.9}{8.2}\selectfont\setlength{\tabcolsep}{3pt}%
  \setlength{\gridcol}{\dimexpr(\gridwidth-2.6cm-36pt)/6\relax}\raggedright
  \begin{tabular}{@{}>{\raggedright\arraybackslash}p{2.6cm}*{6}{>{\raggedright\arraybackslash}p{\gridcol}}@{}}}%
  {\end{tabular}}
\newcommand{\ghead}[2]{{\bfseries\color{ink}#1}\newline{\color{soft}#2}}
\newcommand{\gtop}{\noalign{\vskip3pt{\color{ink}\hrule height .5pt}\vskip5pt}}
\newcommand{\gmid}{\noalign{\vskip2pt{\color{rulec}\hrule height .4pt}\vskip5pt}}
\newcommand{\glabel}[3]{{\fontsize{5}{6}\selectfont\bfseries\color{soft}\MakeUppercase{#1}}\newline
  {\rmfamily\fontsize{13}{15}\selectfont\color{ink}#2}\newline{\rmfamily\fontsize{7}{8.4}\selectfont\color{soft}#3}}
\newcommand{\gbadge}[3]{\tikz[baseline=-.65ex]\node[circle, fill=#1, inner sep=0pt, minimum size=7.4pt, text=#2,
  font=\sffamily\bfseries\fontsize{5.6}{5.6}\selectfont]{#3};}
\newcommand{\gitem}[6]{\par\noindent\hangindent=10pt\hangafter=1\makebox[10pt][l]{\gbadge{#1}{#2}{#3}}%
  {\color{soft}#4}\enspace{\color{ink}#5}\enspace\mbox{#6}\par\vspace{3.2pt}}
\newcommand{\gsq}[1]{\tikz[baseline=0pt]\path[fill=#1, draw=#1!75!ink, line width=.15pt] (0,0) rectangle (3.1pt,3.1pt);\hspace{.6pt}}
\newcommand{\gempty}{{\color{soft}\itshape no entry}}
\newcommand{\gridkey}{{\noindent\sffamily\fontsize{6.6}{8}\selectfont\color{soft}%
  \gbadge{trgrows}{trgtext}{$\uparrow$}\,grows with AI activity\quad
  \gbadge{trfixed}{trftext}{$\rightarrow$}\,fixed\quad
  \gbadge{trfalls}{trltext}{$\downarrow$}\,falls: AI takes over, or will\qquad
  \gsq{stmet}met\quad\gsq{stpart}partly met\quad\gsq{stnot}not met\quad\gsq{stunt}untested,
  one square per test\qquad{\color{ink}\bfseries bold}: load-bearing\quad\dag: rests partly on present capability\par}}
'''


def main():
    doc, _, _ = site_data.build_doc(with_pdfs=False)
    chs = [c for c in doc['chapters'] if c['kind'] == 'chapter']
    allst = [s for c in chs for a in c['aspects'] for s in a['status']]
    L = ['% GENERATED by tools/figures.py -- do not edit.', GRIDMACROS, '\\makeatletter']

    def define(name, body):
        L.append('\\expandafter\\def\\csname %s\\endcsname{%%\n%s}' % (name, body))
    define('atlasmap', atlas_map(doc))
    define('testledger', test_ledger(doc))
    define('coverart', cover(doc))
    define('axesgridA', grid_table(doc, ['why', 'what', 'how']))
    define('axesgridB', grid_table(doc, ['done', 'who', 'worth']))
    needs = [e for e in axes.load(doc) if e['type'] == 'need']
    define('axes@needs', str(len(needs)))
    for t in ('grows', 'fixed', 'falls'):
        define(f'axes@{t}', str(sum(e['trend'] == t for e in needs)))
    for p in doc['parts']:
        define(f'partfig@{p["id"]}', part_fig(doc, p['id']))
    for c in chs:
        if not c['aspects']:
            continue
        define(f'chapfig@{c["n"]}', chap_fig(c))
        for j, a in enumerate(c['aspects']):
            define(f'entryglyph@{c["n"]}.{j + 1}', '\\begin{tikzpicture}[x=1cm,y=1cm,baseline=-.12cm]\n'
                   + hexagon(a, 0, 0, .26, lw=.35, badge=False) + '\n\\end{tikzpicture}')
            define(f'entrymarks@{c["n"]}.{j + 1}', '\\begin{tikzpicture}[x=1cm,y=1cm,baseline=0cm]\n'
                   + '\n'.join(squares(tests_of(a), 0, 0, .19, .05)) + '\n\\end{tikzpicture}')
    for s in STK:
        define(f'tally@{s}', str(allst.count(s)))
    define('tally@all', str(len(allst)))
    L.append('\\makeatother')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')
    print(f'{OUT}: {len(chs)} chapters, {len(allst)} tests')


if __name__ == '__main__':
    main()
