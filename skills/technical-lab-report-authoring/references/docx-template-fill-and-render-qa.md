# Filling a Course DOCX Template and QA-ing the Render

Applies when an official Word/Google-exported `.docx` lab or report template is completed programmatically or manually and then verified by PDF rendering.

## Filling Cells and Paragraphs Safely

- Edit strictly in place on a fresh copy of the official template and assert structural parity before rendering:
  - Keep the exact `<w:sdt>` (Structured Document Tag) wrapper count (`assert sdt_count == template_sdt_count`) — edit text and drawings inside `<w:sdtContent>`, never unwrap `<w:sdt>`.
  - Keep the exact flat table count (`assert flat_table_count == template_table_count`) — never shatter multi-row template tables into separate tables, and avoid bulk-injecting cell margin overrides across unrelated tables.
  - Preserve original `<w:br w:type="page"/>` breaks, paragraph tab stops, and header-to-title spacer paragraphs. Never emit a bare `<w:pageBreakBefore/>` without `w:val="0"` — OOXML evaluates a bare tag as `true` and introduces unintended page breaks.
- Build new text runs fresh using the template's exact body font family and size (for example, `Times New Roman`, `13pt` / `w:sz="26"`, regular weight). Never clone `rPr` from an adjacent label run: template labels (such as "Nhận xét - Đánh giá") are often underlined or italic, and cloned runs inherit that formatting onto every filled answer.
- Templates often use underlined or dotted runs (`........`) as fill-in lines. Replace the entire dotted run with a plain body run so the filled answer does not look like an underlined blank.
- Acceptance check: count runs whose `rPr` contains `w:u` (value other than `none`) in the output and compare against the clean template. Any unexpected extra underlined run is a formatting bug.
- Format electrical/chemical/math subscripts (`V_D`, `V_F`, `H_2O`) as real subscript runs rather than raw underscores.
- Reuse existing user-provided images extracted from prior drafts instead of redrawing them. When inserting or replacing images, update both `<wp:extent>` and `<a:ext>` to match each image's true aspect ratio, and ensure `[Content_Types].xml` declares `<Default Extension="jpeg" ContentType="image/jpeg"/>` (and `jpg`) whenever embedding JPEG assets so LibreOffice and Word do not drop them.
- Template figure frames often share one placeholder media file across multiple cells. Insert a distinct image relationship per cell; never overwrite the shared placeholder file.
- If an identity field is confirmed unnecessary (for example, no kit ID required), delete both the placeholder and its label cleanly rather than leaving stray dots.
- Never alter raw student measurements to match theory. List any physics or consistency discrepancies separately for the student to review or remeasure.

## Honest Evidence Labels per Figure Type

| Figure source | Recommended caption label |
|---|---|
| Plot of measured table values built in Excel (`.xlsx`) | Đồ thị số liệu đo thực nghiệm (biểu đồ Excel), ghi rõ trục và đơn vị |
| Curve reconstructed from datasheet parameters | Đường đặc tuyến dựng từ thông số datasheet (ghi rõ không phải ảnh đọc trực tiếp từ đồ thị gốc) |
| Real circuit simulator oscilloscope capture | Mô phỏng `<Tên phần mềm>` (Oscilloscope), ghi rõ `Vin`, tần số và điều kiện chạy |
| SPICE / script simulation plot | Mô phỏng SPICE / mô phỏng số (`<tên công cụ>`), ghi rõ giả thiết và thông số |
| Analytic / theoretical curve | Đường cong tính toán lý thuyết — không gắn nhãn là kết quả mô phỏng hay đo oscilloscope |

## Native Excel Charts (`.xlsx` -> Cropped PNG)

When a report requires Excel plots (I-V curves, load lines, transfer curves, benchmark comparisons):
1. Build genuine `.xlsx` workbooks with `openpyxl` (native `ScatterChart` / `LineChart` / `BarChart`, parameterized via data/JSON so re-syncing after new measurements is fast), placing one chart per dedicated print sheet.
2. Convert `.xlsx` to PDF via LibreOffice Calc with matching Microsoft/standard fonts available, rasterize at high DPI (`pdftoppm -png -r 300`), and crop tightly around the chart border.
3. Deliver the editable `.xlsx` workbook alongside the DOCX/PDF report. Always inspect rendered labels, Vietnamese diacritics, legends, and markers visually because LibreOffice Calc can render marker strokes slightly differently from desktop Excel.

## Render and Visual QA Loop

1. **DOCX pagination guards:** apply `cantSplit` on table rows, `keepNext` on headings, lead-in sentences, captions, and group-header rows of multi-row tables; set explicit bottom cell borders on the last row of compact tables; give numeric columns enough width so values like `4.10 mA` do not wrap awkwardly; keep captions concise.
2. **Font-faithful PDF export (Linux/container):** run LibreOffice headless as the current user (`HOME=/tmp/lohome`, `-env:UserInstallation=file:///tmp/lohome`) with required TrueType fonts installed or mounted (for example, `$MS_FONTS_DIR` containing `Times New Roman`, `Calibri`, `Cambria`, refreshing with `fc-cache -f` before export) so PDFs do not silently fall back to wider fonts like DejaVu and break pagination. Confirm embedded fonts with `pdffonts`. Note that minimal LibreOffice builds without `libreoffice-math` may fail to rasterize `<m:oMath>` equations in PDF even when intact in DOCX; verify rendered equations visually.
3. **Side-by-side page inspection:** render the blank official template PDF with the same font environment and compare Page 1–2 against the filled output to catch header/title collisions, font mismatches, or broken tab stops. Rasterize all pages (`pdftoppm -png -r 90` or contact sheets) and check every page for:
   - unintended underlines or italics on filled answers,
   - split tables or missing bottom borders,
   - empty placeholder frames that should contain an image,
   - orphan headings at page bottoms,
   - text touching borders or stretched image aspect ratios,
   - garbled Vietnamese diacritics.
4. **Never trust self-reported "clean":** re-render and verify the actual exported PDF bytes after the final edit. Common silent misses are lost bottom borders, missing JPEG MIME declarations, and unreplaced placeholder captions.
