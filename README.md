# Business Opportunity Intelligence Platform (BOIP)

An evolving engineering portfolio for evidence-driven business opportunity discovery. The current implementation demonstrates reproducible synthetic data engineering, not real Ecuadorian market findings.

## What works today
- Local CSV profiling, deterministic synthetic acquisition and SHA-256 provenance.
- SQLite persistence with transactional replay, revision isolation and relational quality checks.
- Exact analytical transformations and FIN-SYN-v1 financial fixtures (six entities, three years, two synthetic sectors).
- Automated governance and regression checks: [117 passing tests at the integrated PR #35 revision](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48865688845).

Financial metrics are integrated via [PR #37](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/pull/37), with [124 passing tests](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48867447114). Dashboard, real-source ingestion and user deployment are not delivered.

## Architecture
```mermaid
flowchart LR
 A[Synthetic CSV] --> B[Acquisition and digest]
 B --> C[SQLite persistence]
 C --> D[Quality validation]
 D --> E[Exact transformations]
 F[FIN-SYN-v1 fixtures] --> G[Separate financial SQLite]
 G --> H[Validated financial read]
 H --> I[Metric engine]
 I -. planned .-> J[Dashboard]
```
The generic and financial databases are separate contracts, not a migration.

## Quick start
Python 3 with SQLite support; no external packages or network required for the demo.
From the repository root run:
```sh
python3 scripts/portfolio_demo.py
python3 -m unittest discover -s tests -p 'test_financial_synthetic.py'
python3 -m unittest discover -s tests -p 'test_financial_metrics.py'
python3 -m unittest discover -s tests -p 'test_portfolio_demo.py'
```
The demo creates a temporary synthetic workspace, persists two revisions and prints validated JSON evidence and financial metrics; the workspace is removed on exit. See [engineering case study](docs/portfolio/data-engineering.md).

## Evidence and boundaries
[Financial contract](docs/data/synthetic-financial-contract.md) · [Quality](docs/data/synthetic-relational-quality.md) · [Project state](docs/context/project-state.md) · [Roadmap](docs/roadmap/roadmap.md) · [Handbook](docs/PROJECT_HANDBOOK.md) · [Documentation index](docs/README.md) · [Workflow](docs/governance/development-workflow.md) · [Methodology](docs/governance/engineering-methodology.md) · [Contributing](CONTRIBUTING.md) · [Agent instructions](AGENTS.md)

Synthetic data only. No official SCVS metric equivalence, commercial rights, real customer impact, production deployment or performance benchmark is claimed. Repository is already public; external promotion and reuse clearance remain subject to the [publication audit](docs/portfolio/publication-audit.md). No open-source license is asserted.
