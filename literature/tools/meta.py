import sys, json, time, re, requests, xml.etree.ElementTree as ET
sys.path.insert(0, sys.argv[1]); from refs import REFS
out = sys.argv[2]
S = requests.Session(); S.headers["User-Agent"] = "lit-fetch/0.1"
ns = {"a": "http://www.w3.org/2005/Atom"}
def norm(s): return re.sub(r"[^a-z0-9]", "", (s or "").lower())
res = []
ax = [r[1][6:] for r in REFS if r[1].startswith("arxiv:")]
axmeta = {}
for i in range(0, len(ax), 40):
    chunk = ax[i:i+40]
    r = S.get("https://export.arxiv.org/api/query", params={"id_list": ",".join(chunk), "max_results": 50}, timeout=60)
    root = ET.fromstring(r.text)
    for e in root.findall("a:entry", ns):
        idurl = e.find("a:id", ns).text
        aid = re.sub(r"v\d+$", "", idurl.split("/abs/")[-1])
        t = e.find("a:title", ns)
        axmeta[aid] = dict(title=" ".join((t.text or "").split()) if t is not None else None,
            authors=[a.find("a:name", ns).text for a in e.findall("a:author", ns)],
            year=(e.find("a:published", ns).text or "")[:4] if e.find("a:published", ns) is not None else None)
    time.sleep(3)
for cat, rid, exp in REFS:
    d = dict(cat=cat, id=rid, expected=exp)
    if rid.startswith("arxiv:"):
        m = axmeta.get(rid[6:]); d.update(m or {})
        d["pdf_urls"] = [f"https://arxiv.org/pdf/{rid[6:]}"]
    else:
        doi = rid[4:]
        try:
            r = S.get("https://api.openalex.org/works/doi:" + requests.utils.quote(doi, safe="/"), timeout=60)
            w = r.json() if r.status_code == 200 else None
        except Exception as ex: w = None
        if w:
            d["title"] = w.get("title"); d["year"] = str(w.get("publication_year"))
            d["authors"] = [a["author"]["display_name"] for a in w.get("authorships", [])]
            urls = []
            for loc in ([w.get("best_oa_location")] + w.get("locations", [])):
                if loc and loc.get("pdf_url") and loc["pdf_url"] not in urls: urls.append(loc["pdf_url"])
            d["pdf_urls"] = urls; d["oa"] = w.get("open_access", {}).get("is_oa")
            d["venue"] = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        else:
            d["title"] = None; d["pdf_urls"] = []
        time.sleep(0.2)
    d["match"] = bool(d.get("title")) and (not exp or norm(exp)[:30] in norm(d["title"]) or norm(d["title"])[:30] in norm(exp))
    res.append(d)
json.dump(res, open(out, "w"), indent=1)
for d in res:
    if not d["match"]: print("MISMATCH", d["id"], "| expected:", d["expected"], "| got:", d.get("title"))
print(len(res), "refs;", sum(d["match"] for d in res), "matched;", sum(bool(d.get("pdf_urls")) for d in res), "with candidate pdf urls")
