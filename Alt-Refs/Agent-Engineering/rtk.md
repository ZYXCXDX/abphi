# RTK

- Upstream: https://github.com/rtk-ai/rtk
- License: upstream README identifies Apache-2.0 and BUSL-1.1 components/editions; verify exact component scope
- Review scope: README and hook architecture documentation
- Reviewed: 2026-12-20
- Status: reference-only

## Useful patterns
RTK rewrites noisy command invocations through a shared registry and platform-specific hooks or plugins. It can compress test, git, log, and build output before the agent consumes it. A common engine with thin adapters reduces duplicated rewrite behavior.

## ABPHI adoption
Treat it as an optional Tool Output Compressor in Execute and Verify. Preserve exit codes, failures, truncation signals, and recovery commands. Its gain metric is command-output savings or token approximation, not remaining provider quota or account billing headroom.

## Risks
Hook formats differ by agent. Pipelines may change command behavior. The engine and proxy licensing is not uniform; do not bundle restricted components by assuming the repository badge covers everything.
