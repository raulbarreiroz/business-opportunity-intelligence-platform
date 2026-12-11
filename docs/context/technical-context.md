# Technical context
Phase 01 first increment (BOIP-P01-T001) integrated a Python standard-library, local-only CSV profiler under `scripts/profile_csv.py`, with synthetic `unittest` coverage. This is a merged PR #16 deliverable, not a deployed application or data pipeline. It has no network operation, database, paid infrastructure or third-party runtime dependency. See [BOIP-DOC-025](../data/local-csv-profiling.md).

SQL and PostgreSQL remain candidates for later ingested storage, not an approved architecture or installed service. A dataset-specific decision and proof of permitted purpose precede any real-source ingestion. The CI runner uses a standard hosted GitHub Actions environment with Python available; local reproducibility is supported by standard library.

T002 closed documentary acquisition-control design via PR #17; real transfer remains unauthorized. See [BOIP-DOC-026](../data/scvs-source-validation.md).

T003 implements a proposed synthetic-only acquisition engine on its dedicated branch, with exclusive content publication, event manifests and T001 integration. Validation pending. See [specification](../data/synthetic-acquisition.md).

## Reconciled technical status
T003 is merged via PR #18; final CI run 48689827078 passed. Earlier branch-pending wording is historical. T004 owner selected SQLite for bounded synthetic persistence; PostgreSQL remains a conditional future option.

T004 is integrated via PR #25 at 96961accc25f4498e3dbf8d2a6fb86c37c03bf50. SQLite via Python standard library is implemented for local synthetic persistence only; three relational tables, transaction, replay and lineage. No production database or real-source ingestion. Final CI 48806827982 passed 70 tests. Earlier candidate wording is historical.
