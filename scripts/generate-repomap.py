#!/usr/bin/env python3
"""Generate a searchable HTML map of repository text/configuration files."""
from __future__ import annotations
import html
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "docs" / "RepoMap.html"
REPOSITORY = "ZYXCXDX/abphi"
BRANCH = "main"
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "dist", "build", "coverage"}
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".json", ".py", ".html", ".toml", ".txt", ".sh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".css", ".xml", ".svg", ".sql", ".ps1", ".bat", ".ini", ".cfg", ".conf", ".lock"}
SPECIAL_FILES = {".gitignore", ".gitmodules", ".editorconfig", ".gitattributes", ".nojekyll", "Dockerfile", "Makefile"}

def included(path: Path, root: Path = ROOT) -> bool:
    relative = path.relative_to(root)
    if any(part in SKIP_DIRS for part in relative.parts):
        return False
    if relative.parts[:2] == ("vendor", "CLI-Anything"):
        return False
    return path.name in SPECIAL_FILES or path.suffix.lower() in TEXT_SUFFIXES

def render(root: Path = ROOT) -> str:
    groups: dict[str, list[Path]] = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() and included(path, root):
            relative = path.relative_to(root)
            if relative.as_posix() == "docs/RepoMap.html":
                continue
            group = relative.parts[0] if len(relative.parts) > 1 else "Root"
            groups.setdefault(group, []).append(relative)
    sections: list[str] = []
    total_files = sum(len(items) for items in groups.values())
    for group, paths in sorted(groups.items()):
        items = []
        for relative in paths:
            label = html.escape(relative.as_posix())
            encoded = quote(relative.as_posix(), safe="/")
            target = f"https://github.com/{REPOSITORY}/blob/{BRANCH}/{encoded}"
            href = html.escape(target, quote=True)
            items.append(f'<li><a href="{href}" target="_blank" rel="noopener noreferrer">{label}</a></li>')
        sections.append(f'<details open><summary>{html.escape(group)} <span>{len(paths)} files</span></summary><ul>{"".join(items)}</ul></details>')
    start_url = f"https://github.com/{REPOSITORY}/blob/{BRANCH}/START-HERE.md"
    submodule = (
        '<section class="submodule"><h2>External source dependency</h2>'
        '<p><a href="https://github.com/HKUDS/CLI-Anything" target="_blank" rel="noopener noreferrer">'
        'vendor/CLI-Anything/</a> is a Git submodule pinned by .gitmodules; its full upstream tree is intentionally not duplicated here.</p></section>'
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Searchable map of the ABPHI repository, including dotfiles and GitHub automation.">
<title>ABPHI · Repository Map</title>
<style>
:root{{color-scheme:light dark;font:16px/1.55 system-ui,sans-serif}}
body{{max-width:1180px;margin:0 auto;padding:2rem}}
h1{{line-height:1.15}}p{{max-width:75ch;color:CanvasText;opacity:.82}}
input{{width:100%;box-sizing:border-box;padding:.8rem;border:1px solid GrayText;border-radius:.5rem;background:Canvas;color:CanvasText}}
details,.submodule{{margin:1rem 0;border:1px solid GrayText;border-radius:.65rem;padding:.8rem}}
summary{{cursor:pointer;font-weight:700}}summary span{{font-weight:400;opacity:.7;margin-left:.5rem}}
ul{{columns:2;column-gap:2rem;padding-left:1.2rem}}li{{break-inside:avoid;margin:.2rem 0}}
a{{color:LinkText;text-decoration-thickness:.08em;text-underline-offset:.15em}}
small{{opacity:.75}}
@media(max-width:650px){{body{{padding:1rem}}ul{{columns:1}}}}
</style>
</head>
<body>
<h1>ABPHI repository map</h1>
<p>Generated from the current repository tree. This map includes hidden configuration directories such as <code>.github/</code> and root dotfiles. Search paths or expand a section. Canonical documentation starts at <a href="{html.escape(start_url, quote=True)}" target="_blank" rel="noopener noreferrer">START-HERE.md</a>.</p>
<p><small>{total_files} indexed text and configuration files · vendor submodule shown as an external dependency</small></p>
<label for="filter">Filter paths</label>
<input id="filter" type="search" placeholder="Search files or directories" autocomplete="off">
<main id="map">{"".join(sections)}</main>
{submodule}
<script>
const filter=document.querySelector('#filter');
filter.addEventListener('input',()=>{{const q=filter.value.toLowerCase();document.querySelectorAll('#map details').forEach(section=>{{let visible=0;section.querySelectorAll('li').forEach(li=>{{const show=li.textContent.toLowerCase().includes(q);li.hidden=!show;if(show)visible++;}});section.hidden=visible===0;if(q&&visible)section.open=true;}});}});
</script>
</body></html>
"""
def main() -> int:
    TARGET.write_text(render(), encoding="utf-8")
    print(f"Generated {TARGET.relative_to(ROOT)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
