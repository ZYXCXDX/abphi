# Context packing

Context should contain enough information to make the task correct and no more.

## Pack contents
- Task objective and non-goals.
- User and project constraints.
- Role and permissions.
- Relevant files or concise excerpts with paths.
- Interface and dependency contracts.
- Prior decisions that affect this task.
- Required output format and acceptance criteria.
- Known failures and verification commands.

## Retrieval policy
Use targeted search before reading whole directories. Prefer a graph only when the corpus is large, unfamiliar, repeatedly queried, or requires relationships that simple search cannot reveal. Reuse a valid existing graph and update it incrementally where supported.

## Compression
Summaries must preserve invariants, edge cases, decisions, exact identifiers, and source links. Never compress away warnings, security constraints, or uncertainty. Prefer artifact references over copying large artifacts into the prompt.

## Cache and prompt prefixes
Stable policy prefixes may benefit from provider prompt caching, but cache availability, pricing, retention, and hit rates vary. Treat caching as an optimization, not a correctness dependency.
