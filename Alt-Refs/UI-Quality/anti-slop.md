# Anti-Slop

- Upstream: https://github.com/miqdadbadjuber/anti-slop
- License: MIT according to upstream README badge
- Review scope: README and code-comment skill
- Reviewed: 2026-12-20
- Status: reference-only

## Useful patterns
The project separates core quality rules from task-specific skills and uses scope guards. Its code-comment skill is deliberately prohibited from changing executable code. It also distinguishes filtering generic patterns from inventing a design direction.

## ABPHI adoption
Use scoped domain gates and evidence-based PASS/FAIL reporting. A UI quality filter should not invent the product's design language; a separate product/design specification supplies direction.

## Risks
Rules can be subjective or context-sensitive. Record justified waivers and avoid applying UI-specific rules to unrelated code.
