---
id: abphi-coding-tech-stack-security-threat-modeling-options-catalog
title: "Threat modeling methods and tools"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Threat modeling methods and tools

Structured identification of assets, trust boundaries, threats, mitigations, and residual risk.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **STRIDE** | Spoofing, tampering, repudiation, disclosure, denial of service, elevation. | Useful for system and data-flow reviews. |
| **LINDDUN** | Privacy threat categories. | Use for personal-data processing and privacy architecture. |
| **OWASP Threat Dragon** | Diagram-oriented threat modeling tool. | Check workflow and export needs. |
| **pytm** | Code-based threat modeling with repeatable models. | Version control the model; security judgment remains necessary. |
| **Attack trees** | Goal-oriented decomposition of attacker paths. | Use to explore high-impact scenarios. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
