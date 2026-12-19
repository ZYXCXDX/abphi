#!/usr/bin/env python3
"""Validate required ABPHI domains, modular categories, and architectural hubs."""
from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md", "START-HERE.md", "AGENTS.md", "docs/RepoMap.html",
    "_meta/manifest.yaml", "_meta/manifest.schema.json", "_meta/agent-role-mapping.md",
    "Shared/README.md", "Text/README.md", "Coding/README.md", "Data/README.md",
    "Reasoning/README.md", "Agents/README.md", "Documents/README.md",
    "Diagrams/README.md", "Image/README.md", "Audio/README.md", "Video/README.md",
    "Alt-Refs/README.md", "Agents/Orchestration/UNIVERSAL-WORKFLOW.md",
    "Agents/State-and-Memory/CHECKPOINT-PROTOCOL.md",
    "Agents/Telemetry-and-Governance/USAGE-TELEMETRY.md",
    "Agents/Integrations/MCP-SERVER.md",
    "Coding/Planning-Specs/PRD/Functional-Requirements/README.md",
    "Coding/Planning-Specs/PRD/NFR/README.md",
    "Coding/Tech-Stack/Observability/SELECTION-RULES.md",
    "Coding/Tech-Stack/Security/SELECTION-RULES.md",
    "Coding/Tech-Stack/Quality-Engineering/SELECTION-RULES.md",
    "Coding/Tech-Stack/Infrastructure/Networking/options-catalog.md",
]
REQUIRED_DIRS = [
    "Coding/Languages/Web-Core", "Coding/Languages/General-Purpose",
    "Coding/Frameworks/Frontend-Web", "Coding/Frameworks/Backend-API",
    "Coding/Planning-Specs/PRD/Functional-Requirements", "Coding/Planning-Specs/PRD/NFR",
    "Coding/Tech-Stack/Observability/Logging", "Coding/Tech-Stack/Observability/Metrics",
    "Coding/Tech-Stack/Observability/Tracing", "Coding/Tech-Stack/Observability/Incident-Tooling",
    "Coding/Tech-Stack/Security/Application-Security", "Coding/Tech-Stack/Security/Secrets-Management",
    "Coding/Tech-Stack/Security/Dependency-Audit", "Coding/Tech-Stack/Security/Threat-Modeling",
    "Coding/Tech-Stack/Security/Compliance", "Coding/Tech-Stack/Quality-Engineering/Test-Strategy",
    "Coding/Tech-Stack/Quality-Engineering/Test-Data-Management",
    "Coding/Tech-Stack/Quality-Engineering/CI-Test-Orchestration",
    "Coding/Tech-Stack/Infrastructure/Networking", "Coding/Applications/Web-Apps",
    "Agents/Agent-Architecture", "Agents/Knowledge-and-Retrieval",
    "Agents/Orchestration-and-Workflows", "Agents/Protocols-and-Integrations/MCP",
    "Agents/Evaluation-and-Observability", "Agents/Safety-and-Guardrails",
]

def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for item in REQUIRED_FILES:
        if not (root / item).is_file():
            errors.append(f"required canonical file missing: {item}")
    for item in REQUIRED_DIRS:
        if not (root / item).is_dir():
            errors.append(f"required modular directory missing: {item}")
    for path in sorted(root.glob("*/README.md")):
        if path.stat().st_size < 100:
            errors.append(f"top-level domain index is too short: {path.relative_to(root)}")
    return errors

def main() -> int:
    errors = validate()
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print("Taxonomy and modular structure validation passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
