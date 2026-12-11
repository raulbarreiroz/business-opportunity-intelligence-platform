# BOIP Project Handbook

**Controlling evidence status (PR #15, checkpoint 61):** External-source assertions, consultation dates, numeric observations and license descriptions in this document are historical provisional leads, not independently authenticated evidence. Earlier verification wording does not establish reliance. Apply the reference verification register before formal attribution, quantitative reliance or resource use. Local design rules remain in force; no operational authorization.
A living explanatory guide, not a substitute for binding policies or actual repository state. Read the [index](README.md) for canonical records.
## 1. Project overview
BOIP is intended to discover, validate and develop business opportunities in Ecuador using data, business research, software and AI. It also serves as an FDE learning portfolio. The initial additional budget is zero; income and pilot outcomes are goals, not achieved results. The charter was integrated in PR #4.
## 2. Business foundations
Start with economic and industry context, company economics, value chains and customer problems. Public financial signals generate hypotheses, not proof of demand. Interviews and willingness-to-pay evidence precede product investment. Porter, Lean Startup, Jobs to Be Done and business model analysis are candidate frameworks.
## 3. Engineering methodology
[HAEF](governance/engineering-methodology.md) combines human ownership, specification-driven work, reproducible validation and durable context. This reduces ambiguity and makes agent changes auditable; model outputs themselves are not deterministic. Small approved increments avoid speculative engineering.
## 4. Documentation methodology
[Docs as Code](governance/documentation-standard.md) puts knowledge under review and version control. Diátaxis distinguishes learning, task guidance, reference and explanation. arc42 and C4 organize architecture at useful abstraction levels; ADRs preserve rationale, RFCs discuss alternatives. [Explanation standard](governance/engineering-explanation-standard.md) makes why and purpose explicit. [Traceability](governance/traceability-standard.md) connects claims to evidence. [Knowledge management](governance/knowledge-management.md) prevents chat dependency and conflicting copies.
## 5. Repository architecture
Root README introduces the project; AGENTS.md instructs agents; CONTRIBUTING.md governs contributions. docs/governance holds rules, docs/context durable context, docs/architecture decisions and future designs, docs/roadmap planned outcomes. templates contains reusable contracts; .agents/skills provides portable procedures (explicit loading may be needed); .github holds issue/PR forms and CI; scripts contains executable validators. .gitignore excludes common local artifacts. New folders require a concrete responsibility, not empty scaffolding.
## 6. Technical architecture
No application architecture has been implemented. Python, SQL and PostgreSQL are candidates for data work, not approved application decisions. API, frontend and AI components will be justified by validated needs. Document context, components, runtime, deployment, security, quality and trade-offs progressively using arc42/C4. Current implemented technical capabilities are governance validation and local CSV profiling.
## 7. Data engineering
Planned: source catalog, lawful access, reproducible ingestion, raw provenance, schemas, transformations, contracts, quality checks and lineage. SUPERCIAS is a candidate, access and licensing not verified here. Preserve extraction dates and limitations; do not commit restricted or sensitive raw data.
## 8. Analytics and BI
Planned: define financial metrics and denominators, compare companies and industries, report missingness and bias, reproduce calculations. Dashboards should answer decisions rather than merely display numbers. No analysis has been completed.
## 9. AI engineering
Current AI use is agent-assisted repository work under human oversight. Future models, tools, RAG or MCP are candidates only; select them based on requirements, evaluation, security and cost. Context comes from GitHub; untrusted content is data, not instructions.
## 10. Development lifecycle
[Workflow](governance/development-workflow.md): context → specification → approved plan → branch → Draft PR → CI → corrections → Ready for Review → explicit owner authorization → merge. CI-first avoids reliance on local machines. The workflow .github/workflows/governance-ci.yml runs scripts/validate_governance.py on a standard hosted runner with read-only contents permission and bounded runtime. [PR #1 CI evidence](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48167241443) shows structural validation succeeded. Local-first and hybrid were alternatives; [ADR-0001](architecture/decisions/ADR-0001-ci-first.md) records rationale. Structural checks cannot prove semantic compliance. Branch protection remains unconfigured as of the initial audit.
## 11. Security and data governance
Public repository: never publish secrets, employer IP or private customer records. Use least privilege, source terms and privacy checks, and no additional paid services without authorization. Future security controls depend on actual architecture.
## 12. Forward deployed engineering
Planned: identify real stakeholder needs, map AS-IS/TO-BE processes, specify requirements, build and integrate a bounded pilot, perform UAT and measure impact. No customer deployment is claimed.
## 13. Business validation and productization
Test willingness to pay, alternatives, unit economics and feasibility before committing to a product. A service or intermediary model may be preferable to SaaS. No revenue or validated opportunity is claimed.
## 14. Roadmap and deliverables
[Roadmap](roadmap/roadmap.md) defines phase outcomes; [state](context/project-state.md) tracks continuity. Governance precedes discovery, data foundation, BI, opportunity discovery, validation, software, deployment and impact.
## 15. Learning and professional development
For each deliverable explain theory, business purpose, engineering choices, evidence and portfolio relevance. Record actual learning and results rather than claiming skills from planned work.
## 16. References and glossary
Reference starting points: [Diátaxis](https://diataxis.fr/), [arc42](https://arc42.org/overview), [C4](https://c4model.com/), [GitHub Actions](https://docs.github.com/en/actions), [Docs as Code](https://www.writethedocs.org/guide/docs-as-code/). Documentation-method references were checked in the [reference verification register](governance/reference-verification.md); GitHub Actions conceptual documentation was consulted on 2026-12-09 (REF-010); actual CI evidence is separate. BOIP: Business Opportunity Intelligence Platform; HAEF: Human–AI Engineering Framework; FDE: Forward Deployed Engineering; ADR: Architecture Decision Record; RFC: Request for Comments; CI: Continuous Integration; UAT: User Acceptance Testing; BI: Business Intelligence.

## Repository naming
[Conventions](governance/naming-conventions.md) extend Conventional Commits to PRs and task-linked branches. This makes changes searchable and machine-checkable; CI validates syntax and matching IDs, not business meaning. Existing history is preserved.

## Product vision and commercialization
The [Project Charter](governance/project-charter.md) and [Product Vision](business/product-vision.md) define BOIP as an internal opportunity engine with an explicit independent commercial product option. Separate solutions may also emerge. Commercial readiness requires customer evidence, lawful reuse, viable economics and security; proposed modules and stack are not implemented. See [phase 00B plan](roadmap/phase-00b-business-discovery.md).

## Business research framework
The [research framework](business/business-research-framework.md) connects macro, industry, company, customer and commercial questions to evidence and decisions for both product paths. [Methodologies](business/research-methodologies.md) explain selection and limitations. Reusable templates and the business-research skill support repeatability; synthetic examples are not market evidence. Branch protection is deferred by owner, not enabled.

## Governance review and maintenance
See [phase 00A review](governance/phase-00a-review.md) and [technical debt register](governance/technical-debt.md). The original governance baseline is delivered; enforcement and maintenance gaps remain tracked. The [industry map](business/industry-map.md) introduces sourced Ecuador section taxonomy and national context, with illustrative value-chain questions, not validated opportunities.

## Data source catalog
The [catalog](business/data-sources-catalog.md) documents seven candidate publishers and acquisition gates. SCVS official CSV downloads take precedence over HTML scraping. No ingestion or commercial clearance yet.

## Opportunity discovery
The [framework](business/opportunity-discovery-framework.md) defines versioned weighted scoring, eligibility gates, uncertainty bounds and sensitivity. It prioritizes research, not validated commercial outcomes. The future engine is not implemented.

## Business hypotheses
The [matrix](business/business-hypotheses-matrix.md) records 20 unvalidated hypotheses for both paths with contextual evidence, alternatives and proposed falsifiers. No ranking or customer validation; T007 designs tests.

## Customer discovery
The [framework](business/customer-discovery-framework.md) and [experiment matrix](business/customer-experiment-matrix.md) define buyer interviews, alternatives, manual experiments, pricing, privacy and stage gates for all 20 hypotheses. Proposed thresholds are not calibrated; no outreach or execution authorized.

## Discovery synthesis and strategic profiles
See [T008 report](business/discovery-report.md), [founder profile](business/swing-weighting.md) and [future strategy profile requirements](business/strategy-profiles.md). No commercial validation or phase 01 authorization implied.

## Technical and methodological knowledge
The [expanded standard](governance/engineering-explanation-standard.md) requires proportionate conceptual, mathematical, computational, engineering, business, implementation, validation and learning explanations. Plan and review them with each task; CI does not prove semantic completeness. Historical audit is separate from adoption of the standard.

## Retrospective knowledge audit
See [audit](governance/retrospective-knowledge-audit.md) for expanded foundations and remaining review scope.

## Incremental inspection
Use [inspection protocol](governance/repository-inspection-protocol.md) for bounded, recoverable repository audits.

## Phase 01 first functional increment (merged PR #16)
The owner authorized beginning phase 01 on 2026-12-10. BOIP-P01-T001 introduces a bounded local CSV profiler and synthetic tests; see [BOIP-DOC-025](data/local-csv-profiling.md). This is not a verified real-source ingestion or a database. The DS-001 source rights, privacy, retrieval and schema controls continue to block acquisition. [Project state](context/project-state.md) records the reconciled PR #15 merge and task status; TD-003/005 remain open. T001 merged at `b8d1b3420b8aa6687a6edce671abbbf1de4b5f59`. [T002 documentary research](data/scvs-source-validation.md) closed within documentary scope via PR #17; real acquisition remains blocked.

## Phase 01 synthetic acquisition (T003)
[Specification](data/synthetic-acquisition.md) explains the authorized branch implementation, content identity, event provenance, structural quality, recovery and limitations. T003 merged via PR #18; see project state. No real acquisition or deployment.

## Evidence-based decision gates
[HAEF](governance/engineering-methodology.md#evidence-based-activity-decision-gates) separates lifecycle from activity permission. GO allows approved work with sufficient evidence; CONDITIONAL GO permits only a bounded subset; NO-GO blocks the affected action. Example: synthetic acquisition may be permitted while real acquisition and deployment remain blocked. CI success does not grant merge authority. Record significant decisions in existing task, PR or ADR records and reevaluate when conditions change. See [quality gates](governance/quality-gates.md). No automatic enforcement or measured productivity benefit is claimed.

## Provider-specific execution profile
See the [OpenAI execution profile](governance/execution-profiles/openai.md) for advisory tool allocation, quota recovery and measurement. Provider-specific preferences do not change HAEF mandatory gates or owner authorization.

## Phase 01 relational persistence and quality
T004 synthetic SQLite persistence merged via PR #25. T005 [quality specification](data/synthetic-relational-quality.md) describes the separate read-only validator in scripts/validate_synthetic.py, report units, fixture provenance and bounded inspection. PR #28 merged at 3cf171a5ab7c67185d67e3065aeacb8ae40281fb; T005 is complete within synthetic scope. Run the synthetic regression suite with `python3 -m unittest discover -s tests -p 'test_validate_synthetic.py'`. Use an authorized, trusted, quiescent workspace outside Git; no repair or real-source quality claim. See project state for acceptance evidence.
