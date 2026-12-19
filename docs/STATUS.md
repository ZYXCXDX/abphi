# Repository status and verification boundary

This file prevents design documents from being mistaken for working software.

## Current state

| Area | Status |
|---|---|
| Knowledge taxonomy and repository conventions | Initial documentation established |
| Universal seven-phase workflow | Specification established |
| Single-agent, multi-agent, hybrid, and headless topologies | Specification established |
| Ledger, HANDOFF, memory, lease, cache, and resume protocols | Specification established |
| Provider telemetry and rate-limit governance | Specification established; provider adapters not implemented here |
| MCP server and platform adapters | Contract specifications only |
| Installer and hook policy | Security and design specifications only |
| CLI-Anything | Pinned source submodule; not yet validated as an ABPHI-integrated adapter |
| Automated repository validation | Initial scripts and tests included |
| Platform compatibility | Not certified until tested on the specific client/version |

## Status vocabulary

- **Proposed:** discussed but not yet specified in a stable document.
- **Specified:** documented contract or procedure exists.
- **Implemented:** executable code exists in the repository.
- **Tested:** automated or repeatable tests passed in a stated environment.
- **Platform-verified:** installed and exercised on a named platform and version.
- **Deprecated:** retained for migration reference but not recommended for new use.

## Verification records

Add dated verification records when a provider, client, installer, hook, or external integration is tested. Include exact version, environment, method, outcome, and limitations. Never use a current-looking date as a substitute for a real test.
