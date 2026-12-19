# Rate limits and retry

## Distinguish failure classes
- Request-per-time-window limit.
- Input-token or output-token throughput limit.
- Context-window overflow.
- Provider overload or temporary service failure.
- Hard quota, billing, or spend cap.
- Authentication or permission failure.
- Invalid model, endpoint, or request.

## Response policy
Use provider reset or `Retry-After` signals when available. Otherwise use bounded exponential backoff with jitter and a conservative retry ceiling. Reduce concurrency after throttling. Do not retry permanent failures as if they were transient.

## Hard limits
When a hard quota or billing cap is reached, checkpoint and stop that route. Use another provider or credential only when it is explicitly configured, authorized, and allowed by the user's policy. Never rotate credentials to evade limits.

## Context overflow
Rebuild the context pack, remove redundant excerpts, retrieve targeted evidence, or split the task. Do not silently drop constraints or acceptance criteria.

## Interruption
Persist task and artifact state before stopping where possible. A manual chat session cannot resume itself after the provider resets; a persistent runner is required for automatic waiting and continuation.
