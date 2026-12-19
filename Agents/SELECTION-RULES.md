# Agent selection rules

| Trigger | Target | Additional material |
|---|---|---|
| Multi-step task or agent workflow | `Orchestration` | role catalog, task DAG |
| Work spans sessions or agents | `State-and-Memory` | checkpoint, handoff |
| Provider limit or usage concern | `Telemetry-and-Governance` | provider adapter |
| Install or connect external tools | `Integrations` | security policy |
| Task can run as one model instance | `Orchestration/EXECUTION-TOPOLOGIES.md` | single-agent baseline |
| Independent work can run concurrently | `Orchestration/ROUTING-AND-SCHEDULING.md` | lease and conflict policy |

Do not assume native sub-agent, background execution, provider switching, or persistent hooks. Detect capabilities and fall back to sequential single-agent work.
