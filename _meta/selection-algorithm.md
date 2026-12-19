# Knowledge selection algorithm

Use this sequence to select the smallest sufficient set of knowledge.

1. Parse the user's intent, requested artifact, constraints, environment, and success criteria.
2. Identify every applicable domain using [docs/ROUTING.md](../docs/ROUTING.md).
3. Read the domain `README.md` and applicable `SELECTION-RULES.md`.
4. Match all relevant trigger rules; one task may need several domains.
5. Retrieve the canonical documents referenced by those rules.
6. Prefer the active project's own patterns and installed dependencies over generic substitutions.
7. Add external references only when they resolve a specific gap; verify their current source and license before adoption.
8. Build a context pack containing the objective, constraints, relevant excerpts or file paths, interface contracts, and expected output.
9. Exclude unrelated documents, duplicate context, stale information, and secrets.
10. Verify that the selected material is sufficient; ask one focused question only if a material ambiguity remains.

## Routing policy

- Explicit user constraints override default recommendations.
- A task may route to multiple destinations when its outputs cross domains.
- Never silently replace an existing project stack.
- Prefer deterministic search for narrow lookups; do not build a graph or run a large semantic extraction unless the workload benefits.
- Treat model/provider selection as capability-dependent, not a universal assumption.
- Record provenance for time-sensitive claims and external sources.
