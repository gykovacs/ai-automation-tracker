# Sources of the atlas

The atlas is written here, in Markdown. `tools/build.py` assembles these files into `atlas.tex` and
`test_status.json`; those are generated and must not be edited by hand.

```
entries/      one file per entry (94 files)
chapters/     one file per chapter: its opening, its entries ({{entry <id>}} lines), "Where the chapter stands"
              and "Where the ideas come from"
outline.yaml  the order of the files; template.tex the LaTeX preamble and title page
abstract.md, introduction.md, part-*.md, conclusion.md, coda.md, authors-note.md
```

Moving an entry means moving its `{{entry <id>}}` line.

## An entry file

```
---
id: requests-rest-on-shared-ground-the-ai-lacks      # equals the file name; never change it
title: Requests rest on shared ground the AI lacks
source: structural                                    # structural | institutional | market | capability
---
The statement of the limit ...

## Example
...

## Tests
1. **not met** † On underspecified tasks ...
   - Evidence: the figures that decide the status, with their references [@pu2026lhaw]
   - Basis: a note on why the status was given (not printed)
   - Sources: @pu2026lhaw, @laban2025llms
   - Note: an internal remark (printed only as a LaTeX comment)
2. **untested** ...

Optional text after the list (pointers to tests counted elsewhere).

## Research so far
...
```

Statuses: `met`, `partly met`, `not met`, `untested`. **Met always means the limit gives way.** A test
that is not untested needs an Evidence line or Sources. † marks a threshold of present capability.

## Writing conventions

| Markdown | meaning |
|---|---|
| `*text*`, `**text**` | emphasis, bold |
| `[@key]`, `[@a; @b]` | citation in parentheses (keys from `literature/bibliography.bib`) |
| `@key` | citation in the text: "Author (year)" |
| `[[entry-id]]` (not in entry files) | pointer to an entry: its title, plus "(Chapter n)" if it sits in another chapter |
| `[[entry-id\|-]]` | the title only |
| `[[entry-id\|ch]]` | "Chapter n, *title*" |
| `Chapter [[ch:goals]]` | a chapter's number |
| `$...$`, `\command{...}` | mathematics and other LaTeX, passed through |

**Entries are independent of each other:** an entry file never points to another entry or to a chapter, so it
reads on its own wherever it is placed (the build fails otherwise). Pointers belong only in chapter, part and
front-matter files; they use ids, so renaming an entry breaks nothing.

## Rules for content

- Numbers only from works read in full; an abstract-only work is not used for figures or a status.
- A proxy does not decide a test.
- Every status other than untested cites its works.
- New works go through `literature/tools/lit.py` first.

## Build

```
python3 tools/build.py            # fails on unknown pointers, entries used twice or missing, bad tests
```
then the PDF and site steps in `atlas/tools/README.md`.
