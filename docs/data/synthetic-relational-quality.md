---
id: BOIP-DOC-029
title: Synthetic relational quality
version: 0.1.0
status: proposed
type: specification
owner: repository-maintainer
---
# BOIP-P01-T005 — Synthetic relational quality

Issue #26. Base 96961accc25f4498e3dbf8d2a6fb86c37c03bf50. Discovery and planning only; implementation requires owner approval.

## Sufficiency assessment
| Dimension | Evidence or limitation |
|---|---|
| Objective | Independent read-only validation of persisted synthetic data |
| Context | T001–T004 merged; T004 reconciliation in this branch |
| Scope | Existing SQLite v1 and built-in fixtures only |
| Inputs | Trusted quiescent workspace, existing database and accepted acquisition events |
| Outputs | Deterministic structured report with per-rule status and counts |
| Dependencies | Python standard library, existing acquisition and persistence contracts |
| Architecture | Separate validator; no importer changes |
| Security | Explicit authorization, no network, no database creation or repair |
| Cost | No additional paid services |
| Acceptance | Rules and negative tests below |
| Knowledge | Inventory below; implementation evidence pending |
| Authority | Discovery authorized; implementation and merge reserved |

## Alternatives
A: importer-only checks: insufficient for independent retrospective inspection.
B: standalone Python validator using SQLite queries and fixture comparison: recommended, no new dependency, explicit boundaries.
C: external quality framework: defer until rule volume or integration needs justify dependency and operational cost.
D: PostgreSQL migration: no measured need; defer.

## Proposed contract
Open existing database read-only using SQLite URI mode=ro; reject missing database, symlink and Git workspace. Require explicit synthetic authorization. Use one read transaction, stable trusted acquisition files, no repair or schema migration. Read-only means no logical database writes; SQLite sidecar behavior must be assessed and documented before implementation. No hostile filesystem guarantee. Validate schema before querying. Report PASS, FAIL or NOT_EVALUATED per rule; operational errors must never become PASS. Overall PASS requires every mandatory rule PASS. Empty database is not positive evidence.

| Rule | Requirement |
|---|---|
| Q01 | Schema version and exact expected schema |
| Q02 | SQLite integrity and foreign-key checks |
| Q03 | Nonempty event and snapshot population |
| Q04 | Required values and composite-key uniqueness |
| Q05 | Each persisted event corresponds to accepted T003 manifest and canonical provenance |
| Q06 | Each snapshot matches allowed fixture digest and byte count |
| Q07 | Exact row set and text amounts match verified fixture |
| Q08 | No unreferenced persisted snapshot; event-to-row lineage complete |

Unpersisted accepted acquisition events are reported separately, not automatically a defect: T004 imports selected events. No economic truth, freshness SLA, completeness of real-world coverage or financial arithmetic asserted.

## Metrics
For a rule with N evaluated units and F failed units, failure fraction F/N for N>0, otherwise null. Counts use rule-specific units, not a combined score. Example: 1 mismatched row among 6 evaluated rows yields 1/6; a mandatory failure still fails overall. No weighted compensation. Deterministic ordering, no timestamps in comparable report payload. Do not publish raw manifest secrets.

## Knowledge inventory (proposed)
K01 quality dimensions and contracts; K02 read-only transactions and SQLite URI; K03 integrity_check and foreign_key_check; K04 relational invariants and anti-joins; K05 set equality and text preservation; K06 provenance and digest boundaries; K07 failure fractions and undefined denominator; K08 deterministic reports and fail-closed aggregation; K09 complexity and boundedness; K10 negative testing and evidence. Conceptual, computational, engineering, implementation and validation dimensions apply to each; mathematical dimension applies to K04/K05/K07/K09, otherwise justify N/A. Business relevance: trustworthy future analyst inputs, not validated revenue. Learning: transferable SQL diagnostics, not demonstrated mastery. Expand each item with primary references actually consulted, examples and exact test evidence before readiness.

## Implementation plan
1. Review SQLite read-only and transaction semantics against primary documentation; resolve sidecar boundary and error contract.
2. Define report schema, rule units and deterministic ordering; specify resource bounds and limitations.
3. Implement separate validator and tests after approval.
4. Test valid baseline/replay/changed, empty/missing/incompatible database, corrupt rows, orphan snapshot, broken FK, missing or altered provenance, denied authorization, no logical mutation and operational errors.
5. Add CI without weakening existing checks; inspect exact revision logs and diff; record semantic and knowledge acceptance.
6. Request owner merge approval only after readiness.

No real acquisition, deployment, paid services or automatic merge. TD-003/005 and E01–E10 remain open.
