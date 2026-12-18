# Why Numbered Ledger IDs (Grounding Research Basis)

Design notes explaining why `grounded-citations` uses a retrieval-time ledger
and mechanical rendering.

## The Structural Trick

Hallucinated citations happen when a model reconstructs a URL or bibliography
entry from memory. When the model only emits a small integer handed to it at
retrieval time, there is nothing to reconstruct: an invalid id is mechanically
detectable (it is missing from the ledger) and a fabricated URL is prevented
because `sources.py render` — not the model — writes the `Sources` block.

Consequence: **register at retrieval, render mechanically.** Any workflow that
retypes URLs by hand gives away that guarantee.

## Cite While Writing, Not After

ALCE (arXiv:2305.14627) evaluates attribution for LLM answers and finds that
generating citations during composition from numbered retrieved snippets yields
stronger attribution than post-hoc citation insertion. Adding citations after
the prose is finished invites rationalizing a source that sounds plausible for a
sentence already written, leading to unsupported attributions.

Hence: cite per supported sentence inline as the sentence is drafted, rather
than appending a dump of references at the end of a paragraph or chapter.

## Verbatim Quotes Ground Claims

WebGPT (arXiv:2112.09332) collects verbatim quotes during browsing and composes
answers from them. When a claim carries a number, date, formula, name, or
empirical finding, verify it against the source's own words rather than a
secondary summary — every summarization hop increases drift.

## Formatting Conventions

- Place markers directly after terminal punctuation with no leading space:
  `water.[1]`
- Put each id in its own brackets: `[1][2]`, not `[1, 2]` (when using inline
  markdown/chat style; adapt to `\cite{...}` or APA/IEEE rules when exporting
  to institutional report templates)
- Cap at 3 ids per sentence so readers can tell which source carries the claim
- Never cite a source that was not actually inspected
- Exempt casual chat, pure formatting edits, and creative prose from citation
  overhead

## Portable Multi-Agent Persistence

Persisting the ledger to a local JSON file (`ledger.json`) with file locking
works across any retrieval channel (web search, browser, curl, local PDFs) and
any agent harness (Hermes Agent, Claude Code, Codex CLI, Cursor), keeping ids
stable across multi-turn drafting and parallel research workers.
