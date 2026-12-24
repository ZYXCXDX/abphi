# ░A░B░Phi░ “𝛂βφ”

[![Repository Map](https://img.shields.io/badge/Repository_Map-Open_Interactive_Map-2563eb?style=for-the-badge&logo=github)](https://htmlpreview.github.io/?https://raw.githubusercontent.com/ZYXCXDX/abphi/main/docs/RepoMap.html) ![Language](https://img.shields.io/badge/Language--555?style=for-the-badge&logo=googletranslate&logoColor=white) [![🇮🇩](https://img.shields.io/badge/-%F0%9F%87%AE%F0%9F%87%A9-f8f8ff?style=for-the-badge)](README.id.md)

**A universal, modular knowledge base and agent-workflow framework for building, operating, and improving AI-assisted work.**

ABPHI brings together practical knowledge, reusable skills, technical decision references, agent roles, execution workflows, quality controls, and integration guidance in one navigable repository. It is designed to work with a single capable agent, native sub-agents, hybrid execution, or an external headless runner.

The repository is a framework and knowledge system first. Runtime capabilities such as scheduling, durable execution, provider telemetry, and MCP services are specified independently from agent-readable instructions; a documented workflow must never imply that a runtime feature exists when it has not been implemented.

## Design principles

- **One orchestration model, multiple execution topologies.** Roles describe responsibilities; adapters determine whether one agent, multiple agents, or deterministic tools perform them.
- **Single-agent is a first-class baseline.** No workflow may require sub-agent support to remain usable.
- **State survives sessions.** Durable project state belongs in files and structured stores, not solely in conversation history.
- **Measure what can be measured.** Provider-reported usage, provider rate-limit signals, local estimates, and tool-output savings remain distinct measurements.
- **Deterministic work before generative work.** Prefer scripts, tests, parsers, CLIs, and other verifiable tools when they can perform a task reliably.
- **Small complete changes.** Minimize unnecessary code, dependencies, context, and output without sacrificing correctness, security, accessibility, or tests.
- **Selective integrations.** External projects are referenced and connected through explicit adapters; their code, skills, trademarks, and licenses are not silently copied.
- **Evidence and provenance.** Document source, verification date, assumptions, limitations, and confidence for claims that can change.
- **Modular by domain and task.** Route work to the smallest set of relevant knowledge and skills rather than loading the entire repository.

## Universal workflow

ABPHI uses one reusable execution cycle:

`SENSE → PLAN → ROUTE → SCHEDULE → EXECUTE → VERIFY → CHECKPOINT`

Cross-cutting services—policy, context management, state storage, cache, telemetry, and governance—support every phase. A task plan is represented as a dependency-aware graph; execution topology is selected from actual platform capabilities and user constraints.

## Repository map

| Path | Purpose |
|---|---|
| `START-HERE.md` | Entry point for people and agents |
| `docs/` | Architecture, conventions, taxonomy, routing, and generated map |
| `_meta/` | Machine-readable manifest, schema, glossary, and selection logic |
| `_templates/` | Canonical templates and metadata specifications |
| `Shared/` | Cross-domain prompt, contract, QA, and safety patterns |
| `Text/`, `Coding/`, `Data/`, `Reasoning/` | Practical knowledge and task-specific skills |
| `Agents/` | Roles, orchestration, memory, state, telemetry, and integrations |
| `Documents/`, `Diagrams/`, `Image/`, `Audio/`, `Video/` | Document and multimodal workflows |
| `Alt-Refs/` | Curated external project references; not vendored copies |
| `vendor/` | Explicitly approved third-party source dependencies only |
| `scripts/`, `tests/` | Repository validation, generation, and automated checks |

See [START-HERE.md](START-HERE.md) for the recommended reading path and [docs/RepoMap.html](docs/RepoMap.html) for the navigable repository map.

## How to use

1. Start with [START-HERE.md](START-HERE.md).
2. Identify the task domain and read its `README.md` and applicable `SELECTION-RULES.md`.
3. Load only the relevant skill, references, output contracts, and quality gates.
4. Respect explicit project constraints and existing stack decisions.
5. For multi-step work, create or update a task plan and persist durable state when the environment supports file access.
6. Verify deliverables against their acceptance criteria; report limitations honestly.

## Repository status

The initial structure and foundational specifications are being established. A document describing a planned capability is not evidence that a corresponding executable runtime, provider connector, installer, or platform adapter has already been implemented or tested. See [docs/STATUS.md](docs/STATUS.md) for implementation and verification boundaries.

## External references and attribution

External projects are listed under [Alt-Refs](Alt-Refs/README.md). ABPHI does not claim ownership of their code, skills, names, or marks. Each integration must be checked against the upstream repository, license, security model, supported platform versions, and current installation instructions before use.

## License

Original ABPHI materials are offered under **Apache License 2.0 OR MIT License**, at the user's option. See [LICENSE](LICENSE), [LICENSE-APACHE](LICENSE-APACHE), and [LICENSE-MIT](LICENSE-MIT). Third-party materials remain governed by their own licenses and notices.
