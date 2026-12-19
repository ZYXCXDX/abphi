---
id: abphi-data-selection-rules
title: "Selection rules: Data workflow selection"
type: workflow
domain: data
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Data workflow selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Inspect, clean, reshape, or profile datasets | [`README.md`](README.md) | Preserve raw inputs and record lineage. |
| Design data model or database schema | [`Data-Modeling.md`](../Coding/General/Data-Modeling.md) | Add database catalog and migration strategy. |
| Build ETL/ELT or streaming pipeline | [`README.md`](README.md) | Add orchestration, observability, privacy, and recovery. |
| Train or evaluate a predictive model | [`Data-and-AI.md`](../Coding/Frameworks/Data-and-AI.md) | Add leakage, reproducibility, and dataset governance checks. |
| Handle sensitive or personal data | [`Privacy-Protection.md`](../Shared/Safety-and-Compliance/Privacy-Protection.md) | Define purpose, access, retention, and deletion. |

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
