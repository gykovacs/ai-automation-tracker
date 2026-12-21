import sys, json, re, time, subprocess, unicodedata, requests, os
meta = json.load(open(sys.argv[1])); outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)
S = requests.Session(); S.headers["User-Agent"] = "Mozilla/5.0 (X11; Linux x86_64) lit-fetch/0.1"
def ascii(s): return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
def norm(s): return re.sub(r"[^a-z0-9]", "", ascii(s or "").lower())
def fname(d):
    au = d.get("authors") or ["Anon"]; sur = ascii(au[0]).split()[-1] if au[0] else "Anon"
    sur = re.sub(r"[^A-Za-z\-]", "", sur) or "Anon"
    if len(au) == 2: sur += "-" + re.sub(r"[^A-Za-z\-]", "", ascii(au[1]).split()[-1])
    elif len(au) > 2: sur += "-etal"
    words = re.findall(r"[A-Za-z0-9]+", ascii(d["title"]))
    stop = {"a","an","the","of","and","in","on","for","to","with","as","via","from","by"}
    short = "_".join([w for w in words if w.lower() not in stop][:6])
    return f"{sur}_{d.get('year')}_{short}.pdf"
def title_in_pdf(path, title):
    try: txt = subprocess.run(["pdftotext", "-l", "3", path, "-"], capture_output=True, text=True, timeout=60).stdout
    except Exception: return None
    t = norm(txt); words = [w for w in re.findall(r"[a-z0-9]+", ascii(title).lower()) if len(w) > 3]
    if not t: return None  # scanned/no text layer: unknown
    return sum(w in t for w in words) >= max(1, int(0.6 * len(words)))
for d in meta:
    d["file"] = None; d["status"] = "no-oa-url"
    for u in d.get("pdf_urls", []):
        try:
            r = S.get(u, timeout=90, allow_redirects=True)
        except Exception as ex:
            d["status"] = f"error {type(ex).__name__}"; continue
        if r.status_code != 200 or not r.content.startswith(b"%PDF") or len(r.content) < 20000:
            d["status"] = f"bad-response {r.status_code}"; continue
        fn = fname(d); p = os.path.join(outdir, fn)
        open(p, "wb").write(r.content)
        ok = title_in_pdf(p, d["title"])
        if ok is False:
            os.remove(p); d["status"] = "title-not-in-pdf"; continue
        d["file"] = fn; d["source_url"] = u; d["status"] = "ok" if ok else "ok-no-textlayer"; break
    print(d["status"], "|", d["id"], "|", d.get("file") or d["title"], flush=True)
    time.sleep(1 if "arxiv" in d["id"] else 0.3)
json.dump(meta, open(sys.argv[1].replace(".json", "_dl.json"), "w"), indent=1)
