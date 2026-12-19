#!/usr/bin/env python3
"""Validate local Markdown links and heading anchors without fetching the web."""
from __future__ import annotations
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)
SKIP = {".git", ".venv", "node_modules", "__pycache__", "vendor"}

def markdown_files(root: Path = ROOT) -> list[Path]:
    return sorted(p for p in root.rglob("*.md") if not any(x in SKIP for x in p.relative_to(root).parts))

def strip_code_blocks(source: str) -> str:
    output: list[str] = []
    fence: str | None = None
    for line in source.splitlines():
        marker = line.lstrip()[:3]
        if marker in {"\`\`\`", "~~~"}:
            if fence is None:
                fence = marker
            elif marker == fence:
                fence = None
            continue
        if fence is None:
            output.append(line)
    return "\n".join(output)

def heading_slug(value: str) -> str:
    value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"<[^>]+>", "", value).lower().strip()
    value = re.sub(r"[^\w\-\s]", "", value)
    return re.sub(r"\s+", "-", value)

def anchors_for(path: Path) -> set[str]:
    counts: dict[str, int] = {}
    anchors: set[str] = set()
    for heading in HEADING.findall(path.read_text(encoding="utf-8")):
        base = heading_slug(heading)
        ordinal = counts.get(base, 0)
        counts[base] = ordinal + 1
        anchors.add(base if ordinal == 0 else f"{base}-{ordinal}")
    return anchors

def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    root_path = root.resolve()
    for path in markdown_files(root):
        source = strip_code_blocks(path.read_text(encoding="utf-8"))
        for match in LINK.finditer(source):
            target = (match.group(1) or match.group(2) or "").strip()
            if not target:
                continue
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith(("#", "mailto:", "tel:")):
                continue
            local_path = unquote(parsed.path)
            candidate = (path.parent / local_path).resolve() if local_path else path.resolve()
            try:
                candidate.relative_to(root_path)
            except ValueError:
                errors.append(f"{path.relative_to(root)}: link escapes repository: {target}")
                continue
            if candidate.is_dir():
                indexes = (candidate / "README.md", candidate / "index.md")
                candidate = next((item for item in indexes if item.is_file()), candidate)
            if not candidate.is_file():
                errors.append(f"{path.relative_to(root)}: broken local link: {target}")
                continue
            if parsed.fragment and candidate.suffix.lower() == ".md":
                if unquote(parsed.fragment).lower() not in anchors_for(candidate):
                    errors.append(f"{path.relative_to(root)}: missing anchor {parsed.fragment!r} in {candidate.relative_to(root)}")
    return errors

def main() -> int:
    errors = validate()
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print(f"Local links and heading anchors validated ({len(markdown_files())} Markdown files).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
