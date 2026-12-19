# Architecture

ABPHI has three separable layers and one shared contract model.

## 1. Knowledge and instruction layer

Contains domain knowledge, reusable skills, selection rules, role definitions, prompts, output contracts, and quality gates. It must remain useful in a chat-only environment and must not assume a local runtime exists.

## 2. Runtime and state layer

Defines optional executable capabilities: task planning, queueing, scheduling, leases, cache, ledger, checkpointing, resumability, telemetry collection, and MCP services. The specification is independent of a particular implementation language or framework.

## 3. Platform and provider adapters

Translate the shared contracts into the conventions of a target coding agent, chat product, model API, CLI, plugin host, or MCP client. An adapter advertises only capabilities it can demonstrate.

## Shared execution cycle

`SENSE → PLAN → ROUTE → SCHEDULE → EXECUTE → VERIFY → CHECKPOINT`

The cycle repeats for each eligible task or wave. A cycle may be reduced for simple work, but its invariants remain: understand the task, honor constraints, choose an execution path, verify results, and preserve durable state.

## Cross-cutting services

- **Policy engine:** permissions, safety, privacy, user approvals, and quality requirements.
- **Context manager:** retrieval, context packing, source provenance, and budget-aware selection.
- **State store:** append-only events or transactional records, artifacts, leases, and recovery metadata.
- **Cache:** deterministic reuse with explicit invalidation.
- **Telemetry:** provider-reported usage, rate-limit signals, local estimates, and tool savings kept separate.
- **Capability registry:** detected platform, model, tool, transport, and integration support.
- **Governor:** concurrency, retries, circuit breakers, resource limits, and stop conditions.

## Design invariants

1. One agent must be able to perform every workflow that is marked single-agent compatible.
2. Roles are logical responsibilities; topology determines which worker instance performs them.
3. Platform features are never assumed. Detect capability and provide a fallback.
4. A task is not complete because a model says it is complete; its output contract and required gates must pass.
5. Persistent artifacts and state are the source of truth for resumption.
6. External integrations remain optional and replaceable.
7. User constraints override defaults.
8. Documentation status must distinguish proposed, implemented, tested, and platform-verified behavior.
