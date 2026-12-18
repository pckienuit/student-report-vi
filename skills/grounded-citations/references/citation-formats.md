# Citation Formats per Output Target

The ledger is format-agnostic: `sources.py render --style ...` emits the
reference block, while this guide defines placement and inline markers per
deliverable format.

## Markdown / Chat Answers

Inline `[n]` immediately after the sentence. Block at the end:

```markdown
## Sources

[1] https://example.com/a — Page title
[2] https://example.com/b
```

`--style plain` emits a bare `Sources:` header for compact chat replies.

## PDF via LaTeX

Use `--style footnotes` and map each id to `\footnote{}` at first use, or keep
numeric markers and emit an endnotes section. For a bibliography-shaped report
(such as IEEE style in Vietnamese engineering capstones), `--style bibtex`
writes `@misc` entries keyed `source<N>`; cite them with `\cite{source3}` and
let BibTeX/biblatex render the bibliography.

Do not mix numeric `[n]` + a manual Sources block with `\cite{}` + BibTeX in
the same document.

## Word (`.docx`)

Real Word footnotes or an IEEE/APA numbered reference list are preferred for
academic reports intended for human editing. Keep ledger ids consistent with a
markdown source-of-truth so `sources.py verify` still validates every reference
before exporting to `.docx`.

## Slides (`.pptx`)

Use inline `[n]` on the bullet or figure caption and place one `Sources` /
`Tài liệu tham khảo` slide at the end rendered with `--style plain`. Avoid
pasting raw URLs into body bullets where they break layout.

## Spreadsheets (`.xlsx`)

Add a `source` column holding the ledger id, plus a `Sources` sheet built from
`render --style plain`. Do not paste long URLs into data cells.

## Multi-Page Docs / Wiki

Use a per-page Sources block with ids shared across pages from one ledger. Do
not reset the ledger between chapters or pages of the same report so `[7]`
always refers to the same source throughout.

## Research Papers and Theses

Export with `--style bibtex` into `references.bib`, enrich bibliographic fields
(author, venue, year, DOI, pages) directly from the primary metadata, and verify
every `\cite{...}` key exists in `references.bib` before final compilation.

## Code and Config Artifacts

Do not scatter web citations inside generated code comments. Record provenance
in the report body, README, commit message, or PR description instead.
