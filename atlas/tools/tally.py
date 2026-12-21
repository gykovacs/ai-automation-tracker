"""Count test statuses per part, the capability (dagger) tests and the totals, from the \\status{} markers in
atlas.tex, and compare with test_status.json. Use after any status change to update the tallies in the text."""
import re,collections,json,sys,os
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=open(sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'atlas.tex')).read()  # optional: a variant file
part=None; sec=None; rows=collections.OrderedDict(); cap=collections.Counter()
for l in s.split('\n'):
    m=re.search(r'\\addcontentsline\{toc\}\{part\}\{Part ([IVX]+)\.',l)
    if m: part=m.group(1)
    m=re.match(r'\\section\{([^}]*)\}',l)
    if m: sec=m.group(1)
    m=re.match(r'\s*\\item \\status\{([^}]*)\}(\\dag)?',l)
    if m:
        key='bets' if sec.startswith('Will capability') else ('worth' if sec.startswith('What being needed') else part)
        rows.setdefault(key,collections.Counter())[m.group(1)]+=1
        if m.group(2) and key not in ('bets','worth'): cap[m.group(1)]+=1
tot=collections.Counter()
for k,c in rows.items():
    print(f"{k:6} & {c['met']} & {c['partly met']} & {c['not met']} & {c['untested']} & {sum(c.values())}")
    if k not in ('bets','worth'): tot+=c
print('ALL', tot['met'],tot['partly met'],tot['not met'],tot['untested'],sum(tot.values()))
print('CAP', cap['not met'],cap['partly met'],cap['untested'],cap['met'],sum(cap.values()))
d=json.load(open(os.path.join(HERE,'test_status.json'))); print('json',dict(collections.Counter(x['status'] for x in d)))
