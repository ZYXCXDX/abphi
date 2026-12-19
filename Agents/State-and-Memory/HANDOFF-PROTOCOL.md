---
id: agents-handoff-protocol
title: Handoff Protocol
type: policy
domain: agents
layer: state
tags: [handoff, recovery, continuity]
related: [agents-checkpoint-protocol, agents-recovery-resume]
---

# Handoff protocol

HANDOFF is the concise operational guide for the next session or worker.

## Source of truth
When a runtime exists, generate HANDOFF from the ledger, verified artifacts, and current task graph. The language model may propose a human-readable summary, but deterministic state must determine completion and next-task status.

## Required sections
Objective; current verified state; completed tasks; pending and blocked tasks; verified artifacts with checksums or stable IDs; important decisions and constraints; known failures; next smallest action; required commands or tools; and resume warnings.

## Update triggers
Refresh after task completion, failure, interruption, provider limit, user cancellation, major decision, or material change to the next action.

## Cross-provider handoff
Do not depend on proprietary conversation history. Include exact paths, contracts, commands, and evidence needed by a different agent. Avoid copying entire artifacts; link to them.

## Integrity
Before using a handoff, compare it with ledger and current files. It may be stale or edited. The receiver must reconcile rather than trust it blindly.
