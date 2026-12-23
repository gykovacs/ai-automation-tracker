# Signals

News filed against the atlas: deployments, incidents, rulings, regulation, labour news, launches. A signal shows
where things are moving. **It never changes a test's status**: only published research, read in full, does that.
Signals appear only on the site (the Signals view, the home page and each entry); **the PDF stays free of them**.

One YAML file per month (`2026-12.yaml`), a list of records, newest first:

```yaml
- date: 2026-12-22          # publication date of the item
  title: Our own short headline
  outlet: Name of the outlet or organisation
  url: https://...
  source: primary | news | vendor          # vendor: a company's claim about its own product or results
  kind: deployment | incident | regulation | court | labour | market | product | research
  sector: software | finance | health | law | public | education | media | customer-service | logistics | science | general
  chapters: [8]             # chapter numbers (1-18; 21 jobs and pay; 22 capability), or [] when it fits none
  entry: verification-needs-an-independent-anchor   # an entry id, or null
  test: 8.1a                # a test id, only if the item bears on its exact criterion, or null
  direction: giving-way | holding   # does it suggest the limit is giving way, or holding?
  summary: One or two sentences in our own words, at most 45 words.
  why: One sentence on how it bears on the entry, test or chapter.
```

Rules: read the item in full before filing it (no paywalled headlines, no search snippets); prefer the primary
source; say only what the source says, and label vendor claims; no quotation longer than 15 words; one signal per
story; file at the deepest level that truly fits; every collection also looks for items that point against the atlas.

The question of each signal follows from its chapter. A signal with no chapter is **unfiled**: when several unfiled
signals share a theme, the theme is a candidate for a new entry.

`sources.yaml` lists the sources every collection checks besides web search, grouped by type, with the questions their
items usually land under. Search barely indexes the last few days, so these carry each run; they never replace reading
the item itself.

`python3 atlas/tools/signals.py` checks every record against the atlas and writes `site/signals.json`.
