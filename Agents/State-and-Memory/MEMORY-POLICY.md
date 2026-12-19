---
id: agents-memory-policy
title: Adaptive Memory Policy
type: policy
domain: agents
layer: memory
tags: [memory, promotion, continuity]
related: [agents-checkpoint-protocol, agents-handoff-protocol]
---

# Adaptive memory policy

## Purpose
MEMORY stores durable knowledge likely to improve future work. It is not a chronological transcript, a task ledger, or a copy of HANDOFF.

## Promotion decision
After meaningful changes, decisions, discoveries, failures, and task boundaries, evaluate whether information deserves long-term memory. A minor update may be valuable; a major update may be temporary.

Promote information when it:
- changes a durable project constraint, interface, or architectural decision;
- captures a verified preference or convention likely to recur;
- records a non-obvious pitfall or recovery method that would be costly to rediscover;
- resolves an ambiguity that future tasks would otherwise repeat;
- records a stable operational fact with source and verification context.

Do not promote information that:
- is already accurately represented in a more appropriate canonical file;
- is merely transient task progress already captured in the ledger or HANDOFF;
- is speculative, unverified, redundant, or likely to become stale quickly;
- contains secrets, credentials, sensitive personal data, or unnecessary private information.

## Update behavior
Use add, revise, consolidate, or remove operations rather than blindly appending. Preserve provenance and dates when time-sensitive. Reassess old memory when contradicted by newer evidence. Keep entries concise and actionable.

## Near-interruption safeguard
When context exhaustion, rate limiting, cancellation, or session termination appears imminent, make a best-effort attempt to persist the most important checkpoint and update durable memory where warranted before the final response. Prioritize verified operational state and the next safe action. This instruction is a safeguard, not a guarantee: a chat agent may not receive an advance signal that its limit is near.

## Separation
The ledger records events; HANDOFF describes how to continue; MEMORY preserves durable project knowledge. Do not duplicate all three.
