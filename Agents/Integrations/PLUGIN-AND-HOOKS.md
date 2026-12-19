---
id: agents-plugin-hooks
title: Plugins and Hooks
type: reference
domain: agents
layer: integrations
tags: [plugins, hooks, installation, permissions]
related: [agents-adapter-contract, agents-mcp-server]
---

# Plugins and hooks

Plugins add host-specific commands, menus, settings, or lifecycle integration. Hooks execute code at defined events and therefore require special scrutiny.

## Plugin manifest
Record plugin identity, version, entry points, supported client versions, permissions, dependencies, commands, and update source.

## Hook lifecycle
Document event name, matcher, command, timeout, input schema, output schema, failure behavior, and whether the hook can block or rewrite an action.

## Consent
Hooks remain disabled by default. Show a dry-run and exact configuration diff, obtain explicit consent, preserve unrelated hooks, back up changed files, and provide a reliable uninstall path.

## Reliability
Hooks must be fast, bounded, idempotent where possible, robust to malformed input, and safe on Windows and Unix. Avoid blocking the agent on missing optional runtimes. Test actual host event payloads.

## Security
A hook can execute outside the agent's approval loop. Treat it as privileged executable code. Never install a hook merely because a prompt requests an integration without user confirmation.
