---
id: BOIP-DOC-028
title: Synthetic relational persistence
version: 0.2.0
status: approved
type: specification
owner: repository-maintainer
---
# Synthetic relational persistence — BOIP-P01-T004

Status: approved; version 0.2.0; owner: repository-maintainer. Task #24. Base d6a732055c25f1b480d81bf6f1b020c7c195590b.

## Decision and scope
Owner approved SQLite first; PostgreSQL is a future alternative triggered by measured contention, latency, remote access or availability needs. CSV alone cannot enforce relational integrity. SQLite via Python standard library avoids new dependencies and services. No automatic migration claim. Synthetic fixtures only; no real data, network, deployment or merge authorization.

## Contract and design
Consume one accepted T003 event in a trusted workspace with quiescent acquisition files outside Git. Require explicit synthetic authorization, canonical event identifier, validated manifest and report, and snapshot bytes matching a built-in fixture and manifest digest. Parse the same verified bytes. Store snapshot identity (resource, SHA-256), event identity (UUID), canonical manifest provenance and rows keyed by snapshot, entity_id and period. Preserve amount as text; no financial arithmetic. Foreign keys enabled on each importer connection; external connections must enable them independently. Use parameterized SQL and a single transaction for schema and import. Reject incompatible schema and conflicting existing content; replay identical event is a no-op. Distinct events referencing identical bytes share rows. Changed snapshots retain history. No automatic deletion.

## Acceptance and plan
1. Reconcile T003 and execution profile context.
2. Implement bounded importer and relational schema.
3. Test baseline, repeated event, distinct events with same bytes, changed snapshot, denial, corrupt input, conflicting persisted content, rollback, foreign keys and Git workspace rejection.
4. Add CI coverage, inspect exact revision logs and diff, record semantic review and request owner merge approval.

## Knowledge and limitations
Content identity differs from event identity; composite primary keys enforce uniqueness and foreign keys enforce lineage. Atomic transactions prevent partial logical imports. With E events, U unique snapshots and R rows per fixture, expected row count is U*R, not E*R. Baseline twice and changed once yields 3 events, 2 snapshots and 6 rows. SQL joins recover event-to-row lineage. Each import scans the workspace via T003 inspection: cost depends on event count, total inspected bytes and directory inventory, plus SQLite foreign-key checks and indexed lookups. Repeated imports may incur quadratic aggregate inspection work as event count grows. Fixture parsing alone is bounded by built-in fixture size. No throughput benchmark or global resource bound. SQLite serializes writers; no production authentication, hostile filesystem defense, global quota or disaster recovery claim. T003 E01–E10 and TD-003/005 remain unresolved. Learning evidence is implementation, queries and tests, not demonstrated mastery. Business value is reproducible future analysis, not revenue or validated demand.

## Execution profile
OpenAI profile applies; zero incremental spend. Record quota measurements only when observed, otherwise unknown. No automatic merge.
 
## Semantic review rework
R01: disclose workspace-wide inspection cost. R02: clarify connection-local foreign-key enforcement. R03: add corrupt manifest, corrupt profile and rehashed nonfixture rejection tests. R04: remove unused imports. Final CI and semantic acceptance pending. Concurrent import test covers stable acquisition files, not concurrent acquisition or hostile mutation. Quota attribution and measured productivity remain unknown.

## Knowledge inventory (retrospective completion)
Canonical destination: this specification, [implementation](../../scripts/persist_synthetic.py), [tests](../../scripts/test_persist_synthetic.py), and linked policies. Dimensions C conceptual, M mathematical, A computational, E engineering, B business, I implementation, V validation, L learning. The following records identify applicable dimensions and evidence; final review remains pending. M is not applicable except K03, K05, K07 and K12 because the other items concern qualitative contracts, not quantitative models. B is shared across all items: reproducible analyst inputs, not demonstrated commercial returns. L is shared: practice transferable relational design, provenance and testing; mastery not assessed.

| ID | Applicable dimensions (plus shared B/L) | Explanation and evidence |
|---|---|---|
| K01 | C A E I V | SQLite embedded local storage, no server or new dependency; CSV lacks enforced relational constraints; PostgreSQL deferred. Schema and baseline test. |
| K02 | C A E I V | One snapshot to many events and rows; three tables in SCHEMA; lineage test. |
| K03 | C M A E I V | Composite key is a tuple; uniqueness applies to the whole tuple, not individual columns. Baseline and changed test. |
| K04 | C A E I V | Foreign keys require a parent snapshot; connection-local enforcement; foreign-key violation test. |
| K05 | C M A E I V | SHA-256 maps bytes to a 256-bit digest; 64 hexadecimal characters, not proof of authenticity or collision impossibility. Corruption and rehashed nonfixture tests. |
| K06 | C A E I V | T003 generates UUID event identity; importer checks lowercase 32-hex syntax and accepted inventory, not independently UUID version. Distinct event test. |
| K07 | C M A E I V | Replay leaves logical state unchanged: F(F(S,e),e)=F(S,e) for accepted unchanged event e and consistent state S. Baseline replay test. |
| K08 | C A E I V | BEGIN IMMEDIATE serializes writers; schema and inserts commit together or rollback on exception. Rollback test; no power-loss certification. |
| K09 | C A E I V | Four workers replay nine requests over three events with frozen acquisition files; three inserts expected. Concurrent replay test, not throughput evidence. |
| K10 | C A E I V | Join event to rows using resource and digest; lineage test and example below. |
| K11 | C A E I V | SQL placeholders separate values from SQL syntax; fixed schema statements; inspect implementation, not a general security audit. |
| K12 | C M A E I V | With U distinct fixtures each containing R rows, rows=U*R; E events may exceed U. Repeated full scans can sum 1+...+E=E(E+1)/2 inspections under growing event count and constant per-event cost. Actual bytes and database checks also matter. No measured latency. |
| K13 | C A E I V | Measure contention, latency and remote access/availability needs before migration; no row-count threshold or automatic migration. Owner decision, no benchmark. |
| K14 | C A E I V | Matching hashes are integrity evidence, not authenticated origin. Built-in byte allowlist is an additional boundary; negative tests. |
| K15 | C E I V | [OpenAI profile](../governance/execution-profiles/openai.md); provider-specific assumptions require profile selection. Quota attribution unknown; no paid services introduced. |

## Reproduction and lineage
From repository root, with Python 3 and its sqlite3 module:
```sh
python3 -m unittest discover -s scripts -p 'test_persist_synthetic.py'
```
The tests create temporary workspaces outside Git. The API is persist(workspace, event_id, authorized=True); only use accepted T003 synthetic events. A successful return includes event_id, sha256, inserted and row_count. Failed transactions roll back logical changes; an empty database file may remain. Do not delete existing data to recover.

```sql
SELECT r.entity_id, r.period, r.amount
FROM acquisition_events e
JOIN snapshot_rows r
  ON e.resource_id=r.resource_id AND e.sha256=r.sha256
WHERE e.event_id=?
ORDER BY r.entity_id;
```
Bind the baseline event ID. Expected tuples: (SYN-001,2025,100.00), (SYN-002,2025,0.00), (SYN-003,2025,-25.50), all text. Two distinct baseline events and one changed event give 3 events, 2 snapshots and 6 rows; replay adds none. Amounts are not rounded or aggregated.

## Evidence and boundaries
[CI 48785849627](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48785849627) verified predecessor af02364b6a0cb88a4c96c56aa9109f74a079f6eb: 19 governance, 17 CSV, 19 acquisition and 14 persistence tests passed, plus naming and structural checks. New documentation revision requires fresh CI. T003 inspection checks report integrity and selected metadata, not all report semantics. Database checks cover schema, foreign keys and selected snapshot/event content, not exhaustive corruption detection. Trusted filesystem required. No external reference was newly consulted; local implementation and tests are the evidence for bounded behavior, not independent certification. Historical reference gaps remain outside scope. Inventory completed retrospectively, not claimed as preimplementation evidence. Owner review and merge remain reserved.

## Additional semantic finding R05
SQL LIKE treats underscore as a wildcard, so the previous schema filter could ignore an unrelated table named sqliteX. Use GLOB with a literal underscore to exclude only the reserved sqlite_ prefix. Regression test test_incompatible_sqlite_prefix requires rejection. This is a scoped correctness correction, not a change to acceptance criteria. CI 48804958069 passed all 69 tests at predecessor 004754e844cc46cb865226374a4a93b78f7b217d; new revision requires fresh CI. The owner authorized correcting the last commit subject only: ecc984264e60d876fa1ce499864e7a776a6d3025 replaced by 004754e844cc46cb865226374a4a93b78f7b217d with identical tree and parent, using expected-head ref update. PR #25 preserved; no merge.

## Post-merge reconciliation
PR #25 merged at 96961accc25f4498e3dbf8d2a6fb86c37c03bf50, accepted HEAD 647410babdfb80fc87ead7867c507f5388400264. Final CI 48806827982 passed 70 tests (19+17+19+15), structural and naming checks. [Scoped agent acceptance](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/pull/25#issuecomment-7624243549) resolves R01–R05 and K01–K15 within synthetic scope; earlier pending wording is historical. Owner authorized conditional merge; identical tree and parents verified. No independent review or real-source approval claimed.
