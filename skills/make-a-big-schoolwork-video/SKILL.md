---
name: make-a-big-schoolwork-video
description: >-
  End-to-end workflow for turning raw university coursework screen recordings into
  polished, style-consistent presentation videos (defaulting to a sanitized SCUT
  blue-and-white academic theme, or adapting user-provided PPT/video styles). Use
  when the user asks to edit, package, polish, add PPT-style chapters/animations,
  clean audio/subtitles, or compress a student coursework demo video.
---

# Make a Big Schoolwork Video (`make-a-big-schoolwork-video`)

Turn a raw student screen recording into a clean, formal, submission-ready
coursework presentation video with structured title/agenda/chapter plates,
audio cleanup, readable code/terminal framing, soft subtitles, MP4 chapters,
and strict duration/size control.

## Bundled References & Tools

- **Style library**: [references/styles/README.md](./references/styles/README.md)
  - Default style: [scut-blue-white/style_guide.md](./references/styles/scut-blue-white/style_guide.md)
    and sanitized template [scut-blue-white-template.pptx](./references/styles/scut-blue-white/scut-blue-white-template.pptx).
- **Concise edit plan template**: [references/edit_plan_template.md](./references/edit_plan_template.md)
- **Production & verification spec**: [references/pipeline_spec.md](./references/pipeline_spec.md)
- **Workspace & media inspector**: [scripts/inspect_inputs.py](./scripts/inspect_inputs.py)

Load detailed references on demand rather than dumping them into context up front.

---

## Step 1: Auto-Discover Workspace Inputs (Zero Redundant Questions)

Before asking the user anything, inspect the current workspace with
[inspect_inputs.py](./scripts/inspect_inputs.py):

```powershell
python "<skill_dir>/scripts/inspect_inputs.py" "."
```

Check what is **already present** in the workspace:
1. Raw screen recording(s) (`*.mp4`, `*.mkv`, `*.mov`): duration, resolution, FPS, audio stream.
2. Assignment requirements (`*.pdf`, `*.png`, `*.md`, `*.txt`): max duration, max file size, required topics.
3. Existing demo scripts, outlines, or slides (`*.md`, `*.pptx`).
4. Any custom reference `.pptx` or reference video supplied by the user.

**Communication rule**:
- Summarize discovered facts in 3–5 bullet points.
- **Skip asking about anything already answered by workspace files.**
- Ask concisely **only for missing constraints**:
  1. Target duration cap (e.g., `<= 5:00`) and file size cap (e.g., `<= 50 MB` or `100 MB`).
  2. Preferred visual style: default `scut-blue-white` (SCUT blue-and-white academic style), or a user-supplied `.pptx` / reference video.
  3. Cover metadata if missing (project title, course/assignment label, presenter name, date).

---

## Step 2: Analyze Recording & Draft a Concise Edit Plan (Approval Gate)

1. **Inspect audio & pacing**:
   - Extract mono WAV from the raw recording, detect long silences / stalls, and transcribe spoken narration with timestamps.
2. **Draft `edit_plan.md`** using [edit_plan_template.md](./references/edit_plan_template.md):
   - Keep it short and scannable (similar to a clean command/outline checklist):
     - Target spec (duration, size, resolution, style).
     - Chapter structure mapping raw timestamps to plate/layout types (cover, agenda, chapter card, terminal demo + command header, split lecture-note + code crop, animated concept diagram, ending card).
     - Proposed pause/stumble cuts (remove dead air and stalls only; **keep complete spoken phrases at 1.0x speed** unless the user explicitly asks to speed up).
     - Key screen highlights (commands, modules, diagrams).
3. **Hard Gate — Wait for User Confirmation**:
   - Present the concise `edit_plan.md` to the user and ask if the chapter structure, titles, highlights, and cuts look right.
   - **Do not start full video rendering until the user confirms the edit plan** (unless the user already provided an approved edit plan in the workspace).

---

## Step 3: Resolve Visual Style & Copy Rules

1. **Default style (`scut-blue-white`)**:
   - Follow [scut-blue-white/style_guide.md](./references/styles/scut-blue-white/style_guide.md)
     and reuse visual assets/proportions from [scut-blue-white-template.pptx](./references/styles/scut-blue-white/scut-blue-white-template.pptx).
2. **User-supplied style (`.pptx` or reference video)**:
   - For `.pptx`: extract slide dimensions, primary/accent/surface palette, fonts, header navigation bar, and clean vector/brand shapes.
   - For reference video: sample representative frames (cover, transition, demo, diagram) to match layout geometry, palette, and pacing.
3. **On-screen copy & clarity guardrails**:
   - **Minimal necessary text**: short headings and crisp key conclusions; avoid walls of text.
   - **Clean punctuation**: avoid `/` slashes, unnecessary parentheses, and trailing Chinese punctuation on titles, cards, and subtitles. Keep syntax punctuation only inside actual executable commands or source code.
   - **Accessible but formal**: retain essential technical terms while pairing them with intuitive, concrete explanations so non-technical viewers can follow without sounding overly casual.

---

## Step 4: Execute Audio-First Edit & Video Composition

Follow [pipeline_spec.md](./references/pipeline_spec.md) to build reproducible edit scripts in a scratch/edit directory (never overwrite the user's raw recording):

1. **Audio-first EDL**:
   - Clean voice track (denoise + loudness normalization), cut approved pause/stumble spans with short crossfades (15–25 ms) to prevent clicks, optionally mix very subtle ambient cues, and freeze the frame map (`frames[]`) and chapter timestamps.
2. **Full-screen plates & live screen crops**:
   - Full-screen plates (cover, agenda, chapter cards, concept diagrams, ending) **replace** spoken intro/segue segments rather than inflating total duration.
   - Live terminal demos: crop legible output area + render syntax-highlighted command header above it.
   - Live code walkthroughs: left structured lecture panel + right **1:1 crisp code crop** with soft edge feathering during scrolling.
3. **Subtitles, chapters, and size-budgeted encoding**:
   - Clean spoken transcript into concise soft subtitles (`mov_text` track + standalone `.srt`).
   - Embed MP4 chapter metadata for every major section.
   - Compute target bitrate from the user's size cap; encode H.264 (`yuv420p`, `bt709`, `+faststart`, NVENC with automatic `libx264` fallback).

---

## Step 5: Sample-Before-Render & Post-Render Proof

1. **Pre-render visual check**:
   - Render key checkpoint frames (cover, agenda, each chapter, terminal demo, code walkthrough, diagrams, ending) into single frames + a contact sheet (`check_sheet.jpg`).
   - Visually inspect images to catch text overflow, misaligned crops, font fallback glitches, or unreadable contrast **before** running the full render.
2. **Post-render hard verification**:
   - Verify with `ffprobe`: exact video/audio duration alignment (`< 0.05 s`), stream codecs (`h264`, `aac`, `mov_text`), chapter count, and file size strictly below the user's limit.
   - Run `ffmpeg -xerror -v error -i <output.mp4> -map 0:v -map 0:a -f null -` to confirm zero decode errors across all frames.
   - Generate a final proof sheet and standalone cover PNG.

---

## Step 6: Deliver, Iterate & Skill Self-Evolution Loop

1. Deliver the final `.mp4`, cover `.png`, standalone `.srt`, and keyframe preview (use an interactive HTML switcher or contact sheet when helpful).
2. **Mandatory Skill Evolution Check**:
   - Whenever the user requests adjustments to **content structure, visual style, typography, color palette, layout, animations, subtitles, or pacing**, or when a new encoding/pipeline pitfall is solved, apply the changes and re-verify.
   - Once the revised output is accepted, classify the changes (**personal/course-specific preference** vs. **generally reusable rule/fix/style**) and **explicitly ask the user**:
     > "Would you like to save these adjustments to your local `make-a-big-schoolwork-video` skill (`SKILL.md` / `style_guide.md` / `references/styles/`), and/or share generalizable improvements upstream to `SCUTWiki/awesome-schoolwork-skill` as a GitHub Issue?"
   - **Sanitize thoroughly** before writing locally or drafting an Issue: remove all personal names, student IDs, course/project titles, concrete demo data, and project screenshots.
   - **Local update**: only patch the local skill copy after the user confirms which items to keep (note that future `npx skills` updates may overwrite local-only edits).
   - **Upstream sharing (Issue-first)**: for generalizable rules, pipeline fixes, or style improvements, prepare a sanitized draft matching `.github/ISSUE_TEMPLATE/skill-improvement.yml` for maintainer & AI triage (reserve PRs for complete new `references/styles/` packs or skills when the user has a git fork):
     - `### 目标技能 / Target Skill`: `make-a-big-schoolwork-video`
     - `### 改动类型 / Change Scope`: `SKILL.md` / `references/` / `style` / `bug`
     - `### 当前问题 / Current Problem`
     - `### 建议改进 / Proposed Improvement`
     - `### 改进材料 / Supporting Materials (Sanitized)` (diff, rule text, or spec snippet)
     - `### 通用性评估 / Generalizability Notes`
   - Show the sanitized draft to the user for approval first. After confirmation:
     - If `gh` CLI is available and authenticated (`gh auth status`), offer to submit via `gh issue create --repo SCUTWiki/awesome-schoolwork-skill --label "skill-improvement" --title "[Skill Improvement]: <summary>" --body "..."`.
     - Otherwise, provide a pre-filled URL to `https://github.com/SCUTWiki/awesome-schoolwork-skill/issues/new?template=skill-improvement.yml&title=...&target_skill=make-a-big-schoolwork-video&...` (or the template URL plus copy-ready blocks if the URL is too long).
