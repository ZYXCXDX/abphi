---
id: abphi-coding-tech-stack-security-application-security-options-catalog
title: "Application security tooling options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Application security tooling options

Static, dynamic, and runtime application security checks.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **Semgrep** | Rule-based static analysis and custom security rules. | Tune rules and validate reachability. |
| **CodeQL** | Semantic code analysis and query-based vulnerability detection. | Check supported languages and query coverage. |
| **OWASP ZAP** | Dynamic web and API security testing. | Use only in authorized test environments. |
| **Burp Suite** | Web application security testing and proxy inspection. | Choose edition and define authorized scope. |
| **DefectDojo** | Vulnerability finding aggregation and triage. | Govern deduplication, ownership, and exceptions. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
