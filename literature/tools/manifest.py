import json, csv, sys, os
m = json.load(open("dl/meta_dl.json")); lit = sys.argv[1]
CAT = {"org-econ": "Organization theory & economics", "info-theory": "Information theory, communication & computational complexity, queueing",
       "human-capacity": "Human information capacity, attention & automation", "oversight": "Alignment, preference learning & scalable oversight",
       "verification": "Verification, evaluation & correlated errors", "llm-mas": "LLMs: context, information distortion & multi-agent systems",
       "coordination": "Coordination & communication complexity of organizational decisions (WP E)",
       "c4-route": "Drifting preferences, data-rate limits, rational inattention & preference elicitation (C4 route)"}
def link(i):
    if i.startswith("arxiv:"): return f"https://arxiv.org/abs/{i[6:]}"
    if i.startswith("doi:"): return f"https://doi.org/{i[4:]}"
    return ""
def au(d):
    a = d.get("authors") or []
    return ", ".join(a[:3]) + (" et al." if len(a) > 3 else "")
with open(os.path.join(lit, "manifest.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["file", "category", "authors", "year", "title", "identifier", "url", "status", "source_url"])
    for d in m: w.writerow([d.get("file") or "", d["cat"], "; ".join(d.get("authors") or []), d.get("year"), d["title"], d["id"], link(d["id"]), "have" if d.get("file") else "missing", d.get("source_url", "")])
have = [d for d in m if d.get("file")]; miss = [d for d in m if not d.get("file")]
L = ["# Literature — The Limits of Agentic Organizations", "",
 "PDF literature for the research programme in `ai_organization_research/agentic_organizations_research_plan.md`.", "",
 "## Conventions", "",
 "- **File names:** `FirstAuthor_Year_ShortTitle.pdf`; two authors → `A-B_`, three or more → `A-etal_`. Short title = first 6 non-stopword words. Year = year of the version on file (for arXiv, first-posting year).",
 "- **Machine-readable manifest:** `manifest.csv` (one row per reference, including missing ones; `status` = have/missing; `source_url` = where the PDF was fetched from).",
 "- **Verification:** every file was checked to be a valid PDF whose first pages contain the paper's title; every identifier was resolved (arXiv API / OpenAlex) and matched against the expected title.",
 "- arXiv files are preprints; cite the published version where one exists.", "",
 f"Last updated: 2026-12-11 · {len(have)} PDFs on file · {len(miss)} references still missing (DOIs listed below).", ""]
for c, name in CAT.items():
    rows = [d for d in m if d["cat"] == c]
    L += [f"## {name}", "", "| File | Authors | Year | Title | ID |", "|---|---|---|---|---|"]
    for d in sorted(rows, key=lambda d: (d.get("file") is None, d.get("year") or "")):
        fn = f"`{d['file']}`" if d.get("file") else "*missing*"
        L.append(f"| {fn} | {au(d)} | {d.get('year')} | {d['title']} | [{d['id']}]({link(d['id'])}) |")
    L.append("")
L += ["## Missing — DOIs to obtain manually", "", "No open-access copy could be fetched automatically (paywalled, blocked, or only a landing page).", ""]
for d in miss: L.append(f"- `{d['id'][4:] if d['id'].startswith('doi:') else d['id']}` — {au(d)} ({d.get('year')}). *{d['title']}*")
L += ["", "## Books referenced in the plan (not fetched)", "",
 "- Cover & Thomas, *Elements of Information Theory* (2nd ed., 2006)",
 "- Kushilevitz & Nisan, *Communication Complexity* (1997)",
 "- Marschak & Radner, *Economic Theory of Teams* (1972)",
 "- Simon, *Administrative Behavior* (1947); Arrow, *The Limits of Organization* (1974)",
 "- Polyanskiy & Wu, *Information Theory: From Coding to Learning* (CUP, 2025)"]
L += ["", "## Version notes (file differs from the cited version)", "",
 "- `Ide-Talamas_2023_...`: arXiv 2312.05481 **v12 (May 2025)**, nearly identical to the JPE 2025 article (`Ide-Talamas_2025_...`). JPE online appendix (proofs, multi-layer case) not on file.",
 "- `Garicano-RossiHansberg_2015_...`: CEP Occasional Paper 43 (Oct 2014), not the Annual Review of Economics typeset version; pagination differs.",
 "- `Agrawal-etal_2019_...`: NBER WP 24626 (2018), not the Information Economics and Policy version. `Athey-etal_2020_...`: NBER WP 26673, not AEA P&P.",
 "- `Alonso-etal_2008_...`, `Dessein-etal_2016_...`: author manuscripts (DGS 2016 includes online appendices); page numbers are not journal pages.",
 "- `Aldridge-etal_2019_...`: 2nd edition (arXiv 1902.06002v4, May 2026).",
 "- `Xu-etal_2025_...`: arXiv 2506.00532 v2 (March 2026).",
 "- `Kim-etal_2025_Towards_Science_Scaling_Agent_Systems` is the preprint of `Kim-etal_2026_Capable_language_models...` (Nature MI); conclusions were softened in the journal version: cite NMI.",
 "- `Neuhoff-Gilbert_1982_...`: scan; the first page is the last page of the preceding article. `Radner_1962_...`, `Galbraith_1974_...`, `Witsenhausen_1968_...`: image scans (no/poor text layer; OCR needed).",
 "- `Bernstein-etal_2013_...`: arXiv posting of the Math. Oper. Res. 2002 paper; `Ambainis-etal_1999_...` published in J. ACM 49(4), 2002.",
 "- `Reis_2006_...`: NBER WP 11820 (2005), not the Review of Economic Studies version. `Alvarez-etal_2011_...`: NBER WP 15852 (2010), not the QJE version. `Mackowiak-Wiederholt_2009_...`: ECB WP 1009 (2009), not the AER version; page numbers are not journal pages.",
 "- `Guo-Kostina_2021_...`: arXiv 2002.01581 v4 (Sept 2021), journal-equivalent preprint of IEEE TIT 67(12). `Weissman-etal_2013_...`: arXiv 1109.0351 v2 (Oct 2012), preprint of IEEE TIT 59(3).",
 "- `Bandiera-etal_2020_...`: NBER WP 23248 (2017), not the JPE version. `Rajan-Wulf_2006_...`: NBER WP 9633 (2003), not the REStat version. `Mark-etal_2008_...`, `Gonzalez-Mark_2004_...`, `Iqbal-Horvitz_2007_...`: author copies of the CHI papers."]
open(os.path.join(lit, "README.md"), "w").write("\n".join(L) + "\n")
print(len(have), "have;", len(miss), "missing")
