# CLI-Anything

- Upstream: https://github.com/HKUDS/CLI-Anything
- License: Apache-2.0 according to upstream README
- Review scope: README, CLI-Hub meta-skill, MCP backend guide
- Reviewed: 2026-12-20
- Status: source pinned as vendor submodule; ABPHI adapter not yet tested

## Useful patterns
CLI-Anything builds software-specific, agent-native CLIs with structured JSON output and a searchable CLI-Hub. Its preflight workflow checks capability gaps before installation and supports scoped installs, dry-run, partial result reporting, resume, and doctor checks.

## ABPHI adoption
Use as a candidate Deterministic Executor and capability source. Search and preflight for one required capability, install only that capability, then verify the tool. Do not bulk-install a matrix for a single task.

## MCP relationship
The upstream MCP backend guide is a pattern for wrapping a service that exposes MCP but lacks a native CLI. It does not make every CLI an MCP server.

## Risks
Generated CLI harnesses and their target software dependencies must be reviewed individually. The submodule is pinned for reproducibility; update intentionally after reviewing upstream changes.
