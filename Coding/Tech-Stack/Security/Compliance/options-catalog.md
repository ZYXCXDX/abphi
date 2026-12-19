---
id: abphi-coding-tech-stack-security-compliance-options-catalog
title: "Security and privacy compliance references"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Security and privacy compliance references

Frameworks and practices for mapping obligations, evidence, controls, and audits.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **ISO/IEC 27001** | Information security management system requirements. | Certification requires an audited management system. |
| **SOC 2** | Assurance reporting against Trust Services Criteria. | Define scope, controls, evidence, and examination. |
| **GDPR** | EU personal data protection regulation. | Determine applicability, lawful basis, rights, processors, and transfers. |
| **PCI DSS** | Security standard for payment account data environments. | Scope payment flows; hosted/tokenized methods can reduce exposure. |
| **NIST Cybersecurity Framework** | Outcome-oriented cybersecurity risk management. | Useful for risk organization; not itself certification. |
| **CIS Controls** | Prioritized cybersecurity safeguards. | Map safeguards to assets, maturity, and evidence. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
