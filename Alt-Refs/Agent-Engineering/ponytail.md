# Ponytail

- Upstream: https://github.com/dietrichgebert/ponytail
- License: MIT (verify upstream files before redistribution)
- Review scope: README, INSTALL, core skill, runtime hook, sub-agent hook, portability document
- Reviewed: 2026-12-20
- Status: reference-only

## Useful patterns
Ponytail's strongest contribution is the smallest complete change: inspect callers and tests, reuse established project patterns, avoid unnecessary dependencies and abstraction, and never cut validation, security, accessibility, or tests for brevity. Its explicit levels demonstrate that strictness can be configured without changing the task's core contract.

Its portability documentation also shows that shared skill content and platform-specific adapters are separate concerns. Hook behavior and sub-agent context propagation differ by host and must be tested rather than assumed.

## ABPHI adoption
Adopt the engineering discipline as a principle in Coding/General and the Implementer role. Keep the external skill optional; do not duplicate upstream text. Treat reported token benchmarks as project-reported results, not universal guarantees.

## Risks
Lifecycle hooks execute code and may modify agent context. Review exact host events, permissions, and platform versions before enabling them.
