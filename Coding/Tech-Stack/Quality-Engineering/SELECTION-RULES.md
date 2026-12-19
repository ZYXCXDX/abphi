---
id: abphi-coding-tech-stack-quality-engineering-selection-rules
title: "Selection rules: Quality engineering selection"
type: workflow
domain: coding
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Quality engineering selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Decide what and when to test | [`options-catalog.md`](Test-Strategy/options-catalog.md) | Use risk-based strategy and meaningful test levels. |
| Choose unit, integration, E2E, API, or load tooling | [`README.md`](Testing/README.md) | Prefer a small compatible set of tools. |
| Build fixtures, factories, seed, or masked data | [`options-catalog.md`](Test-Data-Management/options-catalog.md) | Do not casually reuse production personal data. |
| Parallelize CI or manage flaky tests | [`options-catalog.md`](CI-Test-Orchestration/options-catalog.md) | Keep retries observable and bounded. |
| Formatting, linting, static analysis, monorepos | [`options-catalog.md`](Code-Quality/options-catalog.md) | Reuse existing project CI where practical. |

## Precedence

1. Explicit user requirements, constraints, and the existing project's established stack.
2. Safety, privacy, security, legal obligations, and required human approval.
3. Domain-specific selection rules and output contracts.
4. General defaults and ecosystem preferences.

## Procedure

1. Identify the outcome, target artifact, platform, and acceptance criteria.
2. Match all applicable triggers and retrieve the smallest sufficient set of canonical documents.
3. Preserve existing project choices unless the user authorizes a change or a hard requirement makes them unsuitable.
4. Record assumptions and cross-domain routes; never duplicate a canonical document for convenience.
5. Ask one focused question only when ambiguity materially changes architecture, safety, compatibility, data handling, or quality.

## Fallback

When no rule matches, start at the nearest parent README, inspect local conventions, and use a conservative default. Propose a new page only for a recurring knowledge gap that cannot be handled without duplication.
