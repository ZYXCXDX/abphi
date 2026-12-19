# Impeccable

- Upstream: https://github.com/pbakaus/impeccable
- License: Apache-2.0 (verify current upstream license and NOTICE before redistribution)
- Review scope: README and hook reference
- Reviewed: 2026-12-20
- Status: reference-only

## Useful patterns
Impeccable provides commands for design direction, critique, audit, polish, and responsive adaptation. Its detector uses deterministic rules, and its hook system differentiates shared configuration from local consent. It checks whether hooks are actually wired instead of claiming success from a manifest alone.

## ABPHI adoption
Use as a UI quality integration. Adopt Floor/Reflex/Finish severity and a consent-aware installer design. The design system should be read from the project rather than replacing the project's established brand.

## Risks
Hooks may run outside the normal model approval flow. Live mode and scripts may execute local commands or modify files. Review exact changes and never disable production security controls merely to enable a preview.
