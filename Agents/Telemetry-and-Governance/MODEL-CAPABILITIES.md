# Model and platform capabilities

Maintain a capability matrix rather than a simplistic ranking.

## Capability dimensions
Context window, input/output limits, tool calling, structured output, streaming, image/audio/video input, caching, reasoning controls, parallel tool calls, data retention, region, and usage telemetry.

## Evidence
For each capability record provider, exact model identifier, endpoint, API version, account tier if relevant, official source, date checked, and test result. Distinguish documented support from observed behavior.

## No assumed model tiers
A single-agent workflow must not depend on choosing a cheap model for routine work and a strong model for planning. Effort, context allocation, and output constraints can vary within one available model. Model selection is an optional adapter capability.

## Staleness
Model identifiers and limits change. Re-check official provider documentation before recommending production usage. Do not copy dated model lists into evergreen architecture rules.
