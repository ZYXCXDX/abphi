---
id: abphi-coding-tech-stack-quality-engineering-package-and-monorepo-management-options-catalog
title: "Options Catalog"
type: catalog
domain: coding
layer: package-and-monorepo-management
tags: [options-catalog, quality-engineering, package-and-monorepo-management]
related: []
---

# Options Catalog

## Purpose

npm, pnpm, Yarn, Bun, Turborepo, dan Nx. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves options catalog or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. Translate the requirement into selection criteria: must-haves, constraints, operating model, team capability, and lifecycle risks.
2. Shortlist options that meet the hard constraints; exclude incompatible or unmaintained choices before scoring preferences.
3. Compare candidates on capability fit, maturity, security, interoperability, deployment, portability, ecosystem, and total operating burden.
4. Verify current features, license, pricing or quota, service region, support policy, and integration details from authoritative sources.
5. Record the decision, rejected alternatives, assumptions, migration path, and conditions that would trigger reevaluation.

## Quality and safety gates

- Verify factual, technical, and version-sensitive claims against appropriate primary sources; record date and provenance for claims likely to change.
- Preserve privacy, security, copyright, accessibility, and user-specified constraints that apply to the task.
- Distinguish confirmed facts, assumptions, recommendations, and unresolved questions.
- Prefer deterministic checks and existing project tooling where they can establish correctness more reliably than model judgment.
- Do not claim success until the requested artifact exists and the relevant validation has passed.

Choose test levels based on failure risk. Keep tests deterministic, isolated, repeatable, and fast enough to run at the intended development boundary. State what is not covered rather than treating a passing subset as complete proof.

## Output contract

Return the requested artifact or a clear reference to its saved location. Include the approach taken, important decisions, validation evidence, assumptions, and remaining limitations. Keep the response proportional to the task; do not reproduce large artifacts when a stable file reference is sufficient.

## Maintenance

Recheck upstream documentation, licenses, supported versions, and platform behavior when they affect the task. Update this guide when its decision procedure changes, not merely because an external product publishes a new release.
