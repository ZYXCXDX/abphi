---
id: agents-universal-workflow
title: Universal Workflow
type: blueprint
domain: agents
layer: orchestration
tags: [workflow, single-agent, multi-agent, execution]
related: [agents-execution-topologies, agents-task-dag, agents-checkpoint-protocol]
---

# Universal workflow

ABPHI uses one execution cycle for simple and complex work. The cycle may be compressed for a small request, but its invariants remain.

## 1. SENSE
Understand the request, detect available capabilities, read project instructions, inspect current state, and reconcile prior ledger and handoff data. Verify previously completed artifacts before trusting them.

## 2. PLAN
Define the outcome, non-goals, constraints, acceptance criteria, tasks, dependencies, risk, and required outputs. Build a DAG only when the work has meaningful dependencies. Provide a relative workload preview, not a fabricated token or cost estimate.

## 3. ROUTE
Assign each task a logical role, context pack, required tools, permissions, and execution policy. Select a topology based on detected platform capability and user constraints. Model switching is optional and never assumed.

## 4. SCHEDULE
Select ready tasks, group independent work into waves, serialize conflicting writes, enforce concurrency and resource limits, and honor leases. Pipeline a downstream task as soon as its own dependencies are complete when safe.

## 5. EXECUTE
Prefer deterministic execution for formatting, searching, parsing, tests, and repeatable transforms. Then use a single agent, native sub-agents, CLI tools, or MCP tools as supported. Write to staging where partial output could be mistaken for a completed artifact.

## 6. VERIFY
Validate the output contract, acceptance criteria, file integrity, tests, security, and relevant quality gates. Use a fresh context or independent worker for high-impact review when available. A single agent should perform a deliberate context reset or evidence-only review when no independent worker exists.

## 7. CHECKPOINT
Persist task state, artifact checksums, decisions, usage evidence, and next action. Update HANDOFF from durable state where possible. Promote only durable knowledge into MEMORY. Commit or export state according to the project policy.

## Cross-cutting services
Policy, context management, state store, cache, telemetry, capability registry, and governor participate across all phases.

## Stop conditions
Stop safely when required permissions are missing, critical inputs are ambiguous, a hard limit is reached, a safety gate fails, or the system cannot guarantee artifact integrity. Persist the reason and the next safe action.
