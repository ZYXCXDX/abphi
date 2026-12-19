#!/usr/bin/env python3
"""Validate YAML frontmatter, stable IDs, and canonical document metadata."""
from __future__ import annotations
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
BLOCK = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)
REQUIRED = {"id", "title", "type", "domain"}
TYPES = {"skill", "reference", "catalog", "blueprint", "prd", "adr", "guide", "policy", "template", "workflow", "schema"}
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def markdown_files(root: Path = ROOT) -> list[Path]:
    skipped = {".git", ".github", ".venv", "node_modules", "__pycache__", "vendor"}
    return sorted(p for p in root.rglob("*.md") if not any(x in skipped for x in p.relative_to(root).parts))

def parse_frontmatter(path: Path) -> dict | None:
    source = path.read_text(encoding="utf-8")
    if not source.startswith("---\n"):
        return None
    match = BLOCK.match(source)
    if not match:
        raise ValueError("frontmatter opening or closing delimiter is malformed")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a YAML mapping")
    return data

def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    ids: dict[str, Path] = {}
    for path in markdown_files(root):
        relative = path.relative_to(root)
        try:
            data = parse_frontmatter(path)
        except Exception as exc:
            errors.append(f"{relative}: invalid frontmatter: {exc}")
            continue
        if data is None:
            continue
        missing = REQUIRED - data.keys()
        if missing:
            errors.append(f"{relative}: missing required fields: {', '.join(sorted(missing))}")
        for field in ("id", "title", "type", "domain"):
            if field in data and not isinstance(data[field], str):
                errors.append(f"{relative}: {field} must be a string")
        doc_id = data.get("id")
        if isinstance(doc_id, str):
            if not ID_PATTERN.fullmatch(doc_id):
                errors.append(f"{relative}: invalid id format: {doc_id!r}")
            elif doc_id in ids:
                errors.append(f"{relative}: duplicate id {doc_id!r}; first used by {ids[doc_id]}")
            else:
                ids[doc_id] = relative
        if data.get("type") and data["type"] not in TYPES:
            errors.append(f"{relative}: unsupported type {data['type']!r}")
        for field in ("tags", "related"):
            if field in data and (not isinstance(data[field], list) or any(not isinstance(v, str) for v in data[field])):
                errors.append(f"{relative}: {field} must be a list of strings")
    return errors

def main() -> int:
    errors = validate()
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print(f"Frontmatter validation passed ({len(markdown_files())} Markdown files scanned).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
