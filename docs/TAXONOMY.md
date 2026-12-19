# Taxonomy

The repository is organized by the primary kind of knowledge or work, not by the name of the AI product used to perform it.

## Top-level domains

| Domain | Use it for |
|---|---|
| Shared | Cross-domain prompts, output contracts, QA, safety, and reusable policies |
| Text | Conversation, writing, editing, translation, and summarization |
| Coding | Languages, frameworks, planning, stack decisions, applications, and engineering practices |
| Data | Data modeling, pipelines, analytics, retrieval, governance, and machine learning data work |
| Reasoning | Problem solving, research logic, decision analysis, and structured evaluation |
| Agents | Roles, orchestration, execution topologies, memory, state, telemetry, and connectors |
| Documents | Office documents, technical documents, spreadsheets, and publishing |
| Diagrams | Architecture diagrams, flowcharts, sequence diagrams, and visual modeling |
| Image | Image generation, editing, analysis, and asset workflows |
| Audio | Speech, sound, transcription, and audio production |
| Video | Video analysis, generation, editing, and production |

## Canonical placement

- Provider APIs and model catalogs belong under `Coding/Tech-Stack/Services/AI-LLM`; provider orchestration policy belongs under `Agents/Telemetry-and-Governance`.
- Agent role definitions and workflow logic belong under `Agents`, not under a vendor-specific domain.
- External project profiles belong under `Alt-Refs`; only approved source dependencies belong under `vendor`.
- Generic quality policy belongs under `Shared/Quality-Assurance`; domain-specific gates live near their domain and link back to the shared policy.
- Product requirement and design artifacts belong under `Coding/Planning-Specs`, while templates are centralized in `_templates`.

## Classification rule

Assign each document one canonical domain and one canonical path. Cross-domain use is represented through links, frontmatter relationships, and selection rules—not duplicate copies. If a document has several audiences, keep one source of truth and create short indexes or adapters for the other domains.
