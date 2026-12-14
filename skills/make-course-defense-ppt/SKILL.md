---
name: make-course-defense-ppt
description: >-
  End-to-end workflow for planning, writing, animating, and visually verifying
  Chinese university course defense presentations (.pptx) on Windows, defaulting
  to a sanitized SCUT blue-and-white academic template. Use when the user asks to
  design, build, polish, unify headers, embed experiment charts, or fix PowerPoint
  Morph or layout issues in a course project or defense slide deck.
---

# Make Course Defense PPT (`make-course-defense-ppt`)

Turn a student course project (codebase, reports, UI screenshots, experiment
data) into a concise, visually cohesive, PowerPoint-verified defense slide deck.

## Bundled References, Template & Scripts

Load detailed references on demand instead of dumping everything into context up front:
- **Visual & copy spec**: [references/style_guide.md](./references/style_guide.md)
- **Sanitized SCUT blue-white template**: [references/styles/scut-blue-white/scut-defense-template.pptx](./references/styles/scut-blue-white/scut-defense-template.pptx)
- **Animations & Morph recipes**: [references/animations_and_morph.md](./references/animations_and_morph.md)
- **Troubleshooting playbook**: [references/troubleshooting.md](./references/troubleshooting.md)
- **Automated PPT auditor**: [scripts/audit_ppt.py](./scripts/audit_ppt.py)
- **PowerPoint COM renderer**: [scripts/export_slides_com.ps1](./scripts/export_slides_com.ps1)

---

## Step 1: Discover Inputs & Interview the Author (Why Before Slides)

1. **Auto-discover workspace first**:
   - Inspect existing `.pptx`, `README.md`, course reports, assignment rubric
     images, evaluation results, and UI screenshots before asking questions.
   - Summarize what is already known in 3–5 bullet points; **never ask about
     facts already answered by workspace files**.
2. **Focused "Why & Audience" interview** (1–2 crisp rounds):
   - **Why & Audience**: What defense or course is this for, and what do
     evaluators care about most (engineering delivery, experimental evidence,
     architecture thinking, or live demo impact)?
   - **Time & Pacing**: Total speaking duration (e.g., 5–10 minutes) and how
     many presenters will speak.
   - **Core Takeaway**: If the teacher remembers only one point after the talk,
     what should it be?
   - **Template & Assets**: Default to the bundled sanitized `scut-blue-white`
     template, or adapt a user-supplied `.pptx`? Which screenshots and metrics
     are ready?
3. **Hard Gate — Storyboard Confirmation**:
   - Present a compact slide-by-slide outline table (slide #, chapter, title,
     one-sentence takeaway, visual layout or animation, estimated seconds).
   - **Wait for author approval** before generating or overhauling the full
     `.pptx` (skip the wait only for targeted incremental edits to an existing deck).

---

## Step 2: Organize the Defense Narrative Structure

Default to a tight **4-chapter narrative arc** (adjustable to 3–5 chapters if
the course requires). Keep the **Agenda chapter order strictly identical to the
Top Navigation Bar tab order** on every content slide:

1. **Cover**: University lockup, concise project title, team, presenter, date.
2. **Agenda**: Numbered chapters (`01`–`04`) matching top nav tabs verbatim.
3. **01 项目背景 (Why)**: Real user pain points and motivation (1–2 slides).
4. **02 项目内容 (What)**: High-level capability cards so evaluators understand
   the product scope within 30 seconds (1–2 slides).
5. **03 项目方案 (How)**: Layered architecture diagram, key innovations or
   course integration (e.g., 2×2 grid), and team division (2–4 slides).
6. **04 项目效果 (Proof)**:
   - **Functional Demo**: Real high-resolution UI screenshots paired with 2–3
     line plain captions; use a vertical Morph filmstrip for multi-screen flows.
   - **Data Analysis**: Focus on **one intuitive primary chart per slide**
     (e.g., Hit@8 or accuracy), reserving >= 60% width for the chart and placing
     3–4 concise strategy cards on the right; drop secondary metrics or extra
     efficiency slides unless explicitly requested.
   - **Reflection & Outlook**: Candid engineering takeaways and constructive
     next steps (never defensive phrasing).
7. **Ending**: `请各位老师批评指正` with university lockup and team list.

---

## Step 3: Enforce Visual Consistency & Plain-Copy Rules

Follow [references/style_guide.md](./references/style_guide.md):

1. **Plain, concise, human-sounding Chinese**:
   - Prefer short sentences with concrete engineering facts; keep each card
     body concise (ideally `<= 35` Chinese characters).
   - Avoid empty buzzwords and "AI tone" (`赋能`, `全方位`, `深度融合`, `打造生态`).
   - Slides are visual prompts for the speaker, not pasted Word paragraphs.
2. **Restrained punctuation**:
   - Minimize `/` slashes (replace with `与`, `和`, `或`, `、`, or parallel phrases).
   - Minimize nested Chinese or English parentheses `（）` / `()`; weave needed
     details into plain text and avoid unnecessary bilingual glosses.
   - Omit trailing periods and colons on slide titles, card headings, and short labels.
3. **Chart-to-slide precision**:
   - Render charts (SVG → 2×–2.5× PNG via Playwright) at the **exact aspect
     ratio of the target slide frame** so charts never stretch or waste margin.
   - Sync chart series colors **1:1** with the slide's right-hand accent bars.
   - When replacing an existing picture in a `.pptx`, preserve its exact
     `(left, top, width, height)` and XML z-order (`old_el.addprevious(new_el)`).

---

## Step 4: Apply Purposeful Animations & Avoid PowerPoint Pitfalls

Read [references/animations_and_morph.md](./references/animations_and_morph.md)
and [references/troubleshooting.md](./references/troubleshooting.md) when adding
or repairing transitions:

1. **Vertical Morph Screenshot Filmstrip** (Microsoft PowerPoint rules):
   - Pair every persistent moving object across consecutive slides with BOTH a
     `!!` Morph name (e.g., `!!demo_pic_1..N`, `!!header_*`) AND an identical
     `a16:creationId` GUID. Never rely on WPS default names (`图片 3`) or `shape_id`.
   - Leave per-slide changing caption boxes **without** `!!` so text cleanly
     cross-fades in place without warping.
   - Enforce strict z-order (back → front): sliding screenshots → shadowless
     opaque white mask strip (`!!header_mask`, `effectRef idx="0"` +
     `<a:effectLst/>`) → section title & caption → top nav bar (keeping its
     subtle drop shadow crisp on top).
   - Align active screenshot coordinates and off-canvas thumbnail rail across
     all slides; use crisp `0.8s–1.2s` Morph duration (`p14:dur="1000"`).
2. **Other purposeful animations**:
   - Regional zoom on complex UI screenshots (Morph), step-by-step architecture
     layer highlight, and progressive baseline-vs-method chart reveal.
   - Avoid decorative bounce, fly-in, or spin animations.

---

## Step 5: Automated Audit & Mandatory PowerPoint COM Verification

Never declare a deck finished until BOTH checks pass:

1. **Automated audit**:
   ```powershell
   python "<skill_dir>/scripts/audit_ppt.py" "<deck.pptx>"
   ```
   Verify slash and parenthesis counts, Agenda-to-Header 4-tab order and active
   highlight accuracy, Morph `!!` + `a16:creationId` pairing, and header z-order.
2. **Real PowerPoint COM render & inspection**:
   ```powershell
   powershell -ExecutionPolicy Bypass -File "<skill_dir>/scripts/export_slides_com.ps1" -PptPath "<deck.pptx>" -OutDir "<scratch_dir>"
   ```
   Confirm `EntryEffect` (`3954` for Morph) and `Duration`, then **visually
   read the exported PNGs** to catch text overflow, stray default shape shadows,
   chart distortion, or header occlusion.

---

## Step 6: Deliver & Skill Self-Evolution Loop

1. Deliver the final `.pptx` along with rendered slide preview images and a
   brief summary of updates.
2. **Mandatory Evolution Check**:
   - Whenever the user makes new edits or introduces new layout patterns,
     animation tricks, copy preferences, chart styles, or PowerPoint bug fixes
     during PPT creation/revision, apply the edits and verify them first.
   - Once the user accepts the revised slides, classify the changes
     (**personal / course-specific preference** vs. **generally reusable rule,
     troubleshooting fix, or template/style improvement**) and **explicitly ask**:
     > “这次对 PPT 的新改动和经验（脱敏后）是否需要保存到本地 `make-course-defense-ppt` skill，或以 GitHub Issue 形式提交回上游仓库 `SCUTWiki/awesome-schoolwork-skill`，方便后续课程或更多同学直接复用？”
   - **Sanitize strictly** before writing locally or drafting an Issue: remove
     all personal names, student IDs, specific project/course titles, real
     project screenshots, and project-specific experimental figures.
   - **Local update**: only edit the user's local `SKILL.md`, `references/`,
     or `scut-defense-template.pptx` after the user confirms which items to keep
     (note that future `npx skills` updates may overwrite local-only edits).
   - **Upstream sharing (Issue-first)**: for generally reusable rules,
     Morph/PowerPoint pitfalls, or template improvements, prepare a sanitized
     draft matching `.github/ISSUE_TEMPLATE/skill-improvement.yml` for
     maintainer & AI triage (reserve PRs for complete new college `.pptx`
     templates, new `references/styles/` packs, or brand-new skills when the
     user has a git fork):
     - `### 目标技能 / Target Skill`: `make-course-defense-ppt`
     - `### 改动类型 / Change Scope`: `SKILL.md` / `troubleshooting` / `style` / `bug`
     - `### 当前问题 / Current Problem`
     - `### 建议改进 / Proposed Improvement`
     - `### 改进材料 / Supporting Materials (Sanitized)` (diff, rule text, or template/XML snippet)
     - `### 通用性评估 / Generalizability Notes`
   - Show the sanitized draft to the user for approval first. After confirmation:
     - If `gh` CLI is available and authenticated (`gh auth status`), offer to
       submit via `gh issue create --repo SCUTWiki/awesome-schoolwork-skill --label "skill-improvement" --title "[Skill Improvement]: <summary>" --body "..."`.
     - Otherwise, provide a pre-filled URL to
       `https://github.com/SCUTWiki/awesome-schoolwork-skill/issues/new?template=skill-improvement.yml&title=...&target_skill=make-course-defense-ppt&...`
       (or the plain template URL plus copy-ready Markdown blocks if the URL is too long).
