#!/usr/bin/env python3
"""Give every entry of atlas/references.bib a clickable link.

Entries with neither a doi nor a url get `url = {...}` from the master record in
literature/references.json (via lit.py's keys and best_url): the identifier's landing
page (doi, arXiv, NBER, SSRN, web page), an ISBN page for books, or where the PDF
came from. Entries the catalogue cannot link are listed; give them a url by hand.

Run from atlas/:  python3 -I tools/biblinks.py
"""
import importlib.util
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
spec = importlib.util.spec_from_file_location('lit', os.path.join(ROOT, 'literature', 'tools', 'lit.py'))
lit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lit)

BIB = os.path.join(ROOT, 'atlas', 'references.bib')


def main():
    m = lit.load()
    keys = lit.bibkeys(m)
    url_of = {keys[id(d)]: lit.best_url(d) for d in m}
    s = open(BIB, encoding='utf-8').read()
    ents = re.split(r'\n(?=@)', s)
    added, none = 0, []
    for i, e in enumerate(ents):
        km = re.match(r'\s*@(\w+)\{([^,]+),', e)
        if not km:
            continue
        if re.search(r'\n\s*(doi|url)\s*=', e) or re.search(r'howpublished\s*=\s*\{\\url', e):
            continue
        u = url_of.get(km.group(2), '')
        if not u:
            none.append(km.group(2))
            continue
        e = e.rstrip()
        assert e.endswith('}'), km.group(2)
        body = e[:-1].rstrip()
        if not body.endswith(','):
            body += ','
        ents[i] = f'{body}\n  url = {{{u}}},\n}}' + ('\n' if ents[i].endswith('\n') else '')
        added += 1
    open(BIB, 'w', encoding='utf-8').write('\n'.join(ents))
    print(f'{added} links added; {len(none)} entries without any link: {none}')


if __name__ == '__main__':
    main()
