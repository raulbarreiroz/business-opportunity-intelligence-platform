# Synthetic relational persistence — BOIP-P01-T004

Status: proposed; version 0.1.0; owner: repository-maintainer. Task #24. Base d6a732055c25f1b480d81bf6f1b020c7c195590b.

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
