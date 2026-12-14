# Troubleshooting Index (`write-class-report`)

Consult this directory **only when you encounter an error, template quirk, or visual layout defect** during report generation. Keep `SKILL.md` concise and general; record specific pitfalls and fixes here.

## Quick Lookup by Symptom

| Symptom / Error | Reference File |
| :--- | :--- |
| `KeyError: "no style with name 'Heading 1'"` in `python-docx` on converted `.doc` templates | [word-com-toc-and-headings.md](./word-com-toc-and-headings.md) |
| Word TOC shows `未找到目录项` or stale page numbers | [word-com-toc-and-headings.md](./word-com-toc-and-headings.md) |
| Dense 3-level TOC (40+ entries) spills a few orphan lines onto a second TOC page | [word-com-toc-and-headings.md](./word-com-toc-and-headings.md) |
| Cover page university logo leaks into TOC or Body headers | [word-com-toc-and-headings.md](./word-com-toc-and-headings.md) |
| `matplotlib` warns `findfont: Font family 'NSimSun' not found` or renders missing CJK glyphs | [matplotlib-chinese-fonts.md](./matplotlib-chinese-fonts.md) |
| Arrows or hatch patterns visually obscure labels in generated diagrams/charts | [matplotlib-chinese-fonts.md](./matplotlib-chinese-fonts.md) |

## Adding New Entries

When a run solves a new tool error, template edge case, or rendering glitch (after user confirmation):
1. Add the symptom, root cause, and verified fix to an existing topic file here, or create a new kebab-case `.md` file for a distinct subsystem.
2. Register the new symptom row in the lookup table above so future runs can find it quickly.
