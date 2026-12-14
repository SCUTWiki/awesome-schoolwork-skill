# SCUT Blue-White Academic Video Style Guide (`scut-blue-white`)

Clean, formal Chinese university defense & coursework video aesthetic derived from
[scut-blue-white-template.pptx](./scut-blue-white-template.pptx). Optimized for
1920x1080 (16:9) 30 fps coursework demo videos.

---

## 1. Color Palette

| Role | Hex | RGB | Usage |
| :--- | :--- | :--- | :--- |
| Canvas / Background | `#FFFFFF` | `(255, 255, 255)` | Full-frame clean white background |
| Primary Blue | `#0070C0` | `(0, 112, 192)` | Cover/ending banner, active nav tab, accent bars, animated highlights, keywords |
| Deep Navy | `#004B96` | `(0, 75, 150)` | Emphasis titles, diagram conclusions, inactive agenda text |
| Ink (Primary Text) | `#272F39` | `(39, 47, 57)` | Main headings, code identifiers, card titles |
| Secondary Gray | `#565D66` | `(86, 93, 102)` | Subtitles, explanations, inactive nav items |
| Muted Gray | `#637082` | `(99, 112, 130)` | Module tags, secondary labels |
| Hairline Border | `#CCD9E6` | `(204, 217, 230)` | Dividers, window frames, card outlines |
| Sky Active Fill | `#E8F4FF` | `(232, 244, 255)` | Highlighted module row / active comparison card |
| Pale Card Fill | `#F7FAFD` | `(247, 250, 253)` | Neutral card / diagram block background |
| Top Nav Bar Fill | `#F2F2F2` | `(242, 242, 242)` | Content page top navigation bar |
| Curved Rim Accent | `#9CC5FD` | `(156, 197, 253)` | Soft outer rim around curved blue side pill |
| Literal Green (Code) | `#35634F` | `(53, 99, 79)` | String & numeric literals inside command syntax header |

---

## 2. Typography (Windows Fonts)

| Purpose | Font File | Typical Size (1080p) |
| :--- | :--- | :--- |
| Chinese Bold Headings | `msyhbd.ttc` (Microsoft YaHei Bold) | Cover `100–114 px`, Chapter `106 px`, Page Heading `53–60 px`, Nav `34 px` |
| Chinese Regular Body | `msyh.ttc` (Microsoft YaHei Regular) | Subtitles/Notes `36–50 px`, Diagram labels `36–42 px` |
| Display Numbers / English | `calibrib.ttf` (Calibri Bold) | Chapter number `204 px`, Agenda index `45 px`, `CONTENTS` `54 px` |
| Code / Command Strip | `consola.ttf` / `consolab.ttf` | Syntax header `36–40 px`, Module path `34–39 px` |

Auto-shrink rule: measure rendered width against `maxw`; if a single line overflows,
scale font size down proportionally (`int(size * maxw / width)`) so text never clips.

---

## 3. Reusable Brand Assets (from `scut-blue-white-template.pptx`)

- `ppt/media/image3.png`: Standard horizontal university lockup (aspect ~`4:1`), used centered on cover/ending (`w=790`), top-left of content nav bar (`w=312`), and bottom-center of agenda/chapter pages (`w=322`).
- Soft horizontal shadow strips (`y=323`, `y=798`) flanking the cover/ending blue band.
- Clean blue circular presenter/date icons for the cover/ending footer bar.

---

## 4. Layout Archetypes (1920x1080 Canvas)

### A. Cover & Ending Card
- Pure white background, centered horizontal lockup at top (`y ≈ 185`).
- Full-width Primary Blue (`#0070C0`) band across middle (`y = 348..797`) with subtle shadow strips above and below.
- Cover: bold white project title (`y ≈ 513`) + lighter subtitle (`y ≈ 673`) with subtle upward reveal (`ease` over `0.85 s`). Bottom footer row (`y ≈ 920`) shows presenter and date in Primary Blue.
- Ending: bold white closing phrase (`请各位老师批评指正`) + bottom centered presenter line.

### B. Agenda / Contents Page
- Left curved blue pill anchored to left edge (`x = 0, y = 265..815`) with light-blue outer rim (`#9CC5FD`), displaying `目 录` and `CONTENTS`.
- Right column (`x ≈ 840`): stacked rounded pills — blue number badge (`01`, `02`, `03`, ...) paired with wide chapter title bar.
- Sync animation: each chapter bar smoothly highlights from `#E1EFFB` to `#0070C0` (text `#004B96` → `#FFFFFF`) exactly when the presenter mentions that chapter.
- Bottom center: compact university lockup (`y = 1008`).

### C. Chapter Transition Page
- Same left curved blue pill showing oversized chapter number (`01`, `02`, `03` at `204 px`).
- Right side (`x ≈ 766`): bold chapter title + animated horizontal progress rule (thin `#CCD9E6` full rule + thicker `#0070C0` accent segment) + concise subtitle or keyword highlight synced to narration.

### D. Top Navigation Bar (All Content Pages)
- Full-width `#F2F2F2` top bar (`y = 0..111`) with subtle 16 px bottom drop-shadow gradient.
- Left: university lockup (`cx=233, cy=56, w=312`).
- Middle-right: equal-width chapter tabs (`x` spaced by `270 px`); active chapter uses solid `#0070C0` fill with white bold text; inactive tabs use `#565D66`.

### E. Live Terminal / UI Demo Frame
- Below top nav bar: concise action heading (`y ≈ 189`) + 1–2 line syntax-highlighted command/operation strip (`y ≈ 276..327`, blue bold keywords, dark-green strings/numbers, optional blue pill highlight on critical keyword like `NOT NULL`).
- Framed live screen crop (`x = 81..1839, y = 380..1032`, `2 px` `#CCD9E6` border) using `INTER_AREA` downscaling so terminal text stays razor-sharp.

### F. Split Code / Architecture Walkthrough Frame
- Left lecture column (`x = 80..620`): concise title, short subtitle, and structured visual aid (interactive module list, 3–4 node vertical flow diagram, key-value spec table, or comparison pair) where the active item highlights in `#E8F4FF` / `#0070C0` synced to narration.
- Right live editor window (`x = 670..1842, y = 163..1030`): **1:1 native-resolution crop** of the real IDE/code view so code never blurs. Apply a 24 px soft white edge feather on top, bottom, and right borders when the editor scrolls.

### G. Full-Screen Animated Concept Diagrams
- Uses the same Top Navigation Bar + section heading (`y ≈ 223`) + divider (`y = 300`).
- Typical patterns:
  - **Two-column decision/comparison cards** (`x = 86` and `x = 980`, rounded `23 px`): each card reveals its branch/method/explanation in sync with spoken examples and shifts border/fill to `#0070C0` / `#E8F4FF` while discussed.
  - **Storage / mapping rows**: left concept → animated blue arrow → right file/artifact name in monospace bold.
  - **Memory/data-structure block diagram**: proportional horizontal cells with active-cell blue fill and animated pointer path tracing from index/slot to payload.

---

## 5. Transitions & Motion Rules

- **Scene wipe**: smooth horizontal left-to-right wipe (`0.41 s`, cubic ease) with a thin moving Primary Blue sweep line (`sin(pi * u) * 16 px`).
- **Ending fade**: gentle `0.5 s` fade to black at the very end.
- **Keep motion purposeful**: reveal elements only when narration introduces them; avoid decorative bouncing or spinning effects.

---

## 6. Copy & Subtitle Cleanliness Rules

1. **Minimize on-screen text**: short noun phrases and single-line takeaways only.
2. **Avoid visual clutter**: do not use `/` slashes, decorative English filler, excessive parentheses, or trailing punctuation (`，。？！：、`) on headings, cards, or subtitles.
3. **Preserve real syntax**: keep punctuation verbatim inside executable commands, SQL statements, and source code blocks.
4. **Balanced accessibility**: keep accurate domain terminology, explained via concrete everyday examples rather than slang or dense jargon.
