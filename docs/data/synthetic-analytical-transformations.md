---
id: BOIP-DOC-030
title: Synthetic analytical transformations
version: 1.0.0
status: accepted
type: specification
owner: repository-maintainer
---
# BOIP-P01-T006 — Synthetic analytical transformations

Issue #31; owner approved bounded implementation. Base c2a6ce25a684479d17f8c1908a0f576147493243. No merge permission. Discovery found no prior T006 definition in available searches; directory enumeration unavailable.

## Contract
Select one persisted event explicitly, join rows on resource and digest, order by entity and period. Grain is resource, digest, entity, period. Never sum revisions or multiply rows by event count. Source amount is generic, not currency or revenue. Strict ASCII decimal with two fractional digits, no leading zeros or negative zero; signed 64-bit scaled integer, exact digit conversion. SQL handles selection; Python handles exact conversion. No persistent schema changes.

Require explicit synthetic authorization, trusted quiescent workspace, T005 report v1 PASS and all eight rules PASS. Reuse preflight; hash bounded database before validation, after validation and after read transaction; reject observed mismatch. Separate transactions do not guarantee atomic validation, detect ABA or hostile concurrent mutation. Read-only URI, query_only, DELETE journal, one second timeout, progress budget 1000 callbacks per 1000 instructions, at most three selected rows. No network or new dependencies. Return deterministic report with version, synthetic label, event/resource/snapshot/database digests, scale and ordered original/scaled values; fixed errors, no partial rows. Same event and unchanged database yield same output; distinct event IDs change provenance.

## Acceptance and knowledge
| Dimension | Design and planned evidence |
|---|---|
| C | Snapshot grain and event lineage; baseline, changed and replay tests |
| M | x_scaled=100x; -25.50=-2550; signed 64-bit range; lexical and overflow tests |
| A | Parameterized indexed join and ordered output; conservative O(R log R) sorting, O(B) hashing, inherited T005 cost |
| E | Read-only, bounded trusted workspace; digest mismatch and immutability tests |
| B | Reproducible analyst inputs, not revenue or measured impact |
| I | Python standard library and SQLite; transform API |
| V | Denial, unknown/unpersisted event, quality failure, numeric errors, limits, operational failure, determinism |
| L | Reproduce tests and explain grain versus event identity; mastery not assessed |

Baseline expected scaled values 10000,0,-2550; changed 10100,0,-2550. No financial metrics or real acquisition. No performance benchmark. TD-005 resolved; other restrictions unchanged. Final CI and semantic review required before readiness.

Accepted synthetic scope via PR #32; see [project state](../context/project-state.md) for merge evidence. Earlier pending acceptance language is historical.
