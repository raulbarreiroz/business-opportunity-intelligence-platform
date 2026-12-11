---
id: BOIP-DOC-027
title: Synthetic acquisition
version: 0.1.3
status: proposed
type: specification
owner: repository-maintainer
---
# Synthetic acquisition — BOIP-P01-T003

Owner approved synthetic implementation, tests, documentation, draft PR and CI. Real acquisition, merge and deployment remain unauthorized. Base: PR #17 merge baa253a71f770361cf73aae5bf19962efc1acf7c. Dependencies: [T001](local-csv-profiling.md), [T002](scvs-source-validation.md), [CI-first ADR](../architecture/decisions/ADR-0001-ci-first.md).

## Conceptual and business dimensions
K01 fail-closed: reject unauthorized requests before source generation. K02 content-addressed storage: identify snapshots by resource and digest. K03 integrity: SHA-256 identifies bytes, not authenticity or rights. K04 idempotence applies to stored content, not events. K05 deduplication preserves distinct event records. K06 provenance records source kind, authorization reference, UTC timestamp and byte count. K07 lineage links snapshot, profile and manifest. These mechanisms support future reproducible company-data research; no actual company data, demand, revenue or commercial permission is established.

## Mathematical and computational dimensions
For B input bytes, H = SHA256(bytes), snapshot identity = (resource, H). Digest has 256 bits; collisions are theoretically possible. For E successful events and U distinct identities, E-U redundant snapshot copies are avoided, with ratio (E-U)/E when E > 0. Example: baseline twice and changed once gives E=3, U=2, one avoided copy. K08 streaming uses bounded chunks; built-in fixtures themselves are small byte strings. Hashing and copying cost O(B); T001 additionally costs O(N*C) parsing time and O(Uk*K+C) key memory for N rows, C columns, Uk distinct keys of K columns. Default byte limit 64 MiB and T001 distinct key limit 100000. Temporary source plus profiler copy can require approximately 2B bytes, excluding metadata and other concurrent runs. No global workspace quota is implemented.

## Engineering and implementation dimensions
K09 exclusive publication uses os.link on one filesystem rather than overwrite-capable replacement. K10 concurrent events use UUID identifiers and exclusive event directories. K11 fault injection tests simulate interruption and publication failure. K12 recovery is read-only inventory of incomplete events, orphan snapshots and pending directories; retry may reuse a verified snapshot. No automatic deletion, cross-file transaction or power-loss durability guarantee. Workspace must be trusted and outside a Git working tree; hostile filesystem manipulation is outside the threat model. Hard links require filesystem support. K13 structural contract requires exact entity_id, period, amount headers, nonempty rows and fields, unique complete composite key, UTF-8 and comma delimiter. Zero and negative fixture amounts are allowed; no financial units or numeric semantics are asserted. K14 determinism: baseline and changed fixtures have stable bytes, but event IDs and timestamps vary. K15 integration: reuse T001 with mandatory expected digest; CI retains prior checks and adds T003 tests.

Implementation: [engine](../../scripts/acquire_synthetic.py), [tests](../../scripts/test_acquire_synthetic.py). Call acquire with a Path outside the repository, authorized=True and a nonblank synthetic authorization reference; variants baseline and changed only. This flag is not production authentication. Manifest includes version, event ID, resource ID, source kind, authorization reference, retrieval UTC, bytes, digest, snapshot reference, contract version, profiler source digest, profile reference, profile SHA-256 and status. Profile is published before the manifest, which is the success marker. inspect_workspace reports observed consistency, not authenticated provenance. Inspect only a quiescent trusted workspace; concurrent inspection can observe intermediate states.

## Validation dimension
Acceptance requires denied requests without source reads; valid fixture; repeat deduplication; changed content; byte limit; interrupted transfer; checksum mismatch; malformed CSV; rejected contract; concurrent publication; incomplete publication and recovery; unknown source rejection; T001 regression; exact-revision CI and semantic review. CI #165 passed 19 validator, 17 T001 and 16 T003 tests at HEAD 3868ad3be447318715aac98efd27f3f8cd4f714e. [Run evidence](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48688382410). Logs confirm the PR merge-test revision against the approved base. This is historical evidence for the code revision, not final CI for subsequent documentation commits. No real-source or production security validation. SEC-01/06/10 operational controls remain out of scope; SEC-02/03/04/05/07/08/09 have bounded synthetic applicability only. E01–E10 remain unverified. TD-003/005 remain open.

## Learning dimension
The deliverable demonstrates how to separate byte identity, event identity, structural quality and operational permission. Learning evidence is the code, tests and subsequent reviewed CI results, not a claim of mastery. Mathematical financial modeling, market validation and deployment are not applicable to this increment. The following traceability review records bounded synthetic evidence; final readiness requires CI for the updated HEAD.

## Knowledge acceptance matrix
C = conceptual; M = mathematical; P = computational; E = engineering; B = business; I = implementation; V = validation; L = learning. Each row identifies applicable dimensions, evidence, bounded conclusion and limitation. Shared business purpose and learning objectives are in the sections above; no independent commercial or mastery claim applies to any row.

| Item | Applicable dimensions | Evidence and bounded conclusion | Limitation / decision |
|---|---|---|---|
| K01 fail-closed | C P E B I V L | test_denied, test_unknown_source: gate precedes generation | Synthetic flag only; retain real NO-GO |
| K02 content identity | C M P E B I V L | test_deduplication, test_changed: resource plus digest | No authenticity claim |
| K03 integrity | C M P E B I V L | test_preprofile_digest_mismatch, test_corruption, test_profile_corruption | Digest not signature |
| K04 idempotence | C M P E B I V L | test_deduplication: repeated bytes share path | Events intentionally distinct |
| K05 deduplication | C M P E B I V L | test_concurrency: eight events, one snapshot reference | No global storage savings measurement |
| K06 provenance | C P E B I V L | test_success, test_missing_manifest_field | Local metadata, not publisher proof |
| K07 lineage | C P E B I V L | test_success, test_profile_corruption | Snapshot/profile links checked; no downstream lineage |
| K08 streaming | C M P E B I V L | test_limit, test_interrupted; bounded byte processing | Fixtures in memory; no global quota |
| K09 exclusive publication | C P E B I V L | test_concurrency, test_recovery | Hard-link support required; no power-loss guarantee |
| K10 concurrency | C M P E B I V L | test_concurrency: four workers, eight events | Not a load benchmark |
| K11 fault injection | C P E B I V L | test_interrupted, test_recovery, test_preprofile_digest_mismatch | Simulated faults only |
| K12 recovery | C P E B I V L | test_recovery, test_missing_manifest_field, test_profile_corruption | Read-only inventory; quiescent trusted workspace |
| K13 contract | C P E B I V L | test_contract, test_invalid_csv, test_success | Structural only; no financial meaning |
| K14 determinism | C M P E B I V L | test_deduplication, test_changed | Byte determinism, not event determinism |
| K15 integration | C P E B I V L | CI #165: 17 T001 and 16 T003 tests | No production integration |

M is not independently applicable where no quantitative model is needed. The matrix is a scoped review, not a claim that every dimension has independent empirical evidence. Recovery checks required metadata and profile digest consistency; it does not authenticate a maliciously rewritten manifest. External references and real operational controls remain unresolved.

## Residual review decisions
R01: recovery validates lowercase hexadecimal SHA-256 syntax for the profiler source identifier. Historical source correspondence is not authenticated; no historical code registry is provided. R02: recovery reads at most 64 KiB + 1 byte for manifests and 64 MiB + 1 byte for reports before JSON parsing, rejects oversized inputs, and hashes the same report bytes it parses. These are per-file byte bounds, not total memory or workspace quotas. Manifest publication enforces the same manifest size limit. Tests for invalid profiler digest, oversized manifest and rejection before parsing are written; exact-revision CI is pending. R03–R05 remain declared limitations (authentication, global quota, power-loss durability).

## Final reconciliation
PR #18 merged at c4dde809f04d840db97a55d7a3ecf4c6ed7a249e after owner authorization of HEAD f2f4f8efc278b9e9b95463ffb4aae5a5ad0d0f14. [Final CI](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48689827078) passed 55 tests including 19 acquisition tests. Earlier pending language is historical; R01/R02 accepted within synthetic scope. R03–R05 and real-source NO-GO remain.
