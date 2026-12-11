---
id: BOIP-DOC-027
title: Synthetic acquisition
version: 0.1.1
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

Implementation: [engine](../../scripts/acquire_synthetic.py), [tests](../../scripts/test_acquire_synthetic.py). Call acquire with a Path outside the repository, authorized=True and a nonblank synthetic authorization reference; variants baseline and changed only. This flag is not production authentication. Manifest includes version, event ID, resource ID, source kind, authorization reference, retrieval UTC, bytes, digest, snapshot reference, contract version, profiler source digest, profile reference and status. Profile is published before the manifest, which is the success marker. inspect_workspace reports observed consistency, not authenticated provenance. Inspect only a quiescent trusted workspace; concurrent inspection can observe intermediate states.

## Validation dimension
Acceptance requires denied requests without source reads; valid fixture; repeat deduplication; changed content; byte limit; interrupted transfer; checksum mismatch; malformed CSV; rejected contract; concurrent publication; incomplete publication and recovery; unknown source rejection; T001 regression; exact-revision CI and semantic review. Tests are written but not yet executed at this document revision. Existing snapshot corruption is tested; direct pre-profile digest mismatch coverage is written and pending execution. No real-source or production security validation. SEC-01/06/10 operational controls remain out of scope; SEC-02/03/04/05/07/08/09 have bounded synthetic applicability only. E01–E10 remain unverified. TD-003/005 remain open.

## Learning dimension
The deliverable demonstrates how to separate byte identity, event identity, structural quality and operational permission. Learning evidence is the code, tests and subsequent reviewed CI results, not a claim of mastery. Mathematical financial modeling, market validation and deployment are not applicable to this increment. All K01–K15 are covered by the grouped explanations above; final item-by-dimension review and exact revision evidence remain pending before readiness.
