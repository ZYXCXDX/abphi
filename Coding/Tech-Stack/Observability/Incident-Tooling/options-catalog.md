---
id: abphi-coding-tech-stack-observability-incident-tooling-options-catalog
title: "Incident response tooling options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Incident response tooling options

Incident alerting, escalation, coordination, status communication, and post-incident learning.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **PagerDuty** | On-call scheduling, escalation, and incident response. | Map service ownership and alert priorities. |
| **Rootly** | Incident management and response automation. | Review integration permissions and auditability. |
| **incident.io** | Incident coordination, on-call, and post-incident workflow. | Check team collaboration and integrations. |
| **Statuspage** | Public or private service status communication. | Define update ownership and disclosure policy. |
| **Grafana OnCall** | On-call alert routing in Grafana-oriented environments. | Verify current support status and migration options. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
