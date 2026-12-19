---
id: abphi-coding-tech-stack-security-dependency-audit-options-catalog
title: "Dependency and supply-chain audit options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Dependency and supply-chain audit options

Inventory, vulnerability, license, provenance, and SBOM analysis.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **Dependabot** | GitHub-native dependency alerts and update PRs. | Group updates and review breaking changes. |
| **Renovate** | Policy-driven dependency automation. | Useful for monorepos; tune grouping and automerge. |
| **OSV-Scanner** | Vulnerability scanning using OSV data. | Check ecosystem and lockfile coverage. |
| **Trivy** | Scanning for filesystems, images, repositories, and IaC. | Define thresholds and exception expiry. |
| **Syft and Grype** | SBOM generation and vulnerability matching. | Preserve artifact provenance. |
| **Snyk** | Commercial developer security platform. | Review licensing, data sharing, and triage workflow. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
