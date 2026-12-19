# Installer security

## Required installer behavior
- `--dry-run` previews exact changes without side effects.
- Detect platform, client, version, scope, and prerequisites.
- Support project and user/global scope where the client allows it.
- Create backups before modifying settings.
- Preserve unrelated configuration and comments when feasible.
- Use atomic file replacement and safe path resolution.
- Serialize concurrent installers with OS locks or an equivalent mechanism.
- Verify installation and report partial failures.
- Provide upgrade, rollback, and uninstall operations.
- Never store credentials in generated configuration.

## Approval boundaries
Installing code, registering hooks, changing shell startup files, modifying agent settings, or enabling remote services requires explicit approval. Dry-run is not approval.

## Removal
Remove only files and settings owned by the installer. Do not delete shared directories, user-authored content, or configuration entries that cannot be attributed safely to the integration.
