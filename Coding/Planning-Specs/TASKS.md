# Task specification

Each task should be small, bounded, and verifiable.

## Required fields
- Stable task ID and clear objective.
- Role or responsible worker.
- Dependencies and readiness conditions.
- Read and write paths.
- Inputs and required context.
- Output artifacts and output contract.
- Acceptance criteria and required gates.
- Permission and side-effect declaration.
- Retry and idempotency policy.
- Checkpoint and handoff requirements.

A task is not ready when its goal, ownership, inputs, or done condition is ambiguous. Split it when it combines unrelated deliverables or cannot be verified independently.
