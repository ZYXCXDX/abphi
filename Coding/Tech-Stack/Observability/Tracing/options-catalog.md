---
id: abphi-coding-tech-stack-observability-tracing-options-catalog
title: "Distributed tracing options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Distributed tracing options

Request-level traces reveal latency, causality, and dependency behavior across services.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **OpenTelemetry** | Vendor-neutral tracing APIs, SDKs, conventions, and collectors. | Instrumentation standard; backend remains a separate decision. |
| **Jaeger** | Distributed tracing backend and interface. | Check storage, deployment, and current maintenance. |
| **Grafana Tempo** | Trace backend designed for object-storage-oriented scale. | Fits teams already using Grafana. |
| **Zipkin** | Mature distributed tracing system. | Check ecosystem and instrumentation fit. |
| **Honeycomb** | Managed high-cardinality event exploration. | Evaluate volume, retention, and query model. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
