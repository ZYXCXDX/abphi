---
id: abphi-coding-tech-stack-backend-selection-rules
title: "Selection rules: Backend technology selection"
type: workflow
domain: coding
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Backend technology selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Runtime or execution environment | [`options-catalog.md`](Runtimes/options-catalog.md) | Check supported runtime and version. |
| HTTP, RPC, or backend framework | [`options-catalog.md`](Server-Frameworks/options-catalog.md) | Cross-check Coding/Frameworks/Backend-API. |
| Managed backend or auth platform | [`options-catalog.md`](BaaS-Platforms/options-catalog.md) | Account for data export and portability. |
| Queues, workflow, or realtime messaging | [`options-catalog.md`](Queues-and-Workflows/options-catalog.md) | Define ordering, retry, idempotency, and delivery. |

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
