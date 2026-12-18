---
name: anti-slop-output
description: "Use when creating deliverables. Audit slop and completeness."
license: MIT
metadata:
  author: "Phan Chi Kien"
  version: "0.2.0"
---
# Anti-slop Output

Apply by default to user-facing deliverables: reports, documents, slides, charts, interfaces, and demos. This is a quality gate, not a mandatory aesthetic or technology stack.

## When to Use
- Creating or revising a user-facing deliverable, including delegated work.
- Do not load for ordinary short factual replies or unrelated background tasks.

## Procedure
1. Read source material, audience, rubric/brief, brand, and existing artifacts first. Choose format and visual hierarchy for the content. Preserve required institutional templates, scientific notation, brand identity, and project conventions.
2. Use specific, natural copy. Remove vague marketing claims, filler sections, decorative metadata, and repetitive equal-card layouts. Review formulaic wording (for example: `delve`, `tapestry`, `pivotal`, `intricate`, `realm`, `showcase`, `meticulously`, `seamlessly`, `multifaceted`, or Vietnamese clichés like `đóng vai trò quan trọng`, `toàn diện`, `bức tranh toàn cảnh`); remove only when empty or decorative, preserving precise technical terms and quotations. Word choice alone does not diagnose AI authorship.
3. Remove reflexive flattery, redundant prompt restatement, and unprompted moralizing; preserve context-appropriate courtesy. For natural Vietnamese prose and proportionate length, pair with `natural-vietnamese-writing`. Separate editorial heuristics from empirical findings. Do not add novelty, asymmetric layouts, decorative photos, or animation without a content or usability reason.
4. Keep typography, spacing, radii, color tokens, and navigation coherent. Preserve semantic status colors and chart categories. Avoid em-dashes in UI labels and slide callouts. Keep scientific notation, units, and quoted source text exact.
5. Use real sourced facts and assets. Never invent testimonials, survey metrics, dates, benchmark results, prices, or precision. Label mock/demo data visibly; never silently substitute mock data for unavailable real data. Missing assets, measurements, or backend paths are blockers, not license to fake completion.
6. Finish every requested part. No placeholder implementations, dead actions, or omitted sections. For interactive UIs, implement relevant loading, empty, error, disabled, validation, and success states. Prefer the existing stack, native platform features, and already-installed dependencies before adding packages.
7. Inspect the rendered artifact, not only source text or code.
   - Documents, reports, slides, PDFs: inspect exported pages for clipping, orphan headings, table splits, font substitution, legibility, and template fit.
   - Interfaces and web demos: inspect desktop and mobile viewports, keyboard focus, contrast, reduced motion, and supported themes.
   - Run relevant tests, validators, or builds and fix failures before claiming done.
8. Report actual verification and any remaining blockers plainly. Pass this quality gate explicitly when delegating sub-tasks.

## Pitfalls
- Do not apply marketing-page layout bans to dashboards, dense tables, academic reports, or multi-step product interfaces; use domain-appropriate patterns while keeping the common evidence and completeness gates.
- Anti-slop does not require animation, extra packages, framework migration, or a specific font.
- Style preferences never override accessibility, data integrity, rubric requirements, or higher-priority instructions.
- Concise final status reports are compatible with complete artifacts; do not paste entire generated files into chat unless requested.
- Capture verification screenshots from unmodified default/seeded states rather than test-mutated fixtures that create contradictory copy (such as a simulated title paired with a real-data badge).
- When bundling external, stock, or Wikimedia photos/diagrams, include clear source attribution (URL, author, license) and note when an image is illustrative rather than operational proof.
- Keep interactive non-text contrast compliant with WCAG 1.4.11 (`>= 3:1`) in every supported theme; do not reuse faint layout divider strokes for form controls, toggles, or chart axes.
- Inspect full-page captures and exported PDF pages end-to-end rather than only checking Page 1 or the above-the-fold viewport; clipping, broken tables, and missing footers usually hide near the bottom.

## Verification
- Every requested deliverable exists and has been rendered or executed with real tools.
- Facts have verifiable sources; mock/sample data is labeled visibly; no unimplemented required section or action remains.
- Every changed page or screen has been inspected directly.
- Remaining limitations or missing evidence are stated honestly without invented test results.
