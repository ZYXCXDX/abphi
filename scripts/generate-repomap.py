#!/usr/bin/env python3
"""Generate an accessible HTML repository map from the current tree."""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "docs" / "RepoMap.html"
SKIP = {".git", ".venv", "node_modules", "__pycache__", "vendor"}


def render() -> str:
    groups: dict[str, list[Path]] = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP or part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        if path.suffix.lower() not in {".md", ".yml", ".yaml", ".json", ".py", ".html"}:
            continue
        rel = path.relative_to(ROOT)
        if rel == Path("docs/RepoMap.html"):
            continue
        group = rel.parts[0] if len(rel.parts) > 1 else "Root"
        groups.setdefault(group, []).append(rel)

    sections = []
    for group, paths in sorted(groups.items()):
        items = []
        for rel in paths:
            label = html.escape(rel.as_posix())
            href = html.escape(rel.as_posix(), quote=True)
            items.append(f'<li><a href="../{href}">{label}</a></li>')
        sections.append(
            f'<details open><summary>{html.escape(group)} <span>{len(paths)} files</span></summary>'
            f'<ul>{"".join(items)}</ul></details>'
        )

    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Navigable map of the ABPHI repository.">
<title>ABPHI · Repository Map</title>
<style>
:root{color-scheme:light dark;font:16px/1.55 system-ui,sans-serif}
body{max-width:1100px;margin:0 auto;padding:2rem}
h1{line-height:1.15}p{max-width:70ch;color:CanvasText;opacity:.8}
input{width:100%;box-sizing:border-box;padding:.8rem;border:1px solid GrayText;border-radius:.5rem;background:Canvas;color:CanvasText}
details{margin:1rem 0;border:1px solid GrayText;border-radius:.65rem;padding:.8rem}
summary{cursor:pointer;font-weight:700}summary span{font-weight:400;opacity:.7;margin-left:.5rem}
ul{columns:2;column-gap:2rem;padding-left:1.2rem}li{break-inside:avoid;margin:.2rem 0}
a{color:LinkText;text-decoration-thickness:.08em;text-underline-offset:.15em}
@media(max-width:650px){body{padding:1rem}ul{columns:1}}
</style>
</head>
<body>
<h1>ABPHI repository map</h1>
<p>Generated from the current repository tree. Use search to filter file paths, or expand a section to browse it. Canonical documentation starts at <a href="../START-HERE.md">START-HERE.md</a>.</p>
<label for="filter">Filter paths</label>
<input id="filter" type="search" placeholder="Search files or directories">
<main id="map">""" + "".join(sections) + """</main>
<script>
const filter=document.querySelector('#filter');
filter.addEventListener('input',()=>{const q=filter.value.toLowerCase();document.querySelectorAll('#map details').forEach(section=>{let visible=0;section.querySelectorAll('li').forEach(li=>{const show=li.textContent.toLowerCase().includes(q);li.hidden=!show;if(show)visible++});section.hidden=visible===0; if(q&&visible)section.open=true})});
</script>
</body></html>
"""


def main() -> int:
    TARGET.write_text(render(), encoding="utf-8")
    print(f"Generated {TARGET.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
