# Workload preview

A plan preview exposes the shape and risk of a plan without pretending to know exact token or monetary cost.

## Preview fields
- Number of tasks and dependency depth.
- Task classes: deterministic, analytical, or generative.
- Number of waves and maximum proposed concurrency.
- Expected context size expressed as files, excerpts, or approximate lines.
- Required tools, capabilities, and external integrations.
- Risk level, shared write targets, and approval points.
- Which tasks require model reasoning versus deterministic execution.

## Limits
A preview is heuristic. Actual model calls depend on tool loops, failures, retries, context growth, provider behavior, and verification. Do not report a token or money estimate unless a trustworthy measurement model and its assumptions are explicitly available.
