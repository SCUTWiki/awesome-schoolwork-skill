# Matplotlib Chinese Fonts & Diagram Legibility Troubleshooting

## 1. `findfont: Font family 'NSimSun' not found` / Missing CJK Glyphs

- **Symptom**: Passing `family="NSimSun"` to `matplotlib` text elements prints `findfont: Font family 'NSimSun' not found` and falls back to `DejaVu Sans`, rendering Chinese characters as empty boxes.
- **Root Cause**: On many Windows Python setups, `NSimSun` is packed inside `simsun.ttc` and not registered under the separate family name `NSimSun` in matplotlib's font cache, whereas `Microsoft YaHei` and `SimHei` are reliably indexed.
- **Fix**: Use `Microsoft YaHei` for diagram/chart labels and `SimHei` for dense terminal-style showcase panels:
  ```python
  plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
  plt.rcParams["axes.unicode_minus"] = False
  ```

## 2. Arrows or Hatched Bars Visually Obscuring Text Labels

- **Symptom**:
  - Branch labels on flowchart/tree arrows get sliced through by the arrow line (`zorder` overlap).
  - Numeric labels for a secondary line series collide with hatched (`///`) bar fills behind them.
- **Fix**:
  - Give edge/data labels a higher `zorder` (e.g., `zorder=6` above arrows at `zorder=4`) and an opaque white background patch:
    ```python
    bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=1.5)
    ```
  - For dual-axis line labels plotted over hatched bars, add a subtle bordered white box (`edgecolor="#CCCCCC", lw=0.5, alpha=0.95`) so numbers stay crisp in both screen view and black-and-white print.
