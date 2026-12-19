#!/usr/bin/env python3
"""Validate orchestration YAML, workflow DAGs, role references, and JSON schemas."""
from __future__ import annotations
import json
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "_meta" / "orchestration"

def has_cycle(graph: dict[str, list[str]]) -> bool:
    state: dict[str, int] = {}
    def visit(node: str) -> bool:
        if state.get(node) == 1:
            return True
        if state.get(node) == 2:
            return False
        state[node] = 1
        for dependency in graph.get(node, []):
            if dependency in graph and visit(dependency):
                return True
        state[node] = 2
        return False
    return any(visit(node) for node in graph if state.get(node, 0) == 0)

def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    meta = root / "_meta" / "orchestration"
    try:
        roles_doc = yaml.safe_load((root / "Agents/Orchestration/roles.yaml").read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"Agents/Orchestration/roles.yaml: {exc}"]
    roles = roles_doc.get("roles", []) if isinstance(roles_doc, dict) else []
    role_ids = {str(item.get("id")) for item in roles if isinstance(item, dict) and item.get("id")}
    if not isinstance(roles, list) or not role_ids:
        errors.append("Agents/Orchestration/roles.yaml: expected a non-empty roles list")
    policy = roles_doc.get("policy", {}) if isinstance(roles_doc, dict) else {}
    if not policy.get("single_agent_baseline", False):
        errors.append("Agents/Orchestration/roles.yaml: single_agent_baseline must be true")
    if policy.get("distinct_worker_required", True):
        errors.append("Agents/Orchestration/roles.yaml: distinct_worker_required must be false")

    config_path = meta / "config.yaml"
    try:
        config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
        if not isinstance(config, dict) or config.get("version") != 1:
            errors.append("_meta/orchestration/config.yaml: expected version: 1 mapping")
        phases = config.get("workflow", {}).get("phases", []) if isinstance(config, dict) else []
        expected = ["sense", "plan", "route", "schedule", "execute", "verify", "checkpoint"]
        if phases != expected:
            errors.append("_meta/orchestration/config.yaml: workflow phases do not match the canonical seven-phase cycle")
    except Exception as exc:
        errors.append(f"_meta/orchestration/config.yaml: {exc}")

    for filename in ("routing.yaml", "models.yaml"):
        try:
            data = yaml.safe_load((meta / filename).read_text(encoding="utf-8"))
            if not isinstance(data, dict) or data.get("version") != 1:
                errors.append(f"_meta/orchestration/{filename}: expected version: 1 mapping")
        except Exception as exc:
            errors.append(f"_meta/orchestration/{filename}: {exc}")

    workflow_dir = meta / "workflows"
    for path in sorted(workflow_dir.glob("*.stages.yaml")):
        rel = path.relative_to(root).as_posix()
        try:
            doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{rel}: invalid YAML: {exc}")
            continue
        if not isinstance(doc, dict) or doc.get("version") != 1 or not isinstance(doc.get("stages"), list):
            errors.append(f"{rel}: expected version: 1 and a stages list")
            continue
        graph: dict[str, list[str]] = {}
        for index, stage in enumerate(doc["stages"]):
            label = f"{rel}: stages[{index}]"
            if not isinstance(stage, dict):
                errors.append(f"{label} must be a mapping")
                continue
            required = {"id", "role", "depends_on", "objective", "acceptance"}
            missing = required - stage.keys()
            if missing:
                errors.append(f"{label} missing: {', '.join(sorted(missing))}")
                continue
            stage_id = str(stage["id"])
            if stage_id in graph:
                errors.append(f"{label} duplicate stage id: {stage_id}")
            graph[stage_id] = stage["depends_on"] if isinstance(stage["depends_on"], list) else []
            if stage["role"] not in role_ids:
                errors.append(f"{label} uses unknown role: {stage['role']}")
            if not isinstance(stage["acceptance"], list) or not stage["acceptance"]:
                errors.append(f"{label} must define non-empty acceptance criteria")
        for stage_id, dependencies in graph.items():
            for dependency in dependencies:
                if dependency not in graph:
                    errors.append(f"{rel}: stage {stage_id} depends on unknown stage {dependency}")
        if has_cycle(graph):
            errors.append(f"{rel}: dependency graph contains a cycle")

    schema_dir = meta / "schemas"
    for path in sorted(schema_dir.glob("*.schema.json")):
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(schema, dict) or schema.get("type") != "object" or "$schema" not in schema:
                errors.append(f"{path.relative_to(root)}: schema must be a JSON Schema object")
        except Exception as exc:
            errors.append(f"{path.relative_to(root)}: invalid JSON: {exc}")

    eval_dir = meta / "evals"
    for path in sorted(eval_dir.glob("*.yml")):
        if path.name == "manifest.yml":
            continue
        try:
            case = yaml.safe_load(path.read_text(encoding="utf-8"))
            if not isinstance(case, dict) or not case.get("id") or not isinstance(case.get("acceptance"), list) or not case["acceptance"]:
                errors.append(f"{path.relative_to(root)}: evaluation case needs id and acceptance list")
        except Exception as exc:
            errors.append(f"{path.relative_to(root)}: invalid YAML: {exc}")
    return errors

def main() -> int:
    errors = validate()
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        print(f"Orchestration validation failed with {len(errors)} issue(s).")
        return 1
    print("Orchestration metadata validated: roles, stage DAGs, schemas, and evaluation fixtures.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
