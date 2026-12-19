---
id: agents-adapter-contract
title: Adapter Contract
type: blueprint
domain: agents
layer: integrations
tags: [adapter, plugin, mcp, cli]
related: [agents-mcp-server, agents-plugin-hooks]
---

# Adapter contract

An adapter translates ABPHI's stable capabilities into the interface of a platform, provider, plugin host, CLI, or MCP service.

## Required metadata
Adapter ID, version, upstream or host, supported versions, license, capabilities, required permissions, configuration paths, installation scope, and verification status.

## Capability contract
Declare operations, inputs, outputs, errors, side effects, idempotency, and whether the capability is detected, documented, implemented, or tested.

## Lifecycle
Detect → preflight → dry-run → request approval → install → verify → operate → update → uninstall.

## Safety
Never change unrelated user configuration. Preserve unknown fields. Back up before mutation. Use atomic writes and locks. Do not run hooks, shell installers, or network requests without clear consent.

## Fallback
Provide manual installation instructions or a chat-only workflow when automated integration is unsupported. Do not claim an adapter is universal because several clients share similar file conventions.
