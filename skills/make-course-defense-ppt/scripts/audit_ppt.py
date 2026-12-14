"""Automated quality, copy-style, header-consistency, and Morph auditor for defense PPTX decks."""

import argparse
import re
import sys
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

A16_NS = "http://schemas.microsoft.com/office/drawing/2014/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
P159_NS = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"


def iter_shapes(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from iter_shapes(sh.shapes)


def shape_text(sh):
    parts = []
    if sh.has_text_frame:
        parts.append(sh.text)
    if sh.has_table:
        for row in sh.table.rows:
            for cell in row.cells:
                parts.append(cell.text)
    return "\n".join(p for p in parts if p)


def has_morph(slide):
    return slide._element.find(f".//{{{P159_NS}}}morph") is not None


def creation_id_of(sh):
    el = sh._element.find(f".//{{{A16_NS}}}creationId")
    return el.get("id") if el is not None else None


def extract_header_tabs(slide):
    tabs = []
    for sh in slide.shapes:
        if not sh.has_text_frame:
            continue
        if sh.top.inches < 0.85 and sh.left.inches > 3.0 and sh.width.inches < 2.2:
            txt = " ".join(sh.text.split())
            if txt:
                tabs.append((round(sh.left.inches, 2), txt))
    tabs.sort(key=lambda item: item[0])
    return [t for _, t in tabs]


def audit(ppt_path: Path, forbidden=None):
    prs = Presentation(ppt_path)
    issues = []
    slash_hits = []
    paren_counts = {}
    morph_slides = []

    print(f"Auditing: {ppt_path} ({len(prs.slides)} slides, "
          f"{prs.slide_width.inches:.2f} x {prs.slide_height.inches:.2f} in)")

    # Extract Agenda chapters from Slide 2 if present
    agenda_chapters = []
    if len(prs.slides) >= 2:
        candidates = []
        for sh in iter_shapes(prs.slides[1].shapes):
            if sh.has_text_frame:
                txt = " ".join(sh.text.split())
                if txt and not re.fullmatch(r"0?\d", txt) and "华南" not in txt and "South China" not in txt and "CONTENTS" not in txt and "目录" not in txt.replace(" ", ""):
                    candidates.append((round(sh.top.inches, 2), round(sh.left.inches, 2), txt))
        candidates.sort()
        agenda_chapters = [t for _, _, t in candidates]

    for idx, slide in enumerate(prs.slides, 1):
        slide_parens = 0
        for sh in iter_shapes(slide.shapes):
            txt = shape_text(sh)
            if not txt.strip():
                continue
            cleaned = re.sub(r"https?://\S+", "", txt)
            # Check slashes
            for line in cleaned.splitlines():
                if "/" in line:
                    slash_hits.append((idx, sh.name, line.strip()[:80]))
            # Count parentheses pairs
            slide_parens += len(re.findall(r"[（(]", cleaned))
            # Optional forbidden term check (sanitization mode)
            if forbidden:
                for term in forbidden:
                    if term and term.lower() in txt.lower():
                        issues.append(f"[Slide {idx:02d}] Forbidden residual term '{term}' in {sh.name!r}")

        if slide_parens:
            paren_counts[idx] = slide_parens

        # Check top nav tab order consistency against Agenda (4-chapter decks)
        tabs = extract_header_tabs(slide)
        if len(tabs) == 4 and len(agenda_chapters) == 4:
            if tabs != agenda_chapters:
                issues.append(
                    f"[Slide {idx:02d}] Top nav tabs {tabs} do not match Agenda {agenda_chapters}"
                )

        # Check Morph pairing & z-order
        if has_morph(slide):
            morph_slides.append(idx)
            names = [sh.name for sh in slide.shapes]
            demo_pics = [(i, sh) for i, sh in enumerate(slide.shapes)
                         if sh.shape_type == MSO_SHAPE_TYPE.PICTURE and "header" not in sh.name.lower()]
            headers = [(i, sh) for i, sh in enumerate(slide.shapes)
                       if "header" in sh.name.lower()]
            for _, pic in demo_pics:
                if not pic.name.startswith("!!"):
                    issues.append(f"[Slide {idx:02d}] Morph picture {pic.name!r} lacks '!!' prefix")
                if not creation_id_of(pic):
                    issues.append(f"[Slide {idx:02d}] Morph picture {pic.name!r} lacks a16:creationId")
            if demo_pics and headers:
                max_pic_z = max(i for i, _ in demo_pics)
                min_hdr_z = min(i for i, _ in headers)
                if min_hdr_z < max_pic_z:
                    issues.append(
                        f"[Slide {idx:02d}] Header z-order ({min_hdr_z}) is behind Morph picture ({max_pic_z})"
                    )
            for sh in slide.shapes:
                if sh.name == "!!header_mask":
                    style = sh._element.find(f"{{{P_NS}}}style")
                    if style is not None:
                        ef = style.find("{http://schemas.openxmlformats.org/drawingml/2006/main}effectRef")
                        if ef is not None and ef.get("idx", "0") != "0":
                            issues.append(f"[Slide {idx:02d}] !!header_mask still has non-zero theme shadow effectRef")

    print(f"Agenda chapters detected: {agenda_chapters or 'N/A'}")
    print(f"Morph slides detected:    {morph_slides or 'None'}")
    print(f"Slash occurrences:        {len(slash_hits)}")
    for s_idx, name, line in slash_hits[:10]:
        print(f"  [Slide {s_idx:02d}] {name}: {line}")
    print(f"Parentheses per slide:    {paren_counts or '0 across all slides'}")
    print(f"Structural/Audit issues:  {len(issues)}")
    for item in issues:
        print(f"  - {item}")

    return 1 if issues else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ppt", type=Path, help="Path to the .pptx file to audit")
    parser.add_argument("--forbid", nargs="*", default=[],
                        help="Strings that must not appear anywhere (useful for sanitization audit)")
    args = parser.parse_args()
    sys.exit(audit(args.ppt, forbidden=args.forbid))


if __name__ == "__main__":
    main()
