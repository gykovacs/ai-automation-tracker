import json, re, unicodedata, sys
m = json.load(open("dl/meta_dl.json"))
def ascii(s): return unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode()
def esc(s): return (s or "").replace("&", r"\&").replace("_", r"\_").replace("%", r"\%")
seen = {}; out = []
for d in m:
    au = d.get("authors") or ["Anon"]
    sur = re.sub(r"[^A-Za-z]", "", ascii(au[0].split()[-1])).lower() or "anon"
    w = [x for x in re.findall(r"[A-Za-z]+", ascii(d["title"]).lower()) if x not in {"a","an","the","of","on","and","for","in","to","why","what","how","do","when"}]
    key = f"{sur}{d.get('year')}{w[0] if w else ''}"
    if key in seen: seen[key] += 1; key += "abcdefgh"[seen[key]]
    else: seen[key] = 0
    title = d["title"]; title = title.title() if title.isupper() else title
    f = {"author": " and ".join(esc(a) for a in au), "title": "{" + esc(title) + "}", "year": d.get("year")}
    if d["id"].startswith("arxiv:"):
        typ = "misc"; f.update(eprint=d["id"][6:], archivePrefix="arXiv", howpublished=f"arXiv:{d['id'][6:]}")
    elif d["id"].startswith("doi:"):
        typ = "article"; f["doi"] = d["id"][4:]
        if d.get("venue"): f["journal"] = esc(d["venue"])
    else:
        typ = "inproceedings"; f["booktitle"] = esc(d.get("venue", ""))
    if d.get("note"): f["note"] = esc(d["note"])
    if d.get("file"): f["file"] = d["file"]
    f["keywords"] = d["cat"]
    out.append(f"@{typ}{{{key},\n" + ",\n".join(f"  {k} = {v}" if str(v).startswith("{") else f"  {k} = {{{v}}}" for k, v in f.items()) + "\n}\n")
s = "\n".join(out).replace("journal = {INFORMS Journal on Applied Analytics}", "journal = {Interfaces}")
open(sys.argv[1], "w").write(s); print(len(out), "entries")
