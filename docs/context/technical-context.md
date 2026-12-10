# Technical context
Phase 01 first increment (BOIP-P01-T001) adds a proposed Python standard-library, local-only CSV profiler under `scripts/profile_csv.py`, with synthetic `unittest` coverage. This is an unmerged branch deliverable, not a deployed application or data pipeline. It has no network operation, database, paid infrastructure or third-party runtime dependency. See [BOIP-DOC-025](../data/local-csv-profiling.md).

SQL and PostgreSQL remain candidates for later ingested storage, not an approved architecture or installed service. A dataset-specific decision and proof of permitted purpose precede any real-source ingestion. The CI runner uses a standard hosted GitHub Actions environment with Python available; local reproducibility is supported by standard library.
