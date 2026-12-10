---
name: session-handoff
description: Preserve verified task state across agents and sessions.
---
Use templates/handoff.md. Record branch, HEAD, PR, actual validation, decisions, blockers and next action. Do not claim unmerged work is accepted.

Persist inspection checkpoint with exact pending paths, coverage and invalidations; resume only after verifying revision.

Apply adaptive batching in docs/governance/repository-inspection-protocol.md. Record last confirmed remote HEAD, pending writes, budget known/unknown, reuse keys and invalidations. Reconcile ambiguous mutations before retry; resume from persisted evidence, not chat assertions.


Report functional progress separately from documentation and CI. Record blocking findings, nonblocking debt, exit criteria remaining, evidence reuse/invalidation and the next authorized functional action. Apply the proportional governance rule in docs/governance/engineering-methodology.md; do not restart a completed review or propose another governance-only task without a concrete blocker.
