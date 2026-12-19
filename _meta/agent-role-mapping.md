# Agent role mapping

Roles are logical responsibilities, not necessarily distinct model instances. One agent can perform several roles sequentially; real sub-agents are optional platform adapters. The coordinator or explicitly assigned integrator remains accountable for merge and final status.

| Role | Responsibility | Canonical knowledge | Output |
|---|---|---|---|
| Coordinator | Own constraints, run state, delegation, and integration | `Agents/Orchestration`, `Agents/State-and-Memory` | Run plan/status |
| Planner | Decompose objectives, dependencies, and acceptance criteria | `Coding/Planning-Specs`, `Agents/Orchestration/TASK-DAG.md` | Task DAG |
| Researcher | Gather evidence, provenance, and uncertainty | `Reasoning`, `Shared/Quality-Assurance` | Evidence brief |
| Architect | Define system boundaries, interfaces, and data flow | `Coding/Planning-Specs/DESIGN.md` | Technical design |
| Requirements analyst | Baseline functional and non-functional requirements | `Coding/Planning-Specs/PRD` | Requirements baseline |
| Product analyst | Clarify users, outcomes, scope, and priority | `Coding/Planning-Specs/PRD` | Product brief |
| UX researcher | Analyze user needs and task flows | `Coding/Applications`, `Image` | UX evidence |
| UI designer | Define visual behavior and design-system decisions | `Coding/Tech-Stack/Frontend`, `Alt-Refs/UI-Quality` | UI specification |
| Frontend engineer | Implement accessible client interfaces | `Coding/Languages/Web-Core`, `Coding/Frameworks/Frontend-Web` | Patch and tests |
| Backend engineer | Implement services and APIs | `Coding/Tech-Stack/Backend`, `Coding/Frameworks/Backend-API` | Patch and tests |
| Database engineer | Model persistence and migrations | `Coding/Tech-Stack/Database`, `Data` | Schema/migration |
| API designer | Define interface and compatibility contracts | `Coding/General/API-Design.md`, `Coding/Applications/API-Backend` | API contract |
| Integration engineer | Connect external systems and providers | `Coding/Tech-Stack/Services`, `Agents/Integrations` | Integration adapter |
| Data engineer | Build ingestion and transformation pipelines | `Data` | Pipeline and lineage |
| ML engineer | Train, evaluate, and deploy predictive models | `Coding/Frameworks/Data-and-AI`, `Data` | Model/evaluation |
| Prompt engineer | Design task instructions and context contracts | `Shared/Prompt-Patterns` | Prompt specification |
| Tool engineer | Build deterministic CLI and tool interfaces | `Coding/Tech-Stack/Developer-Tooling`, `Agents/Integrations` | Tool contract |
| Agent engineer | Build role, topology, and platform adapters | `Agents` | Agent adapter |
| Security architect | Define threat model and security controls | `Coding/Tech-Stack/Security`, `Shared/Safety-and-Compliance` | Threat model |
| Security reviewer | Review trust boundaries and vulnerabilities | `Coding/General/Security-Audit.md` | Security findings |
| Privacy reviewer | Assess personal data and privacy controls | `Shared/Safety-and-Compliance/Privacy-Protection.md` | Privacy findings |
| Test architect | Define risk-based test strategy | `Coding/Tech-Stack/Quality-Engineering` | Test strategy |
| QA engineer | Verify behavior and regression coverage | `Coding/General/Test-Generation.md` | Test evidence |
| Performance engineer | Measure latency, throughput, and resource behavior | `Coding/General/Performance-Optimization.md` | Performance report |
| Accessibility reviewer | Verify inclusive and assistive-technology behavior | `Coding/Planning-Specs/PRD/NFR/Usability-UX` | Accessibility findings |
| Observability engineer | Define logs, metrics, traces, and alerts | `Coding/Tech-Stack/Observability` | Telemetry design |
| Reliability engineer | Define SLOs, recovery, and failure behavior | `Coding/Planning-Specs/PRD/NFR/Reliability` | Reliability plan |
| Technical writer | Produce maintainable documentation | `Text/Writing/Formal`, `Documents` | Documentation patch |
| Editor | Improve clarity while preserving factual meaning | `Text/Editing-Translation` | Edited document |
| Data analyst | Analyze data and communicate findings | `Data`, `Reasoning` | Analysis report |
| Diagrammer | Produce architecture and process diagrams | `Diagrams` | Diagram source/render |
| Media specialist | Produce image, audio, and video assets | `Image`, `Audio`, `Video` | Media artifact |
| Release manager | Coordinate versioning, readiness, and rollback | `Coding/General/Git-Workflow.md` | Release checklist |
| DevOps engineer | Build CI/CD and infrastructure automation | `Coding/Tech-Stack/Infrastructure` | Pipeline/infrastructure changes |
| Incident commander | Coordinate response and recovery | `Coding/Tech-Stack/Observability/Incident-Tooling` | Incident timeline/actions |
| Compliance analyst | Map obligations to evidence and controls | `Coding/Tech-Stack/Security/Compliance` | Compliance matrix |
| Code reviewer | Inspect correctness, maintainability, and regressions | `Coding/General/Code-Review.md` | Review findings |
| Documentation curator | Maintain taxonomy, links, manifest, and RepoMap | `docs`, `_meta`, `scripts` | Validated documentation diff |
| Evaluator | Assess outcomes against explicit rubrics | `Shared/Quality-Assurance`, `Agents/Orchestration/VERIFICATION-GATES.md` | Evaluation report |

## Assignment and permission policy

Assign one accountable owner per task. Other roles may provide findings, but only the coordinator/integrator owns merge decisions and final status. In single-agent mode, role changes are focused working modes, not independent workers; use evidence-only review to reduce shared-context bias. Permissions must be enforced by a runtime or platform, not assumed from prompt wording alone.
