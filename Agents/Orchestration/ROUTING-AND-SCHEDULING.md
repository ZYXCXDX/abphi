---
id: agents-routing-scheduling
title: Routing and Scheduling
type: reference
domain: agents
layer: orchestration
tags: [routing, scheduling, concurrency, retry]
related: [agents-task-dag, agents-role-capability-model]
---

# Routing and scheduling

## Routing inputs
User constraints, task type, risk, required capabilities, available tools, role contracts, data sensitivity, project stack, and verified provider features.

## Routing sequence
1. Preserve existing project stack and explicit constraints.
2. Route deterministic subwork to scripts, CLI, or tests.
3. Select an execution topology compatible with the environment.
4. Select model/provider only when a real choice is available and authorized.
5. Build the smallest sufficient context pack.
6. Apply concurrency and permission policy.

## Scheduling
Schedule only ready tasks. Use wave execution for independent tasks, work stealing only when task leases and resource ownership are safe, and pipelining only after direct dependencies are complete.

## Adaptive concurrency
Start conservatively. Reduce concurrency after provider throttling, resource pressure, or increased failure rates. Increase gradually after stable success. Keep per-provider and per-tool limits distinct.

## Retry
Use bounded exponential backoff with jitter for retryable transient failures. Do not retry authentication errors, hard spend limits, invalid requests, unsafe side effects, or non-idempotent operations without a specific recovery policy.
