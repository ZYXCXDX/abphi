# Usage telemetry

## Measurement layers

1. **Provider-reported usage:** input/output/cache token counts and request IDs returned by the provider or a supported usage endpoint.
2. **Provider rate-limit signals:** remaining request/token capacity, reset times, retry-after, and related headers where exposed.
3. **Local estimates:** tokenizer counts, byte-based heuristics, or prompt-size approximations.
4. **Tool-output savings:** reduced terminal or tool output measured by a compressor such as RTK.
5. **Workload indicators:** task count, model-call count, context pack size, retries, and concurrency.

Never combine these into one unqualified number.

## Normalized record
Record provider, model, endpoint family, observation time, account/credential label (never the secret), usage source, units, raw field mapping, and confidence. Preserve missing data as unknown, not zero.

## Dashboard meaning
Display actual usage, rate headroom, local estimate, and tool savings as separate panels. A remaining quota value is valid only when the provider exposes a trustworthy signal for the relevant account and endpoint.

## Privacy
Do not log prompts, outputs, API keys, private customer data, or sensitive request bodies by default. Redact identifiers according to the deployment's privacy policy.
