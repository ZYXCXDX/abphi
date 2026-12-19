# Cross-domain routing

Use this document when a task crosses domain boundaries or when the correct knowledge location is unclear.

## First-match routing table

| Task intent | Canonical destination | Add when relevant |
|---|---|---|
| Define agent roles or multi-step agent workflow | `Agents/Orchestration` | `Shared/Prompt-Patterns`, `Agents/State-and-Memory` |
| Resume interrupted work or persist project state | `Agents/State-and-Memory` | `Agents/Telemetry-and-Governance` |
| Measure model usage or react to provider limits | `Agents/Telemetry-and-Governance` | `Coding/Tech-Stack/Services/AI-LLM` |
| Install or connect a provider, plugin, hook, CLI, or MCP server | `Agents/Integrations` | relevant provider or tool catalog |
| Design or build a software product | `Coding/Applications` | `Coding/Planning-Specs`, `Coding/Tech-Stack` |
| Select a language or framework | `Coding/Languages` or `Coding/Frameworks` | `Coding/Tech-Stack` |
| Write a PRD, plan, or technical design | `Coding/Planning-Specs` | `Shared/Output-Contracts` |
| Analyze, transform, or model data | `Data` | `Coding/Tech-Stack/Database`, `Reasoning` |
| Produce or edit prose | `Text/Writing` | `Shared/Quality-Assurance` |
| Produce an office or technical document | `Documents` | `Text`, `Diagrams` |
| Create a diagram | `Diagrams` | relevant architecture or product domain |
| Generate or edit visual assets | `Image` | `Coding/Applications` or design-system reference |
| Work with sound or speech | `Audio` | `Data` where structured analysis is needed |
| Work with video | `Video` | `Image`, `Audio`, `Documents` |

## Multi-domain tasks

Match every relevant trigger rather than stopping at the first row. Build one task graph with explicit inputs and outputs for each domain. Avoid loading entire directories: retrieve the smallest set of documents that resolve the active decisions.

## Precedence

1. Explicit user constraints and the existing project's established stack.
2. Safety, privacy, legal, and security requirements.
3. Domain-specific selection rules.
4. General defaults and recommendations.

If two valid choices remain and the choice materially changes cost, compatibility, risk, or architecture, ask one focused question. Otherwise select a conservative default and state the assumption.
