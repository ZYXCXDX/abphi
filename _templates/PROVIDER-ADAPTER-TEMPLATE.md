---
id: provider-adapter-id
title: Provider adapter
type: blueprint
domain: agents
tags: [provider, telemetry, routing]
related: []
---

# Provider adapter

## Provider and API
Official API surface, endpoint family, API version, and supported models.

## Authentication
Credential source, scope, rotation, and secret handling. Never record actual credential values.

## Capabilities
Streaming, tool calls, structured output, usage metadata, rate-limit headers, cache support, and known limitations.

## Usage telemetry
Fields reported by the provider, normalization mapping, and unknown values.

## Error mapping
Authentication, quota, request rate, token rate, overload, context overflow, invalid request, and transport failures.

## Retry and routing
Retryable classes, reset signals, idempotency, and user-authorized fallback policy.

## Verification
Dated tests against named endpoints and SDK versions.
