# PowerPoint & `python-pptx` Troubleshooting Playbook

Load on demand when encountering visual defects, broken transitions, or XML issues.

---

## 1. Morph (平滑切换) Works in WPS but Fades/Jumps in Microsoft PowerPoint

- **Symptoms**: Slides 8–15 have `EntryEffect=3954` (`ppEffectMorphByObject`),
  yet PowerPoint cross-fades screenshots or pairs the wrong images instead of
  smoothly pushing one screenshot off-screen with the next.
- **Root causes**:
  1. WPS strips or omits `<a16:creationId>` and relies on `shape_id`/Chinese names.
  2. Different slide layouts between Slide 1 of the sequence and subsequent slides
     (e.g., `slideLayout12.xml` vs `slideLayout1.xml`) weaken heuristic matching.
- **Fix**: Assign identical `!!` Morph names (`!!demo_pic_1..N`, `!!header_*`)
  AND matching `<a16:creationId>` GUIDs across every slide in the Morph sequence
  (see `references/animations_and_morph.md`). Verify with `audit_ppt.py`.

---

## 2. Sliding Screenshots Fly OVER the Top Navigation Bar & Title

- **Symptoms**: During Morph upward push, outgoing screenshots cover the university
  logo, blue chapter highlight, and section title before leaving the top edge.
- **Root cause**: Batch header replacement scripts often insert the 10 header
  shapes at the start of `spTree` (backmost z-order), leaving content screenshots
  on top.
- **Fix**: Re-append elements in `spTree` from back to front:
  `screenshots -> !!header_mask (white, y=0.84..1.58) -> title & caption -> 10 header shapes`.

---

## 3. Faint Gray Horizontal Line Under White Mask Rectangle

- **Symptoms**: After adding a borderless white rectangle (`!!header_mask`) via
  `slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, ...)`, a thin gray drop-shadow line
  appears along its bottom edge in PowerPoint.
- **Root cause**: PowerPoint's theme style applies `<a:effectRef idx="2"/>` to
  newly created AutoShapes by default even when line fill is cleared.
- **Fix**: Set `shape.shadow.inherit = False`, set `effectRef idx="0"` inside
  `<p:style>`, and add an empty `<a:effectLst/>` child inside `<p:spPr>`.

---

## 4. Agenda Chapter Order Does Not Match Top Navigation Bar

- **Symptoms**: Slide 2 lists `01 项目背景, 02 项目内容, 03 项目方案, 04 项目效果`,
  but later content slides display `项目内容 | 项目背景 | 项目方案 | 项目效果` in the
  top navbar.
- **Root cause**: Copy-pasting an outdated header bar across slides without
  checking against Slide 2.
- **Fix**: Always derive the top nav tab list programmatically from the Agenda
  chapter list and verify with `audit_ppt.py`.

---

## 5. Replaced Chart Looks Stretched or Covers Adjacent Shapes

- **Symptoms**: Swapping an old chart image with a new `2:1` PNG inside a
  `8.64 × 5.30 in` (`1.63:1`) card distorts text, or `add_picture` puts the
  new image on top of overlapping badges.
- **Fix**:
  1. Render the SVG/PNG chart at the **exact pixel ratio** of the slide slot
     (e.g., `864 × 530` at `2.5×` = `2160 × 1325 px`).
  2. Insert at exact `(left, top, width, height)`, move the new `<p:pic>` XML
     immediately before the old element (`old_el.addprevious(new_el)`), then
     remove `old_el` to preserve exact z-order.

---

## 6. Grouped Shapes & Hidden Image Fills Missed When Sanitizing

- **Symptoms**: Personal names, slashes, or old screenshots inside decorative
  device mockups (e.g., monitor frames) remain after updating top-level shapes,
  or orphaned old screenshots stay inside `ppt/media/` inflating template size.
- **Root causes**:
  1. Iterating only `slide.shapes` misses children inside `MSO_SHAPE_TYPE.GROUP`
     (`shape_type == 6`) and picture fills (`a:blipFill`) on AutoShapes.
  2. Removing `<p:pic>` elements does not drop their `rId` in `slide*.xml.rels`.
- **Fix**: Recurse into groups and tables, prune unreferenced image `rId`s from
  `slide.part.rels`, and inspect **every** remaining file in `ppt/media/` before
  saving a sanitized template.

---

## 7. Deleting Slides Safely in `python-pptx` Without Corrupting Package Relationships

- **Symptoms**: PowerPoint shows a "Repair" warning after removing slides by
  deleting only `sldIdLst` entries.
- **Fix**: Drop the slide's relationship from `prs.part.drop_rel(rId)` AND remove
  the `<p:sldId>` element from `prs.slides._sldIdLst` (and delete associated
  notes slides if unused), then verify by opening and exporting via PowerPoint COM.
