---
id: abphi-coding-languages-formats-and-patterns-config-formats
title: "Config Formats"
type: reference
domain: coding
layer: formats-and-patterns
tags: [config-formats, languages, formats-and-patterns]
related: []
---

# Config Formats

## Purpose

JSON, YAML, TOML, INI, dan environment configuration. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves config formats or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. Confirm the language version, compiler or runtime, target platform, and project conventions before choosing syntax or APIs.
2. Model the data and control flow explicitly; use the language's established type, error, resource, and concurrency mechanisms.
3. Prefer standard-library and project-native solutions before adding dependencies or introducing abstractions.
4. Add focused examples or tests for boundary cases, malformed input, resource cleanup, and platform-specific behavior.
5. Run the project's formatter, static checks, compiler, and tests; verify compatibility against the official documentation for the selected version.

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
