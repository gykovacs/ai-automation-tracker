# Website: AI Automation Tracker

`index.html` is the whole page (vanilla JS, inline CSS and SVG, no libraries or fonts, so it works offline and on GitHub Pages); `atlas.json` is generated from `atlas/atlas.tex`, so the site and the PDF say the same thing. The one external script is the GoatCounter visit counter (no cookies; it does not count localhost): each view and each entry opened counts as a page (`/#map`, `/#chapter-5/a1`), and a PDF download as an event. The statistics are at gykovacs.goatcounter.com. Do not edit `atlas.json` or `pdf/` by hand.

Rebuild, from `atlas/`: run the usual build (which runs `tools/chapterbib.py` and makes the PDF), then `python3 -I tools/site_data.py`. The script also copies `atlas.pdf` into `pdf/someone-has-to-check.pdf`, which the front page offers under "Read the atlas".

## Views (by the hash in the address)

- `#home`: title, subtitle, author line, the opening of the abstract, the tally of all tests by status, the map (colour switch only), the five questions with their status bars, how the tracker works, the download and the abstract.
- `#map`: the map with all its controls. Each of the five questions (and the two synthesis parts) is an island; each chapter is a cluster of hexagons; each hexagon is an entry. In the default colouring a hexagon is striped by its tests (met, partly met, not met, untested); it can be recoloured by the source of the limit or by weight. "Size by weight" shrinks hexagons from load-bearing to counted apart; a † badge marks an entry that rests partly on present capability. The islands can be regrouped by source or by weight (clusters are then the questions). Highlighting by word, source, weight, status or † dims the rest without moving anything. Pointing at or tabbing to a hexagon shows a card (title, chapter, the summary sentence, the status bar, tags); selecting it opens the entry. On touch screens the first tap shows the card, with a link to read. The layout is computed for the available width, so it reflows from desktop to phone.
- `#list`: all entries, grouped by question, source or weight, filtered by status, search or capability tests, with one mark per test.
- `#tests`: all tests, filtered by part, status or search.
- One page per chapter (`#introduction`, `#chapter-N`, `#conclusion`, `#coda`); `#chapter-N/aK` opens entry K of chapter N. Citations open their reference. Old links to `#grid` and `#network` go to `#map`.

The header has a theme button (automatic, light, dark); the choice is kept in the browser. The list and test views answer the `claude:export` event with their rows.

## Data

Fields per entry in `atlas.json` besides the text: `summary` (the opening sentence of the claim, two when the first is very short, as plain text; used by the map card), `source`, `chapter` (label of its chapter), `weight`, `status`, `cap` (capability tests), `dag`. The weight is derived in `tools/site_data.py` (function `weights`) from the three items of "Which reasons carry the weight"; entries of the chapters the atlas counts apart are "Counted apart". Entries do not refer to each other, so there are no links between them. Top level: `site`, `title`, `subtitle`, `author`, `email` (when the tex gives one), `date`, `abstract`, `parts`, `chapters`, `weights` (the order of the weight groups), `downloads`, `refs`. All counts on the page are computed from these fields.

Preview locally with `python3 -I -m http.server` from this folder; opening the file directly does not work, because the page fetches `atlas.json`.
