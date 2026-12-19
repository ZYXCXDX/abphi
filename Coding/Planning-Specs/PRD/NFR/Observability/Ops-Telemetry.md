---
id: abphi-coding-planning-specs-prd-nfr-observability-ops-telemetry
title: "Ops Telemetry"
type: prd
domain: coding
layer: observability
tags: [ops-telemetry, nfr, observability]
related: []
---

# Ops Telemetry

## Purpose

Logging, metrics, tracing, alerting, dan operational monitoring. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves ops telemetry or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. State the problem, users, business or technical outcome, scope boundaries, and explicit non-goals.
2. Separate confirmed facts, assumptions, dependencies, constraints, and open questions; assign an owner or validation method to material unknowns.
3. Express requirements as observable behavior with stable identifiers and acceptance criteria; cover relevant non-functional qualities.
4. Trace requirements to architecture, data, APIs, UX, risks, test strategy, and implementation tasks without duplicating canonical detail.
5. Review the artifact with stakeholders, baseline the accepted version, and update downstream documents when a decision changes.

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
