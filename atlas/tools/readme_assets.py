"""Images for the README, drawn from site/atlas.json so they stay current.

  python3 tools/readme_assets.py            # from atlas/; writes ../docs/banner.svg, ../docs/questions.svg
  python3 tools/readme_assets.py --map      # also ../docs/map.png, a screenshot of the site's map
                                            # (needs the site served on http://127.0.0.1:8765/)
"""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DOCS = os.path.join(ROOT, 'docs')
D = json.load(open(os.path.join(ROOT, 'site', 'atlas.json'), encoding='utf-8'))

PAPER, INK, SOFT, LINE = '#f6f2ea', '#1c1f26', '#555a68', '#d9d0bf'
COL = {'met': '#c83c23', 'partly met': '#e0a030', 'not met': '#3b5fb0', 'untested': '#e3dac8'}
ORDER = ['met', 'partly met', 'not met', 'untested']
SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif"
SANS = "-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def entries():
    out = []
    for c in D['chapters']:
        for a in c.get('aspects') or []:
            out.append((c.get('part') or '', [s if s in COL else 'untested' for s in a.get('status') or []], a))
    return out


def hexagon(cx, cy, r, statuses, uid):
    pts = ' '.join(f'{cx + r * math.cos(math.radians(60 * k - 90)):.1f},{cy + r * math.sin(math.radians(60 * k - 90)):.1f}'
                   for k in range(6))
    w = 2 * r * math.cos(math.radians(30))
    x0 = cx - w / 2
    n = max(len(statuses), 1)
    stripes = ''.join(f'<rect x="{x0 + k * w / n:.1f}" y="{cy - r:.1f}" width="{w / n + .4:.1f}" height="{2 * r:.1f}" fill="{COL[s]}"/>'
                      for k, s in enumerate(statuses or ['untested']))
    return (f'<clipPath id="h{uid}"><polygon points="{pts}"/></clipPath>'
            f'<g clip-path="url(#h{uid})">{stripes}</g><polygon points="{pts}" fill="none" stroke="{PAPER}" stroke-width="1.6"/>')


def banner():
    W, H = 1280, 520
    es = entries()
    parts = [p for p in D['parts']]
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="{esc(D["title"])}: {esc(D["subtitle"])}">',
         f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
         f'<text x="64" y="86" font-family="{SANS}" font-size="15" font-weight="700" letter-spacing="2.4" fill="#c83c23">'
         f'{esc(D.get("site", "AI AUTOMATION TRACKER").upper())} · AN ATLAS AND A TRACKER</text>',
         f'<text x="60" y="176" font-family="{SERIF}" font-size="92" font-weight="700" fill="{INK}">{esc(D["title"])}</text>',
         f'<text x="64" y="226" font-family="{SERIF}" font-size="30" font-style="italic" fill="{SOFT}">{esc(D["subtitle"])}</text>']
    # a band of hexagons: every entry, grouped by part, striped by the status of its tests
    r, gap = 13.5, 3
    w = 2 * r * math.cos(math.radians(30))
    x, y0, uid = 64, 300, 0
    rows = 3
    for p in parts:
        mine = [e for e in es if e[0] == p['id']]
        if not mine:
            continue
        cols = math.ceil(len(mine) / rows)
        for k, (_, st, _) in enumerate(mine):
            cx = x + (k // rows) * (w + gap) + (w / 2 + gap / 2 if (k % rows) % 2 else 0) + w / 2
            cy = y0 + (k % rows) * (1.5 * r + gap)
            s.append(hexagon(cx, cy, r, st, uid))
            uid += 1
        s.append(f'<text x="{x}" y="{y0 + rows * (1.5 * r + gap) + 22}" font-family="{SERIF}" font-size="17" '
                 f'font-weight="700" fill="{INK}">{p["id"]}</text>')
        x += cols * (w + gap) + w / 2 + 22
    # legend and counts
    allst = [t for e in es for t in e[1]]
    lab = {'met': 'met: the limit gives way', 'partly met': 'partly met', 'not met': 'not met: the limit holds',
           'untested': 'untested'}
    lx = 64
    for st in ORDER:
        n = allst.count(st)
        s.append(f'<rect x="{lx}" y="438" width="16" height="16" rx="3" fill="{COL[st]}"/>'
                 f'<text x="{lx + 24}" y="451" font-family="{SANS}" font-size="16" fill="{INK}"><tspan font-weight="700">{n}</tspan> {lab[st]}</text>')
        lx += 70 + 8.6 * len(lab[st])
    s.append(f'<text x="64" y="488" font-family="{SANS}" font-size="15" fill="{SOFT}">'
             f'{len(es)} entries · {len(allst)} tests · each hexagon is one entry, each stripe one of its tests · by {esc(D.get("author", ""))}</text>')
    s.append('</svg>')
    return '\n'.join(s)


def questions():
    es = entries()
    parts = D['parts']
    W, row = 1280, 64
    H = 40 + row * len(parts) + 20
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Test status by part">',
         f'<rect width="{W}" height="{H}" rx="14" fill="{PAPER}"/>']
    bx, bw = 640, 520
    for i, p in enumerate(parts):
        y = 40 + i * row
        st = [t for e in es if e[0] == p['id'] for t in e[1]]
        ne = sum(1 for e in es if e[0] == p['id'])
        s.append(f'<text x="40" y="{y + 20}" font-family="{SERIF}" font-size="22" font-weight="700" fill="#c83c23">{p["id"]}</text>'
                 f'<text x="96" y="{y + 20}" font-family="{SERIF}" font-size="22" fill="{INK}">{esc(p["title"])}</text>'
                 f'<text x="96" y="{y + 44}" font-family="{SANS}" font-size="14" fill="{SOFT}">{ne} entries · {len(st)} tests</text>')
        x = bx
        for k in ORDER:
            n = st.count(k)
            if not n:
                continue
            ww = bw * n / max(len(st), 1)
            s.append(f'<rect x="{x:.1f}" y="{y + 4}" width="{ww:.1f}" height="26" fill="{COL[k]}"/>')
            if ww > 26:
                s.append(f'<text x="{x + ww / 2:.1f}" y="{y + 22}" text-anchor="middle" font-family="{SANS}" font-size="14" '
                         f'font-weight="700" fill="{"#fff" if k in ("met", "not met") else INK}">{n}</text>')
            x += ww
        if i < len(parts) - 1:
            s.append(f'<line x1="40" x2="{W - 40}" y1="{y + row - 6}" y2="{y + row - 6}" stroke="{LINE}"/>')
    s.append('</svg>')
    return '\n'.join(s)


def map_png():
    chrome = os.path.expanduser('~/.cache/ms-playwright/chromium_headless_shell-1217/chrome-headless-shell-linux64/chrome-headless-shell')
    tmp = os.path.join(DOCS, '_map_full.png')
    subprocess.run([chrome, f'--screenshot={tmp}', '--window-size=1440,1500', '--virtual-time-budget=6000',
                    '--hide-scrollbars', 'http://127.0.0.1:8765/#map'], check=True, capture_output=True)
    from PIL import Image
    im = Image.open(tmp)
    im.crop((40, 445, 1400, im.height - 60)).save(os.path.join(DOCS, 'map.png'), optimize=True)
    os.remove(tmp)


if __name__ == '__main__':
    os.makedirs(DOCS, exist_ok=True)
    open(os.path.join(DOCS, 'banner.svg'), 'w', encoding='utf-8').write(banner())
    open(os.path.join(DOCS, 'questions.svg'), 'w', encoding='utf-8').write(questions())
    if '--map' in sys.argv:
        map_png()
    print('docs/: banner.svg, questions.svg' + (', map.png' if '--map' in sys.argv else ''))
