#!/usr/bin/env python3
"""lit.py — one tool for the literature collection.

Master record: literature/references.json (one entry per work, PDF or not).
PDF folder:    $LIT_PDF_DIR (default: the Drive folder below). PDFs never enter the repo.
Themes:        literature/themes.json (code -> name, description, group). A work may carry several themes.

Commands
  add SEEDS.json [...]  resolve ids, fetch open-access PDFs into the PDF folder, merge into references.json
  ingest [--dir D]      pick up user-supplied PDFs named by DOI suffix (default: Windows Downloads)
  adopt                 register PDFs already in the PDF folder but missing from references.json
  build                 regenerate PDF-folder README.md + manifest.csv, literature/bibliography.bib, literature/CATALOG.md
  status                counts by theme / priority / status; missing DOIs
Seed format: list of {"id", "themes" | "theme", "title", "authors", "year", "priority", "kind", "oa_pdf", "note"};
ids: arxiv:XXXX.XXXXX | doi:10.x/... | nber:w12345 | ssrn:1234567 | book:ISBN-or-key | url:https://...
"""
import argparse, csv, datetime, glob, json, os, re, shutil, subprocess, sys, time, unicodedata
import xml.etree.ElementTree as ET
import requests

LIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFS = os.path.join(LIT, "references.json")
THEMES = os.path.join(LIT, "themes.json")
PDFDIR = os.environ.get("LIT_PDF_DIR", "/mnt/g/My Drive/workspaces/github/ai_organization/literature")
_SYSTEM_USERS = {"All Users", "Default", "Default User", "Public", "defaultuser0"}
DOWNLOADS = os.environ.get("LIT_DOWNLOADS") or next(iter(sorted(
    (d for d in glob.glob("/mnt/c/Users/*/Downloads") if os.path.basename(os.path.dirname(d)) not in _SYSTEM_USERS),
    key=lambda d: -os.path.getmtime(d))), os.path.expanduser("~/Downloads"))
S = requests.Session(); S.headers["User-Agent"] = "academic-research-script/0.1 (aggregate statistics only)"
TODAY = datetime.date.today().isoformat()
ARCHIVE_DIR = "Archive - not cited in the essay"  # PDFs the essay does not cite, by theme


# ---------------------------------------------------------------- helpers
def ascii(s): return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
def norm(s): return re.sub(r"[^a-z0-9]", "", ascii(s).lower())
def load(): return json.load(open(REFS))
def save(m):
    json.dump(m, open(REFS + ".tmp", "w"), indent=1, ensure_ascii=False); os.replace(REFS + ".tmp", REFS)
def themes_of(d): return d.get("themes") or ([d["cat"]] if d.get("cat") else [])
def title_match(a, b):
    """Fuzzy: at least 70% of the content words of the shorter title occur in the longer one."""
    wa = [w for w in re.findall(r"[a-z0-9]+", ascii(a).lower()) if len(w) > 3]
    wb = [w for w in re.findall(r"[a-z0-9]+", ascii(b).lower()) if len(w) > 3]
    if not wa or not wb: return False
    short, long_ = (wa, set(wb)) if len(wa) <= len(wb) else (wb, set(wa))
    return sum(w in long_ for w in short) >= 0.7 * len(short)

def fname(d):
    au = d.get("authors") or ["Anon"]
    def sur(x):
        t = ascii(x).split() if x else []
        return re.sub(r"[^A-Za-z\-]", "", t[-1] if t else "Anon") or "Anon"
    s = sur(au[0])
    if len(au) == 2: s += "-" + sur(au[1])
    elif len(au) > 2: s += "-etal"
    stop = {"a", "an", "the", "of", "and", "in", "on", "for", "to", "with", "as", "via", "from", "by", "is", "are"}
    short = "_".join([w for w in re.findall(r"[A-Za-z0-9]+", ascii(d.get("title") or "")) if w.lower() not in stop][:6])
    return f"{s}_{d.get('year')}_{short}.pdf"

def pdf_index():
    """{file name: path relative to PDFDIR}. PDFs may sit in subfolders (see `organize`); names stay unique."""
    out = {}
    for dp, dn, fn in os.walk(PDFDIR):
        dn[:] = [x for x in dn if not x.startswith(".")]
        for f in fn:
            if f.lower().endswith(".pdf"): out[f] = os.path.relpath(os.path.join(dp, f), PDFDIR)
    return out
def pdf_path(fn, idx=None): return os.path.join(PDFDIR, (idx if idx is not None else pdf_index()).get(fn, fn))
def pdf_text(path, pages=3):
    try: return subprocess.run(["pdftotext", "-l", str(pages), path, "-"], capture_output=True, text=True, timeout=90).stdout
    except Exception: return ""

def title_in_pdf(path, title):
    t = norm(pdf_text(path))
    if not t: return None  # no text layer: unknown
    words = [w for w in re.findall(r"[a-z0-9]+", ascii(title).lower()) if len(w) > 3]
    return sum(w in t for w in words) >= max(1, int(0.6 * len(words)))


THEME_ALIAS = {"E1": "econ-growth", "E2": "econ-labor", "E3": "econ-value", "E4": "econ-human-role", "E5": "econ-policy",
               "E6": "econ-agents", "E7": "econ-measurement", "E8": "econ-strategic", "E9": "econ-practice", "E10": "econ-generality"}

def norm_id(i):
    """Canonical ids: arxiv:/doi:/nber:/ssrn:/book:/url:/jstor:. Bare DOIs and DOI-wrapped arXiv ids are converted."""
    i = i.strip()
    if re.match(r"(?i)^arxiv:", i): return "arxiv:" + re.sub(r"v\d+$", "", i.split(":", 1)[1])
    if re.match(r"^10\.\d{4,9}/", i): i = "doi:" + i
    if i.lower().startswith("https://doi.org/"): i = "doi:" + i[16:]
    m = re.match(r"(?i)^doi:10\.48550/arxiv\.(.+)$", i)
    if m: return "arxiv:" + m.group(1)
    m = re.match(r"(?i)^doi:10\.3386/(w\d+)$", i)
    if m: return "nber:" + m.group(1).lower()
    if re.match(r"(?i)^nber:", i): return "nber:" + i[5:].lower()
    if i.startswith("doi:"): return "doi:" + i[4:].lower()
    return i


# ---------------------------------------------------------------- metadata
def resolve(entries):
    """Fill title/authors/year/venue/pdf_urls from arXiv or OpenAlex; seed values are kept when lookup fails."""
    ax = [d["id"][6:] for d in entries if d["id"].startswith("arxiv:")]
    axm = {}
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for i in range(0, len(ax), 40):
        r = S.get("https://export.arxiv.org/api/query", params={"id_list": ",".join(ax[i:i + 40]), "max_results": 50}, timeout=90)
        for e in ET.fromstring(r.text).findall("a:entry", ns):
            aid = re.sub(r"v\d+$", "", e.find("a:id", ns).text.split("/abs/")[-1])
            t = e.find("a:title", ns)
            axm[aid] = dict(title=" ".join((t.text or "").split()) if t is not None else None,
                            authors=[a.find("a:name", ns).text for a in e.findall("a:author", ns)],
                            year=(e.find("a:published", ns).text or "")[:4], venue="arXiv")
        time.sleep(3)
    for d in entries:
        seed_title = d.get("title")
        got = None
        if d["id"].startswith("arxiv:"):
            got = axm.get(d["id"][6:])
            d["pdf_urls"] = [f"https://arxiv.org/pdf/{d['id'][6:]}"]
        elif d["id"].startswith("doi:"):
            try:
                r = S.get("https://api.openalex.org/works/doi:" + requests.utils.quote(d["id"][4:], safe="/"), timeout=60)
                w = r.json() if r.status_code == 200 else None
            except Exception: w = None
            if w:
                got = dict(title=w.get("title"), year=str(w.get("publication_year")),
                           authors=[a["author"]["display_name"] for a in w.get("authorships", [])],
                           venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name"))
                urls = []
                for loc in [w.get("best_oa_location")] + w.get("locations", []):
                    if loc and loc.get("pdf_url") and loc["pdf_url"] not in urls: urls.append(loc["pdf_url"])
                d["pdf_urls"] = urls; d["oa"] = (w.get("open_access") or {}).get("is_oa")
            time.sleep(0.2)
        elif d["id"].startswith("nber:"):
            n = d["id"][5:]
            d["pdf_urls"] = [f"https://www.nber.org/system/files/working_papers/{n}/{n}.pdf"]; d.setdefault("venue", f"NBER Working Paper {n}")
        elif d["id"].startswith("url:") and d["id"].lower().endswith(".pdf"):
            d["pdf_urls"] = [d["id"][4:]]
        d.setdefault("pdf_urls", [])
        if d.get("oa_pdf") and d["oa_pdf"] not in d["pdf_urls"]: d["pdf_urls"].insert(0, d["oa_pdf"])
        if got and got.get("title"):
            d["match"] = (not seed_title) or title_match(seed_title, got["title"])
            if d["match"]:
                for k, v in got.items():
                    if v: d[k] = v
        else:
            d["match"] = bool(seed_title)  # unresolvable id: trust the verified seed
        if isinstance(d.get("authors"), str): d["authors"] = [a.strip() for a in d["authors"].split(";") if a.strip()]
        if d.get("year") is not None: d["year"] = str(d["year"])
    return entries

def s2_pdf(d):
    key = {"arxiv": "ARXIV:", "doi": "DOI:"}.get(d["id"].split(":")[0])
    if not key: return None
    try:
        r = S.get(f"https://api.semanticscholar.org/graph/v1/paper/{key}{d['id'].split(':', 1)[1]}", params={"fields": "openAccessPdf"}, timeout=60)
        time.sleep(1.1)
        return ((r.json() or {}).get("openAccessPdf") or {}).get("url") if r.status_code == 200 else None
    except Exception: return None


# ---------------------------------------------------------------- fetching
def fetch(d, existing_files):
    urls = list(d.get("pdf_urls") or [])
    tried_s2 = False
    i = 0
    while True:
        if i >= len(urls):
            if tried_s2: break
            tried_s2 = True; u = s2_pdf(d)
            if u and u not in urls: urls.append(u)
            if i >= len(urls): break
        u = urls[i]; i += 1
        try: r = S.get(u, timeout=90, allow_redirects=True)
        except Exception as ex: d["status"] = f"error {type(ex).__name__}"; continue
        if r.status_code != 200 or not r.content.startswith(b"%PDF") or len(r.content) < 20000:
            d["status"] = f"bad-response {r.status_code}"; continue
        fn = fname(d)
        if fn in existing_files: fn = fn[:-4] + "_" + re.sub(r"[^A-Za-z0-9]", "", d["id"].split(":", 1)[1])[-10:] + ".pdf"
        p = os.path.join(PDFDIR, fn)
        with open(p, "wb") as fh: fh.write(r.content)
        ok = title_in_pdf(p, d["title"])
        if ok is False: os.remove(p); d["status"] = "title-not-in-pdf"; continue
        d.update(file=fn, source_url=u, status="ok" if ok else "ok-no-textlayer"); existing_files.add(fn); return True
    if d.get("status") is None or d["status"] == "pending": d["status"] = "no-oa-url"
    return False


def cmd_add(args):
    m = load(); byid = {norm_id(d["id"]): d for d in m}
    files = set(pdf_index())
    new = []
    for path in args.seeds:
        for s in json.load(open(path)):
            s = dict(s); th = s.pop("themes", None) or ([s.pop("theme")] if s.get("theme") else [])
            th = [THEME_ALIAS.get(t, t) for t in th]; s.pop("theme", None); s.pop("on_file", None)
            s["id"] = norm_id(s["id"])
            if not re.match(r"^(arxiv|doi|nber|ssrn|book|url|jstor|file):", s["id"]):
                print("SKIP unrecognised id:", s["id"]); continue
            if s["id"] in byid:
                d = byid[s["id"]]
                d["themes"] = sorted(set(themes_of(d)) | set(th))
                for k in ("priority", "kind", "note"):
                    if s.get(k) and not d.get(k): d[k] = s[k]
                continue
            s["themes"] = th; s["added"] = TODAY; s["status"] = "pending"
            byid[s["id"]] = s; new.append(s); m.append(s)
    print(len(new), "new entries; resolving metadata", flush=True)
    resolve(new)
    for d in new:
        if not d["match"]: d["status"] = "id-title-mismatch"; print("MISMATCH", d["id"], "|", d.get("title")); continue
        if d["id"].split(":")[0] in ("book",) or args.no_fetch: d["status"] = "not-fetched"; continue
        fetch(d, files)
        print(d["status"], "|", d["id"], "|", d.get("file") or d.get("title"), flush=True)
        time.sleep(1 if d["id"].startswith("arxiv:") else 0.3)
        save(m)
    save(m); cmd_build(args)


# ---------------------------------------------------------------- user-supplied PDFs
def doi_names(doi):
    tail = doi.split("/", 1)[1] if "/" in doi else doi
    c = {tail, tail.split("/")[-1], doi.replace("/", "_"), requests.utils.quote(tail, safe=""), requests.utils.quote(tail.split("/")[-1], safe="")}
    return {x.lower() + ".pdf" for x in c}

def cmd_ingest(args):
    m = load(); files = set(pdf_index()); n = 0
    avail = {os.path.basename(p).lower(): p for p in glob.glob(os.path.join(args.dir, "*.pdf"))}
    for d in m:
        if d.get("file"): continue
        pre, val = (d["id"].split(":", 1) + [""])[:2]
        if pre == "doi": cands = doi_names(val)
        elif pre in ("nber", "ssrn", "arxiv"): cands = {val.lower() + ".pdf", f"ssrn-{val}.pdf"}
        else: continue
        hit = next((avail[c] for c in cands if c in avail), None)
        if not hit: continue
        ok = title_in_pdf(hit, d["title"])
        if ok is False: print("SKIP (title not found in PDF):", os.path.basename(hit), "for", d["id"]); continue
        fn = fname(d); shutil.copyfile(hit, os.path.join(PDFDIR, fn))
        d.update(file=fn, source_url="user-supplied", status="ok-user-supplied" if ok else "user-supplied-scan-no-textlayer")
        files.add(fn); n += 1; print("ingested", fn)
    save(m); print(n, "PDFs ingested"); cmd_build(args)


# ---------------------------------------------------------------- adopt files already in the folder
def cmd_adopt(args):
    m = load(); known = {d.get("file") for d in m}
    rows = {r["file"]: r for r in csv.DictReader(open(os.path.join(PDFDIR, "manifest.csv")))} if os.path.exists(os.path.join(PDFDIR, "manifest.csv")) else {}
    hints = json.load(open(args.hints)) if args.hints else {}
    new = []
    idx = pdf_index()
    for fn in sorted(idx):
        if not fn.endswith(".pdf") or fn in known: continue
        h = hints.get(fn, {}); r = rows.get(fn, {})
        ident = h.get("id") or r.get("identifier") or ""
        if not ident:
            t = pdf_text(pdf_path(fn, idx), 2)
            a = re.search(r"arXiv:\s?(\d{4}\.\d{4,5})", t); dd = re.search(r"\b(10\.\d{4,9}/[^\s\"<>]+[^\s\"<>.,;)\]])", t)
            ident = f"arxiv:{a.group(1)}" if a else (f"doi:{dd.group(1)}" if dd else "")
        if not ident:
            q = " ".join(fn[:-4].split("_")[2:]); yr = fn.split("_")[1]
            try:
                w = S.get("https://api.openalex.org/works", params={"search": q, "per-page": 5}, timeout=60).json().get("results", [])
                w = [x for x in w if str(x.get("publication_year")) in (yr, str(int(yr) - 1), str(int(yr) + 1))]
                if w and w[0].get("doi"): ident = "doi:" + w[0]["doi"].replace("https://doi.org/", "")
            except Exception: pass
            time.sleep(0.3)
        d = dict(id=ident or f"file:{fn[:-4]}", themes=h.get("themes", []), file=fn, status="ok", added=TODAY,
                 source_url=h.get("source_url", "open access (fetched 2026-12)"), title=" ".join(fn[:-4].split("_")[2:]))
        new.append(d)
    resolve([d for d in new if not d["id"].startswith("file:")])
    for d in new: verify_against_pdf(d); d.pop("pdf_urls", None); print(d["id"], "|", d.get("title"))
    m.extend(new); save(m); print(len(new), "adopted"); cmd_build(args)


def verify_against_pdf(d):
    """Accept resolved metadata only if the resolved title is printed in the PDF; else fall back to a file: id."""
    ok = title_in_pdf(pdf_path(d["file"]), d.get("title") or "")
    d["note"] = re.sub(r"\s*\[metadata unverified[^\]]*\]", "", d.get("note", "")).strip()
    if ok is False or not d.get("match", True):
        d["note"] = (d["note"] + " [metadata unverified: resolved title not found in PDF; check id]").strip()
    return ok

def cmd_recheck(args):
    """Re-resolve entries flagged unverified (fuzzy matching), then re-verify against the PDF text."""
    m = load(); bad = [d for d in m if "metadata unverified" in (d.get("note") or "") and d.get("file")]
    seedtitle = {id(d): " ".join(d["file"][:-4].split("_")[2:]) for d in bad}
    for d in bad: d["title"] = seedtitle[id(d)]
    resolve([d for d in bad if not d["id"].startswith("file:")])
    for d in bad:
        d.pop("pdf_urls", None)
        if verify_against_pdf(d) is False: d["title"] = seedtitle[id(d)]
        print("ok " if "unverified" not in d["note"] else "BAD", d["id"], "|", d.get("title"))
    save(m); cmd_build(args)


# ---------------------------------------------------------------- outputs
def link(i):
    p, v = (i.split(":", 1) + [""])[:2]
    return {"arxiv": f"https://arxiv.org/abs/{v}", "doi": f"https://doi.org/{v}", "url": v,
            "nber": f"https://www.nber.org/papers/{v}", "ssrn": f"https://papers.ssrn.com/abstract={v}"}.get(p, "")

def best_url(d):
    """A web address for the record: its identifier's landing page, else where the PDF came from."""
    u = link(d["id"])
    if u: return u
    p, v = (d["id"].split(":", 1) + [""])[:2]
    if p == "book" and re.fullmatch(r"[0-9Xx-]{10,17}", v): return f"https://openlibrary.org/isbn/{v.replace('-', '')}"
    for c in [d.get("source_url")] + list(d.get("pdf_urls") or []):
        if c and str(c).startswith("http"): return c
    return ""

def au(d):
    a = d.get("authors") or []
    return ", ".join(a[:3]) + (" et al." if len(a) > 3 else "")

def cmd_build(args):
    m = load(); T = json.load(open(THEMES))
    pri = {"core": 0, "important": 1, "frontier": 2}
    # manifest.csv
    with open(os.path.join(PDFDIR, "manifest.csv"), "w", newline="") as f:
        w = csv.writer(f)
        idx = pdf_index()
        w.writerow(["file", "folder", "themes", "priority", "kind", "authors", "year", "title", "identifier", "url", "status", "source_url"])
        for d in m:
            w.writerow([d.get("file") or "", os.path.dirname(idx.get(d.get("file") or "", "")), ";".join(themes_of(d)), d.get("priority", ""), d.get("kind", ""), "; ".join(d.get("authors") or []),
                        d.get("year"), d.get("title"), d["id"], link(d["id"]), "have" if d.get("file") else "missing", d.get("source_url", "")])
    have = [d for d in m if d.get("file")]; miss = [d for d in m if not d.get("file")]
    vn = open(os.path.join(LIT, "version_notes.md")).read() if os.path.exists(os.path.join(LIT, "version_notes.md")) else ""
    # README.md (PDF folder) and CATALOG.md (repo): same content
    L = ["# Literature — The Limits of Agentic Organizations / AI, the economy and the role of humans", "",
         "Generated by `literature/tools/lit.py build` from `literature/references.json` (do not edit by hand).", "",
         "- **File names:** `FirstAuthor_Year_ShortTitle.pdf`; two authors `A-B_`, three or more `A-etal_`.",
         "- **Every fetched file** is a valid PDF whose first pages contain the paper's title; identifiers were resolved via arXiv / OpenAlex.",
         "- **Priority:** core (must read) · important · frontier (recent, check status). Unmarked entries predate the priority field.",
         "- arXiv / NBER / SSRN files are preprints; cite the published version where one exists.", "",
         f"Last built: {TODAY} · {len(m)} works · {len(have)} PDFs on file · {len(miss)} without PDF.", "",
         "## Themes", "", "| Code | Theme | Works | PDFs |", "|---|---|---|---|"]
    for code, t in T.items():
        rows = [d for d in m if code in themes_of(d)]
        L.append(f"| `{code}` | {t['name']} | {len(rows)} | {sum(bool(d.get('file')) for d in rows)} |")
    L.append("")
    for code, t in T.items():
        rows = [d for d in m if code in themes_of(d)]
        if not rows: continue
        L += [f"## {t['name']} (`{code}`)", "", t.get("description", ""), "", "| Pri | File | Authors | Year | Title | ID |", "|---|---|---|---|---|---|"]
        for d in sorted(rows, key=lambda d: (pri.get(d.get("priority"), 3), d.get("file") is None, str(d.get("year")))):
            fn = f"`{d['file']}`" if d.get("file") else "*no PDF*"
            L.append(f"| {d.get('priority', '')} | {fn} | {au(d)} | {d.get('year')} | {d.get('title')} | [{d['id']}]({link(d['id'])}) |")
        L.append("")
    untagged = [d for d in m if not themes_of(d)]
    if untagged:
        L += ["## Not yet themed", ""] + [f"- `{d.get('file') or d['id']}` — {d.get('title')}" for d in untagged] + [""]
    L += ["## Without PDF — to obtain manually", "", "Paywalled, blocked, or no open copy found. DOIs can be dropped as PDFs named by DOI suffix in Downloads and picked up with `lit.py ingest`.", ""]
    for d in sorted(miss, key=lambda d: (pri.get(d.get("priority"), 3), d["id"])):
        L.append(f"- `{d['id']}` — {au(d)} ({d.get('year')}). *{d.get('title')}* [{d.get('status', '')}]{' · ' + d['priority'] if d.get('priority') else ''}")
    if vn: L += ["", vn.strip()]
    txt = "\n".join(L) + "\n"
    open(os.path.join(PDFDIR, "README.md"), "w").write(txt)
    open(os.path.join(LIT, "CATALOG.md"), "w").write(txt)
    # bibliography.bib
    out = []; keys = bibkeys(m)
    def esc(s): return re.sub(r"\$(?=\d)", r"\\$", (s or "").replace("&", r"\&").replace("_", r"\_").replace("%", r"\%").replace("#", r"\#"))
    for d in m:
        a = d.get("authors") or ["Anon"]; key = keys[id(d)]
        title = d.get("title") or ""; title = title.title() if title.isupper() else title
        f = {"author": " and ".join(esc(x) for x in a), "title": "{" + esc(title) + "}", "year": d.get("year")}
        p, v = (d["id"].split(":", 1) + [""])[:2]
        if p == "arxiv": typ = "misc"; f.update(eprint=v, archivePrefix="arXiv", howpublished=f"arXiv:{v}")
        elif p == "doi":
            typ = "article"; f["doi"] = v
            if d.get("venue"): f["journal"] = esc(d["venue"])
        elif p == "nber": typ = "techreport"; f.update(institution="National Bureau of Economic Research", type="NBER Working Paper", number=v)
        elif p == "book": typ = "book"; f["publisher"] = esc(d.get("venue", ""))
        else: typ = "misc"; f["howpublished"] = esc(d.get("venue") or link(d["id"]))
        if p != "doi" and best_url(d): f["url"] = best_url(d)
        if d.get("note"): f["note"] = esc(d["note"])
        if d.get("file"): f["file"] = d["file"]
        f["keywords"] = ",".join(themes_of(d))
        out.append(f"@{typ}{{{key},\n" + ",\n".join(f"  {k} = {v}" if str(v).startswith("{") else f"  {k} = {{{v}}}" for k, v in f.items()) + "\n}\n")
    open(os.path.join(LIT, "bibliography.bib"), "w").write("\n".join(out).replace("journal = {INFORMS Journal on Applied Analytics}", "journal = {Interfaces}"))
    print(f"built: {len(m)} works, {len(have)} PDFs, {len(miss)} missing")


def bibkeys(m):
    """{id(record): BibTeX key}, in catalogue order (the keys of bibliography.bib). A record's own `bibkey` field, if
    set, is used as is, so that keys stay stable when records are merged or removed; other keys are derived from the
    first author, year and first title word, with a letter suffix on collisions."""
    fixed = {d["bibkey"] for d in m if d.get("bibkey")}
    seen = {}; out = {}
    for d in m:
        if d.get("bibkey"):
            out[id(d)] = d["bibkey"]; continue
        a = d.get("authors") or ["Anon"]
        sur = re.sub(r"[^A-Za-z]", "", ascii(a[0].split()[-1] if a[0].split() else "anon")).lower() or "anon"
        wds = [x for x in re.findall(r"[A-Za-z]+", ascii(d.get("title") or "").lower()) if x not in {"a", "an", "the", "of", "on", "and", "for", "in", "to", "why", "what", "how", "do", "when"}]
        base = f"{sur}{d.get('year')}{wds[0] if wds else ''}"
        key = base
        while key in seen or key in fixed:
            seen[base] = seen.get(base, 0) + 1
            key = base + "abcdefghijklmnop"[seen[base] % 16]
        seen.setdefault(key, 0)
        out[id(d)] = key
    return out


def folder_name(s):
    s = re.sub(r"\\[a-zA-Z]+\s*|[{}]", "", s)
    s = s.replace(": ", " - ")
    s = re.sub(r'[<>:"/\\|?*]', "", s).replace(". ", " - ", 1) if s.startswith("Part ") else re.sub(r'[<>:"/\\|?*]', "", s)
    return re.sub(r"\s+", " ", s).strip().rstrip(".")


def cmd_organize(args):
    """Move each PDF into the folder of the first essay chapter that cites it (Part/NN Chapter); PDFs the essay does not
    cite go to ARCHIVE_DIR/<first theme>. The map comes from atlas/tools/chapterbib.py. --dry-run lists only."""
    m = load(); T = json.load(open(THEMES))
    chapters = json.load(open(args.map)); keys = bibkeys(m); first = {}
    last = 0
    for i, c in enumerate(chapters):
        ch = c["chapter"]; num = re.match(r"(\d+) (.*)", ch)
        if num: last = int(num.group(1))
        if not num and i > 0: last += 1  # unnumbered sections after the chapters (Coda, notes) count on
        name = f"{last:02d} {num.group(2)}" if num else (f"00 {ch}" if i == 0 else f"{last:02d} {ch}")
        folder = os.path.join(folder_name(c["part"]), folder_name(name)) if c.get("part") else folder_name(name)
        for k in c["keys"]: first.setdefault(k, folder)
    idx = pdf_index(); moves = []; dest_of = {}
    for d in m:  # a file shared by several records goes to a chapter that cites any of them
        fn = d.get("file")
        if fn and first.get(keys[id(d)]): dest_of.setdefault(fn, first[keys[id(d)]])
    done = set()
    for d in m:
        fn = d.get("file")
        if not fn or fn not in idx or fn in done: continue
        done.add(fn); dest = dest_of.get(fn)
        if not dest:
            th = (themes_of(d) or ["unthemed"])[0]
            dest = os.path.join(ARCHIVE_DIR, folder_name((T.get(th) or {}).get("name") or th))
        new = os.path.join(dest, fn)
        if os.path.normpath(idx[fn]) != os.path.normpath(new): moves.append((idx[fn], new))
    print(len(moves), "PDFs to move")
    from collections import Counter
    for k, v in sorted(Counter(os.path.dirname(b) for a, b in moves).items()): print(f"  {v:4d}  {k}")
    if args.dry_run: return
    for a, b in moves:
        os.makedirs(os.path.join(PDFDIR, os.path.dirname(b)), exist_ok=True)
        os.rename(os.path.join(PDFDIR, a), os.path.join(PDFDIR, b))
    for dp, dn, fn in sorted(os.walk(PDFDIR), reverse=True):  # remove emptied folders
        if dp != PDFDIR and not dn and not fn: os.rmdir(dp)
    print(len(moves), "moved"); cmd_build(args)


def cmd_map(args):
    """READING_MAP.md: per theme group and theme, works with priority, ordered core -> important -> frontier, with notes."""
    m = load(); T = json.load(open(THEMES)); pri = {"core": 0, "important": 1, "frontier": 2}
    L = ["# Reading map", "", f"Generated by `lit.py map` on {TODAY} from `references.json`. Only works with a priority appear here; the full list is `CATALOG.md`.", "",
         "Tags in notes: PRE-EMPTS (states one of our results) · CONTRADICTS (tension with the floor thesis) · EXTENDS (adds a mechanism) · CALIBRATES (gives a parameter).", ""]
    groups = {}
    for code, t in T.items(): groups.setdefault(t["group"], []).append(code)
    for g, codes in groups.items():
        rows_g = [(c, [d for d in m if c in themes_of(d) and d.get("priority")]) for c in codes]
        if not any(r for _, r in rows_g): continue
        L += [f"## {g}", ""]
        for c, rows in rows_g:
            if not rows: continue
            L += [f"### {T[c]['name']} (`{c}`)", ""]
            for d in sorted(rows, key=lambda d: (pri.get(d["priority"], 3), -int(str(d.get("year") or 0)[:4] or 0))):
                pdf = "" if d.get("file") else " · *no PDF*"
                L.append(f"- **[{d['priority']}]** {au(d)} ({d.get('year')}). *{d.get('title')}*. `{d['id']}`{pdf}" + (f" — {d['note']}" if d.get("note") else ""))
            L.append("")
    open(os.path.join(LIT, "READING_MAP.md"), "w").write("\n".join(L) + "\n"); print("READING_MAP.md written")


def cmd_watch(args):
    """Query arXiv for recent papers matching literature/watch.json; write candidates (not yet in references.json) to watch/<date>.md."""
    W = json.load(open(os.path.join(LIT, "watch.json"))); known = {norm_id(d["id"]) for d in load()}
    since = args.since or W.get("last_run") or "2026-01-01"
    ns = {"a": "http://www.w3.org/2005/Atom"}; out = {}
    for q in W["queries"]:
        entries = []
        for attempt in range(4):  # arXiv answers throttled requests with an empty feed, not an error
            r = S.get("https://export.arxiv.org/api/query", params={"search_query": q["q"], "sortBy": "submittedDate", "sortOrder": "descending", "max_results": args.n}, timeout=90)
            try: entries = ET.fromstring(r.text).findall("a:entry", ns)
            except ET.ParseError: entries = []
            if entries: break
            time.sleep(15 * (attempt + 1))
        if not entries: print("WARNING: no results for", q["label"], "(throttled?)")
        for e in entries:
            pub = (e.find("a:published", ns).text or "")[:10]
            if pub < since: continue
            aid = re.sub(r"v\d+$", "", e.find("a:id", ns).text.split("/abs/")[-1])
            if "arxiv:" + aid in known: continue
            t = " ".join(e.find("a:title", ns).text.split()); ab = " ".join(e.find("a:summary", ns).text.split())
            au_ = [a.find("a:name", ns).text for a in e.findall("a:author", ns)]
            out.setdefault(aid, dict(title=t, authors=au_, date=pub, abstract=ab, hits=[]))["hits"].append(q["label"])
        time.sleep(3)
    os.makedirs(os.path.join(LIT, "watch"), exist_ok=True)
    L = [f"# arXiv watch {TODAY} (submitted since {since})", "", f"{len(out)} candidates not yet in references.json. Triage: copy the relevant ones into a seed file with themes and priority, then `lit.py add`.", ""]
    for aid, c in sorted(out.items(), key=lambda kv: (-len(kv[1]["hits"]), kv[1]["date"])):
        a = ", ".join(c["authors"][:3]) + (" et al." if len(c["authors"]) > 3 else "")
        L += [f"- **{c['title']}** — {a} ({c['date']}) `arxiv:{aid}` [{', '.join(c['hits'])}]", f"  > {c['abstract'][:400]}{'…' if len(c['abstract']) > 400 else ''}"]
    open(os.path.join(LIT, "watch", f"{TODAY}.md"), "w").write("\n".join(L) + "\n")
    W["last_run"] = TODAY; json.dump(W, open(os.path.join(LIT, "watch.json"), "w"), indent=1)
    print(len(out), "candidates ->", f"watch/{TODAY}.md")


def cmd_cited(args):
    """Scan the repo's notes (.md, .tex) for arXiv ids and DOIs that are not in references.json; write seeds/cited_missing.json."""
    root = os.path.dirname(LIT); known = {norm_id(d["id"]) for d in load()}; found = {}
    for dp, dn, fn in os.walk(root):
        dn[:] = [x for x in dn if x not in (".git", "data", "literature", "__pycache__", "node_modules")]
        for f in fn:
            if not f.endswith((".md", ".tex")): continue
            path = os.path.join(dp, f); txt = open(path, errors="ignore").read()
            for a in re.findall(r"(?i)arxiv[:\s/]*(?:abs/)?(\d{4}\.\d{4,5})", txt): found.setdefault(norm_id("arxiv:" + a), set()).add(os.path.relpath(path, root))
            for dd in re.findall(r"\b(10\.\d{4,9}/[^\s,;)\]`*|]+)", txt):
                dd = dd.rstrip(".")
                found.setdefault(norm_id("doi:" + dd), set()).add(os.path.relpath(path, root))
    miss = {k: v for k, v in found.items() if k not in known}
    seeds = [dict(id=k, themes=[], title="", note="cited in " + ", ".join(sorted(v)[:3])) for k, v in sorted(miss.items())]
    json.dump(seeds, open(os.path.join(LIT, "seeds", "cited_missing.json"), "w"), indent=1)
    print(len(found), "ids cited in notes;", len(miss), "not in references.json -> seeds/cited_missing.json")


def alt_urls(d):
    """Other open copies by title: OpenAlex locations (repositories, author pages) and Semantic Scholar."""
    urls = []
    try:
        r = S.get("https://api.openalex.org/works", params={"search": d["title"], "per-page": 5}, timeout=60).json()
        for w in r.get("results", []):
            if not title_match(w.get("title") or "", d["title"]): continue
            for loc in [w.get("best_oa_location")] + (w.get("locations") or []):
                if loc and loc.get("pdf_url") and loc["pdf_url"] not in urls: urls.append(loc["pdf_url"])
    except Exception: pass
    time.sleep(0.3)
    try:
        r = S.get("https://api.semanticscholar.org/graph/v1/paper/search", params={"query": d["title"], "limit": 3, "fields": "title,openAccessPdf,externalIds"}, timeout=60)
        for w in (r.json().get("data") or []) if r.status_code == 200 else []:
            if not title_match(w.get("title") or "", d["title"]): continue
            u = (w.get("openAccessPdf") or {}).get("url")
            if u and u not in urls: urls.append(u)
            ax = (w.get("externalIds") or {}).get("ArXiv")
            if ax: urls.append(f"https://arxiv.org/pdf/{ax}")
    except Exception: pass
    time.sleep(1.2)
    return urls

def cmd_retry(args):
    """Second chance for works without PDF: search other open copies by title."""
    m = load(); files = set(pdf_index()); n = 0
    todo = [d for d in m if not d.get("file") and d.get("title") and not d["id"].startswith(("book:",)) and (not args.priority or d.get("priority"))]
    print(len(todo), "works without PDF to retry", flush=True)
    for d in todo:
        old = set(d.get("pdf_urls") or []); urls = [u for u in alt_urls(d) if u not in old]
        if not urls: continue
        d["pdf_urls"] = urls
        if fetch(d, files): n += 1
        print(d["status"], "|", d["id"], "|", d.get("file") or d["title"][:70], flush=True)
        save(m)
    save(m); print(n, "recovered"); cmd_build(args)


def cmd_status(args):
    from collections import Counter
    m = load()
    print("works", len(m), "| PDFs", sum(bool(d.get("file")) for d in m))
    print("themes", Counter(t for d in m for t in themes_of(d)).most_common())
    print("priority", Counter(d.get("priority", "-") for d in m))
    print("status", Counter(d.get("status") for d in m))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("add"); a.add_argument("seeds", nargs="+"); a.add_argument("--no-fetch", action="store_true")
    i = sp.add_parser("ingest"); i.add_argument("--dir", default=DOWNLOADS)
    d = sp.add_parser("adopt"); d.add_argument("--hints", help="JSON {file: {id, themes}}")
    sp.add_parser("build"); sp.add_parser("status"); sp.add_parser("recheck"); sp.add_parser("map"); sp.add_parser("cited")
    rt = sp.add_parser("retry"); rt.add_argument("--priority", action="store_true", help="only works that have a priority")
    o = sp.add_parser("organize"); o.add_argument("--map", default=os.path.join(os.path.dirname(LIT), "atlas", "refs", "chapter_keys.json")); o.add_argument("--dry-run", action="store_true")
    w = sp.add_parser("watch"); w.add_argument("--since"); w.add_argument("--n", type=int, default=100)
    args = ap.parse_args()
    {"add": cmd_add, "ingest": cmd_ingest, "adopt": cmd_adopt, "build": cmd_build, "status": cmd_status, "recheck": cmd_recheck, "map": cmd_map, "watch": cmd_watch, "cited": cmd_cited, "retry": cmd_retry, "organize": cmd_organize}[args.cmd](args)
