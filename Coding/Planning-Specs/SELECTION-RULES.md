---
id: abphi-coding-planning-specs-selection-rules
title: "Selection rules: Planning artifact selection"
type: workflow
domain: coding
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Planning artifact selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Explore an early idea or feasibility | [`PLAN.md`](PLAN.md) | Use a compact plan before producing a full PRD. |
| Define product scope, users, and requirements | [`README.md`](PRD/README.md) | Select relevant functional and non-functional requirements. |
| Describe architecture and interface decisions | [`DESIGN.md`](DESIGN.md) | Cover architecture, data, APIs, UX, deployment, and ADRs. |
| Break work into implementable packages | [`TASKS.md`](TASKS.md) | Define dependencies, acceptance criteria, and verification. |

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
