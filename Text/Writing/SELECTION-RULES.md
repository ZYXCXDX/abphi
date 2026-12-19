---
id: abphi-text-writing-selection-rules
title: "Selection rules: Writing workflow selection"
type: workflow
domain: text
layer: routing
tags: [selection, routing]
related: []
---

# Selection rules: Writing workflow selection

Match every relevant trigger; one task may route to several canonical documents. Do not stop at the first match when outputs cross domains.

## Trigger-to-target routing

| Trigger | Canonical target | Additional routing or decision |
|---|---|---|
| Fiction, poetry, screenplay, narrative | [`README.md`](Creative/README.md) | Follow genre and voice constraints. |
| Professional correspondence or formal document | [`README.md`](Formal/README.md) | Use audience, purpose, channel, and required sections. |
| Advertising, SEO, social, product messaging | [`README.md`](Marketing/README.md) | Substantiate claims and respect channel limits. |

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
