#!/usr/bin/env python3
"""Run repository validators and verify the canonical manifest."""
from __future__ import annotations
import importlib.util
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)
REQUIRED = {"id", "title", "type", "domain"}

def load_validator(name: str, filename: str):
    path = ROOT / "scripts" / filename
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load validator: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def markdown_files(root: Path = ROOT) -> list[Path]:
    """Preserve the historical helper exposed by the repository validator."""
    module = load_validator("abphi_frontmatter_compat", "validate-frontmatter.py")
    return module.markdown_files(root)

def parse_frontmatter(path: Path) -> dict | None:
    source = path.read_text(encoding="utf-8")
    if not source.startswith("---\n"):
        return None
    match = FRONTMATTER.match(source)
    if not match:
        raise ValueError("malformed frontmatter delimiters")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a mapping")
    return data

def validate_manifest(root: Path, source_ids: dict[str, Path]) -> list[str]:
    errors: list[str] = []
    path = root / "_meta" / "manifest.yaml"
    try:
        manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"_meta/manifest.yaml: cannot parse: {exc}"]
    if not isinstance(manifest, dict) or manifest.get("version") != 1:
        return ["_meta/manifest.yaml: expected version: 1 mapping"]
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
        doc_id, doc_path = str(item["id"]), str(item["path"])
        if doc_id in indexed:
            errors.append(f"{label} duplicate id: {doc_id}")
        indexed[doc_id] = item
        if doc_path in indexed_paths:
            errors.append(f"{label} duplicate path: {doc_path}")
        indexed_paths.add(doc_path)
        target = (root / doc_path).resolve()
        try:
            target.relative_to(root.resolve())
        except ValueError:
            errors.append(f"{label} path escapes repository: {doc_path}")
            continue
        if not target.is_file():
            errors.append(f"{label} target does not exist: {doc_path}")
            continue
        try:
            source = parse_frontmatter(target)
        except Exception as exc:
            errors.append(f"{label} target invalid: {exc}")
            continue
        if not source or str(source.get("id", "")) != doc_id:
            errors.append(f"{label} id does not match source: {doc_path}")
    excluded = {"_templates", "tests", "workspace", "vendor"}
    canonical = {key: value for key, value in source_ids.items()
                 if not (excluded & set(value.parts))
                 and not any(part.startswith(".") for part in value.parts)}
    for doc_id in sorted(set(canonical) - set(indexed)):
        errors.append(f"_meta/manifest.yaml: missing canonical id: {doc_id}")
    for doc_id in sorted(set(indexed) - set(canonical)):
        errors.append(f"_meta/manifest.yaml: unknown id: {doc_id}")
    for source_path in canonical.values():
        try:
            source = parse_frontmatter(root / source_path)
        except Exception:
            continue
        related = source.get("related", []) if isinstance(source, dict) else []
        if isinstance(related, list):
            for related_id in related:
                if str(related_id) not in indexed:
                    errors.append(f"{source_path}: related id does not exist: {related_id}")
    return errors

def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    modules = [
        load_validator("abphi_frontmatter_validator", "validate-frontmatter.py"),
        load_validator("abphi_link_validator", "validate-links.py"),
        load_validator("abphi_taxonomy_validator", "validate-taxonomy.py"),
        load_validator("abphi_orchestration_validator", "validate-orchestration.py"),
    ]
    for module in modules:
        errors.extend(module.validate(root))
    source_ids: dict[str, Path] = {}
    for path in modules[0].markdown_files(root):
        try:
            data = modules[0].parse_frontmatter(path)
        except Exception:
            continue
        if data and isinstance(data.get("id"), str):
            source_ids[data["id"]] = path.relative_to(root)
    errors.extend(validate_manifest(root, source_ids))
    return errors

def main() -> int:
    errors = validate()
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        print(f"Repository validation failed with {len(errors)} issue(s).")
        return 1
    print("Repository validation passed: frontmatter, links, taxonomy, orchestration, and manifest.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
