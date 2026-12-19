---
id: abphi-coding-planning-specs-prd-functional-requirements-payments-billing
title: "Payments Billing"
type: prd
domain: coding
layer: functional-requirements
tags: [payments-billing, prd, functional-requirements]
related: []
---

# Payments Billing

## Purpose

Checkout, pembayaran, subscription, invoice, refund, dan billing. This document is a reusable operating guide for ABPHI workflows. Apply it with the active project's constraints and treat version-sensitive details as items to verify against authoritative sources.

## When to use

Use this guide when the requested outcome directly involves payments billing or when a task's acceptance criteria depend on it. Do not load it for unrelated work; select the smallest sufficient set of canonical references.

## Required inputs

- The user's objective, intended audience or target environment, and explicit constraints.
- Relevant source material, existing project conventions, dependencies, and current state.
- Observable acceptance criteria, required artifact formats, and any approval or safety boundaries.

## Workflow

1. State the problem, users, business or technical outcome, scope boundaries, and explicit non-goals.
2. Separate confirmed facts, assumptions, dependencies, constraints, and open questions; assign an owner or validation method to material unknowns.
3. Express requirements as observable behavior with stable identifiers and acceptance criteria; cover relevant non-functional qualities.
4. Trace requirements to architecture, data, APIs, UX, risks, test strategy, and implementation tasks without duplicating canonical detail.
5. Review the artifact with stakeholders, baseline the accepted version, and update downstream documents when a decision changes.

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
