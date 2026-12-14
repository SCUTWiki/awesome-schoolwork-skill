# SCUT Blue-White Defense PPT Style Guide (`scut-blue-white`)

Visual, layout, typography, chart, and copy specification derived from the
sanitized template [scut-defense-template.pptx](./styles/scut-blue-white/scut-defense-template.pptx).
Canvas: widescreen 16:9 (`13.33 × 7.50 in`).

---

## 1. Color Palette

| Role | Hex | RGB | Usage |
| :--- | :--- | :--- | :--- |
| Canvas Background | `#FFFFFF` | `(255, 255, 255)` | Clean white slide canvas and chart card fill |
| Primary SCUT Blue | `#0070C0` | `(0, 112, 192)` | Cover/ending band, active top-nav tab, primary accents |
| Deep Navy | `#004B96` | `(0, 75, 150)` | Emphasis titles, numbered badges |
| Primary Ink | `#1A2639` / `#272F39` | `(26, 38, 57)` | Main headings and card titles |
| Secondary Body Gray | `#4A5568` / `#565D66` | `(86, 93, 102)` | Body copy, subtitles, inactive nav tabs |
| Muted Gray | `#64748B` | `(100, 116, 139)` | Axis labels, sample counts, footnotes |
| Top Nav Bar Fill | `#F2F2F2` | `(242, 242, 242)` | Content slide top navigation bar (`h = 0.86 in`) |
| Card Border | `#CBD5E1` / `#CCD9E6` | `(204, 217, 230)` | Thin card outlines (`0.75–1.0 pt`) |
| Strategy Series 1 (Baseline) | `#5B9BD5` | `(91, 155, 213)` | Baseline bar & Card 1 accent bar |
| Strategy Series 2 (Enhanced) | `#ED7D31` | `(237, 125, 49)` | Method 2 bar & Card 2 accent bar |
| Strategy Series 3 (Hybrid / Best) | `#0F8B7D` | `(15, 139, 125)` | Method 3 bar & Card 3 accent bar |

Rule: When a slide pairs a comparison chart on the left with strategy cards on
the right, the chart series fills **must match** the card vertical accent bars
1-to-1 (`#5B9BD5`, `#ED7D31`, `#0F8B7D`).

---

## 2. Typography & Sizing (13.33 × 7.50 in)

- **Chinese font**: `Microsoft YaHei` (微软雅黑) for headings and body.
- **English / Numbers**: `Segoe UI` or `Calibri` (or `Microsoft YaHei` for uniform SVG→PNG charts).
- **Recommended sizes**:
  - Cover title: `36–44 pt` Bold white on `#0070C0` band
  - Section title (`1 项目背景`, `4 项目效果 数据分析`): `24–26 pt` Bold (`x = 0.46, y = 1.02 in`)
  - Top nav chapter tabs: `14–15 pt` (Bold white when active, Regular gray when inactive)
  - Card heading: `16–18 pt` Bold
  - Card body / demo caption: `13–15 pt` Regular, line spacing `1.2–1.35`
  - Chart labels: readable at back of classroom (`>= 13 px` on an `864 × 530` canvas)

---

## 3. Unified 4-Chapter Top Navigation Bar

All content slides (between Agenda and Ending) share identical top-bar geometry:
- Full-width bar: `x = 0.00, y = -0.01, w = 13.33, h = 0.86 in`, fill `#F2F2F2`, subtle bottom drop shadow.
- Left lockup: SCUT emblem (`x = 0.58, y = 0.19, w = 0.49, h = 0.49 in`) + bilingual university name (`x = 1.11, y = 0.15, w = 2.22, h = 0.56 in`).
- 4 chapter tabs ordered **identically to the Agenda** (`01 项目背景` → `02 项目内容` → `03 项目方案` → `04 项目效果`):
  - Tab 1 center ≈ `4.35 in`, Tab 2 center ≈ `5.97 in`, Tab 3 center ≈ `7.61 in`, Tab 4 center ≈ `9.25 in`
  - Active highlight box: `w = 1.60, h = 0.86 in`, fill `#0070C0`, centered over the current chapter tab; active tab text `#FFFFFF` Bold.
  - Thin vertical dividers between inactive tabs.
- **Critical**: Always verify that the active blue highlight sits on the exact chapter the slide belongs to, and that tab text order matches Slide 2 (Agenda).

---

## 4. Layout Archetypes (Bundled in `scut-defense-template.pptx`)

1. **Cover (Slide 1)**: SCUT lockup top, blue middle band with title, team/presenter/date footer.
2. **Agenda (Slide 2)**: 4 numbered items (`01`–`04`) with concise 4-character chapter names.
3. **Background / Pain Points (Slide 3)**: Numbered problem blocks stating real user or domain pain points.
4. **Project Content Overview (Slide 4)**: 2–3 large capability cards summarizing core modules.
5. **Architecture / Solution (Slides 5–7)**:
   - Layered stack cards + architecture graphic (Slide 5)
   - 2×2 innovation or course-integration grid with left vertical accent markers (Slide 6)
   - Team division & collaboration layout (Slide 7)
6. **Functional Demo Vertical Morph Filmstrip (Slides 8–9)**:
   - Left caption column (`x = 0.69, y = 2.00, w = 2.29 in`): short heading + 2–3 line plain description.
   - Right active screenshot (`x = 3.29, y = 1.63, w = 9.15 in`, preserving exact aspect ratio).
   - Off-canvas queued screenshots aligned at `x = 4.35, w = 6.68 in`, peeking at `y = 7.11 in` below and retreating to `y = -4.24 in` above (step `4.42 in`).
7. **Data Analysis Chart + Strategy Cards (Slide 10)**:
   - Left white chart card (`x = 0.46, y = 1.62, w = 8.81, h = 5.49 in`), chart slot (`x = 0.55, y = 1.71, w = 8.64, h = 5.30 in`, exact ratio `864 : 530`).
   - Right stacked cards (`x = 9.49, w = 3.39 in`): 3 strategy explanation cards (accent bars `#5B9BD5`, `#ED7D31`, `#0F8B7D`) + 1 final recommendation/adaptive-strategy card.
8. **Reflection & Outlook (Slide 11)** and **Ending (Slide 12)**: Constructive lessons/next steps + `请各位老师批评指正`.

---

## 5. Copywriting & Punctuation Guardrails

1. **Plain & direct**: Write as you would speak clearly to an instructor. Replace vague fluff (`全面赋能`、`深度融合`、`多维度协同`) with concrete behavior (`输入中文关键词即可命中英文课件页`).
2. **Minimize `/` slashes**: Avoid `A/B/C` chains in body copy and titles; use `与`、`和`、`或`、`、` or split into separate bullet lines.
3. **Minimize parentheses `（）` / `()`**: Avoid frequent parenthetical asides or redundant English translations. Keep parentheses only when a standard acronym or metric name truly requires it (e.g., `Hit@8` in a chart title).
4. **Clean endings**: Drop trailing `。` or `：` on slide titles, card titles, and short labels.
5. **One idea per card**: Aim for `<= 35` Chinese characters per card description; let screenshots and charts carry the visual detail.
