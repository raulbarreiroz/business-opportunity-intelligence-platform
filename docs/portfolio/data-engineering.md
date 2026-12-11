---
id: BOIP-DOC-033
title: Data engineering portfolio evidence
version: 1.0.0
status: proposed
type: specification
owner: repository-maintainer
---
# Portfolio case — reproducible synthetic financial data
Issue #38, BOIP-GOV-010. Problem: revisions and missing values can distort business analysis. Approach: explicit snapshot digest, integer cents, unique fact grain, foreign keys, transactional persistence, exact replay and read validation. Run python3 scripts/portfolio_demo.py from root. Expected baseline and revision each contain 18 observations, distinct digests, replay identical digest. These are synthetic test results, not market findings.
```mermaid
erDiagram
 SNAPSHOTS ||--o{ FACTS : identifies
 ENTITIES ||--o{ FACTS : identifies
 SECTORS ||--o{ FACTS : classifies
```
Fact grain: snapshot, entity, fiscal year, statement scope; sector version/code is a composite foreign key. Separate generic and financial schemas. See FIN-SYN-v1 specification for full constraints.
Evidence: PR35 CI231 117 tests; PR37 merged at cdce63a74b3e1f469c675eb49b02cd2eaf7dfb0f; CI235 124 tests. Demo includes baseline and revision metrics. No throughput, savings or customer impact measured.
Publication gates: review repository visibility, full history for secrets and personal data, third-party rights, license and attribution before changing visibility or publishing a release. No clearance claimed. Do not expose real source files. Current demo is local and synthetic.
Portfolio narrative: Data Engineer — designed reproducible Python/SQLite data contracts, snapshot lineage, quality gates and regression CI. Data Analyst — metrics integrated, dashboard planned. Forward Deployed Developer — requirements and engineering evidence only; customer validation and deployment pending.
PF-01–05 draft deliverables; PF-06 audit pending; PF-07 external profile publication pending; PF-08–10 depend on dashboard and validated deployment. No paid services.
