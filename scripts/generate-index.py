#!/usr/bin/env python3
"""Generate the machine-readable manifest from canonical Markdown frontmatter."""
from __future__ import annotations
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
BLOCK = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)
EXCLUDED = {".git", ".venv", "node_modules", "__pycache__", "vendor", "_templates", "workspace", "tests"}

def generate(root: Path = ROOT) -> dict:
    documents: list[dict] = []
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root)
        if any(part in EXCLUDED or part.startswith(".") for part in relative.parts):
            continue
        match = BLOCK.match(path.read_text(encoding="utf-8"))
        if not match:
            continue
        data = yaml.safe_load(match.group(1)) or {}
        if not isinstance(data, dict) or not all(field in data for field in ("id", "title", "type", "domain")):
            continue
        documents.append({
            "id": data["id"], "title": data["title"], "path": relative.as_posix(),
            "type": data["type"], "domain": data["domain"], "layer": data.get("layer", ""),
            "tags": data.get("tags", []), "related": data.get("related", []),
        })
    return {"version": 1, "documents": documents}

def main() -> int:
    manifest = generate()
    target = ROOT / "_meta" / "manifest.yaml"
    target.write_text(yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True), encoding="utf-8")
    print(f"Generated {target.relative_to(ROOT)} with {len(manifest['documents'])} canonical documents.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
