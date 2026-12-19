# Provider routing

Routing may select a provider or model only when the environment exposes a real, authorized choice.

## Routing criteria
Task capability, output contract, context requirements, tool-call compatibility, latency, privacy/data residency, reliability, configured limits, user preference, and availability.

## Fallback
Fallback is allowed only to a provider/model explicitly configured by the user or administrator. Verify tool schema compatibility and output behavior before retrying the task. Preserve task state and avoid duplicate external side effects.

## Credential separation
Credential values remain in a secure secret store or environment. The ledger stores only a non-sensitive credential alias and provider route metadata. Never infer a user's available subscriptions or API keys from conversation content.

## Chat-only environments
When model selection and provider APIs are not exposed, retain the current agent and adapt context, effort, batching, and output size instead.
