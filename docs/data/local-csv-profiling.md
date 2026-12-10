---
id: BOIP-DOC-025
title: Phase 01 Local CSV Profiling — First Functional Increment
version: 0.1.1
status: proposed
type: specification
owner: repository-maintainer
---
# BOIP-P01-T001 — Bounded local CSV profiling

## Purpose and scope
Phase 01 is authorized by the owner on 2026-12-10. The [roadmap](../roadmap/roadmap.md) specifies reproducible ingestion, a database and data quality evidence as its **phase** outcome, not as already implemented components. This first incremental task delivers a dependency-free local CSV inspection and reproducible quality summary to prepare for lawful ingestion. Actual retrieval, database creation, scheduling, external API calls, CIIU crosswalk use, personal data processing and production/commercial deployment are **excluded**. This is a profiling tool, not a completed pipeline or licensed dataset.

The catalog's DS-001 (SCVS) is the first prospective source but its exact resource URL, use permissions, file size, encoding, statement grain and keys remain unverified. **Do not download or process DS-001** until a resource-specific documented rights, privacy and security decision is approved. Public access alone is not permission. Alternative: use wholly synthetic data, or a local file already separately reviewed and authorized for the stated purpose. Never commit raw company records to this public repository.

## Dependencies and gates
- `master` reconciled from PR #15 merge `c95ce8380ffdbbcc5f1fb16b77e4e47ba93cdc4f`; phase 00A/00B closed with residual debt. TD-003/TD-005 remain open and do not grant resource reuse.
- Python 3 standard library, local filesystem, explicit CSV dialect, known source ID and release. Zero paid services and zero additional dependencies.
- For any real source: explicit publisher/resource URL, access and snapshot dates, release/vintage, permitted purpose, dataset-specific rights including commercial/redistribution limits, minimization/privacy classification, retention/deletion safeguards, owner decision and verified schema. Record separately before acquisition or processing.
- CIIU 4.0/4.1 recodings are quarantined. No cross-release joins or inferred primary keys.

## Execution
With an approved locally stored CSV (or a *synthetic* fixture), from the repository root:

```shell
python3 scripts/profile_csv.py /path/to/authorized.csv --source-id SYNTHETIC --release fixture-v1 --key company --key year --output /tmp/boip-profile.json
python3 -m unittest discover -s scripts -p 'test_profile_csv.py' -v
```

The input is not downloaded or modified. The JSON output contains only column names, counts, hashes and diagnostic metadata; still check column/header sensitivity before publishing. The timestamp is execution time in UTC, not the source's reporting period. SHA-256 is the hash of the input bytes; `--expected-sha256` optionally rejects unexpected bytes. The source URL and license approval must be tracked independently before working with real data. The output file should stay local unless its disclosure is approved. Output creation is exclusive: existing files, including the source, are not overwritten.

### Quality semantics
For `N` observed CSV records, `missing_rate(c) = missing(c)/N` if `N > 0`; otherwise `null` (undefined). Empty/whitespace-only strings and absent trailing values are missing; numeric string `0` is not. For specified composite keys, key-missing rows are counted separately. Of `K` complete-key rows and `D` distinct complete-key tuples, duplicate excess is `K-D` and duplicate excess rate is `(K-D)/K` if `K > 0`; otherwise undefined. Example: four rows, one missing key, three complete key rows with two distinct complete keys → 1 duplicate excess and rate 1/3. These describe a *candidate* key; they do not certify uniqueness, financial grain or the semantics of the publisher's schema.

The implementation streams CSV records in O(N×C) column inspections, with O(U×K + C) memory for U distinct complete key tuples, K key columns and C columns. SHA-256 is computed while copying input bytes into a private temporary file, which is then parsed; the original path is not reopened. The default limits are 64 MiB input and 100,000 distinct complete keys, configurable through the Python function, not the CLI. Exceeding either limit raises an error before any report is written. These are provisional engineering limits, not measured capacity guarantees. Temporary storage must be approved for real data; deletion is not secure erasure. Concurrent source mutation during capture is not an atomic snapshot guarantee; use an approved immutable input and expected checksum. The standard-library CSV reader handles quoting; encoding and delimiter remain explicit parser assumptions. Duplicate or whitespace-only header names, repeated or absent key columns, malformed quoting, excessive row fields and hash mismatches are rejected rather than silently normalized. There is no schema conversion, business aggregation, inferential statistic, database or network operation.

## Acceptance and evidence
1. Executable Python CLI profiles a local CSV without external network, paid dependency or raw-row publishing.
2. Reports SHA-256, UTC processing time, local filename, declared source/release, header and parser parameters, record count, field missingness and composite-key missingness/duplicate excess.
3. Tests use synthetic data for duplicates, nulls, zero, empty dataset, invalid headers/key, malformed extra fields, checksum mismatch, delimiter override, strict quoting, header collision, source/output preservation, exact byte and key limits, repeated key columns and snapshot identity under source replacement; all 17 tests must pass on the current revision.
4. Diff, source/security/knowledge review and applicable Governance CI are checked on Draft PR's final HEAD; evidence includes commit, workflow and limitations. No merge before explicit owner authorization.

Functional coverage: local CSV quality summary only. Not evidence of lawful acquisition, accepted CIIU mappings, operational ingestion, PostgreSQL design, external source truth or commercial usefulness. The next activity after review is a source-specific DS-001 rights/access decision and bounded acquisition design, followed by an independently accepted ingestion/storage increment.

## Knowledge and engineering justification
Concept: column completeness and key uniqueness are basic observational quality diagnostics, not dataset fitness guarantees. Mathematics and edge cases above. Computational implementation: `scripts/profile_csv.py`, tests `scripts/test_profile_csv.py`. Engineering: standard-library streaming keeps dependencies and external attack surface minimal; duplicate tracking still grows with key cardinality and key width within the configured limits; no measured peak-memory guarantee is asserted. Business: these measurements determine whether candidate financial datasets are suitable for later company/sector analytics; they do **not** validate demand. Validation is synthetic and reproducible, not a publisher schema or production proof. Learning: demonstrates byte identity, schema scrutiny, reproducible profiling and the distinction between metadata, quality and lawful reuse. External references are not relied on for tool behavior or rights.
