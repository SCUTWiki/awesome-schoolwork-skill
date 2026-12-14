"""Inspect workspace media, docs, and reference PPTX files for coursework video editing.

Usage:
    python inspect_inputs.py [workspace_dir]
"""

from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from xml.etree import ElementTree as ET
import zipfile

VIDEO_EXTS = {".mp4", ".mkv", ".mov", ".webm", ".avi"}
DOC_EXTS = {".md", ".txt", ".pdf", ".docx"}
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache"}


def probe_video(path: Path) -> dict[str, object]:
    if not shutil.which("ffprobe"):
        return {"path": str(path), "size_mb": round(path.stat().st_size / 1048576, 2), "ffprobe": "missing"}
    try:
        raw = subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_format",
                "-show_streams",
                "-of",
                "json",
                str(path),
            ],
            stderr=subprocess.DEVNULL,
        )
        info = json.loads(raw)
        v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
        a = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), {})
        fmt = info.get("format", {})
        return {
            "path": str(path),
            "size_mb": round(path.stat().st_size / 1048576, 2),
            "duration_sec": round(float(fmt.get("duration", 0.0)), 2),
            "video": {
                "codec": v.get("codec_name"),
                "width": v.get("width"),
                "height": v.get("height"),
                "fps": v.get("r_frame_rate"),
            },
            "audio": {
                "codec": a.get("codec_name"),
                "sample_rate": a.get("sample_rate"),
                "channels": a.get("channels"),
            }
            if a
            else None,
        }
    except Exception as exc:
        return {"path": str(path), "error": str(exc)}


def inspect_pptx(path: Path) -> dict[str, object]:
    try:
        with zipfile.ZipFile(path, "r") as z:
            names = z.namelist()
            pres = ET.fromstring(z.read("ppt/presentation.xml"))
            sld_sz = pres.find("{*}sldSz")
            size_emu = sld_sz.attrib if sld_sz is not None else {}
            slides = [n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n)]
            media = [n for n in names if n.startswith("ppt/media/")]
            colors: Counter[str] = Counter()
            fonts: Counter[str] = Counter()
            for s in slides:
                root = ET.fromstring(z.read(s))
                for c in root.findall(".//{*}srgbClr"):
                    val = c.get("val")
                    if val:
                        colors[val.upper()] += 1
                for f in root.findall(".//{*}ea") + root.findall(".//{*}latin"):
                    tf = f.get("typeface")
                    if tf and not tf.startswith("+"):
                        fonts[tf] += 1
            return {
                "path": str(path),
                "slides": len(slides),
                "size_emu": size_emu,
                "media_count": len(media),
                "top_colors": [c for c, _ in colors.most_common(8)],
                "top_fonts": [f for f, _ in fonts.most_common(6)],
            }
    except Exception as exc:
        return {"path": str(path), "error": str(exc)}


def scan_workspace(root: Path) -> dict[str, object]:
    videos: list[dict[str, object]] = []
    pptx_files: list[dict[str, object]] = []
    docs: list[str] = []

    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        ext = path.suffix.lower()
        if ext in VIDEO_EXTS:
            videos.append(probe_video(path))
        elif ext == ".pptx":
            pptx_files.append(inspect_pptx(path))
        elif ext in DOC_EXTS and path.stat().st_size < 10_000_000:
            docs.append(str(path))

    return {
        "workspace": str(root.resolve()),
        "tools": {
            "ffmpeg": shutil.which("ffmpeg") is not None,
            "ffprobe": shutil.which("ffprobe") is not None,
        },
        "videos": videos,
        "pptx_references": pptx_files,
        "docs": docs[:30],
    }


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    result = scan_workspace(target)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
