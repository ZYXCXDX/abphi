---
id: agents-task-dag
title: Task DAG
type: reference
domain: agents
layer: orchestration
tags: [task-planning, dependencies, concurrency]
related: [agents-universal-workflow, agents-routing-scheduling]
---

# Task DAG

Represent meaningful dependencies as a directed acyclic graph.

## Task node
Each node contains an ID, objective, role, inputs, read set, write set, dependencies, output contract, acceptance criteria, permissions, retry policy, idempotency classification, and checkpoint requirement.

## Dependency edges
An edge means the downstream task requires a verified upstream output or decision. Do not add an edge merely because tasks share a broad phase.

## Readiness
A task is ready when every required dependency is verified, required inputs are available, no conflicting lease exists, and policy permits execution.

## Conflict detection
Two tasks may run together only if their writes do not overlap and neither task can invalidate the other's inputs. Shared configuration, generated indexes, migrations, and common interfaces are common conflict sources.

## Cycle and scope checks
Reject dependency cycles. Split tasks with unrelated outputs. Merge tiny tasks when the overhead of separate context and verification would exceed the benefit.
