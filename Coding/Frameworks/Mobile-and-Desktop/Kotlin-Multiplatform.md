---
id: abphi-coding-frameworks-mobile-and-desktop-kotlin-multiplatform
title: "Kotlin Multiplatform"
type: reference
domain: coding
layer: mobile-and-desktop
tags: [kotlin-multiplatform, frameworks, mobile-and-desktop]
related: []
---

# Kotlin Multiplatform

## Purpose

Shared Kotlin business logic dan multiplatform architecture. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves kotlin multiplatform or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. Inspect the repository's installed framework version, application structure, build system, and existing conventions.
2. Identify the framework lifecycle, routing, state, dependency-injection, rendering, or data-flow features relevant to the task.
3. Implement using the framework's idiomatic primitives and keep framework-specific code behind clear interfaces where useful.
4. Verify behavior with focused component, integration, or request tests; include accessibility and security checks where the surface requires them.
5. Check migration notes and official documentation for version-sensitive APIs instead of assuming examples from another release.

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
