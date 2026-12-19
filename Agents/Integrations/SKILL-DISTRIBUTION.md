# Skill distribution

Use a canonical skill source and generate or package platform-specific wrappers where needed.

## Distribution forms
- Portable skill directory with a clear entry file and references.
- Agent-specific plugin manifests and marketplace metadata.
- Project or user-level agent instruction files.
- ZIP package for clients that accept uploaded skills.
- Manual prompt instructions as a low-capability fallback.

## Compatibility matrix
For each client record exact version, installation route, skill loading behavior, command syntax, sub-agent behavior, hook support, and known gaps.

## Installation rules
Support dry-run, scoped install, version pinning, conflict detection, backups, verification, update, and uninstall. Never copy a full vendor repository into a user's project when a skill-only install is sufficient.

## Content rules
ABPHI-authored adapters must not embed third-party skill text unless licensing and attribution permit it. Link to upstream sources and explain their role instead.
