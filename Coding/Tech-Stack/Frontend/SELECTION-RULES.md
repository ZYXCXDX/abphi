---
id: abphi-coding-tech-stack-frontend-selection-rules
title: "Selection rules: Frontend technology selection"
type: workflow
domain: coding
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Frontend technology selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Choose UI framework | [`options-catalog.md`](UI-Frameworks/options-catalog.md) | Read framework reference for implementation. |
| Choose design tools, tokens, or prototyping | [`README.md`](UI-UX-Design/README.md) | Preserve design-system portability and accessibility. |
| Choose styling or component system | [`README.md`](Styling-and-Components/README.md) | Check customization, bundle impact, and license. |
| Choose client/server state or data fetching | [`README.md`](State-and-Fetching/README.md) | Avoid duplicating server state in client state. |
| Choose forms, schemas, or bundlers | [`options-catalog.md`](Forms-and-Validation/options-catalog.md) | Check type inference and build constraints. |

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
