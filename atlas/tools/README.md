# Build tools of the atlas

- `build.py`: assembles `src/` (outline, chapters, entries) into `atlas.tex` and `test_status.json`. Fails on unknown
  pointers, entries used twice or never, malformed tests, and an entry that refers to another. `srclib.py` holds the
  Markdown-to-LaTeX conversion.
- `bibsync.py`: appends to `references.bib` every key cited in `atlas.tex` that is in `literature/bibliography.bib`;
  entries already in `references.bib` (with hand fixes) are kept.
- `chapterbib.py`: puts a short reference list after each entry, chapter opening and state of research. It runs
  bibtex once per piece in `refs/` (generated, not tracked) and writes `refs/unit_refs.tex`, which the preamble reads,
  and `refs/chapter_keys.json` for `lit.py organize`.
- `tally.py`: counts the test statuses in `atlas.tex`, to update the tallies in the text.
- `to_markdown.py --read`: writes the atlas as GitHub Markdown into `read/` and the Contents of the root README.
- `figures.py`: writes `fig/figures.tex` (generated, not tracked), the TikZ figures of the PDF: the map of
  the atlas, the ledger of all tests, the part and chapter figures and the striped hexagon of each entry. It
  reads `atlas.tex` through `site_data.build_doc()`, so the PDF's figures and the site show the same data.
- `readme_assets.py`: writes the README's images into `../docs/` (banner, tests, map; a light and a dark SVG
  each) by compiling the figures of `fig/figures.tex` with the PDF's fonts. Run it after `figures.py`.
- `updates.py`: the list of updates in `src/updates.yaml`, newest first, whose newest date is the draft's date.
  `build.py` prints it in the PDF after the contents and `site_data.py` puts it on the site's home page; run alone,
  after `site_data.py`, it writes the newest three into the root README. `updates.py --since REF` lists the tests
  whose status changed since a git commit or tag, ready to paste into `src/updates.yaml`.
- `signals.py`: checks the news filed in `../signals/*.yaml` (chapters, entries and test ids must exist; see
  `signals/README.md`) and writes `site/signals.json` for the site's Signals view. Run it after `site_data.py`.
  Signals never change a test's status.
- `axes.py`: checks `src/axes.yaml`, which places every entry by question (row), level (column) and trend, and
  writes `site/axes-draft.json` for the site's grid page (`#axes`). `figures.py` draws the same placements as
  Figure 3 of the PDF. Every entry must be placed exactly once.
- `site_data.py`: writes `site/atlas.json` and copies the PDF to `site/pdf/`.
- `to_markdown.py`: writes the GitHub Markdown version (README, one file per chapter, TESTS.md) into a given folder.
- `biblinks.py`: gives every entry of `references.bib` a clickable link.

Order, from `atlas/`: `build.py`, `figures.py`, `bibsync.py`, `pdflatex atlas`, `chapterbib.py`, `pdflatex atlas` twice, then
`site_data.py`, `to_markdown.py --read`, `readme_assets.py`, `updates.py`, `signals.py` and `axes.py`.

## Test statuses

Each test in an entry file is a numbered line starting with its status in bold: `met`, `partly met`, `not met` or
`untested` (nothing measures it yet). Its Evidence, Basis and Sources lines sit right under it, so status and evidence
change together in one file.
