# Human–AI Engineering Framework (HAEF) v1.0.0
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
