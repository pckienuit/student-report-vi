---
name: technical-lab-report-authoring
description: "Use when completing technical lab reports from source files."
license: MIT
metadata:
  author: "Phan Chi Kien"
  version: "1.1.0"
---

# Technical Lab Report Authoring

## When to Use

Use for engineering, computer science, electronics, embedded systems, and science lab reports assembled from official templates, schematics, datasheets, calculations, simulations, code, and measurements — especially multi-part lab assignments with strict deliverable packaging.

## Procedure

1. **Inventory sources before drafting.** Identify each lab folder, official template, schematic, datasheet, starter code, and any supplied measurements or simulation files. Resolve the latest authoritative version before auditing: check LMS attachments, course announcements, cloud drafts, and local files so an older local copy is never mistaken for the current submission. Before generating any figure or diagram, extract and map every user-added image already embedded in existing drafts so real student screenshots or photos are preserved inside the official template rather than discarded and redrawn. For a multi-lab course sequence, inspect the previously submitted report's source and rendered PDF before designing a new layout; reuse its preamble, cover, margins, typography, table captions, code styling, and citation format unless the rubric changes. Fix pagination locally instead of shrinking global body font or margins.
2. **Extract the actual assignment and its scope.** Read body paragraphs, tables, embedded diagrams, schematics, and attached archives — not only plain extracted text. Inventory every numbered folder or task in the lab package; distinguish mandatory exercises, optional/bonus parts, demonstrations, and reference examples. Map every question and table to its required evidence. A schematic image can determine topology, test points, component values, and whether a claimed formula applies. Flag contradictory labels or instructions rather than silently resolving them.
3. **Partition independent reports or assets cleanly.** When splitting work across subtasks or collaborators, assign each lane a distinct output path, the shared source inventory, and the same integrity rule: theory and calculations are allowed, but no invented hardware measurements, simulation runs, screenshots, or demo clips. Never allow two writers to overwrite the same deliverable file concurrently.
4. **Complete in strict evidence tiers.**
   - **Theory & calculation:** fill formulas and computed values only when circuit/system topology and parameters are known; state every assumption explicitly (peak vs. RMS input, diode/transistor model, ideal vs. supply-limited rails, clock source, sampling rate).
   - **Simulation:** keep simulated results labeled with the exact simulator, version, model parameters, and stimulus; never present a generic analytic plot as a simulator oscilloscope capture.
   - **Hardware / runtime measurement:** keep unmeasured cells explicitly pending until real measurements or captures exist; never backfill missing kit measurements with theoretical or simulated numbers.
   - **Charts & spreadsheets:** when a rubric asks for Excel plots (I-V curves, load lines, transfer curves, benchmark charts), build genuine `.xlsx` workbooks with native chart objects, export cropped high-DPI PNGs for report embedding, and deliver the editable `.xlsx` alongside the report.
5. **Cross-check engineering claims.** Recompute high-risk tables independently with code and verify region-of-operation conditions, headroom, active-low mappings, bit widths, sign conventions, clock dividers, and cutoff/bandwidth definitions. Treat supply-limited devices and component tolerances as ranges, not exact observed outcomes. For cascaded filters or multi-stage systems, evaluate the combined transfer function rather than assuming single-stage cutoffs equal overall `-3 dB` cutoffs.
6. **Verify and deliver.** Open every output with the relevant parser and visual renderer; check required identity fields (student name, ID, class/section), table counts, embedded images, and archive contents.
   - For DOCX lab templates, place generated plots, figures, and calculated parameters directly inside their designated pre-existing table cells (clearing placeholder dots/prompts and scaling widths cleanly) rather than appending them at the bottom of the document body.
   - For web/multimedia labs, inspect rendered screenshots, captions, and media frames against surrounding claims; valid syntax or existing paths do not prove semantic accuracy. Verify external asset licenses and keep attributions intact.
   - Package only the intended student deliverable and required dependencies — never answer keys, debug renders, cache directories, or unrelated course materials.
   - Keep the visible submission natural: do not paste audit-style self-disclaimers, grading claims, or AI-workflow narration into the report body. Put concise factual labels on simulated vs. measured data and keep detailed provenance notes outside the submission.
   - Treat local report completion and LMS upload as separate states. Never claim a file is submitted until you verify the target assignment, uploaded filename, final submission status, and byte/hash match.

## Updating Measurements and Preparing a Lab-Session Field Guide

1. **Transcribe raw measurement images before editing.** Inspect the actual pixels, map each row to its exact exercise and report table, and record the raw numeric strings, units, source image filename, and unconfirmed conditions in a small source-data file. Mark units inferred from the template as assumptions; never silently guess supply accuracy, potentiometer settings, or probe factors.
2. **Preserve raw readings while checking physics.** Verify KCL/KVL, resistor-drop, and bias consistency with code (for example, checking `IE` against `IC + IB` after unit conversion). Flag suspect readings for remeasurement instead of overwriting them with theoretical or simulated values.
3. **Update only affected cells and dependent prose.** Back up the current final DOCX/PDF before patching, preserve template structure and existing images, replace only obsolete "pending" notes for newly supplied tables, and keep unrelated missing hardware evidence blank. Re-render and visually inspect every changed page before promoting the revised PDF/DOCX together.
4. **Build a practical lab-session guide when bench time is limited.** Start with a one-page priority map; then give step-by-step multimeter/oscilloscope measurement instructions per exercise with verified test points, required units, a blank recording worksheet, quick sanity checks, and safety notes placed right beside the relevant step (power off before re-wiring current-meter jacks or jumpers; keep oscilloscope/generator earth-ground references safe).

## Pitfalls

- **Appending figures to the end of a DOCX:** lab templates expect plots and captures inside their pre-existing designated table cells.
- **Shallow DOCX audits:** flat paragraph loops miss content inside `<w:sdt>/<w:sdtContent>`, nested tables inside cells (where prior-year student names/IDs often hide), Office Math (`m:oMath`), and tracked revisions (`<w:ins>`/`<w:del>`). Inspect `word/document.xml` directly and rebuild from a clean copy of the official template when a draft has corrupted structure or tracked revisions.
- **Inventing hardware identifiers or results:** a generic board/kit model name is not a measured hardware serial/kit ID; an analytic curve is not an oscilloscope screenshot; a host syntax check (`gcc -fsyntax-only`) is not proof of cross-build or board execution.
- **Discarding user-supplied captures:** always extract and reuse real screenshots/photos from the student's draft unless explicitly asked to replace them.
- **Breaking DOCX XML structure:** preserve `<w:sdt>` wrappers, multi-row table structures, original page breaks, and template body font/weight parity. See [DOCX template fill and render QA](references/docx-template-fill-and-render-qa.md).
- **LaTeX silent failures:** a partial PDF emitted before a fatal LaTeX error is not a successful build. Always compile twice with `-halt-on-error`, check exit code 0, inspect logs for missing glyphs or overfull boxes, and visually inspect rendered pages. See [LaTeX engineering report build and packaging](references/latex-engineering-reports.md).
- **Period vs. toggle interval confusion:** for timer/PWM labs, define full on/off period versus toggle interval explicitly before computing prescaler/ARR values.
- **MCU board/pin mismatch:** match the exact microcontroller and board revision in the lab handout; verify peripheral instances, pin mappings, LED polarity, and peripheral clock trees (for example, valid SYSCLK does not guarantee a valid 48 MHz USB clock) against the board schematic before writing firmware.
- **Piecewise circuit approximations:** for diode rectifiers, integrate over conducting intervals rather than blindly subtracting a constant drop; do not assign a universal capacitor charge time like `T/4` without accounting for RC dynamics; check ADC state counts against claimed bit resolution; read cascaded-filter cutoffs from the combined response rather than assuming stage cutoffs match.
- **Fundamental web/HTML lab constraints:** when a basic web lab tests native semantic HTML, use native `<sub>`, `<sup>`, `<time datetime="...">`, `<abbr title="...">`, `<q>`, `<cite>`, and `<address>` rather than injecting heavy external frameworks or math renderers.
- **Stale submission packages:** when revising a report that is also included inside a submission ZIP, regenerate and replace both the standalone PDF and the ZIP under their required filenames; verify file list and hashes before delivery.
