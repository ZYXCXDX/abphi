---
id: agents-recovery-resume
title: Recovery and Resume
type: workflow
domain: agents
layer: state
tags: [recovery, resume, rate-limit, crash]
related: [agents-checkpoint-protocol, agents-handoff-protocol]
---

# Recovery and resume

## Resume sequence
1. Read project instructions and durable MEMORY.
2. Read HANDOFF, then reconcile it with ledger events and the current filesystem.
3. Validate ledger integrity and reconstruct task state.
4. Recompute task fingerprints and verify completed artifact checksums.
5. Identify active, expired, and conflicted leases; acquire ownership safely.
6. Re-run only invalid, missing, or incomplete tasks.
7. Continue from the first ready task and checkpoint each transition.

## Failure classification
Separate provider throttling, hard quota or spend limits, context overflow, authentication, invalid request, tool failure, process crash, user cancellation, and verification failure. Apply only the recovery action appropriate to the class.

## Cross-agent handoff
A different provider or platform may continue only if it can access the required state and artifacts and has the required permissions. Preserve provider-specific assumptions as metadata, not as hidden conversation context.

## No automatic wake-up promise
A chat session cannot wake itself after a rate-limit reset. Automatic resume requires an external runner, scheduler, or watcher that remains active and has authorized access. Otherwise resume is manual after the user starts a new session.
