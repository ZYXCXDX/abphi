# Graphify

- Upstream: https://github.com/Graphify-Labs/graphify
- License: Apache-2.0 LICENSE plus separate LICENSE-MIT; inspect exact file-level terms
- Review scope: README, skill, installer, MCP ingestion module, package metadata
- Reviewed: 2026-12-20
- Status: reference-only

## Useful patterns
Graphify turns code and document corpora into a queryable knowledge graph, supports incremental updates, and can expose graph operations through MCP. Its guidance explicitly recommends ordinary search for narrow questions and graph construction when repeated, large-scale, or relational queries justify it.

## ABPHI adoption
Use as an optional Context Intelligence provider. Query an existing graph before rebuilding. Build incrementally when possible. Do not run semantic extraction across all files by default; document and media extraction can consume substantial model usage.

## Risks
Graph freshness, inferred versus extracted relationships, parser compatibility, and plugin permissions need explicit verification. Never store environment-variable values from MCP configuration; index names only.
