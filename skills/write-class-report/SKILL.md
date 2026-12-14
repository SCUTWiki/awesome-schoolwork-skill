---
name: write-class-report
description: >-
  End-to-end workflow for writing, illustrating, formatting, and visually verifying
  Chinese university course reports and technical design papers in Word (.docx)
  on Windows. Use when the user asks to write or polish a course report, course
  paper, or project design document based on school templates, reference reports,
  PPT decks, codebase, and git history.
---

# Write Class Report (`write-class-report`)

A structured workflow for producing publication-grade Chinese university course
reports in `.docx` format with official covers, native Word Table of Contents,
monochrome academic diagrams, three-line tables, accessible prose, and visual
PDF page verification.

## Bundled Reference Template & Troubleshooting KB

- Default `.docx` template: [本科生课程论文参考模板.docx](./resources/本科生课程论文参考模板.docx)
  (converted from the official undergraduate course paper `.doc` template with
  cover page, university logo header, evaluation table, and typography specs
  intact).
- When the user does not supply a different school template, use this bundled
  `.docx` file as the starting reference template, and always produce the final
  report in `.docx` format.
- **Troubleshooting knowledge base**: [troubleshooting/README.md](./troubleshooting/README.md)
  holds problem-specific fixes (template style quirks, Word COM TOC pitfalls,
  font/layout glitches). Do not load it up front; search it on demand whenever
  you hit an error or layout defect.

## Step 1: Gather Grounded Materials & Inspect Templates

Before writing any prose, collect all authentic evidence and formatting constraints:

1. **Locate all inputs**: assignment requirement images/docs, school `.doc`/`.docx`
   templates (or fall back to the bundled
   [本科生课程论文参考模板.docx](./resources/本科生课程论文参考模板.docx)),
   reference style reports, presentation `.pptx` decks, project docs,
   evaluation results, live test counts, and `git log` / `git shortlog`.
2. **Convert legacy `.doc` templates via Word COM** (only if the user supplies a
   separate `.doc` template; store scratch conversions in a scratch folder):
   - Save as `.docx` (`FileFormat=16`) and `.pdf` (`FileFormat=17`) to inspect
     exact cover layout, margins, fonts, and where the university logo resides
     (often in Section 0's header, NOT in body paragraphs).
   - Always deliver the final course report in `.docx` format.
3. **Extract PPT content recursively**:
   - When reading `.pptx` with `python-pptx`, recursively descend into grouped
     shapes (`shape.shape_type == 6`) so grouped team-division or summary cards
     are never missed.
   - Extract high-resolution embedded UI screenshots (`shape_type == 13`,
     width > 300 px) for optional system-effect showcase figures.
4. **Protect existing user edits**:
   - If the target `.docx` already exists and is non-empty, inspect its cover
     table and text first and make a backup copy before editing. For incremental
     tasks (e.g., adding a TOC or revising a section), patch in-place rather
     than overwriting from scratch.

## Step 2: Plan Structure & Enforce Prose Style Rules

1. **Follow template hierarchy & typography strictly**:
   - Remove template instruction pages and colored placeholder hints.
   - Preserve the official cover page (Section 1, no page number) and configure
     body margins, fonts, sizes, line spacing (e.g., A4, 2.5 cm margins, 宋体 +
     Times New Roman, 20 pt fixed line spacing, 小四 12 pt body, 五号 10.5 pt
     captions and references) exactly per the school template.
   - Use Arabic hierarchical numbering without trailing dots (`1 标题`, `1.1 标题`)
     and concise lead-in points (`（1）简明要点。说明……`).
2. **Prose clarity & tone guardrails**:
   - **Accessible yet formal written Chinese**: write so non-technical readers
     can follow every mechanism, pairing specialized concepts with structured
     analogies and end-to-end worked examples, while strictly maintaining formal,
     dignified academic written Chinese (avoid colloquialisms, slang, or overly
     casual phrasing).
   - **Zero defensive phrasing**: never write “我没有……”, “本系统不做……”,
     “不支持……”, or “不保证……”. Frame design scope positively and express
     future improvements constructively.
   - **Minimize English jargon and avoid math formulas**: use natural Chinese
     terms throughout body prose (keep only essential proper names/acronyms).
   - **Eliminate `/` slashes in body text and tables**: replace `/` with `与`,
     `和`, `或`, or `、`.

## Step 3: Generate Monochrome Academic Diagrams & Charts

Create figures in a clean, print-friendly academic style (300 DPI PNG via
`matplotlib` + `PIL`, using `Microsoft YaHei` or `SimHei`):

1. **Block & workflow diagrams**:
   - Pure white canvas, crisp dark borders (`#1A1A1A` / `#2B2B2B`, `1.0–1.2 pt`),
     subtle light-gray fills (`#E6E8EC` / `#F2F3F5`) only for headers or stage
     labels, dashed boxes for logical groupings, straight orthogonal arrows with
     solid arrowheads. Avoid bright rainbow palettes and 3D effects.
2. **Data comparison charts**:
   - Muted grayscale/slate palette with distinct hatch patterns (e.g., `///`) so
     bars stay readable in black-and-white print, with direct numeric labels
     above every bar and non-overlapping legends.
3. **Real UI showcases**:
   - Frame side-by-side high-res screenshots with thin neutral borders (`#777777`)
     and clean `(a)` / `(b)` sub-captions.
4. **Inspect every generated PNG before embedding**:
   - Visually view each figure image to catch text clipping inside diamonds or
     boxes, arrows crossing labels, or legends overlapping bar values.

## Step 4: Build `.docx` with Proper Sections, Tables & Native TOC

1. **Three-line academic tables**:
   - Caption centered ABOVE the table (`表 N ……`, `keep_with_next=True`).
   - Top/bottom `1.5 pt` dark rules, header bottom `0.75 pt`, light-gray header
     shading (`#F0F2F5`), subtle row separators (`#D8DCE0`).
   - Set `w:tblHeader` on the header row, `w:cantSplit` on every row, and
     `keep_with_next=True` on non-final rows of short tables so tables stay
     intact on a single page. Size columns so narrow labels never wrap an
     orphan character.
2. **Figures**:
   - Center image (`keep_with_next=True`) with caption centered BELOW (`图 N ……`).
   - Verify strictly monotonic figure and table numbering matching all in-text
     references.
3. **Section isolation & Native Word TOC (Word COM)**:
   - Use built-in Word Heading styles (`Heading 1`–`Heading 3`) for all chapter
     and section titles (including `参考文献`), keeping cover text and `目  录`
     at body outline level. If a legacy template lacks `Heading` styles in
     `python-docx` or shows `未找到目录项`, see
     [troubleshooting/word-com-toc-and-headings.md](./troubleshooting/word-com-toc-and-headings.md).
   - Arrange three sections with unlinked headers and footers:
     - **Section 1 (Cover)**: Keeps school logo header; no page number.
     - **Section 2 (TOC)**: Next-page break; empty unlinked header; no page
       number; centered `目  录` title followed by a native Word TOC (levels
       1–3, right-aligned dot leaders at the printable width, compact spacing so
       entries fit cleanly without orphan spillover).
     - **Section 3 (Body)**: Empty unlinked header; unlinked footer with
       centered Arabic `PAGE` field restarting at `1`.
   - Repaginate and update TOC/fields until all page numbers stabilize.
4. **Multi-member group reports (Name + Student ID layout)**:
   - When student IDs are provided for a team report, append each member's
     student ID consistently across all three canonical locations: the Cover
     `学生姓名` line, the Body Page 1 author block, and the Team Division table
     (using a `姓名与学号` first column).
   - Arrange Cover and Body Page 1 author lines in balanced centered rows (e.g.,
     3 members per line with `Times New Roman` digits; use `10.5 pt` bold on the
     cover and tighten blank cover spacers if needed) so IDs never wrap
     mid-number and the cover evaluation table stays on Page 1.
   - Widen the Team Division table's first column to at least `2.8–2.9 cm`
     (updating both `tblGrid/gridCol` and cell `tcW`) and place `姓名` and `学号`
     on two centered lines so 12-digit IDs stay on one line without wrapping.

## Step 5: Automated Audit & Visual PDF Verification

Never consider the report finished until BOTH checks pass:

1. **Automated text audit** (Python over `python-docx` body + tables, excluding
   References):
   - Report total Chinese character count, paragraph/table/figure counts.
   - Verify `0` `/` characters in prose and tables.
   - Inspect all English tokens (`[A-Za-z]{2,}`) to confirm minimal jargon.
   - Scan for defensive phrases (`我没有`, `我们没有`, `不做`, `不支持`, `不保证`,
     `不提供`) and confirm `0` hits.
   - Confirm monotonic `图 1..N` and `表 1..M` numbering.
2. **Full visual PDF verification**:
   - Export `.docx` to `.pdf` via Word COM (`FileFormat=17`).
   - Render pages to PNG with `pypdfium2` and stitch 2×5 contact sheets via
     `PIL`.
   - Inspect visually:
     - **Page 1 (Cover)**: Official logo intact, balanced title wrap, entire
       evaluation table fits on Page 1 with zero overflow to Page 2.
     - **Page 2 (TOC)**: All chapters/sections present (no `未找到目录项`),
       crisp dot leaders, accurate page numbers, no leaked cover logo.
     - **Body Page 1 & Last Page**: Body starts cleanly at page `1`, tables do
       not tear across pages, figures are crisp and well-placed, `参考文献`
       starts cleanly and matches its TOC page number.

## Step 6: Post-Delivery Skill Evolution Check

After delivering or revising a report with this skill, if the run involved any
user-requested adjustments, new formatting/writing rules, template-specific
fixes, or newly solved pitfalls beyond what is currently recorded:

1. **Classify and summarize candidate improvements** from this run:
   - **Personal / course-specific preferences** (e.g., one-off visual tweaks) →
     local-only candidate.
   - **Generally reusable rules** → belong in `SKILL.md`.
   - **Error-specific fixes, template quirks, or layout pitfalls** → belong in
     `./troubleshooting/` (indexed in `./troubleshooting/README.md`) so
     `SKILL.md` stays concise and general.
2. **Ask the user how to persist confirmed changes** (local copy vs. upstream):
   - **Local update**: patch the user's local `SKILL.md` or `./troubleshooting/`
     only after the user confirms which items to keep (note that future
     `npx skills` updates may overwrite local-only edits).
   - **Upstream sharing (recommended for general fixes/rules)**: ask whether
     the user wants to submit a **GitHub Issue** to
     `SCUTWiki/awesome-schoolwork-skill` using the structured
     `skill-improvement` format (reserve PRs for whole new `.docx` templates or
     new skills when the user has a git fork).
3. **Mandatory sanitization & structured Issue draft**:
   - Before writing locally or drafting an Issue, **sanitize thoroughly**:
     remove all personal names, student IDs, course/project titles, concrete
     assignment data, and private screenshots.
   - Show the user the sanitized Issue draft first with these exact headings
     (matching `.github/ISSUE_TEMPLATE/skill-improvement.yml` for maintainer &
     AI triage):
     - `### 目标技能 / Target Skill`: `write-class-report`
     - `### 改动类型 / Change Scope`: `SKILL.md` / `troubleshooting/` / `template` / `bug`
     - `### 当前问题 / Current Problem`
     - `### 建议改进 / Proposed Improvement`
     - `### 改进材料 / Supporting Materials (Sanitized)` (diff, rule text, or fix snippet)
     - `### 通用性评估 / Generalizability Notes`
   - Only after the user confirms the sanitized draft:
     - If `gh` CLI is available and authenticated (`gh auth status`), offer to
       create it directly via `gh issue create --repo SCUTWiki/awesome-schoolwork-skill --label "skill-improvement" --title "[Skill Improvement]: <summary>" --body "..."`.
     - Otherwise, provide a pre-filled URL to
       `https://github.com/SCUTWiki/awesome-schoolwork-skill/issues/new?template=skill-improvement.yml&title=...&target_skill=write-class-report&...`
       (or the plain template URL plus copy-ready blocks if the URL is too long).
