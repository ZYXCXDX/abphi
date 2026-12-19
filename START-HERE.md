# Start here

ABPHI is both a human-readable knowledge base and an agent-usable operating framework. Read only the layers needed for the current task.

## Choose your entry path

### For an AI agent

1. Read [AGENTS.md](AGENTS.md) for repository-wide operating rules.
2. Read [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/TAXONOMY.md](docs/TAXONOMY.md) to understand boundaries.
3. Consult [_meta/manifest.yaml](_meta/manifest.yaml), [_meta/glossary.md](_meta/glossary.md), and [_meta/selection-algorithm.md](_meta/selection-algorithm.md) when routing knowledge.
4. Read the closest domain `README.md` and `SELECTION-RULES.md`.
5. Load only the referenced documents needed to answer or execute the task.

### For a human

1. Start with [README.md](README.md).
2. Browse [docs/RepoMap.html](docs/RepoMap.html).
3. Read [docs/CONVENTIONS.md](docs/CONVENTIONS.md) before adding files.
4. Check [docs/STATUS.md](docs/STATUS.md) to distinguish documented design from tested implementation.

### For contributors

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
2. Use the canonical templates in [_templates](_templates/README.md).
3. Follow [docs/ROUTING.md](docs/ROUTING.md) and the relationship rules in [docs/CONVENTIONS.md](docs/CONVENTIONS.md).
4. Run `python scripts/validate-repository.py` and `python -m unittest discover -s tests -v`.

## Reading hierarchy

Use the narrowest applicable source in this order:

1. Explicit user constraints and the active project's own instructions.
2. Safety, privacy, security, and legal requirements.
3. Canonical architecture and output contracts.
4. Domain selection rules and domain knowledge.
5. External references, only where needed and with provenance.
6. General model knowledge, clearly separated from verified facts.

A project-specific convention takes precedence over a generic recommendation unless it conflicts with safety, an explicit user constraint, or a hard technical requirement.

## Generated artifacts

Files marked as generated are outputs of scripts or workflows. Update their source inputs and run the generator; do not hand-edit generated output unless the generator is intentionally being replaced. Current generated outputs include `_meta/manifest.yaml` and `docs/RepoMap.html`.

## Operating boundary

ABPHI documentation can describe a runner, MCP server, scheduler, or telemetry adapter before one exists. Treat those as specifications until a tested implementation and its verification evidence are present. Never claim a connector is installed or active merely because its instructions exist.
