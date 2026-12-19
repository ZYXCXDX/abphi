---
id: agents-checkpoint-protocol
title: Checkpoint Protocol
type: policy
domain: agents
layer: state
tags: [ledger, checkpoint, crash-recovery]
related: [agents-handoff-protocol, agents-recovery-resume]
---

# Checkpoint protocol

## Purpose
Preserve enough verified state to continue without regenerating valid work after interruption or worker replacement.

## Checkpoint boundaries
Persist after each task completion, failure, block, cancellation, gate decision, significant state transition, or rate-limit stop. For long-running tasks, checkpoint at safe internal milestones. Do not wait for an entire phase to finish.

## Required record
A checkpoint records run and task IDs, event sequence, status, task fingerprint, actor/role/topology, attempt, lease generation, input and dependency fingerprints, output paths and checksums, verification results, usage evidence if available, and a concise factual summary.

## Persistence order
1. Write outputs to a staging location.
2. Validate file completeness and output contract.
3. Compute checksums.
4. Run mandatory gates.
5. Publish completed outputs atomically.
6. Append the completion event and ensure durable persistence.
7. Refresh derived HANDOFF state.

For multi-file output, publish a directory or manifest as one logical unit. Never expose partial output as completed.

## Crash recovery
Ignore only a final incomplete JSONL record that can be proven to be a torn append. A malformed record in the middle of the ledger is corruption and must be surfaced. Reconstruct current state from events and reconcile with the filesystem.

## Chat-only fallback
When durable tools are unavailable, emit a compact state block after meaningful task boundaries. The user must save it externally if they need continuity across chats. Do not claim automatic persistence.
