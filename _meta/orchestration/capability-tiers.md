# Capability and effort profiles

This document does not rank models as cheap or strong. It defines work profiles that remain useful when only one agent and one model are available.

## Routine

Use bounded effort, a minimal sufficient context pack, and concise structured output for low-risk tasks with clear criteria.

## Analytical

Use deliberate effort, source-focused context, explicit assumptions, and synthesis that explains material trade-offs.

## Critical review

Use thorough effort and an evidence-first context containing requirements, changed artifacts, tests, risks, and relevant source material. Prefer an independent reviewer when actual worker isolation is available.

## Deterministic

Use scripts, parsers, linters, test runners, or CLIs when they can establish the result without model generation. No model is required for the deterministic operation itself.

## Model selection boundary

Changing model/provider is an optional platform capability. Do not infer it from a role name. Never label a model tier as available until the active client or runtime exposes and verifies it. Record provider-reported usage separately from local estimates and tool-output savings.
