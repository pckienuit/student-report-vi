---
name: grounded-citations
description: "Ground answers and documents in cited, verifiable sources."
license: MIT
metadata:
  author: "Hermes Agent + Teknium (adapted for portable standalone use)"
  version: "1.3.0"
---

# Grounded Citations

Every claim taken from an outside source gets an inline numbered citation and a
`Sources:` list. A local ledger script (`scripts/sources.py`) owns the
`url -> [n]` mapping so citation numbers and URLs come from retrieval, never
from memory — the model only ever emits small integers it was handed.

For high-stakes reports, literature reviews, and fact-checking, the same ledger
doubles as a verbatim evidence chain: exact quotes are attached to each source
(rejected unless they literally appear in the fetched page text), unsupported
model-knowledge claims are flagged `[unverified]`, and `verify --evidence`
fails any draft whose cited sources carry no attached quote.

This skill covers answers in chat, student reports, literature reviews,
technical briefs, markdown, PDF/LaTeX, DOCX, and slide decks. See
[citation formats](references/citation-formats.md) for output-specific styling
and [grounding rationale](references/grounding-rationale.md) for design notes.

## When to Use

Use whenever an answer or report rests on information retrieved from external
sources:

- Literature reviews, academic essays, technical comparisons, current facts
- Any deliverable written to disk that quotes, paraphrases, or reports outside
  facts — reports, briefs, docs, decks, wiki pages
- Fact-checking where a lecturer or reader must be able to verify every claim
- Multi-source synthesis where conflicting findings must be attributed clearly

Skip inline citations when retrieval is incidental to another task (a quick
syntax lookup mid-coding, casual chat, pure formatting edits).

## Prerequisites

Python 3.9+ (stdlib only — zero third-party packages required).
Retrieval comes from whatever search, web-fetch, browser, or CLI tools your
environment provides.

Default ledger path resolution (first match wins):
1. `--ledger <path>`
2. `$CITATION_LEDGER`
3. `$HERMES_CITATION_LEDGER`
4. `$HERMES_HOME/cache/citations/ledger.json` (when `HERMES_HOME` is set)
5. `~/.cache/grounded-citations/ledger.json`

## How to Run

Point `S` at this skill's bundled `scripts/sources.py` and keep one ledger file
per report (`--ledger` or `CITATION_LEDGER`) so separate reports never overwrite
each other on `reset`:

```bash
S=path/to/grounded-citations/scripts/sources.py
export CITATION_LEDGER=./report.ledger.json

python3 "$S" reset                                  # start a clean ledger for this report
python3 "$S" add https://example.com/a --title "A"  # prints: [1]
python3 "$S" add https://example.com/b --title "B"  # prints: [2]
python3 "$S" list                                   # show ledger table
python3 "$S" render                                 # render Sources block
python3 "$S" verify draft.md                        # catch bad citations
```

`add` is idempotent and URL-normalized: the same page always returns the same
id within a ledger, so ids stay stable across multiple search/extract rounds.

## Quick Reference

| Action | Command |
|---|---|
| Fresh ledger for a new task | `sources.py reset` |
| Register a source, get its id | `sources.py add <url> [--title T]` |
| Register several at once | `sources.py add <url1> <url2> ...` |
| Register from JSON tool output | `sources.py ingest results.json` |
| Attach verbatim evidence to a source | `sources.py quote <id> --text "exact wording" --from page.txt` |
| Show ledger | `sources.py list [--json]` |
| Render the Sources block | `sources.py render [--style markdown\|plain\|footnotes\|bibtex\|evidence] [--only 1,3]` |
| Render only what a draft cites | `sources.py render --cited-in draft.md` |
| Rewrite a draft's Sources block in place | `sources.py render --replace-in draft.md` |
| Check a draft's citations | `sources.py verify draft.md [--strict] [--min-coverage 0.6] [--evidence]` |

## Procedure

1. **Pick a per-report ledger and reset it** (`--ledger ./report.ledger.json` or
   `export CITATION_LEDGER=./report.ledger.json`) at the start of a new report.
   Skip `reset` when continuing work whose ids are already embedded in a draft —
   reusing the same ledger keeps numbering stable and avoids wiping another
   project's default ledger.
2. **Register every source at retrieval time.** Immediately after fetching a
   paper, standard, doc page, or article, pass the URL to `sources.py add` (or
   pipe JSON results through `sources.py ingest`). Do this *before* writing
   prose. Registering afterward from memory defeats the guarantee.
3. **Cite while drafting.** Place bracketed id(s) immediately after each
   sentence the source supports:

   ```text
   Ice floats because it is less dense than liquid water.[1][2]
   ```

   - No space before the bracket; each id in its own brackets.
   - Max 3 ids per sentence. Cite per sentence, not one dump at the end of a
     paragraph.
   - Use only ids the ledger returned. Never invent an id or URL.
   - Claims from your own local measurements/code get local references
     (figure/table/file), not fabricated web citations.
   - Conflicting sources: present both readings with their own ids and explain
     differences in scope, dataset, or measurement method.
   - Quote exact figures, dates, and names as stated in the source; flag gaps
     explicitly rather than smoothing them over.
4. **Render the Sources block mechanically** with
   `sources.py render --cited-in <draft>` (or `--replace-in <draft>`) so the
   `id -> URL` mapping comes directly from the ledger, never retyped. Pick the
   matching `--style` for Markdown, LaTeX/BibTeX, DOCX, or slides (see
   [citation formats](references/citation-formats.md)).
5. **Verify before delivering** — run `sources.py verify <draft>`. Fix any
   unknown id, mismatched Sources block, or thin coverage, then re-run.

## Multi-Source Research Sweeps

When a topic spans official documentation, academic papers, community feedback,
and source code, collect across source types and keep evidence levels separate:

| Source type | What it supports | Caution |
|---|---|---|
| Official docs, RFCs, standards | Specifications, API contracts, formal definitions | Check version/date matches what the project uses |
| Peer-reviewed papers & preprints | Empirical findings, benchmarks, methods | Distinguish peer-reviewed venues from preprints/workshops; check full text, not abstract only |
| Repositories & release tags | Actual implementation and shipped features | `main` branch + README does not prove a feature shipped in a release tag; confirm extracted file is not a 404 shell |
| Community posts / forums | User-reported issues, sentiment, workarounds | Report as user sentiment/anecdote unless paired with primary evidence |

When web search misses an academic paper, query Crossref or OpenAlex for
identifiers (DOI, venue, author-hosted PDF) rather than guessing metadata.
Report coverage gaps explicitly instead of narrowing the scope silently.

## Fact-Checking Mode

For literature reviews, thesis chapters, disputed claims, or any report where
the grader may check every source chain:

1. **Attach a verbatim quote per source.** Save the extracted page/paper text
   to a file and attach the exact supporting sentence(s):

   ```bash
   python3 "$S" quote 1 --text "Ice is about 9% less dense than liquid water." --from page1.txt
   ```

   The script rejects the quote unless it literally appears in the saved text
   (insensitive to whitespace, case, and inline markdown markup). Copy from the
   extracted text; never paraphrase into `--text`.
2. **Flag unsourced claims with `[unverified]`.** If a load-bearing claim
   cannot be sourced yet, mark it explicitly rather than hiding the gap:

   ```text
   The refactor likely predates the 2.0 release.[unverified]
   ```

   `verify --min-coverage` counts `[unverified]` as declared provenance. Keep
   it rare — if most sentences need it, do more source retrieval first.
3. **Corroborate disputed facts.** When two sources disagree, cite both with
   their own ids and quotes, and explain the difference in methodology or scope.
4. **Gate with `--evidence` and render:**

   ```bash
   python3 "$S" verify report.md --evidence --min-coverage 0.5
   python3 "$S" render --style evidence --replace-in report.md
   ```

   `--evidence` fails if any cited source lacks an attached verbatim quote.
5. **Adversarial audit check:** when someone challenges a claim as
   "hallucinated", never agree reflexively. Check primary course texts, PDFs
   (for example via `pdftotext <file.pdf> -`), or saved sources directly before
   judging whether a claim is authentic or erroneous.

## Pitfalls

- **Registering after writing:** populate the ledger at retrieval time, never
  reconstructed from a finished draft.
- **Renumbering mid-task:** never hand-edit citation ids in a draft; ids are
  stable ledger identities. Run `reset` only between separate tasks.
- **Retyping URLs into the Sources block:** always use `render`. A hand-typed
  URL is an unverified claim.
- **Citing a search snippet as full text:** a search snippet only proves what
  the snippet literally says. Read/extract the target page or paper before
  citing body claims.
- **Over-citing:** max 3 ids per sentence; citing every clause hides which
  source actually carries the claim.
- **Citing web sources inside generated code:** keep citations in prose
  reports, commit messages, or doc headers, not scattered in code comments.
- **Parallel subagents colliding on one ledger:** pass one shared `--ledger`
  path (or `CITATION_LEDGER`) when merging parallel research outputs so ids do
  not collide.
- **Hand-editing the Sources block:** use `render --replace-in <draft>` so the
  block stays synchronized with `verify`.

## Verification

```bash
python3 "$S" verify report.md --strict --min-coverage 0.5
```

Exit `0` means every `[n]` in the draft exists in the ledger, the Sources block
matches the ledger's URLs, and citation coverage meets the threshold. Review
warnings even on exit `0` — uncited registered sources often reveal a claim
whose attribution was lost during editing.
