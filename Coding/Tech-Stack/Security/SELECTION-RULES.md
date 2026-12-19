---
id: abphi-coding-tech-stack-security-selection-rules
title: "Selection rules: Security tooling selection"
type: workflow
domain: coding
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Security tooling selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Secure application code and runtime | [`options-catalog.md`](Application-Security/options-catalog.md) | Cross-link Coding/General/Security-Audit.md. |
| Store, rotate, or inject credentials | [`options-catalog.md`](Secrets-Management/options-catalog.md) | Never store secrets in source, logs, memory, or manifests. |
| Audit packages, images, and supply chain | [`options-catalog.md`](Dependency-Audit/options-catalog.md) | Assess reachability and remediation, not only scanner counts. |
| Model threats and trust boundaries | [`options-catalog.md`](Threat-Modeling/options-catalog.md) | Include human, agent, tool, and automation identities. |
| Map compliance obligations | [`options-catalog.md`](Compliance/options-catalog.md) | Tool selection does not establish certification. |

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
