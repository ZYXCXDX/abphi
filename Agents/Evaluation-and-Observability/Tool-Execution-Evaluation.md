---
id: abphi-agents-evaluation-and-observability-tool-execution-evaluation
title: "Tool Execution Evaluation"
type: workflow
domain: agents
layer: evaluation-and-observability
tags: [tool-execution-evaluation, evaluation-and-observability]
related: []
---

# Tool Execution Evaluation

## Purpose

Validasi pemanggilan tools dan ketepatan tindakan. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves tool execution evaluation or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. Identify the agent capability, trust boundary, execution topology, and permission scope required by the task.
2. Use explicit role responsibilities, task inputs, acceptance criteria, and bounded context; keep single-agent fallback available.
3. Prefer deterministic tools for repeatable work; use delegation only when the platform exposes real isolated workers and safe result collection.
4. Persist durable decisions and task state, verify artifacts rather than trusting completion claims, and apply human approval to consequential actions.
5. Record capability evidence and limitations; label integrations as specified, implemented, tested, or platform-verified accurately.

## Quality and safety gates

- Verify factual, technical, and version-sensitive claims against appropriate primary sources; record date and provenance for claims likely to change.
- Preserve privacy, security, copyright, accessibility, and user-specified constraints that apply to the task.
- Distinguish confirmed facts, assumptions, recommendations, and unresolved questions.
- Prefer deterministic checks and existing project tooling where they can establish correctness more reliably than model judgment.
- Do not claim success until the requested artifact exists and the relevant validation has passed.

Define signals around user-visible outcomes and service-level objectives. Avoid logging secrets or unnecessary personal data; use correlation identifiers, cardinality controls, retention limits, and alert thresholds tied to actionable incidents.

## Output contract

Return the requested artifact or a clear reference to its saved location. Include the approach taken, important decisions, validation evidence, assumptions, and remaining limitations. Keep the response proportional to the task; do not reproduce large artifacts when a stable file reference is sufficient.

## Maintenance

Recheck upstream documentation, licenses, supported versions, and platform behavior when they affect the task. Update this guide when its decision procedure changes, not merely because an external product publishes a new release.
