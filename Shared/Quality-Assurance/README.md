# Quality assurance

Quality checks should be proportional to impact and risk, ordered from inexpensive deterministic checks to expensive judgment-based review.

## Gate tiers

- **Floor:** non-negotiable safety, correctness, security, data integrity, accessibility, and explicit requirements.
- **Reflex:** common failure patterns that should block by default but may be waived with an explicit reason when the rule is contextual.
- **Finish:** polish and craft improvements; non-blocking unless required by the user or product contract.

## Verification order

1. File and schema integrity.
2. Static checks, format, lint, and type checks.
3. Unit and integration tests.
4. Security and dependency checks.
5. Runtime or visual verification.
6. Independent review for high-impact changes.

Record failed checks and waivers. A waived gate is not a passed gate.
