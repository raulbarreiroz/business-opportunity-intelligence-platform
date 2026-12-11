---
id: BOIP-DOC-029
title: Synthetic relational quality
version: 0.2.3
status: approved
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


## Implementation knowledge and validation record

The owner authorized implementation in PR #28; merge remains separately reserved. This section supersedes planning-only statements above. Status remains proposed until exact-revision acceptance. Evidence below identifies implemented mechanisms and regression cases, not successful executions.

Primary references consulted on 2026-12-11: [Python sqlite3](https://docs.python.org/3/library/sqlite3.html) (connection, cursor and transaction interfaces); [SQLite URI](https://www.sqlite.org/uri.html) (read-only mode and escaping); [SQLite PRAGMA](https://www.sqlite.org/pragma.html) (engine diagnostics); [SQLite file format](https://www.sqlite.org/fileformat.html) (header and schema); [SQLite WAL](https://www.sqlite.org/wal.html) (sidecar constraints). Project-specific authority: T003 acquisition contract, T004 SCHEMA in scripts/persist_synthetic.py, and S01–S05 above.

| Knowledge | Concept and computational implementation | Mathematics and units | Engineering choice and validation evidence | Business relevance and learning objective |
|---|---|---|---|---|
| K01 | Contract quality is distinct from economic truth. validate() emits ordered Q01–Q08 and compares user_version and schema SQL to SCHEMA. | N/A: categorical schema predicate, no numerical model. | Exact schema instead of permissive column checks; test_schema, test_empty. | Prevent incompatible analyst inputs; learn explicit data contracts. |
| K02 | preflight checks signature, header versions, sidecars and path; escaped URI mode=ro, query_only, BEGIN and close. | N/A: access and transaction semantics, not a metric. | Reject WAL rather than checkpoint or bypass locking; test_wal_header, test_sidecar, test_symlink, test_nested_git, test_valid_replay_changed_and_read_only. | Preserve source evidence; learn read-only transaction boundaries. |
| K03 | Q02 combines integrity_check and foreign_key_check; structural integrity alone does not establish referential integrity. | N/A: composite Boolean diagnostic, not a statistical measure. | Both diagnostics rather than integrity alone; test_foreign_key. | Avoid misleading joins; learn separate structural and relational diagnostics. |
| K04 | Q04 counts keys per table and checks required fields; Q08 tests membership in referenced snapshot identities. | For key k, count(k)=1; orphan set S minus projected event keys must be empty. Units: persisted rows or snapshots, respectively. | Python dictionaries and sets instead of repeated SQL anti-joins; test_empty_mandatory_value, test_orphan_snapshot. | Prevent duplicate and unlinked records; learn key invariants and anti-joins. |
| K05 | Q07 groups tuples by snapshot and compares sorted expected and actual tuples, requiring str values. | Sorted actual tuples = sorted expected tuples, including multiplicity; one unit per snapshot. Example: extra tuple makes that snapshot fail. | Exact comparison instead of numeric coercion or row counts; test_extra_row, test_corrupt_rows, test_blob. | Preserve source representations; learn equality versus aggregate checks. |
| K06 | Q05 compares accepted event identity and canonical JSON; Q06 maps digest to allowed fixture and compares actual bytes and integer byte count. | N/A: digest identity and byte equality, not a probability or authenticity estimate. | Allowlist plus byte comparison rather than trusting stored checksum alone; test_provenance, test_missing_manifest, test_changed_snapshot_bytes. | Trace analyst inputs to evidence; learn provenance versus authenticity. |
| K07 | record() counts evaluated and failed predicates. | f=F/N for N>0, null otherwise; 1/2=0.5, 0/0 undefined. Dimensionless fraction; Q07 unit is snapshot. | No weighted compensation; test_zero_denominator, test_mixed_fraction. | Interpret quality metrics without hiding failure; learn denominator semantics. |
| K08 | Fixed report fields and rule order; operational exceptions retain ERROR; FAIL precedes incomplete evaluation. | N/A: categorical precedence, not numerical ranking. | Fail closed instead of default PASS; test_missing_denied, test_empty, test_schema, repeated report equality. | Avoid false readiness; learn deterministic error contracts. |
| K09 | preflight bounds entries and bytes including SQLite; bounded fetchmany(limit+1); progress callback and connection timeout. | E<=1000 entries, B<=64*1024^2 bytes, DB<=16*1024^2 bytes; S<=1000, A<=1000, R<=10000 records. Grouping expected O(S+A+R), sorting worst-case O(R log R); traversal O(E), engine diagnostics depend on pages and indexes. | Reject over-budget rather than truncate; test_limit, test_entry_limit, test_aggregate_includes_database, test_relational_processing_ceilings. No absolute runtime or memory guarantee. | Bound pilot resource exposure; learn limits versus measured capacity. |
| K10 | Negative tests create isolated temporary databases and mutate only test fixtures. | N/A: deterministic regression cases, not a statistical sample. | Test exact limits and limit+1; compare file bytes and directory entries; CI retains existing suites. | Reduce regression risk; learn reproducible evidence and exact revision verification. |

### Acceptance evidence and limitations

R03: the three relational populations are independently bounded. At the ceiling, deliberately invalid populations must yield FAIL; one additional record must yield ERROR/LIMIT. The regression method test_relational_processing_ceilings covers all six scenarios. The two valid fixtures and six valid rows are not resource ceilings.

R06: K01–K10 now identify conceptual, computational, mathematical (or justified N/A), engineering, implementation, validation, business and learning dimensions. References and named regression cases are traceable; execution results and independent review are not asserted. Exact HEAD CI logs, semantic review and owner merge approval remain required. TD-003/005 and E01–E10 remain open.


## Scoped semantic and documentary review — 2026-12-11

Reviewer: implementation agent (self-review, not independent). Reviewed revision d4734e81cf708329685e550f21740f380c433a51; validator blob 664a09b27a154a2d72652a08d825847a7fee1e36; test blob 19e7ef531432dfcdc38f6f61606d5db0808ec206. CI #200 at 0292572e40cbca709d93407ece6b8b130752b2eb: inspected logs, 97 tests passed (19/17/19/15/27), no ResourceWarning in inspected logs. CI #201 at reviewed revision reports success. Final review-record revision requires its own CI.

| Criterion | Review finding | Disposition |
|---|---|---|
| Q01 | Exact non-internal schema SQL and user_version; test_schema | Pass |
| Q02 | integrity_check and foreign_key_check separately evaluated; test_foreign_key | Pass |
| Q03 | Both snapshots and events required; test_empty | Pass |
| Q04 | Required values and key multiplicity across three populations; test_empty_mandatory_value | Pass |
| Q05 | Accepted T003 identity, digest and canonical JSON; test_provenance, test_missing_manifest, test_altered_manifest_and_failure_immutability | Pass |
| Q06 | Allowlisted digest, actual bytes and integer length; test_changed_snapshot_bytes | Pass |
| Q07 | Exact sorted text tuples per snapshot; test_extra_row, test_blob, test_mixed_fraction | Pass within snapshot population; orphan rows separately fail Q02 |
| Q08 | Expected rows and referencing event for each snapshot; test_orphan_snapshot | Pass within specified snapshot-level unit |
| S01 | Header and sidecars checked before read-only connection; delete mode, query_only, BEGIN; WAL and URI regression cases | Pass within trusted quiescent boundary |
| S02 | ERROR initialization and exception paths, FAIL precedence, zero-unit null fraction; test_zero_denominator | Pass |
| S03 | Entry and aggregate byte limits, database size, timeout and progress handler present; nested symlink and FIFO tests | Conditional: ancestor symlink path components are resolved before inspection; clarify or reject them before readiness |
| S04 | Q05–Q08 checks as above; unpersisted accepted events separately counted | Pass |
| S05 | Independent fetchmany ceilings; six boundary scenarios in test_relational_processing_ceilings | Pass |

Documentary review: K01–K10 matrix covers all eight dimensions at pilot depth, with mathematical N/A rationales. K07 example independently recomputed: one failed snapshot out of two is 0.5, dimensionless; zero denominator undefined. K09 limits are policy, not benchmark. Primary source pages reopened on 2026-12-11: Python Software Foundation, sqlite3 reference (connect, cursor, progress handler and transaction interfaces); SQLite project, URI filenames section 3, PRAGMA statements, Database File Format section 1.3, WAL sections 1 and 5. These are living references, not evidence of the runner's exact library version. Reproduction: from repository root run python3 -m unittest discover -s tests -p 'test_validate_synthetic.py'. Inputs are generated temporary synthetic fixtures; expected outputs are report v1 PASS/FAIL/ERROR. No real-data or commercial inference. K02/K09 remain conditional on S03 path clarification and final evidence. No independent review or merge approval claimed.

Disposition: B and C review records formalized; readiness remains NO-GO pending S03 resolution, final diff and exact revision CI inspection. TD-003/005 and E01–E10 remain open.


## S03 functional closure and K02/K09 revalidation

The conditional S03 finding above is resolved by commit a461376064cbcd205bdec3e8ebc87a41d313ef6d and regression commit d869861c1fd214ef2cce059305c37585830ee003. Lexical absolute path components are checked for symlinks before resolve(), including the tested alias containing a parent traversal. The trusted quiescent filesystem assumption remains; no race-free hostile filesystem guarantee.

[CI #204](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48837748741), job 150169023099: inspected checkout log confirms merge-test revision c42abba6d84f103214ca6a6e621c41b064809b52 combining HEAD d869861c1fd214ef2cce059305c37585830ee003 and base 061e698a497417fd178892723412658091787067. All 98 tests passed (19 governance, 17 CSV, 19 acquisition, 15 persistence, 28 quality), structural and naming checks succeeded. No ResourceWarning detected in inspected logs; Git initialization emitted a default-branch naming hint. The ancestor-symlink regression asserts ERROR/UNSAFE_PATH for both aliases and unchanged original inventory. S03 functional PASS; K02 and K09 reviewed against the correction, retaining the stated scope and resource limitations. This supersedes their earlier conditional finding. Self-review only; final documentation revision CI and final readiness review remain required. No merge authorization implied.


## Accepted revision and handoff
PR28 merged 2026-12-11 at 3cf171a5ab7c67185d67e3065aeacb8ae40281fb after owner authorization of HEAD 01760632f367b301096d3d1f89f25cfc85e40ca5 and CI206 (98 tests). See [project state](../context/project-state.md) for comparison and limitations. Approved status refers to the previously merged synthetic specification; this lifecycle-only amendment remains subject to PR29 acceptance. Earlier planning and readiness statements are historical. No new functionality or operational permission.
