# Execution plan

A useful plan contains outcome, scope, tasks, dependencies, ownership, risks, gates, and recovery.

## Decomposition rules

- Create tasks around independently verifiable outputs.
- Use a DAG when tasks have real dependencies; do not invent parallelism.
- Specify read and write sets to detect conflicts.
- Keep task size small enough for a checkpoint and handoff.
- Separate analysis and implementation when they require different permissions or outputs.
- Mark external side effects and approval points.

## Plan review

Check coverage, dependency cycles, ambiguous deliverables, shared write targets, test ownership, and the path to completion. A workload preview is a relative planning aid, not a guaranteed token, money, or time estimate.
