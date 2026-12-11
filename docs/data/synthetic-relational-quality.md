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

## Refined decisions — 2026-12-11
Primary references consulted: [SQLite URI filenames, section 3.3](https://www.sqlite.org/uri.html#recognized_query_parameters), [PRAGMA reference](https://www.sqlite.org/pragma.html), [WAL overview and read-only constraints](https://www.sqlite.org/wal.html). URI mode=ro prevents ordinary database writes; immutable and nolock bypass protections and are excluded. WAL can require sidecar creation even for read-only access. For this increment require quiescent database and acquisition files, reject existing -wal/-shm/-journal sidecars before opening, reject non-delete journal mode, never checkpoint or change journal mode. Use escaped Path.as_uri(), uri=True, query_only=ON and one read transaction. No ATTACH. Test file bytes and directory entries before/after; no claim of unchanged access timestamps or hostile concurrent mutation. Operational errors fail closed.

Report v1: {version:1, overall:"PASS|FAIL|ERROR", rules:[{id,status,evaluated,failed,failure_fraction}], unpersisted_accepted_events:integer|null, error_code:string|null}. Rule order Q01–Q08. Counts are nonnegative integers or null when not evaluated; fraction null for zero or unknown denominator. Q01/Q02/Q03 each one composite predicate, Q04 one unit per persisted row across three tables, Q05 per event, Q06 per snapshot, Q07 per snapshot (exact row-set comparison, not row error fraction), Q08 per snapshot (at least one event and complete expected lineage). Earlier row-level metric is illustrative only. No raw manifest or exception strings in report. Any operational error yields ERROR; any mandatory FAIL yields FAIL unless ERROR; otherwise any NOT_EVALUATED yields ERROR. Dependent rules not evaluated after invalid schema. Missing database, denied authorization and unsupported journal state are ERROR, not quality failures.

Proposed conservative pilot limits: database 16 MiB, 1000 acquisition directory entries total, 1000 persisted events, 2 snapshots, 6 rows for a passing database. Reject over-limit input as ERROR, not a partial PASS. Count directory entries before T003 inspection; T003 per-file bounds still apply. Use bounded iteration, SQLite progress handler with explicit instruction budget and bounded busy timeout; no hard wall-clock or total memory guarantee. Complexity depends on database pages, index checks, acquisition bytes and entries; avoid repeated full workspace inspection per event. Limits are design choices, not measured capacity. Validate report units, sidecar rejection, URI escaping, empty input, deterministic output and unchanged database bytes in CI. Implementation remains pending approval.

## Specification review corrections
S01: reject WAL before SQLite opens the file: read the first 100 bytes of the existing regular database file, require SQLite format 3 signature and header read/write version bytes at offsets 18 and 19 both equal to 1. Reject unsupported or truncated header as ERROR; retain journal-mode verification and sidecar preflight. This is a conservative format gate, not a corruption diagnosis. Reference: https://www.sqlite.org/fileformat.html#the_database_header (verified 2026-12-11, sections 1.3 and 1.3.3; version 1 denotes rollback journalling, not specifically DELETE mode).
S02: aggregation precedence is operational ERROR first, then any evaluated mandatory FAIL, then NOT_EVALUATED without a preceding failure as ERROR, otherwise PASS. Invalid schema therefore produces FAIL with dependent rules NOT_EVALUATED. Empty populations fail Q03; zero-unit dependent rules are NOT_EVALUATED, never PASS by vacuity.
S03: use a 1000-entry bounded traversal without following symlinks; reject symlinks and nonregular acquisition files. Proposed aggregate inspected file budget 64 MiB, busy timeout 1000 ms and progress callback every 1000 VM instructions with 1000 callbacks maximum. These are pilot policies, not performance guarantees. Enforce bounds before invoking T003 inspection; trusted quiescent workspace remains required.
S04: Q06 checks both stored metadata and actual snapshot bytes against built-in fixtures; Q07 compares exact tuples including text storage class; Q05 compares canonical manifest and event identity. Q08 checks each snapshot has a referencing event and its expected rows; no requirement to import every accepted acquisition event.

## Design acceptance evidence matrix
K01/Q01–Q08: rule contract and negative cases; K02/S01: header and read-only URI, WAL and sidecar rejection; K03/Q02: separate integrity and FK checks; K04/Q04/Q08: composite uniqueness and anti-join; K05/Q07: exact fixture tuples and storage classes; K06/Q05/Q06: manifest and digest comparison, not authenticity; K07: 1 failed snapshot / 2 evaluated = 0.5, zero denominator null; K08/S02: deterministic rule order and fail-closed precedence; K09/S03: bounded input and instruction budget, no wall-clock guarantee; K10: regression tests and exact CI revision. All ten groups have design destinations; implementation examples, test results and final knowledge acceptance remain pending. No independent reviewer claimed.

## Final planning clarification
S05: two distinct snapshots and six rows are maximum valid fixture cardinalities, not processing cutoffs. Evaluate invalid extra snapshots and rows as quality failures within hard processing ceilings of 1000 snapshots and 10000 rows; retain the 1000 event ceiling. Exceeding a processing ceiling yields ERROR, not PASS or a partial quality result. Test extra invalid rows below the ceiling and separately test ceiling exhaustion. These ceilings are conservative pilot choices subject to measured review. Q07 compares snapshot-level sets, not individual-row failure fractions. Design acceptance is distinct from implementation acceptance; owner approval is required before coding. Earlier conflicting wording is superseded by S01–S05.
