---
id: agents-execution-topologies
title: Execution Topologies
type: reference
domain: agents
layer: orchestration
tags: [single-agent, sub-agents, hybrid, headless]
related: [agents-universal-workflow, agents-role-capability-model]
---

# Execution topologies

Roles describe work. Topology describes how worker instances execute that work.

## Single-agent emulation
One agent performs multiple roles sequentially. It explicitly changes task mode, limits the context for each role, saves artifacts, and checks its own work against written criteria. This is the mandatory compatibility baseline. It is not true parallel execution and does not provide full independence between planner and reviewer.

## Native multi-agent
A coordinator delegates bounded tasks to actual sub-agent instances. Use only when the platform exposes reliable delegation, task isolation, permissions, and result collection. The coordinator retains ownership of the plan and merge decisions.

## Hybrid
Use sub-agents for genuinely independent analysis or implementation, while deterministic tools handle tests, formatting, builds, or data transforms. A primary agent coordinates shared interfaces and integration.

## Headless or CI
A runner drives the same task contracts outside an interactive chat. It needs durable state, explicit credentials, permission scopes, cancellation, logging, and recovery. It must not be described as background execution unless a persistent process or scheduler exists.

## Selection policy
Choose the simplest topology that satisfies task constraints. Parallelize only independent tasks whose expected coordination cost is justified. User requests, platform limitations, privacy, and tool permissions override performance preferences.
