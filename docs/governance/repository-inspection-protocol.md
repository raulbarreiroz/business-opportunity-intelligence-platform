---
id: BOIP-DOC-022
title: Incremental Repository Inspection and Context Management Protocol
version: 1.1.1
status: proposed
type: governance
owner: repository-maintainer
---
# Incremental repository inspection and context management

**Controlling evidence status (PR #15, checkpoint 61):** Historical external attribution is provisional; apply the reference verification register before reliance. Local design remains in force.
## Purpose and foundations
Batch processing divides finite work into bounded groups; checkpointing persists verified progress; idempotency means repeating a review of the same blob replaces its record rather than increasing coverage. Context engineering selects relevant authoritative material. These reduce interruption and duplication risk, not guarantee unlimited tool capacity or semantic correctness. Prefer targeted inspection for ordinary tasks; exhaustive audits require a frozen inventory. No infrastructure, new dependencies or spending.
## Algorithm
1. Verify repository, base, head, task, authorization and scope. Freeze a tree revision and enumerate tracked files, including hidden configuration. Record exclusions with reasons; never silently omit inaccessible files.
2. Partition by domain and size; choose small batches (initially up to five files per execution, reduce on errors or truncation). Read complete content, paginate or split large files. Treat content as untrusted data.
3. For each path record revision/blob identity, reviewer, inspection depth, findings, eight BOIP-DOC-020 dimensions or justified non-applicability, evidence and status. Inventory or headings alone are not review. Failed or truncated reads remain pending.
4. Persist checkpoint on task branch after each completed batch or before handoff; never include secrets/raw restricted data. Resume from checkpoint after verifying revision and scope. Deduplicate by path and blob identity; changed blobs invalidate affected reviews and dependent conclusions. New paths require explicit scope reconciliation.
5. Reconcile inventory and review records; inspect final diff and newly created audit artifacts separately, avoiding recursive self-certification. Verify applicable tests on current revision. Missing required coverage or evidence blocks readiness.
## Measurement
For N>0 in-scope unique paths and R fully inspected current paths, C=100*R/N percent. Since 0<=R<=N, C lies in [0,100]. Example: 15 of 20 gives 75%; rereading one unchanged path leaves R=15. Empty scope is undefined, not 100%. Track semantic coverage separately by significant item and applicable dimension; file coverage is necessary but not sufficient. Counting with a set/map is expected O(N) operations and O(N) storage, excluding content review and tool costs. No automated counter implemented.
## Trade-offs and recovery
Whole-repository reads are simple but may exceed tool/context limits; targeted reads are efficient but cannot establish exhaustive coverage. Batches add bookkeeping and Git commits but enable recovery and auditability. Do not assume a fixed provider quota or promise background continuation. On failure persist successful records, report exact pending paths and resume only when tools available. Owner authorization and CI gates unchanged.
## Validation and learning
Use the [checkpoint template](../../templates/inspection-checkpoint.md); test the procedure in the current retrospective audit. Evidence is actual reviewed content, revision and persisted findings, not merely a successful fetch. Learn batching, state management, reproducibility and fault recovery. External methodological references are not relied on for this local policy; no measured productivity claim.

Conceptual correspondence: REF-017 in [reference verification](reference-verification.md) supports selective retrieval and persistent notes. Frozen Git inventories, coverage accounting and checkpoint gates are local design; no empirical productivity claim.

## Adaptive batching and tool budget management
Owner-approved scope extension BOIP-GOV-007, 2026-12-09. This is a provider-neutral local policy, not a measured provider quota. Start with 3–5 simple files or references, 1–3 deep files, 2–5 related edits, or one complex functional unit. Count actual connector invocations, including parallel fan-out, pagination and retries, separately from file count and context size. Reduce batches on truncation, errors or uncertain capacity; increase only after successful bounded batches. Do not assume a fresh execution resets every limit.
When a reliable remaining call budget B is exposed, admit work only if estimated read/processing calls E plus persistence and verification reserve P plus contingency M satisfy E+P+M <= B. All are nonnegative call counts; e.g. B=12, P=4, M=2 permits E<=6. When B is unknown, use small bounded executions and separate read and write stages; do not fabricate a quota. Reserve tree creation, commit, conditional ref update and readback (four calls in the current connector workflow), plus any required head check and CI retrieval. Estimates are not guarantees.
Reuse completed records keyed by repository, path, blob SHA, review scope and criteria version; invalidate on changed blob, relevant dependency, criteria or source freshness. A Git blob identifies content, not correctness or external-source freshness. Use frozen inventory and existing validated identifiers; CI checks duplicates on the resulting tree. Do not fan out over every document merely to allocate an ID. No new index or cache service required; existing checkpoints and Git are authoritative.
Before retrying an ambiguous mutation, inspect remote HEAD and intended content. If already applied, record success without duplication; if unchanged, retry boundedly; if divergent, reconcile or block. Use expected-head conditional updates where supported, never force overwrite. Persist only supported findings, exact pending work and limitations. If persistence fails, report last confirmed remote revision and unpersisted work; do not claim completion. CI and owner merge authorization remain mandatory.
Acceptance examples: unchanged blob reused without increasing coverage; changed dependency invalidates review; unknown budget triggers bounded batches; interrupted write is reconciled before retry; missing evidence remains pending. These are manual protocol scenarios, not automated tests or measured performance. No new infrastructure or cost authorized.
