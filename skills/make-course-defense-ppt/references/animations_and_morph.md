# Defense PPT Animations & PowerPoint Morph Recipes

Keep motion purposeful, restrained, and strictly verified in Microsoft PowerPoint
(not just WPS). Never use decorative bounce, swivel, or random fly-ins.

---

## 1. Vertical Morph Screenshot Filmstrip (功能演示纵向截图轮播)

**Visual effect**: Next UI screenshot peeks slightly at the bottom edge of the
slide; advancing the slide smoothly glides it upward into the main showcase slot
while enlarging it, pushing the previous screenshot upward behind the title and
top navigation bar.

### Mandatory PowerPoint Compatibility Rules (All 5 Required)

1. **Dual Pairing Identity (`!!` Name + `a16:creationId`)**:
   - Microsoft PowerPoint's Morph (`p159:morph option="byObject"`) does NOT
     reliably pair shapes by `shape_id` or default Chinese names (`图片 3`).
   - Every persistent object across the filmstrip slides MUST share:
     - A name starting with `!!` (e.g., `!!demo_pic_1` .. `!!demo_pic_N`,
       `!!header_bg`, `!!header_hl`, `!!header_logo`, `!!demo_section_title`,
       `!!header_mask`).
     - An identical deterministic `<a16:creationId id="{GUID}"/>` inside
       `<p:cNvPr><a:extLst><a:ext uri="{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}">`.
2. **Changing Caption Box Must NOT Use `!!`**:
   - Keep the left description text box (`文本框 2`) WITHOUT `!!` so each slide's
     caption cross-fades cleanly in place instead of stretching/warping.
3. **Strict Z-Order + Shadowless White Occlusion Mask**:
   - Stack shapes from **back to front** in `spTree`:
     1. All `N` sliding screenshots (`!!demo_pic_1..N`) — **backmost**
     2. Opaque white mask rectangle (`!!header_mask`, `x=0, y=0.84, w=13.333, h=0.74 in`, fill `#FFFFFF`, no line)
     3. Section title (`!!demo_section_title`) and left caption (`文本框 2`)
     4. All 10 Top Navigation Bar shapes (`!!header_*`) — **frontmost** (preserves the navbar's drop shadow over the white mask)
   - **Strip default PowerPoint shadow on `!!header_mask`**: `add_shape(RECTANGLE)`
     inherits theme shadow (`effectRef idx="2"`), creating an unwanted gray line
     across the slide at `y = 1.58 in`. Explicitly set `mask.shadow.inherit = False`,
     set `<a:effectRef idx="0"/>` inside `<p:style>`, and append empty `<a:effectLst/>`
     inside `<p:spPr>`.
4. **Consistent Vertical Rail Geometry**:
   - Active screenshot: `left = 3.29 in`, `top = 1.63 in`, `width = 9.15 in` (preserve aspect ratio).
   - Off-canvas queued thumbnails: `left = 4.35 in`, `width = 6.68 in` (preserve aspect ratio),
     step `4.42 in`:
     - Below active (`rel > 0`): `top = 7.11 + (rel - 1) * 4.42 in`
     - Above active (`rel < 0`): `top = -4.24 + (rel + 1) * 4.42 in`
   - To reverse direction (**top-to-bottom push**): flip signs (`rel > 0` above, `rel < 0` below)
     and place the peeking thumbnail just above the top edge or mask if desired.
5. **Crisp Transition XML (`p159:morph`, `1.0s`)**:
   - Place `<mc:AlternateContent>` directly after `<p:clrMapOvr>` on Slides 2..N of the sequence:
     ```xml
     <mc:AlternateContent
         xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
         xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main">
       <mc:Choice Requires="p159">
         <p:transition xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main"
                       spd="med" p14:dur="1000">
           <p159:morph option="byObject"/>
         </p:transition>
       </mc:Choice>
       <mc:Fallback>
         <p:transition spd="med"><p:fade/></p:transition>
       </mc:Fallback>
     </mc:AlternateContent>
     ```
   - Verify via PowerPoint COM: `EntryEffect == 3954` (`ppEffectMorphByObject`) and `Duration == 1`.

### Python Snippet for `a16:creationId` & Shadowless Mask

```python
import uuid
from lxml import etree

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
A16_NS = "http://schemas.microsoft.com/office/drawing/2014/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

def set_creation_id(shape, key: str):
    guid = "{" + str(uuid.uuid5(uuid.NAMESPACE_DNS, key)).upper() + "}"
    cNvPr = shape._element.find(f".//{{{P_NS}}}cNvPr")
    extLst = cNvPr.find(f"{{{A_NS}}}extLst")
    if extLst is None:
        extLst = etree.SubElement(cNvPr, f"{{{A_NS}}}extLst")
    for ext in list(extLst):
        if ext.get("uri") == "{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}":
            extLst.remove(ext)
    ext = etree.SubElement(extLst, f"{{{A_NS}}}ext",
                           uri="{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}")
    etree.SubElement(ext, f"{{{A16_NS}}}creationId", nsmap={"a16": A16_NS}, id=guid)

def strip_default_shadow(shape):
    shape.shadow.inherit = False
    spPr = shape._element.find(f"{{{P_NS}}}spPr")
    if spPr is not None:
        for ef in spPr.findall(f"{{{A_NS}}}effectLst"):
            spPr.remove(ef)
        etree.SubElement(spPr, f"{{{A_NS}}}effectLst")
    style = shape._element.find(f"{{{P_NS}}}style")
    if style is not None:
        efRef = style.find(f"{{{A_NS}}}effectRef")
        if efRef is not None:
            efRef.set("idx", "0")
```

---

## 2. Regional Morph Zoom (复杂界面局部放大讲解)

- **When to use**: A UI screenshot or architecture diagram has a dense detail area
  (e.g., citation panel, score card, or key module) that back-row teachers cannot read.
- **How**: Duplicate the slide, give the screenshot `!!zoom_target` + identical
  `a16:creationId`, enlarge and pan the screenshot on Slide B (or crop/highlight
  with a `#0070C0` callout border `!!zoom_box`), and apply `0.8s–1.0s` Morph.

---

## 3. Step-by-Step Architecture / Pipeline Highlight (架构分层渐进聚焦)

- **When to use**: Explaining a 3–4 layer system architecture or data pipeline.
- **How**: Keep all blocks visible at low contrast (`#F7FAFD` fill, `#CBD5E1` border),
  and across 2–3 Morph slides (or subtle Fade-in highlight overlays) spotlight
  one active layer in `#E8F4FF` fill + `#0070C0` border as the speaker explains it.

---

## 4. Progressive Chart Takeaway (数据图对比递进)

- **When to use**: Highlighting why the proposed method beats the baseline.
- **How**: Either show one clean grouped bar chart (preferred when time is tight,
  with bold labels on every bar and a clear conclusion card on the right), or
  use a 2-slide Morph where Slide A shows Baseline vs Method B and Slide B adds
  the final proposed/adaptive conclusion callout.
