---
id: abphi-coding-tech-stack-observability-metrics-options-catalog
title: "Metrics tooling options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Metrics tooling options

Numeric measurements for service health, performance, capacity, and product outcomes.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **Prometheus** | Open-source time-series monitoring with pull-based collection. | Manage retention, cardinality, and federation. |
| **VictoriaMetrics** | Prometheus-compatible time-series backend. | Choose single-node or cluster mode based on scale. |
| **Grafana** | Visualization and alerting across telemetry sources. | Usually complements a metrics backend. |
| **Datadog** | Managed infrastructure and application observability. | Evaluate pricing by host, metric, retention, and volume. |
| **OpenTelemetry Collector** | Vendor-neutral telemetry collection and processing. | Use when a common collection/export layer is valuable. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
