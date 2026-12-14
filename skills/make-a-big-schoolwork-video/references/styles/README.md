# Style Reference Library (`references/styles/`)

This directory stores reusable visual style packs for coursework presentation videos.
Each style lives in its own subfolder so users can switch styles or add new ones
without changing the core workflow.

## Directory Layout

```text
references/styles/
├── README.md
├── scut-blue-white/                   # Built-in default: SCUT blue-and-white academic theme
│   ├── style_guide.md
│   └── scut-blue-white-template.pptx
└── <custom-style-name>/               # User-imported style packs (optional)
    ├── style_guide.md
    ├── reference-template.pptx        # Optional sanitized PPTX reference
    └── ref_frames/                    # Optional sanitized reference frames from a sample video
```

## Using a Custom Style (PPTX or Reference Video)

1. **One-off use**: The user drops a `.pptx` file or reference video into the current project workspace and mentions it. The agent inspects it, extracts palette/fonts/layout grammar, and applies it to the current video without modifying this directory.
2. **Permanent archiving**: After the user approves the resulting video style, ask if they want to archive it as a reusable pack under `references/styles/<custom-style-name>/`.

## Mandatory Sanitization Checklist Before Archiving Any Style

Before saving any `.pptx`, frame image, or `style_guide.md` into `references/styles/`:

- [ ] Delete all project-specific content slides, UI screenshots, experiment charts, and code snippets.
- [ ] Keep only 3–5 representative layout archetypes (e.g., cover, contents, content page with navigation, ending).
- [ ] Replace all personal names, team member lists, course names, dates, and project titles with generic placeholders (`课程大作业项目标题`, `汇报人：姓名`, `20XX年XX月XX日`, `项目概述` 等).
- [ ] Scrub hidden PPTX metadata (`docProps/core.xml` author / last modified by / title) and remove orphaned files in `ppt/media/` and `docProps/thumbnail.*`.
- [ ] Visually render every retained slide to PNG and inspect it to confirm zero residual sensitive text or images.
