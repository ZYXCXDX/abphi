# Observability

Observability is a cross-cutting engineering capability, not a subfolder of infrastructure.

- Logging: structured events, redaction, retention, and correlation IDs.
- Metrics: service and business indicators with bounded cardinality.
- Tracing: distributed context propagation and sampling.
- Incident tooling: alert quality, runbooks, escalation, and post-incident learning.

Instrument user-visible behavior and system boundaries. Never log credential values or sensitive payloads by default.
