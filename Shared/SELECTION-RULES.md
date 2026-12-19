---
id: abphi-shared-selection-rules
title: "Selection rules: Shared policy and reusable contract selection"
type: workflow
domain: shared
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Shared policy and reusable contract selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Prompt or task instruction design | [`Prompt-Engineering.md`](Prompt-Patterns/Prompt-Engineering.md) | Add task decomposition and context management for multi-step work. |
| Strict output schema or format | [`Structured-Output.md`](Output-Contracts/Structured-Output.md) | Add schema validation and formatting rules. |
| Quality, factuality, or source confidence review | [`Source-Validation.md`](Quality-Assurance/Source-Validation.md) | Add evaluation rubrics and self-verification. |
| Privacy, safety, legal, or consequential actions | [`README.md`](Safety-and-Compliance/README.md) | Select the relevant privacy, copyright, and human-oversight policy. |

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
