---
name: write-scut-skill
description: >-
  End-to-end workflow for designing, authoring, sanitizing, validating, and
  submitting new skills or major skill upgrades for SCUTWiki/awesome-schoolwork-skill.
  Use when the user asks to create a new schoolwork skill, turn a repeated
  coursework workflow into a reusable skill, or package and open a GitHub PR
  contributing a skill to awesome-schoolwork-skill.
---

# Write SCUT Skill (`write-scut-skill`)

Turn a proven coursework workflow, lesson learned, or template pipeline into a
clean, sanitized, progressive-disclosure skill aligned with
`SCUTWiki/awesome-schoolwork-skill` conventions—and automatically prepare or
submit a Pull Request when ready to share.

---

## Step 1: Analyze Intent & Decide Create vs. Update

Before writing any skill files, inspect the target workspace and existing skills
(`skills/` in `awesome-schoolwork-skill` or the user's installed skill directory):

1. **Extract concrete lessons**:
   - Identify what repeatedly works, what failed before, and the root cause
     (missing guardrail, environment quirk, verification gap, or missing template).
2. **Prefer Update over Create when scope overlaps**:
   - If an existing skill already owns the workflow:
     - General rule change → update that skill's `SKILL.md`.
     - Error-specific fix or template quirk → add to its `troubleshooting/` or
       `references/` instead of bloating `SKILL.md`.
   - Create a new skill only when the workflow covers a distinct deliverable or
     end-to-end process.
3. **Enforce descriptive, unabbreviated naming**:
   - Use lowercase, hyphen-separated (`kebab-case`) verb-object or action-phrase
     names that read like plain English:
     - Good: `make-a-big-schoolwork-video`, `make-course-defense-ppt`,
       `write-class-report`, `write-scut-skill`, `build-course-experiment-chart`
     - Avoid opaque abbreviations: `mk-vid`, `gen-rpt`, `ppt-hlp`, `exp-viz`
       (only universally standard terms such as `scut`, `ppt`, `pdf`, `cli` are acceptable).

---

## Step 2: Proposal Gate (Confirm Before Writing)

Present a concise proposal to the user and wait for confirmation before creating
or editing skill files:

1. **Action & target path**: Create new skill vs. update existing skill, and
   whether to write to the repository (`skills/<skill-name>/`), the user's
   local global skills folder, or both.
2. **Directory & progressive-disclosure plan**:
   - `SKILL.md` (concise workflow, target `< 220` lines)
   - `references/` (bulky specs, style guides, checklists)
   - `troubleshooting/` (error-specific fixes with `README.md` index)
   - `scripts/` (reusable validation/inspection scripts)
   - `resources/` (strictly sanitized `.docx` / `.pptx` / asset templates)
3. **Sanitization scope**: List any names, IDs, course titles, screenshots, or
   local paths that must be stripped or replaced with placeholders.

---

## Step 3: Author `SKILL.md` & Modular Assets

Follow `agy-customizations` and `SCUTWiki/awesome-schoolwork-skill` standards:

1. **YAML Frontmatter (Required)**:
   - `name`: exact folder name (`kebab-case`, unabbreviated).
   - `description`: concise third-person summary stating **what** the skill
     does and **when** the agent should trigger it (critical for progressive
     disclosure discovery).
2. **Actionable, Verification-Driven Workflow**:
   - Start with workspace auto-discovery to minimize redundant user questions.
   - Include explicit approval gates before expensive generation steps.
   - Include hard automated + visual verification steps (scripts, renders,
     lint/syntax checks) rather than trusting unverified output.
   - Link supporting files with relative paths (`./references/...`,
     `./scripts/...`) and tell the agent to load references on demand.
3. **Mandatory Step 6: Post-Delivery Self-Evolution & Issue Loop**:
   - Every skill authored for `awesome-schoolwork-skill` MUST include a final
     self-evolution section modeled on the repo standard:
     - Distinguish **personal/one-off preferences** (local-only) from
       **generally reusable rules, troubleshooting fixes, or template improvements**.
     - Always **sanitize strictly** before saving locally or drafting upstream
       feedback.
     - Ask whether to save confirmed changes **locally** and/or submit a
       structured **GitHub Issue** matching
       `.github/ISSUE_TEMPLATE/skill-improvement.yml` (`Target Skill`,
       `Change Scope`, `Current Problem`, `Proposed Improvement`,
       `Supporting Materials (Sanitized)`, `Generalizability Notes`) via
       `gh issue create` or a pre-filled Issue URL.

---

## Step 4: Sanitize & Validate Before Packaging

Never skip verification before committing or opening a PR:

1. **PII & Private Data Scan**:
   - Search all `.md`, `.py`, `.ps1`, `.yml`, and bundled `.docx`/`.pptx`
     files/metadata for real names, student IDs, emails, private API keys,
     absolute local paths (`C:\Users\...`), real project titles, or screenshots.
2. **Syntax & Integrity Checks**:
   - Validate YAML frontmatter (`name` matches directory name, `description`
     non-empty).
   - Verify all relative Markdown links inside `SKILL.md` resolve to real files.
   - Run syntax checks on scripts (e.g., `python -B -m py_compile` so no
     `__pycache__` is left behind; PowerShell parser check for `.ps1`).
   - Confirm no temporary/cache files (`__pycache__/`, `*.pyc`, `*.bak`,
     `Thumbs.db`) remain in the skill directory.

---

## Step 5: Sync Repo Metadata & Auto-Open GitHub PR

When the user uses this skill to contribute a new skill or major update to
`SCUTWiki/awesome-schoolwork-skill`:

1. **Update Repository Indexes** (for new skills):
   - Add `<skill-name>` to the `target_skill` dropdown in
     `.github/ISSUE_TEMPLATE/skill-improvement.yml`.
   - Update `README.md`: skill count badge, "做了什么" table, `npx skills add`
     command, environment prerequisites, daily usage example, directory tree,
     and doc links.
2. **Confirm Before Public Push**:
   - Show the user a brief summary of all files to be committed, the branch name
     (e.g., `feat/add-<skill-name>`), Conventional Commit message(s) (`feat: ...`,
     `chore: ...`, `docs: ...`), and PR title/body.
   - Proceed with push and PR creation only after explicit user confirmation.
3. **Prepare Fork / Branch & Commit**:
   - Check git remote and `gh auth status`.
   - If working in a clone without push permission to upstream, run
     `gh repo fork SCUTWiki/awesome-schoolwork-skill --remote=true` (or use the
     user's existing fork remote) and branch off updated `main`:
     `git checkout -b feat/add-<skill-name>`.
   - Commit changes cleanly in Conventional Commits style (`feat:`, `docs:`,
     `chore:`).
4. **Create Pull Request Automatically**:
   - If `gh` CLI is authenticated, push the branch and run:
     ```powershell
     git push -u <remote> feat/add-<skill-name>
     gh pr create --repo SCUTWiki/awesome-schoolwork-skill --title "feat: add <skill-name> skill" --body "..."
     ```
     Include a clear PR summary (goal, file list, sanitization check, and
     validation results), and return the PR URL to the user.
   - If `gh` CLI is unavailable or unauthenticated, push to the user's remote
     (if permitted) and generate a pre-filled GitHub compare/PR URL plus the
     copy-ready PR title and body.

---

## Step 6: Self-Evolution & Issue Feedback Check

After authoring or updating a skill with `write-scut-skill`:

1. Summarize any new skill-writing patterns, naming rules, validation checks, or
   PR workflow improvements discovered during the run.
2. Ask the user whether to save sanitized improvements back to their local
   `write-scut-skill` copy (`SKILL.md` / `references/`) and/or submit a
   structured GitHub Issue (matching `.github/ISSUE_TEMPLATE/skill-improvement.yml`
   with `Target Skill: write-scut-skill`) to `SCUTWiki/awesome-schoolwork-skill`
   after previewing the sanitized draft (via `gh issue create` or pre-filled URL).
