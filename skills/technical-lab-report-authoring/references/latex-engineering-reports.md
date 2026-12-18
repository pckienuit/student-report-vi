# LaTeX Engineering Report Build and Packaging

Applies when building Vietnamese engineering, CS, or scientific reports with XeLaTeX and packaging reproducible deliverables.

## 1. Establish Scope and Identity

Read the official assignment handout and rubric before relying on older course materials or prior reports. Build a requirement-to-section checklist covering preparation, mandatory exercises, optional parts, and required evidence. Verify student name, student ID, class/section code (distinguishing practical/lab section suffixes from theory classes), and submission filename rules before final packaging.

## 2. Separate Evidence Levels

Label theoretical calculations and analytic waveforms clearly once in the methodology and in relevant figure/table captions. Keep unperformed hardware or live tests explicitly pending. Prefer a compact verification matrix over repetitive self-disclaimers scattered through the body prose.

For embedded or systems code, distinguish:
- arithmetic or event-model checks,
- host syntax checks (`gcc -fsyntax-only`),
- cross-compilation and linking to target ELF/binary,
- physical hardware or live runtime tests.

A host syntax check proves neither linker/vector-table integration nor runtime behavior. Preserve upstream license notices for any copied vendor headers or libraries.

## 3. Write a Minimal, Complete LaTeX Package

- Use **XeLaTeX** with `fontspec` for full Vietnamese Unicode support (prefer `Times New Roman` or the font required by the faculty template). Verify the font is actually installed on the build host rather than guessing.
- For a multi-lab course series, reuse the prior report's verified preamble and `titlepage` block, updating only lab-specific titles, changed metadata, and new content. Keep TOC style, headers/footers, caption numbering, and listing styles consistent across the series.
- Keep source code in its real source files (`.c`, `.py`, `.js`, etc.) and include it via `\lstinputlisting` or `\VerbatimInput` instead of manual copy-paste. Write every `\input` dependency and `.bib` file before compiling.
- Use `table[H]` (with the `float` package) plus `\small` and `tabularx` ragged-right columns when appropriate. End the preceding paragraph before a full-width table (`\par\noindent` or a float environment) so tables do not start mid-line and spill past the margin.
- For deterministic timing or math checks, keep a small Python verification script (for example, using stdlib `fractions.Fraction` and `assert`) alongside the report source; label generated CSV/TikZ plots as analytic models, not oscilloscope captures.

## 4. Build, Extract, and Inspect

Run in the report source directory:

```sh
xelatex -interaction=nonstopmode -halt-on-error report.tex
xelatex -interaction=nonstopmode -halt-on-error report.tex
pdfinfo report.pdf
pdftotext -layout report.pdf report_text.txt
pdftoppm -scale-to 650 -png report.pdf preview
```

Verification checklist:
- Check exit code `0` on every compile run. A fatal LaTeX error can still leave a partial PDF on disk.
- Inspect `report.log` for missing glyphs/characters, unresolved references (`??`), and `Overfull \hbox` warnings.
- Remove stale `preview-*.png` files or use a fresh filename prefix on each build so a shorter revised PDF does not leave trailing pages from an older render. Compare the image count against `pdfinfo` page count.
- Visually inspect cover, TOC, tables, equations, figures, code listings, and references.
- **UTF-8 code & log listings:** XeLaTeX `listings` can garble Vietnamese diacritics or miscount `firstline` on UTF-8 files. For exact excerpts, slice with a small script and pass `firstnumber=<original line>`, or use `fvextra`'s `\VerbatimInput` with a glyph-complete monospace font (such as `FreeMono` or `DejaVu Sans Mono`) and automatic line wrapping. Verify first and last lines in extracted PDF text.
- **Generated LaTeX tables:** escape literal `%` in cells before writing `.tex` rows; an unescaped `%` comments out the rest of the row without failing the build. If rows are included via `\input` inside `tabularx`, place `\bottomrule` cleanly and verify expected row labels in extracted PDF text.
- **Local layout fixes:** compact a spilling TOC by tuning TOC depth or local spacing rather than shrinking global body font; keep long equations in display math; allow line breaks in long URLs (`xurl`/`hyperref`); use `\emergencystretch` for isolated paragraph overflows before altering margins.

## 5. Package Clean, Reproducible Deliverables

- Include only what the assignment requires: final PDF, `.tex` source and included assets/code, deterministic verification script (if any), short `README`, and upstream license notices.
- Exclude temporary build artifacts (`.aux`, `.log`, `.out`, `.toc`), downloaded SDK archives, debug renders, `__MACOSX`, `.DS_Store`, and unrelated course files.
- Validate any `.zip` archive with `python3 -m zipfile -t <archive.zip>` (or `ZipFile.testzip()`), verify the exact file manifest, and confirm every `\input`/`\lstinputlisting` dependency is present so the package rebuilds cleanly from an unpacked copy.
- When uploading to an LMS (Moodle, Canvas, Blackboard, Classroom), verify the exact target assignment, confirm overwrite rather than creating duplicate `(1)` copies on revision, check final "submitted for grading" status (not merely draft upload), and download back the uploaded file with cache bypass to confirm byte count and SHA-256 match your local deliverable.
