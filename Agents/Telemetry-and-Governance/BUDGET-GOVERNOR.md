# Budget governor

The governor enforces user-defined resource and policy limits.

## Inputs
Provider usage and limit signals, local estimates, task workload, retry history, concurrency, wall-clock policy, user-configured limits, and safety stop conditions.

## Actions
Allow, reduce concurrency, defer, request approval, switch to an authorized route, checkpoint and stop, or reject an unsafe action.

## Guardrails
- Do not invent provider limits or monetary estimates.
- Keep per-provider, per-model, per-endpoint, and per-credential limits distinct.
- Reserve capacity for state persistence where the environment supports it, but do not promise that a final checkpoint can always be written.
- Do not use a provider fallback unless its credentials, data handling, model capabilities, and user authorization are known.
- Stop on hard spend caps and permanent errors.

## Workload preview
Provide relative indicators before execution: task count, reasoning versus deterministic work, expected context size, wave count, proposed concurrency, and risk. These are planning indicators, not billing estimates.
