#!/usr/bin/env python3
"""Validate ABPHI frontmatter, local Markdown links, and metadata IDs."""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:  # pragma: no cover - exercised in CLI environment
    raise SystemExit("PyYAML is required: python -m pip install pyyaml") from exc

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
REQUIRED = {"id", "title", "type", "domain"}
ALLOWED_TYPES = {
    "skill", "reference", "catalog", "blueprint", "prd", "adr",
    "guide", "policy", "template", "workflow", "schema",
}


def markdown_files(root: Path = ROOT) -> list[Path]:
    return sorted(
        p for p in root.rglob("*.md")
        if not any(part.startswith(".") for part in p.relative_to(root).parts)
        and "vendor" not in p.relative_to(root).parts
    )


def parse_frontmatter(path: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        return None
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a YAML mapping")
    return data


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    seen: dict[str, Path] = {}

    for path in markdown_files(root):
        rel = path.relative_to(root)
        try:
            data = parse_frontmatter(path)
        except Exception as exc:
            errors.append(f"{rel}: invalid frontmatter: {exc}")
            continue

        if data is not None:
            missing = REQUIRED - data.keys()
            if missing:
                errors.append(f"{rel}: missing frontmatter fields: {', '.join(sorted(missing))}")
            doc_id = data.get("id")
            if doc_id:
                if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(doc_id)):
                    errors.append(f"{rel}: invalid id format: {doc_id!r}")
                if doc_id in seen:
                    errors.append(f"{rel}: duplicate id {doc_id!r} also used by {seen[doc_id]}")
                else:
                    seen[str(doc_id)] = rel
            doc_type = data.get("type")
            if doc_type and doc_type not in ALLOWED_TYPES:
                errors.append(f"{rel}: unsupported type {doc_type!r}")
            if "tags" in data and not isinstance(data["tags"], list):
                errors.append(f"{rel}: tags must be a list")
            if "related" in data and not isinstance(data["related"], list):
                errors.append(f"{rel}: related must be a list")

        text = path.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{rel}: link escapes repository: {target}")
                continue
            if not resolved.exists():
                errors.append(f"{rel}: broken local link: {target}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        print(f"Validation failed with {len(errors)} issue(s).")
        return 1
    print(f"Repository validation passed ({len(markdown_files())} Markdown files scanned).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
