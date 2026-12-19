---
id: abphi-diagrams-architecture-diagrams
title: "Architecture Diagrams"
type: blueprint
domain: diagrams
layer: general
tags: [architecture-diagrams]
related: []
---

# Architecture Diagrams

## Purpose

System architecture, infrastructure, dan component diagrams. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves architecture diagrams or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. Identify the diagram's audience, scope, viewpoint, notation, and the decision or explanation it must support.
2. Extract entities, boundaries, relationships, direction, cardinality, lifecycle, and important exceptions from source evidence.
3. Choose the simplest notation that conveys the model; keep labels consistent with architecture and domain terminology.
4. Validate completeness, direction, naming, legibility, and consistency with the underlying source or implementation.
5. Deliver the editable diagram source where possible and state any simplifications or assumptions.

## Quality and safety gates

- Verify factual, technical, and version-sensitive claims against appropriate primary sources; record date and provenance for claims likely to change.
- Preserve privacy, security, copyright, accessibility, and user-specified constraints that apply to the task.
- Distinguish confirmed facts, assumptions, recommendations, and unresolved questions.
- Prefer deterministic checks and existing project tooling where they can establish correctness more reliably than model judgment.
- Do not claim success until the requested artifact exists and the relevant validation has passed.

## Output contract

Return the requested artifact or a clear reference to its saved location. Include the approach taken, important decisions, validation evidence, assumptions, and remaining limitations. Keep the response proportional to the task; do not reproduce large artifacts when a stable file reference is sufficient.

## Maintenance

Recheck upstream documentation, licenses, supported versions, and platform behavior when they affect the task. Update this guide when its decision procedure changes, not merely because an external product publishes a new release.
