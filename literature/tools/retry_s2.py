import sys, json, time, requests
meta = json.load(open(sys.argv[1]))
S = requests.Session(); S.headers["User-Agent"] = "lit-fetch/0.1"
n = 0
for d in meta:
    if d.get("file"): continue
    doi = d["id"][4:]
    for attempt in range(3):
        r = S.get(f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}", params={"fields": "openAccessPdf,externalIds"}, timeout=60)
        if r.status_code == 429: time.sleep(5); continue
        break
    extra = []
    if r.status_code == 200:
        j = r.json()
        u = (j.get("openAccessPdf") or {}).get("url")
        if u: extra.append(u)
        ax = (j.get("externalIds") or {}).get("ArXiv")
        if ax: extra.append(f"https://arxiv.org/pdf/{ax}")
    d["pdf_urls"] = [u for u in extra if u not in d.get("pdf_urls", [])]
    if d["pdf_urls"]: n += 1
    print(r.status_code, d["id"], d["pdf_urls"], flush=True)
    time.sleep(1.2)
json.dump(meta, open(sys.argv[2], "w"), indent=1)
print(n, "with new candidates")
