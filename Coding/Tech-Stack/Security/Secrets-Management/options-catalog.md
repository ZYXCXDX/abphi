---
id: abphi-coding-tech-stack-security-secrets-management-options-catalog
title: "Secrets management options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Secrets management options

Secure creation, storage, delivery, rotation, and revocation of credentials.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **HashiCorp Vault** | Policy-controlled secret storage and dynamic credentials. | Powerful but operationally demanding; design recovery. |
| **Infisical** | Secrets and environment configuration for development/deployment. | Compare self-hosted and managed operation. |
| **Doppler** | Managed secrets and configuration distribution. | Check access policy, scope, and pricing. |
| **1Password Secrets Automation** | Secrets access through service accounts. | Define automation identity and vault scopes. |
| **Cloud provider secret managers** | Managed secrets integrated with cloud IAM. | Often simplest within an existing cloud; consider portability. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
