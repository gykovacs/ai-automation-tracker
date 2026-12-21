# Literature tools

Everything goes through `lit.py`. Run it from `literature/` with `python3 -I tools/lit.py <command>`.

| File | Role |
|---|---|
| `../references.json` | Master record: one entry per work, with or without PDF. Fields: `id`, `title`, `authors`, `year`, `venue`, `themes` (list), `priority` (core / important / frontier), `kind`, `note`, `file`, `status`, `source_url`, `added`. |
| `../themes.json` | Theme codes, names and groups. Add a theme here first, then use its code in seeds. |
| `../seeds/*.json` | Seed lists as they were added (audit trail). |
| `../CATALOG.md` | Generated catalogue by theme, also written as `README.md` in the PDF folder. Do not edit. |
| `../bibliography.bib` | Generated BibTeX; `keywords` = themes, `file` = PDF name. |
| `../version_notes.md` | Hand-written notes on files that differ from the cited version; appended to the catalogue. |

PDFs live outside the repo, in `/mnt/g/My Drive/workspaces/github/ai_organization/literature/` (override with `LIT_PDF_DIR`).

## Commands

- `add seeds/X.json [...]` — new ids are resolved (arXiv API, OpenAlex, NBER) and the open-access PDF is fetched (seed `oa_pdf`, then arXiv / OpenAlex locations, then Semantic Scholar). A PDF is kept only if its first three pages contain at least 60% of the title words. Ids already present only gain the new themes. Use `--no-fetch` to record without downloading.
- `ingest [--dir D]` — picks up user-supplied PDFs named by DOI suffix (default: Windows Downloads), checks the title, and copies them in.
- `adopt [--hints H.json]` — registers PDFs already in the folder but not in `references.json`. It reads the identifier from the PDF, or searches OpenAlex by title, and accepts the metadata only if the resolved title is printed in the PDF.
- `recheck` — re-resolves entries flagged `metadata unverified`.
- `build` — regenerates the catalogue, the PDF-folder manifest and README, and `bibliography.bib`.
- `status` — counts by theme, priority and status.

## Seed format

```json
[{"id": "arxiv:2603.20617", "themes": ["econ-strategic"], "title": "The AI Layoff Trap",
  "authors": "Falk; Tsoukalas", "year": 2026, "priority": "core", "kind": "theory",
  "oa_pdf": null, "note": "one line: claim, and why it matters here"}]
```

Ids: `arxiv:`, `doi:`, `nber:w12345`, `ssrn:1234567`, `book:<ISBN or key>`, `url:<https://...>`. Entries adopted without a resolvable id get `file:<stem>`.

## Conventions

- File names are `FirstAuthor_Year_ShortTitle.pdf`; two authors `A-B_`, three or more `A-etal_`.
- Requests use a generic User-Agent and carry no personal information.
- Downloads are untrusted: only `pdftotext` reads them, and nothing in them is executed.

The older scripts (`refs*.py`, `meta.py`, `download.py`, `retry_s2.py`, `manifest.py`, `bib.py`) built the first 211 entries. They are kept for provenance and superseded by `lit.py`.

## PDF folders

PDFs sit in subfolders of the PDF folder that follow the extended essay: `Part .../NN Chapter`, plus `00 Introduction`,
`23 Coda ...` and `Archive - not cited in the essay/<theme>`. A PDF cited in several chapters is filed under the first. Every
command finds PDFs by file name in any subfolder, so file names must stay unique. New PDFs land in the top folder; to
re-file after the essay changes, run from `essay/`: `python3 -I tools/chapterbib.py`, then from `literature/`:
`python3 -I tools/lit.py organize` (add `--dry-run` to list the moves first). `manifest.csv` has a `folder` column.

## Stable keys and merged versions

Every record carries `bibkey`, its BibTeX key, fixed on 2026-12-20 so that keys no longer shift when records are
merged or removed; `bibkeys()` uses it and derives keys only for records without one (new records get a fresh key that
avoids all fixed ones). Duplicates were merged into one record per work: the cited version, else the published one.
`alt_ids` lists the other ids of the same work (preprint, working paper, other DOI), and `alt_files` lists PDFs of other
versions that are kept on disk but not filed by `organize`. Byte-identical duplicate PDFs were deleted.
