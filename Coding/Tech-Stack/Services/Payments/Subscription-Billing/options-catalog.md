---
id: abphi-coding-tech-stack-services-payments-subscription-billing-options-catalog
title: "Options Catalog"
type: catalog
domain: coding
layer: subscription-billing
tags: [options-catalog, payments, subscription-billing]
related: []
---

# Options Catalog

## Purpose

Stripe Billing, Chargebee, Recurly, dan subscription management. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves options catalog or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. Translate the requirement into selection criteria: must-haves, constraints, operating model, team capability, and lifecycle risks.
2. Shortlist options that meet the hard constraints; exclude incompatible or unmaintained choices before scoring preferences.
3. Compare candidates on capability fit, maturity, security, interoperability, deployment, portability, ecosystem, and total operating burden.
4. Verify current features, license, pricing or quota, service region, support policy, and integration details from authoritative sources.
5. Record the decision, rejected alternatives, assumptions, migration path, and conditions that would trigger reevaluation.

## Quality and safety gates

- Verify factual, technical, and version-sensitive claims against appropriate primary sources; record date and provenance for claims likely to change.
- Preserve privacy, security, copyright, accessibility, and user-specified constraints that apply to the task.
- Distinguish confirmed facts, assumptions, recommendations, and unresolved questions.
- Prefer deterministic checks and existing project tooling where they can establish correctness more reliably than model judgment.
- Do not claim success until the requested artifact exists and the relevant validation has passed.

For payment-related work, model authorization, capture, settlement, refund, dispute, and reconciliation as distinct states. Use idempotency keys, verified webhooks, immutable transaction references, currency-aware amounts, and auditable state transitions. Never treat a browser redirect as proof of payment.

## Output contract

Return the requested artifact or a clear reference to its saved location. Include the approach taken, important decisions, validation evidence, assumptions, and remaining limitations. Keep the response proportional to the task; do not reproduce large artifacts when a stable file reference is sufficient.

## Maintenance

Recheck upstream documentation, licenses, supported versions, and platform behavior when they affect the task. Update this guide when its decision procedure changes, not merely because an external product publishes a new release.
