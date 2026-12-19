---
id: abphi-coding-planning-specs-prd-selection-rules
title: "Selection rules: PRD component selection"
type: workflow
domain: coding
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: PRD component selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Problem, goals, audience, and scope | [`Overview.md`](Problem-Statement/Overview.md) | Include measurable outcomes and explicit non-goals. |
| Observable product or system behavior | [`README.md`](Functional-Requirements/README.md) | Select all applicable functional requirement pages. |
| Performance, security, reliability, or UX quality | [`README.md`](NFR/README.md) | Include every quality attribute material to the product. |
| Assumptions, risks, and release planning | [`Assumptions-Dependencies.md`](Assumptions-Dependencies/Assumptions-Dependencies.md) | Assign owners and validation methods to open assumptions. |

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
