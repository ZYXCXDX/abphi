#!/usr/bin/env python3
"""Generate _meta/manifest.yaml from canonical Markdown frontmatter."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PATTERN = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)


def main() -> int:
    documents = []
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        if (
            any(part.startswith(".") for part in rel.parts)
            or "vendor" in rel.parts
            or "_templates" in rel.parts
        ):
            continue
        match = PATTERN.match(path.read_text(encoding="utf-8"))
        if not match:
            continue
        data = yaml.safe_load(match.group(1)) or {}
        if not isinstance(data, dict):
            continue
        if not all(key in data for key in ("id", "title", "type", "domain")):
            continue
        documents.append({
            "id": data["id"],
            "title": data["title"],
            "path": rel.as_posix(),
            "type": data["type"],
            "domain": data["domain"],
            "layer": data.get("layer", ""),
            "tags": data.get("tags", []),
            "related": data.get("related", []),
        })

    output = {"version": 1, "documents": documents}
    target = ROOT / "_meta" / "manifest.yaml"
    target.write_text(
        yaml.safe_dump(output, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    print(f"Generated {target.relative_to(ROOT)} with {len(documents)} canonical document(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
