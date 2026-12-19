# CLI and headless execution

CLIs are preferred for deterministic tasks such as formatting, tests, parsing, building, and repeatable transforms.

## CLI contract
Provide stable command names, explicit arguments, predictable exit codes, machine-readable JSON, human-readable summaries, bounded output, and dry-run for side effects.

## Capability discovery
Search or inspect the available tool registry, perform preflight, install only the capability required by the task, verify it, and record its version. Avoid bulk installation.

## Headless runner
A runner requires durable state, task isolation, cancellation, logs, permission enforcement, scheduler policy, rate-limit handling, and recovery. Use an explicit `--watch` or scheduler mode only when a real persistent process exists.

## Agent output
Compress noisy output but preserve all decision-relevant information, test failures, exit status, and recovery hints. A concise summary must not hide errors.
