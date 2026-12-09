---
id: BOIP-DOC-019
title: Dynamic Weight Configuration and Strategy Profiles
version: 1.1.0
status: proposed
type: specification
owner: repository-maintainer
---
# Dynamic Weight Configuration and Strategy Profiles
BOIP-FR-001; proposed future capability, not implemented. Linked to BOIP-OBJ-001/003 and [owner profile](swing-weighting.md). Enable strategy comparisons without changing scoring code or historical results.
## Requirements and acceptance
- Create, duplicate, edit draft and archive named profiles; immutable approved revisions store criterion schema version, raw values, exact normalized weights, horizon, geography, decision stage, rationale, owner and approval evidence. Reject missing/duplicate criteria, negative/nonfinite weights or zero total. Zero weight policy requires explicit schema review because coverage semantics may change.
- Select profile for simulation; compare original, equal and founder profiles using identical evidence snapshot and criterion definitions. Never silently change ratings or historical results. Store profile revision, evidence snapshot, gate state, threshold version, engine version and sensitivity settings with each evaluation.
- Only authorized owner can activate official revision; preserve audit trail, rollback by selecting prior revision, never overwrite history. Simulations clearly labeled; no tuning to favor an opportunity. Gates independent of weights; unknown/fail blocks affected step.
- Deterministic calculation separate from AI extraction; validate inputs, use exact or specified precision, inclusive thresholds, reproduce fixtures and report missing evidence and instability. No ranking by known-only score.
- Future multi-user access must isolate profiles/evidence and enforce authorization; no private evidence in public repository. No new service, UI, storage or dependencies selected here.
Acceptance in future implementation: tests for normalization, invalid input, immutability, authorization, replay, cross-profile comparison, unknown ratings, gate override prevention and sensitivity. Review scope in phases 03/05 before implementation. Alternatives: hardcoded weights (simple but not adaptable), unrestricted mutable global weights (not auditable); versioned configuration preferred. No implementation or commercial readiness claimed.

## Design rationale and example
Separate configuration (preferences), evidence (ratings and provenance), pure evaluation and authorization (gates). A profile revision is an immutable snapshot; a new revision changes future evaluations, not historical results. Example: replay the same synthetic rating vector under original and founder weights, preserving evidence and threshold version; differences reflect preference changes, not newly observed demand. Mutable global weights would make replay ambiguous; hardcoded weights require code changes for each scenario. A versioned configuration contract supports auditability but requires storage, schema migration and access controls later. No database, API or UI selected; no implementation or performance claim. See [exact arithmetic](swing-weighting.md) for fixture limitations.
