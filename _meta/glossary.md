# Glossary

| Term | Meaning |
|---|---|
| Agent | An AI-driven execution instance with a specific context and tool surface |
| Role | A logical responsibility such as planner, researcher, implementer, or reviewer |
| Topology | How roles are assigned to one or more execution instances |
| Single-agent emulation | One agent performs multiple roles sequentially with explicit context boundaries |
| Sub-agent | A separate agent instance delegated a bounded task |
| Task DAG | Directed acyclic graph of tasks and dependency edges |
| Wave | A set of ready tasks eligible for the same scheduling interval |
| Context pack | Minimal, curated inputs delivered to an agent for one task |
| Output contract | Machine- or human-checkable requirements for a task result |
| Ledger | Durable sequence of execution events from which current state can be reconstructed |
| Checkpoint | Persisted state and artifact reference sufficient to recover progress |
| Handoff | Concise, actionable transfer of task state to another session or worker |
| Lease | Time-bounded ownership claim for a task or resource |
| Fencing token | Monotonically increasing generation that prevents a stale worker from publishing results |
| Provider-reported usage | Token or request usage returned by a provider response or usage endpoint |
| Rate-limit signal | Provider header or response describing capacity, remaining quota, or retry timing |
| Local estimate | Approximation computed by a local tokenizer, heuristic, or byte-size measure |
| Deterministic execution | Work performed by a tool or program whose output does not require generative reasoning |
| MCP | Model Context Protocol for connecting clients with tools and resources |
| Adapter | Platform-specific translation layer implementing a shared ABPHI contract |
| Gate | Verification rule with a defined severity and pass/fail behavior |
| Memory promotion | Decision to preserve information beyond the current task or session
