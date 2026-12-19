# Agents

This domain contains ABPHI's agent operating model. It supports one agent performing multiple roles, native sub-agents, hybrid execution, and headless runners.

- [Orchestration](Orchestration/README.md): universal workflow, roles, DAG, routing, context, scheduling, verification.
- [State and memory](State-and-Memory/README.md): ledger, checkpoints, HANDOFF, adaptive memory, leases, cache, recovery.
- [Telemetry and governance](Telemetry-and-Governance/README.md): provider usage, limits, budgets, retries, model capabilities.
- [Integrations](Integrations/README.md): skills, plugins, hooks, MCP, CLI, installer contracts.

Read [SELECTION-RULES.md](SELECTION-RULES.md) to route a task. Runtime implementations are separate from these specifications.
