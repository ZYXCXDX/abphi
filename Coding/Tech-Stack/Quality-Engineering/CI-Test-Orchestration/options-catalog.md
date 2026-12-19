---
id: abphi-coding-tech-stack-quality-engineering-ci-test-orchestration-options-catalog
title: "CI test orchestration options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# CI test orchestration options

Efficient and observable test scheduling and failure triage in CI.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **GitHub Actions matrix** | Parallelize by runtime, platform, or test shard. | Control concurrency, cache keys, artifact size, and permissions. |
| **Buildkite** | Flexible pipeline orchestration with scalable agents. | Evaluate infrastructure and agent isolation. |
| **Nx affected** | Run tasks affected by a change in a monorepo graph. | Keep the project graph accurate. |
| **Turborepo** | Cache and orchestrate monorepo tasks. | Protect remote cache and use trustworthy keys. |
| **Test sharding** | Partition suites by stable IDs or timing. | Aggregate failures without hiding flaky tests. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
