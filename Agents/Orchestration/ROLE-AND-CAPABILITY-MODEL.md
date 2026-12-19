---
id: agents-role-capability-model
title: Role and Capability Model
type: reference
domain: agents
layer: orchestration
tags: [roles, capabilities, permissions]
related: [agents-execution-topologies, agents-routing-scheduling]
---

# Role and capability model

A role is a stable responsibility with defined inputs, permissions, output contract, and verification criteria. A capability is a demonstrable feature of the environment.

## Role versus worker
A Planner role can be performed by the primary agent or a delegated worker. The role does not imply a named model, provider, or separate process.

## Capability descriptors
Record whether the environment supports: file read/write, shell execution, test execution, sub-agent delegation, parallel tool calls, model selection, provider usage metadata, rate-limit headers, durable storage, hooks, plugins, MCP client/server, and background scheduling.

Each capability should include source, version, scope, and verification status. Treat unknown as unavailable until checked.

## Permissions
Declare readable paths, writable paths, executables, network access, secret access, and external side effects. Read access to knowledge base files does not imply write permission to them.

## Adaptation
If a feature is absent, fall back to the simplest safe topology. Do not emulate parallelism by pretending sequential role switches are independent agents.
