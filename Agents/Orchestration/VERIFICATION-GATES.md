# Verification gates

Gates turn acceptance criteria into repeatable checks.

## Gate tiers
- **Floor:** hard blockers such as missing required output, failed tests, security violations, data loss, or explicit user constraints.
- **Reflex:** strong defaults that may be waived only with a specific reason and recorded owner.
- **Finish:** quality improvements that are reported but do not block unless required.

## Reviewer independence
For high-impact work, use a fresh-context reviewer who receives the specification, diff, evidence, and risks—not the implementer's full persuasive narrative. If a second worker is unavailable, the same agent should reset context as far as the platform allows and conduct an evidence-first review, while acknowledging the reduced independence.

## Completion
A task is complete only when output files exist, contracts validate, required checks pass, and state is persisted. A model's assertion is not evidence.
