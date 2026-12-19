---
id: abphi-coding-tech-stack-selection-rules
title: "Selection rules: Technology stack selection"
type: workflow
domain: coding
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Technology stack selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Browser UI, styling, forms, or frontend state | [`README.md`](Frontend/README.md) | Cross-link the implementation reference under Coding/Frameworks. |
| Server, API, runtime, identity, or queue | [`README.md`](Backend/README.md) | Check architecture and operational capability. |
| Persistence, search, cache, or graph | [`README.md`](Database/README.md) | Check consistency, migration, backup, and lifecycle. |
| Payments, communications, maps, CMS, or model provider | [`README.md`](Services/README.md) | Check region, compliance, pricing, quota, and fallback. |
| Hosting, networking, deployment, or infrastructure | [`README.md`](Infrastructure/README.md) | Check reliability, security, portability, and operations. |
| Testing, code quality, security, or observability | [`README.md`](Quality-Engineering/README.md) | Use Security and Observability as cross-cutting concerns. |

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
