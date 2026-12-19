---
id: abphi-coding-tech-stack-observability-logging-options-catalog
title: "Logging tooling options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Logging tooling options

Centralized logs for diagnosis, audit, and operational search.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **Grafana Loki** | Label-oriented log aggregation that pairs naturally with Grafana. | Control label cardinality, retention, and tenant isolation. |
| **Elastic Stack** | Search and analytics for structured and unstructured logs. | Plan indexing, storage, security, and operating complexity. |
| **OpenSearch** | Open-source search and analytics for logs. | Check managed-service support and index lifecycle needs. |
| **Fluent Bit** | Lightweight log processor and forwarder. | Treat it as a pipeline component, not a complete analytics backend. |
| **Vector** | High-performance telemetry pipeline for logs and metrics. | Verify source/sink support, transformations, and operations. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
