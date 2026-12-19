---
id: abphi-coding-tech-stack-quality-engineering-test-strategy-options-catalog
title: "Test strategy methods"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Test strategy methods

Methods for deciding test scope, timing, and feedback boundaries.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **Test Pyramid** | More fast unit tests, fewer integration tests, small E2E layer. | A balance guideline, not a fixed ratio. |
| **Testing Trophy** | Emphasizes integration tests around user-visible behavior. | Useful for UI-heavy systems; adapt to risk. |
| **Test-Driven Development** | Red-green-refactor development loop. | Best with small increments and clear behavior. |
| **Risk-based testing** | Prioritizes tests by impact and likelihood. | Document the risk model and critical low-frequency scenarios. |
| **Contract testing** | Verifies assumptions between API consumers and providers. | Useful for distributed systems and versioned contracts. |
| **Property-based testing** | Generates input classes and checks invariants. | Useful for parsers, algorithms, and serialization. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
