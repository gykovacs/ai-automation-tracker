import re
E=__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', '..'))+'/atlas/'
tex=''.join(open(f).read() for f in sorted(__import__('glob').glob(E+'atlas.tex')))
keys=sorted({k.strip() for m in re.findall(r'\\cite[pt]?\{([^}]*)\}',tex) for k in m.split(',')})
cur=open(E+'references.bib').read()
have=set(re.findall(r'@\w+\{([^,]+),',cur))
bib=open(__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', '..'))+'/literature/bibliography.bib').read()
ents={}
for e in re.split(r'\n(?=@)',bib):
    m=re.match(r'@(\w+)\{([^,]+),',e.strip())
    if m: ents[m.group(2)]=(m.group(1),e.strip())
KEEP=['author','title','year','journal','booktitle','publisher','volume','number','pages','doi','url','howpublished','institution','type','eprint','archiveprefix']
rep={'‐':'-','−':'-','†':'','≤':r'$\leq$','≥':r'$\geq$','φ':r'$\varphi$','ρ':r'$\rho$','ℓ':r'$\ell$','γ':r'$\gamma$','λ':r'$\lambda$','σ':r'$\sigma$','π':r'$\pi$','“':'``','”':"''",'’':"'",'‘':"`",'ő':r'{\H{o}}','Ľ':r'{\v{L}}','ğ':r'{\u{g}}'}
ORG=('Board','Committee','Fund','Agency','Office','Union','Center','Bureau','Federal','Department','Collaborative','Institute','Commission','Gartner','METR','Eurostat','Anthropic','OpenAI','Google','DeepMind','Research','Security','Justice','Journal','Safety','Company','Stanford','Pew','DORA','Faros','QuantumBlack','McKinsey','AI Index','arXiv','Wharton')
# Corporate authors: braced so BibTeX does not split them into surnames.
CORP={'commission2022matter','administration2025marketing','administration2020revocation','commission2025code','innovation2025evaluation','markets1999hedge','medicine2026insilico','assembly2026data','association2026us','australia2026align','clinic2023review','england2024update','england2024updateb','england2025synnovis','finance2026annual','law2026united','library2024learning','lovells2023japans','netherlands2024netherlands','security2022implementation','systems2026rolling','team2024from','force2018screening','force2024screening'}
AUTHOR_FIX={'commission2025code':'European Commission'}
def brace(k,v):
    v=AUTHOR_FIX.get(k,v)
    return v if v.startswith('{') else '{'+v+'}'
def fixcur(text):
    key=None; L=text.split('\n')
    for n,l in enumerate(L):
        m=re.match(r'@\w+\{([^,]+),',l)
        if m: key=m.group(1); continue
        a=re.match(r'(\s*author\s*=\s*\{)(.*)(\},?)$',l)
        if a and key in CORP: L[n]=a.group(1)+brace(key,a.group(2))+a.group(3)
    return '\n'.join(L)
fixed=fixcur(cur)
if fixed!=cur: open(E+'references.bib','w').write(fixed); cur=fixed
missing=[];out=[]
for k in keys:
    if k in have: continue
    if k not in ents: missing.append(k); continue
    typ,e=ents[k]; lines=[f"@{typ}{{{k},"]
    for n in KEEP:
        m=re.search(r'\n\s*'+n+r'\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}',e,re.I)
        if not m or not m.group(1).strip(): continue
        v=m.group(1)
        for a,b in rep.items(): v=v.replace(a,b)
        if n=='title': v='{'+v.strip('{}')+'}'
        if n=='author' and any(o in v for o in ORG) and ' and ' not in v: v='{'+v+'}'
        if n=='author' and k in CORP: v=brace(k,v)
        if n=='url' or (n=='howpublished' and v.startswith('http')): v=v.replace('\\_','_'); v=r'\url{'+v+'}' if n=='howpublished' else v
        lines.append(f"  {n} = {{{v}}},")
    lines.append("}"); out.append('\n'.join(lines))
if out: open(E+'references.bib','a').write('\n\n'+'\n\n'.join(out)+'\n')
print(len(keys),'cited;',len(out),'added; missing:',missing)
nonascii=sorted({c for c in open(E+'references.bib').read() if ord(c)>127})
print('non-ascii:',''.join(nonascii))
