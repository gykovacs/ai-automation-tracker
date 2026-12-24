"""Images for the README: the PDF's own figures, as SVG, in a light and a dark version.

  python3 -I tools/readme_assets.py      # from atlas/, after figures.py; writes ../docs/*-light.svg, *-dark.svg

It compiles fig/figures.tex (written by tools/figures.py from atlas.tex) with the PDF's fonts, once per colour
scheme, and converts each page to SVG with pdftocairo, so the README shows exactly what the PDF shows. The
backgrounds are transparent; the README picks the version that matches GitHub's theme with <picture>.

  banner   the title and every entry as a hexagon, striped by the status of its tests
  tests    every test as one square, a row per chapter (Figure 2 of the PDF)
  grid     the six questions by six levels, shaded by trend (Figure 1 of the PDF)
  status   the same grid, striped by test status (Figure 2 of the PDF)
"""
import os
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = os.path.dirname(HERE)
DOCS = os.path.join(os.path.dirname(ATLAS), 'docs')
FIGS = os.path.join(ATLAS, 'fig', 'figures.tex')

# Light is the PDF's palette on GitHub's white; dark uses the site's dark steps on GitHub's dark surface.
SCHEMES = {
    'light': dict(ink='1C1F26', soft='5A5F6C', accent='B23F28', rulec='DADDE3', paper='FFFFFF', stmet='C83C23',
                  stpart='E0A030', stnot='3B5FB0', stunt='E9EBEF', stuntl='A3AAB6', hexline='A4A5A8', dotc='FFFFFF', tint='F4F5F7',
                  trgrows='0E3D7E', trfixed='257DE0', trfalls='84B9F3', trgtext='FFFFFF', trftext='FFFFFF', trltext='0E3D7E'),
    'dark': dict(ink='E6EDF3', soft='9198A1', accent='F0896F', rulec='30363D', paper='0D1117', stmet='E8573A',
                 stpart='D9A335', stnot='7090E0', stunt='262C36', stuntl='4E5866', hexline='59636E', dotc='0D1117', tint='161B22',
                 trgrows='B6D5F8', trfixed='519CED', trfalls='1757AC', trgtext='0B2447', trftext='0B2447', trltext='E6F0FD'),
}

PREAMBLE = r"""\documentclass[border=4pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{newpxtext}
\usepackage[scale=0.92]{sourcesanspro}
\usepackage{tikz}
\usetikzlibrary{patterns}
%(colours)s
\color{ink}
\input{%(figs)s}
\makeatletter
\newcommand{\fig}[1]{\csname #1\endcsname}
\newcommand{\tally}[1]{\csname tally@#1\endcsname}
\makeatother
\newcommand{\swatch}[1]{\tikz[baseline=-.6pt]\path[#1, rounded corners=.6pt] (0,-.07) rectangle (.2,.13);}
\newcommand{\key}{{\sffamily\small\color{soft}%%
  \swatch{fill=stmet}\,met: the limit gives way \textbf{\color{ink}\tally{met}}\qquad
  \swatch{fill=stpart}\,partly met \textbf{\color{ink}\tally{partly met}}\qquad
  \swatch{fill=stnot}\,not met: the limit holds \textbf{\color{ink}\tally{not met}}\qquad
  \swatch{fill=stunt, pattern=north east lines, pattern color=stuntl}\,untested \textbf{\color{ink}\tally{untested}}}}
\begin{document}
"""

PAGES = {
    'banner': r"""\begin{minipage}{17cm}
{\fontsize{34}{38}\selectfont Someone Has to Check\par}\vspace{5pt}
{\fontsize{15}{19}\selectfont\itshape\color{soft} An Atlas of the Limits of Full Automation by AI\par}\vspace{16pt}
\resizebox{17cm}{!}{\fig{coverart}}\par\vspace{10pt}
\key\par\vspace{4pt}
{\sffamily\small\color{soft}Every entry of the atlas as a hexagon, one stripe per test, coloured by its status in December 2026.\par}
\end{minipage}""",
    'tests': r"""\begin{minipage}{17cm}
\key\par\vspace{4pt}
{\sffamily\small\color{soft}One square per test, a row per chapter, sorted by status. A dot marks a threshold of present capability (\dag).\par}\vspace{12pt}
\resizebox{17cm}{!}{\fig{testledger}}
\end{minipage}""",
    'grid': r"""\begin{minipage}{17cm}
{\sffamily\small\color{soft}Each row is one of the six questions, each column the level where a need binds, each hexagon an entry. The shade says whether better AI will remove the need: it grows with AI activity, stays fixed or falls with capability. A dark outline marks an entry that carries the argument.\par}\vspace{12pt}
\resizebox{17cm}{!}{\fig{axesgrid}}
\end{minipage}""",
    'status': r"""\begin{minipage}{17cm}
\key\par\vspace{4pt}
{\sffamily\small\color{soft}The same grid, each hexagon striped by the status of its tests.\par}\vspace{12pt}
\resizebox{17cm}{!}{\fig{axesstatus}}
\end{minipage}""",
}


def build(scheme, name, tmp):
    colours = '\n'.join(r'\definecolor{%s}{HTML}{%s}' % kv for kv in SCHEMES[scheme].items())
    tex = PREAMBLE % {'colours': colours, 'figs': FIGS} + PAGES[name] + '\n\\end{document}\n'
    src = os.path.join(tmp, f'{name}-{scheme}.tex')
    with open(src, 'w', encoding='utf-8') as fh:
        fh.write(tex)
    r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', os.path.basename(src)],
                       cwd=tmp, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stdout[-2000:])
    subprocess.run(['pdftocairo', '-svg', src[:-4] + '.pdf', os.path.join(DOCS, f'{name}-{scheme}.svg')], check=True)


def main():
    if not os.path.exists(FIGS):
        raise SystemExit('fig/figures.tex not found: run tools/figures.py first')
    os.makedirs(DOCS, exist_ok=True)
    tmp = tempfile.mkdtemp()
    try:
        for scheme in SCHEMES:
            for name in PAGES:
                build(scheme, name, tmp)
    finally:
        shutil.rmtree(tmp)
    print('docs/: ' + ', '.join(f'{n}-{s}.svg' for n in PAGES for s in SCHEMES))


if __name__ == '__main__':
    main()
