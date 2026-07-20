#!/usr/bin/env python3
"""Check local course media references and report missing or unsafe paths."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
COURSES = [
    "minimal",
    "showcase",
    "calculus-i",
    "basic-arithmetic",
    "edgar-allan-poe",
    "ancient-egypt",
    "history-of-computer-science",
]

MARKDOWN_IMAGE_RE = re.compile(r"!\[[^\]]*\]\((.*?)\)")
MEDIA_RE = re.compile(r"@\[(?:audio|video)\]\((.*?)\)")


def target(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith("<") and ">" in raw:
        return raw[1 : raw.index(">")]
    # Remove an optional quoted title after the path.
    match = re.match(r'^(.*?)(?:\s+["\'][^"\']*["\'])?$', raw)
    return (match.group(1) if match else raw).strip()


def check(course: Path, source: Path, ref: str, errors: list[str]) -> None:
    if not ref or ref.startswith(("http://", "https://", "youtube:")):
        return
    resolved = (source.parent / ref).resolve()
    course_root = course.resolve()
    try:
        resolved.relative_to(course_root)
    except ValueError:
        errors.append(f"{source.relative_to(ROOT)}: unsafe path {ref}")
        return
    if not resolved.is_file():
        errors.append(f"{source.relative_to(ROOT)}: missing file {ref}")


def main() -> int:
    errors: list[str] = []
    checked = 0
    for name in COURSES:
        course = ROOT / name
        manifest_path = course / "manifest.yaml"
        if not manifest_path.is_file():
            errors.append(f"{name}: missing manifest.yaml")
            continue
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
        cover = manifest.get("cover")
        if cover:
            check(course, manifest_path, str(cover), errors)
            checked += 1
        for lesson in course.glob("chapters/*/lessons/*.mcf"):
            text = lesson.read_text(encoding="utf-8")
            for raw in MARKDOWN_IMAGE_RE.findall(text) + MEDIA_RE.findall(text):
                check(course, lesson, target(raw), errors)
                checked += 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {checked} local media references; all exist within their course roots.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
