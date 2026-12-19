#!/usr/bin/env python3
"""Validate ABPHI frontmatter, local Markdown links, and generated manifest consistency."""

from __future__ import annotations

import re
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


def validate_manifest(root: Path, source_ids: dict[str, Path]) -> list[str]:
    errors: list[str] = []
    manifest_path = root / "_meta" / "manifest.yaml"
    try:
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"_meta/manifest.yaml: cannot parse manifest: {exc}"]

    if not isinstance(manifest, dict) or manifest.get("version") != 1:
        return ["_meta/manifest.yaml: expected a mapping with version: 1"]
    documents = manifest.get("documents")
    if not isinstance(documents, list):
        return ["_meta/manifest.yaml: documents must be a list"]

    indexed: dict[str, dict] = {}
    indexed_paths: set[str] = set()
    for index, item in enumerate(documents):
        label = f"_meta/manifest.yaml: documents[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{label} must be a mapping")
            continue
        missing = (REQUIRED | {"path"}) - item.keys()
        if missing:
            errors.append(f"{label} missing fields: {', '.join(sorted(missing))}")
            continue

        doc_id = str(item["id"])
        doc_path = str(item["path"])
        if doc_id in indexed:
            errors.append(f"{label} duplicate id: {doc_id}")
        indexed[doc_id] = item
        if doc_path in indexed_paths:
            errors.append(f"{label} duplicate path: {doc_path}")
        indexed_paths.add(doc_path)

        if "_templates" in Path(doc_path).parts:
            errors.append(f"{label} points to a template, which is not a manifest document: {doc_path}")
            continue

        target = (root / doc_path).resolve()
        try:
            target.relative_to(root.resolve())
        except ValueError:
            errors.append(f"{label} path escapes repository: {doc_path}")
            continue
        if not target.is_file():
            errors.append(f"{label} path does not exist: {doc_path}")
            continue
        try:
            source = parse_frontmatter(target)
        except Exception as exc:
            errors.append(f"{label} target has invalid frontmatter: {exc}")
            continue
        if not source or str(source.get("id", "")) != doc_id:
            errors.append(f"{label} id does not match frontmatter at {doc_path}")

    canonical_source_ids = {
        doc_id: path for doc_id, path in source_ids.items()
        if "_templates" not in path.parts
    }
    source_ids_set = set(canonical_source_ids)
    manifest_ids_set = set(indexed)
    for missing in sorted(source_ids_set - manifest_ids_set):
        errors.append(f"_meta/manifest.yaml: missing frontmatter document id: {missing}")
    for extra in sorted(manifest_ids_set - source_ids_set):
        errors.append(f"_meta/manifest.yaml: id has no canonical source: {extra}")

    for doc_id, source_path in canonical_source_ids.items():
        try:
            source = parse_frontmatter(root / source_path)
        except Exception:
            continue
        related = source.get("related", []) if isinstance(source, dict) else []
        if not isinstance(related, list):
            continue
        for related_id in related:
            if str(related_id) not in indexed:
                errors.append(f"{source_path}: related id does not exist in manifest: {related_id}")

    return errors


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
            doc_id = str(data.get("id", ""))
            if doc_id:
                if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", doc_id):
                    errors.append(f"{rel}: invalid id format: {doc_id!r}")
                if doc_id in seen:
                    errors.append(f"{rel}: duplicate id {doc_id!r} also used by {seen[doc_id]}")
                else:
                    seen[doc_id] = rel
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

    errors.extend(validate_manifest(root, seen))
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
