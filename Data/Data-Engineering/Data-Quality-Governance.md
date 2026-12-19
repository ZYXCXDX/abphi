---
id: abphi-data-data-engineering-data-quality-governance
title: "Data Quality Governance"
type: skill
domain: data
layer: data-engineering
tags: [data-quality-governance, data-engineering]
related: []
---

# Data Quality Governance

## Purpose

Validitas, lineage, governance, dan kualitas data. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves data quality governance or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. Inspect the source, schema, grain, provenance, access permissions, sensitivity, and expected downstream use before processing.
2. Profile nulls, duplicates, outliers, types, units, time zones, keys, and referential integrity; preserve raw inputs where practical.
3. Apply documented, reproducible transformations with explicit assumptions and deterministic handling of edge cases.
4. Validate row counts, invariants, quality thresholds, leakage risks, and reproducibility; retain lineage for derived outputs.
5. Summarize the method, material assumptions, quality findings, limitations, and artifact locations.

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
