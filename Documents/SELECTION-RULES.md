---
id: abphi-documents-selection-rules
title: "Selection rules: Document workflow selection"
type: workflow
domain: documents
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Document workflow selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Create or edit Word documents | [`README.md`](README.md) | Use semantic styles, fields, and render validation. |
| Create or analyze spreadsheets | [`README.md`](README.md) | Use formula-safe workflows and inspect calculated values. |
| Create or revise PDF deliverables | [`README.md`](README.md) | Check pagination, embedded media, and accessibility. |
| Create presentations | [`README.md`](README.md) | Align narrative with slide purpose and verify rendered layout. |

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
