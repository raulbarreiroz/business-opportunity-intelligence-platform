---
id: BOIP-DOC-004
title: BOIP Product Vision and Commercialization Options
version: 1.1.0
status: proposed
type: product-vision
owner: repository-maintainer
---
# Product vision
## What, why and for whom
BOIP (Business Opportunity Intelligence Platform) is intended to transform business data and qualitative research into actionable, evidence-linked hypotheses. Initial user: the project owner as researcher and engineer. Candidate external users: entrepreneurs, consultants, analysts, SMEs and business development teams; these segments are hypotheses, not validated customers.
## Two complementary product paths
| Path | Value proposition | Outcome |
|---|---|---|
| A: BOIP as an independent commercial product | Help external users investigate industries, compare companies, identify signals and manage opportunity validation | Potential subscription, paid reports, licensing or research service |
| B: BOIP as an internal opportunity engine | Identify and validate specific customer problems and build targeted solutions | Separate software, AI automation, data service or other validated business |
Both paths can coexist. Path A does not require Path B to succeed; Path B does not require selling BOIP. BOIP may remain internal if external demand or economics are weak. The owner decides based on evidence, not technology preference.
## Conceptual capabilities
| Module | Purpose |
|---|---|
| Overview | Economic and business indicators with coverage and limitations |
| Industries | Sector comparisons, trends and value chains |
| Companies | Search and company profiles with provenance |
| Financial Analysis | Reproducible ratios, benchmarks and denominators |
| Opportunities | Signals, hypotheses, evidence and prioritization |
| Validation | Customer research, experiments and decisions |
| AI Copilot | Evidence-grounded interpretation and controlled queries |
| Data Catalog | Source rights, freshness, quality and lineage |
| Reports | Reproducible decision-oriented outputs |
All modules are proposed, not implemented. Financial distress or growth is a signal, not proof of customer need. AI is optional and must be evaluated.
## Conceptual architecture
```mermaid
flowchart TD
  A[Candidate public sources] --> B[Data engineering and quality]
  B --> C[Business intelligence]
  C --> D[Opportunity intelligence]
  E[Customer research] --> D
  D --> F[Internal research interface]
  D --> G[Optional evaluated AI assistance]
  G --> F
  F --> H[Commercial BOIP experiments]
  F --> I[Separate solution experiments]
```
Candidate sources include SUPERCIAS, SRI, INEC, BCE and SERCOP; access, terms and commercial reuse rights remain unverified. Python, SQL, PostgreSQL and Jupyter are data candidates; FastAPI, Next.js, TypeScript, Tailwind, shadcn/ui, ECharts, Pytest, Playwright and Docker are later candidates, not approved dependencies. MCP only if justified. GitHub Actions currently supports repository governance, not data pipelines or deployment.
## Progressive delivery and commercial readiness
1. Internal discovery: research framework, source catalog, hypothesis tracking; manual work is acceptable.
2. Data foundation and BI: lawful reproducible ingestion, quality, sector/company analysis; use notebooks or a minimal interface before committing to a full web application.
3. Opportunity intelligence: evidence-linked hypotheses, scoring rationale, qualitative research and validation workflow.
4. Commercial discovery for BOIP itself: identify buyer, job-to-be-done, current alternatives, frequency, measurable benefit, acquisition channel and willingness to pay. Test interviews, manual reports, demonstrations and pilot offers before investing in SaaS.
5. Product decision: compare internal-only, independent commercial BOIP, separate solutions, or both. Record evidence, alternatives, economics, risks and owner approval. Rejected or inconclusive hypotheses do not justify expansion.
6. If justified, build a bounded external pilot and measure actual usage, repeat use, value, willingness to pay and support effort. Define thresholds before experiments. No invented conversion or retention targets.
7. Commercial release only after verifying source redistribution rights, privacy, security, reliability, onboarding, accessibility, support, billing/tax obligations, operating costs and viable unit economics. Multi-tenancy, authentication, authorization, tenant isolation, audit logs, backups and billing are conditional requirements, not current features. No paid services without explicit approval.
## Business models and differentiation
Test subscription tiers, one-off reports, research-as-a-service, enterprise licensing or a hybrid. Pricing is unknown; compare buyer value, acquisition cost, data/model/hosting cost, support effort and gross margin. Prefer manual or low-cost experiments initially. Potential differentiation: Ecuador-specific coverage, transparent provenance, reproducible analytics, integrated hypothesis-to-validation workflow and domain knowledge. These are proposed advantages, not proven competitive moats.
## Commercial data and repository strategy
Public availability does not establish commercial reuse rights. Track source terms, attribution, redistribution and retention restrictions before ingestion or sale. Keep private interviews, customer data, credentials and restricted datasets outside the public repository. Review licensing, intellectual property and whether a separate commercial repository or service is needed before external release; no license or repository split is decided here.
## Evidence and decision gates
Record source/date/limitations, interview evidence without personal identifiers, experiment design, outcome, willingness to pay, cost model and decision. Use [charter](../governance/project-charter.md) objectives and [roadmap](../roadmap/roadmap.md). No market research, data ingestion, application, pilot, revenue or product-market fit is claimed. The vision is owner-directed planning, not external market evidence.

## Candidate technology and commercial tradeoffs
Python supports data processing, SQL declarative relational queries, PostgreSQL relational constraints and transactions, and Jupyter exploratory reproducible analysis when execution order and inputs are controlled. A notebook or manual report avoids premature web infrastructure; FastAPI would expose typed API interfaces, Next.js and TypeScript support a web interface, Tailwind and shadcn/ui styling and components, and ECharts interactive charts. Pytest and Playwright would test Python behavior and browser workflows respectively; Docker could package runtime dependencies. MCP would standardize selected tool interfaces only if integration needs justify its security and operational overhead. None is an approved dependency or implemented architecture. Compare simpler scripts, SQL views and static reports before adding services. Subscription requires repeat value and ongoing support; one-off reports test discrete demand; research services trade scalability for direct learning; licensing adds contractual and rights obligations. Compare contribution after delivery costs and owner time using the customer discovery framework, not hypothetical revenue alone. Selection requires validated requirements, zero-budget feasibility and an approved decision record.
