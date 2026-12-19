# MCP server

MCP provides a standard protocol for exposing tools and resources to supported clients. It is an adapter, not the orchestration engine itself.

## Proposed ABPHI tool surface
- `umaf.plan`: create or validate a task plan.
- `umaf.status`: read run and task status.
- `umaf.next`: identify the next eligible task.
- `umaf.run_task`: execute an approved task.
- `umaf.verify`: run required verification.
- `umaf.resume`: reconcile and resume durable state.
- `umaf.handoff`: read or refresh handoff information.
- `umaf.artifact_read`: read an artifact within authorized scope.

These names are proposed contracts, not evidence of a running server.

## Transport
Use stdio for a local client-managed subprocess as the simplest initial mode. Add Streamable HTTP only when remote or shared service access is required.

## Security
Validate all arguments, enforce path allowlists and role permissions, limit resource size, redact secrets, and audit state-changing calls. For HTTP, bind locally by default, validate Origin, authenticate remote access, protect sessions, and use TLS where required.

## Tool design
Keep tools narrow and idempotent where possible. Return structured content and explicit error categories. Separate read-only status operations from state-changing operations. Require approval for external side effects.
