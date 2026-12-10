# Human–AI Engineering Framework (HAEF) v1.1.1
Internal, provider-neutral methodology; not an industry standard. Human-directed, AI-assisted, specification-driven, evidence-based and reproducibly validated. Model outputs are not assumed deterministic.

## Principles
Git is the authoritative project record. Use context as code, specifications before implementation, small increments, ADRs for consequential decisions, tests for executable behavior, and evidence for business claims. Apply Lean discovery, TDD where appropriate, Docs as Code, GitHub Flow and human oversight. Learn the theory, business problem, engineering choices, validation and portfolio implications of each deliverable.

## Lifecycle
BACKLOG → DISCOVERY → SPECIFIED → PLANNED → APPROVED → IN_PROGRESS → VALIDATING → REVIEW → DONE. BLOCKED records missing prerequisites; REWORK returns to implementation or planning. DONE requires accepted deliverables and authorized merge where applicable. See [workflow](development-workflow.md) and [quality gates](quality-gates.md).

## Context and evidence
Load only relevant versioned context, task, ADRs and current Git state. Record source, date, limitations and reproducible calculations. Distinguish FACT, OBSERVATION, ASSUMPTION, HYPOTHESIS, INFERENCE and UNKNOWN; hypothesis status is separate (unvalidated, supported, rejected, inconclusive). Financial signals alone do not establish willingness to pay. Never publish confidential interview data.

## Decisions
Record context, alternatives, evidence, decision, consequences and review triggers in ADRs. Supersede rather than silently rewrite accepted decisions. Repository-specific configuration may vary; mandatory workflow and authorization remain stable. See [working agreements](working-agreements.md).

## Documentation and knowledge
Apply [documentation standard](documentation-standard.md), [knowledge management](knowledge-management.md), [traceability](traceability-standard.md) and [explanation standard](engineering-explanation-standard.md). Documentation is part of implementation, not a later activity.

## Technical and methodological knowledge
Apply the expanded [knowledge standard](engineering-explanation-standard.md) across specification, implementation, validation and review. Learning, mathematical reasoning and engineering rationale are deliverables where significant; documentation depth is proportional to risk and complexity.

## Method foundations and boundaries
Specification-driven development establishes intended behavior, constraints and acceptance before implementation; TDD uses failing executable examples before minimal code and refactoring where applicable. They complement rather than replace each other: specifications cover business intent and tests cover selected observable behavior. HAEF is a local synthesis, not a certified external method. Agile incremental delivery limits batch size; Kanban visualizes work and limits work in progress, but no formal WIP measurement is implemented. Human-in-the-loop retains consequential decisions with the owner; DevSecOps integrates security checks and risk review throughout delivery, not a claim of full security tooling. Forward deployed engineering connects real stakeholder workflows to bounded integrated solutions and measured outcomes; no deployment yet.
Context engineering selects versioned relevant instructions, facts, constraints and evidence for the current task rather than relying on conversation memory. Context can be stale or contradictory; compare actual Git state and stop on material conflict. ADR records context, alternatives, decision and consequences; RFC solicits review before commitment. Alternatives include ad hoc chat-driven work (low setup, weak traceability) and heavyweight upfront planning (high overhead under uncertainty). HAEF uses bounded approved increments and explicit evidence to balance these. No measured productivity improvement claimed. Reproduce workflow using task/spec/plan, draft PR, CI and authorized merge; see [validation explanation](governance-validation.md). External methodology origins remain reference-audit work, not newly verified here.

Reference correspondence: Agile, Kanban and TDD descriptions are bounded by REF-006–008 in [reference verification](reference-verification.md). The local HAEF lifecycle is not an upstream requirement. Other origins remain pending.

SDD and ADR references REF-011/012 and RFC distinction REF-013: see [reference verification](reference-verification.md). Internal RFC proposals are not IETF publications; no Spec Kit adoption implied.

Security integration, context retrieval and human oversight are supported by REF-016–018; FDE customer proximity is partially supported by REF-019. Bounded pilots and measured outcomes remain BOIP objectives, not a universal role definition. See [reference verification](reference-verification.md).

## Resilient incremental execution
HAEF adopts adaptive batching, tool budget management, content-identity-based review reuse, checkpoint/resume, idempotent retries and fail-safe execution as local engineering principles. Apply the [repository inspection protocol](repository-inspection-protocol.md) proportionally to code, data and documentation tasks. Unknown tool capacity is a constraint, not a numeric assumption; evidence and authorization gates are unchanged. No productivity improvement is asserted without measurement.


## B06.2 evidence boundary
[Checkpoint 56](reference-verification.md) verifies Agile, Kanban and Fowler's practitioner TDD account. HAEF remains local; formal workflow definition, flow metrics and historical red-green-refactor evidence are not established. CI success is not proof of TDD.
