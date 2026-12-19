# Security policy

ABPHI contains agent instructions, workflow designs, integration metadata, and may eventually contain executable tooling. Treat every executable integration as a security boundary.

## Reporting

Do not publish exploitable vulnerabilities, credentials, private data, or attack details in public issues. Contact the repository owner through GitHub's private vulnerability reporting mechanism when available. Include affected paths, impact, reproduction conditions, and a safe mitigation.

## Security principles

- Default to least privilege and project-scoped access.
- Keep hooks disabled until explicitly enabled by the user.
- Installer operations must support dry-run, preserve unrelated configuration, make backups before edits, and use atomic writes.
- Validate paths after canonicalization; defend against traversal, symlinks, race conditions, and stale worker ownership.
- Do not place API keys or secrets in source, logs, memory, handoffs, manifests, test fixtures, or generated reports.
- Redact credential values; record environment variable names only when mapping configuration dependencies.
- Treat MCP servers and CLI tools as executable code with their own trust, dependency, and permission boundaries.
- Bind local MCP HTTP services to loopback by default; validate Origin, authenticate remote clients, and protect session state.
- Make network, filesystem, process execution, and external side effects explicit in tool permissions.
- Do not silently bypass provider rate limits, spend limits, usage policy, or access restrictions.

## Dependency and integration review

Before adopting an external dependency, review its source, license, maintenance status, install scripts, hooks, permissions, network behavior, and transitive dependencies. Pin versions or commits for reproducible builds and define an update procedure.

A link in `Alt-Refs` is not an endorsement, a security audit, or permission to redistribute upstream material.
