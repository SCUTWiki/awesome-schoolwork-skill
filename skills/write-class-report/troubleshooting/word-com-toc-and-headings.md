# Word COM, Heading Styles & Native TOC Troubleshooting

## 1. `KeyError: "no style with name 'Heading 1'"` on Legacy `.doc`-Converted Templates

- **Symptom**: Accessing `doc.styles["Heading 1"]` (or `Heading 2`/`3`) in `python-docx` raises `KeyError`, especially when starting from university templates originally saved as legacy `.doc` (including the bundled `本科生课程论文参考模板.docx`).
- **Root Cause**: Legacy `.doc` files often omit unused built-in heading definitions from `styles.xml` when converted to `.docx`. Meanwhile, Word COM `TablesOfContents.Add(..., UseHeadingStyles=True)` requires Word's native built-in heading styles (`wdStyleHeading1 = -2`, `wdStyleHeading2 = -3`, `wdStyleHeading3 = -4`)—custom styles alone trigger `未找到目录项`.
- **Fix**:
  1. In `python-docx`, create temporary custom paragraph styles (`ReportH1`, `ReportH2`, `ReportH3`) and assign them to chapter/section heading paragraphs (including `参考文献`), while keeping cover text and `目  录` at body outline level (`w:outlineLvl w:val="9"`).
  2. In the Word COM post-processing pass, configure Word's built-in styles `doc.Styles(-2)`, `doc.Styles(-3)`, `doc.Styles(-4)` with the template's exact font, size, bold, and spacing.
  3. Iterate `doc.Paragraphs`: whenever `para.Style.NameLocal` is in `{"ReportH1": -2, "ReportH2": -3, "ReportH3": -4}`, reassign `para.Style = doc.Styles(const)` and reapply run font formatting before calling `doc.TablesOfContents.Add(...)`.

## 2. TOC Shows `未找到目录项` or Stale Page Numbers

- **Symptom**: Native TOC fails to pick up headings or shows off-by-one page numbers after export.
- **Fix**:
  1. Ensure every chapter/section title uses built-in `wdStyleHeading1/2/3` (`-2/-3/-4`) and pass `UseHeadingStyles=True, UpperHeadingLevel=1, LowerHeadingLevel=3, UseFields=False`.
  2. Run a double stabilization cycle after adding and styling the TOC:
     ```python
     doc.Repaginate()
     toc.Update()
     doc.Fields.Update()
     doc.Repaginate()
     toc.Update()
     ```
  3. Assert `"未找到目录项" not in toc.Range.Text` before saving and exporting PDF.

## 3. Dense 3-Level TOC Spills Orphan Lines onto a Second Page

- **Symptom**: A report with ~40+ headings across 3 levels spills its last 4–6 TOC entries onto an almost-empty second TOC page.
- **Root Cause**: Default `TOC 1/2/3` line spacing (`16.5–18 pt`) exceeds the printable height of a single A4 page with `2.5 cm` top/bottom margins (`24.7 cm ≈ 700 pt`, minus ~`30 pt` for the `目  录` title).
- **Fix**: Calculate available height per entry (`~665 pt / entry_count`) and configure `wdStyleTOC1 (-20)`, `wdStyleTOC2 (-21)`, and `wdStyleTOC3 (-22)` with compact exact line spacing and right-aligned dot-leader tab stops at printable width (`16.0 cm = 453.54 pt`):
  - `TOC 1`: `10.0 pt` bold, exact `14.5 pt` line spacing, `space_before=1.5 pt`, `space_after=1.0 pt`, `left_indent=0 pt`.
  - `TOC 2`: `9.5 pt` regular, exact `13.8 pt` line spacing, `space_before=0 pt`, `space_after=0 pt`, `left_indent=14 pt`.
  - `TOC 3`: `9.5 pt` regular, exact `13.4 pt` line spacing, `space_before=0 pt`, `space_after=0 pt`, `left_indent=28 pt`.

## 4. Cover University Logo Leaks into TOC or Body Headers

- **Symptom**: The university emblem/banner stored as a floating shape in Section 1's header reappears on the TOC page or body pages.
- **Fix**: In addition to setting `is_linked_to_previous = False` in `python-docx`, explicitly unlink and strip shapes in Word COM for Sections 2 and 3:
  ```python
  for sec_idx in (2, 3):
      hdr = doc.Sections(sec_idx).Headers(1)
      hdr.LinkToPrevious = False
      while hdr.Shapes.Count > 0:
          hdr.Shapes(1).Delete()
      hdr.Range.Text = ""
  ```
