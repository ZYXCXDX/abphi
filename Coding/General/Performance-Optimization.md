---
id: abphi-coding-general-performance-optimization
title: "Performance Optimization"
type: skill
domain: coding
layer: general
tags: [performance-optimization, general]
related: []
---

# Performance Optimization

## Purpose

Profiling, Big-O, penggunaan memori, dan optimasi performa. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves performance optimization or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. Clarify the required outcome, constraints, source materials, and acceptance criteria before acting.
2. Inspect the existing project or source context and reuse established conventions rather than introducing unnecessary alternatives.
3. Perform the smallest complete sequence of actions that satisfies the task while preserving reversibility and traceability.
4. Validate the result with appropriate deterministic checks and a focused quality review.
5. Report the output, evidence, assumptions, limitations, and next action.

## Quality and safety gates

- Verify factual, technical, and version-sensitive claims against appropriate primary sources; record date and provenance for claims likely to change.
- Preserve privacy, security, copyright, accessibility, and user-specified constraints that apply to the task.
- Distinguish confirmed facts, assumptions, recommendations, and unresolved questions.
- Prefer deterministic checks and existing project tooling where they can establish correctness more reliably than model judgment.
- Do not claim success until the requested artifact exists and the relevant validation has passed.

Inspect callers, tests, fixtures, exports, configuration, and dependency boundaries before editing. Prefer a minimal complete diff, but never shorten code by removing validation, error handling, accessibility, security, or tests.

## Output contract

Return the requested artifact or a clear reference to its saved location. Include the approach taken, important decisions, validation evidence, assumptions, and remaining limitations. Keep the response proportional to the task; do not reproduce large artifacts when a stable file reference is sufficient.

## Maintenance

Recheck upstream documentation, licenses, supported versions, and platform behavior when they affect the task. Update this guide when its decision procedure changes, not merely because an external product publishes a new release.
