# Human–AI Engineering Framework (HAEF) v1.2.0

**Controlling evidence status (PR #15, checkpoint 61):** External-source assertions, consultation dates, numeric observations and license descriptions in this document are historical provisional leads, not independently authenticated evidence. Earlier verification wording does not establish reliance. Apply the reference verification register before formal attribution, quantitative reliance or resource use. Local design rules remain in force; no operational authorization.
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

Security integration and context selection have scoped support in REF-016/017. REF-018/019 remain unverified; human oversight and FDE objectives are local choices. Bounded pilots and measured outcomes remain BOIP objectives, not a universal role definition. See [reference verification](reference-verification.md).

## Resilient incremental execution
HAEF adopts adaptive batching, tool budget management, content-identity-based review reuse, checkpoint/resume, idempotent retries and fail-safe execution as local engineering principles. Apply the [repository inspection protocol](repository-inspection-protocol.md) proportionally to code, data and documentation tasks. Unknown tool capacity is a constraint, not a numeric assumption; evidence and authorization gates are unchanged. No productivity improvement is asserted without measurement.


## B06.2 evidence boundary
[Checkpoint 56](reference-verification.md) verifies Agile, Kanban and Fowler's practitioner TDD account. HAEF remains local; formal workflow definition, flow metrics and historical red-green-refactor evidence are not established. CI success is not proof of TDD.


## Proportional governance and prevention of methodological overengineering
Owner-requested lesson, 2026-12-10, PR #15. Observation: at checkpoint 56, two of nine roadmap phases have foundational deliverables integrated, while data ingestion, product implementation and customer validation have not begun. The reference audit has accumulated many checkpoints. This indicates a risk of methodological overengineering, not a measured productivity loss or proof that earlier controls were unnecessary.
For every task identify the functional outcome or decision, bounded scope, applicable mandatory gates, evidence needed and explicit exit criteria. Choose the smallest sufficient method and documentation depth. Do not create a new framework, audit, template, skill or governance-only PR merely to improve completeness or polish. Require a concrete blocker or material risk, alternatives and owner approval for consequential scope expansion.
Classify unresolved findings: blocking (mandatory acceptance, material correctness, security, privacy, lawful data access, required CI or authorization); nonblocking (record impact, rationale, owner, next review trigger and debt reference where applicable); out of scope (record boundary). Never defer a mandatory gate by relabeling it. Uncertainty about a critical claim remains a blocker for reliance on that claim; remove or qualify unsupported claims rather than repeatedly seeking confirmation without a new evidence path.
Reuse valid evidence per inspection protocol; recheck only on material change, freshness requirement, missing evidence or explicit review need. After two consecutive batches without new decision-relevant evidence or reduction of a blocking risk, stop expanding the investigation, record the gap and propose a bounded alternative or owner decision. This is a review trigger, not permission to skip required coverage. Do not recursively audit audit artifacts beyond their applicable acceptance criteria.
At each handoff report functional progress separately from documentation, commits, CI and reference coverage. Phase-count percentages are unweighted indicators, not effort estimates. Once scoped acceptance is met, stop polishing, request review and advance to the next authorized functional increment. For PR #15 finish the existing bounded audit, reconcile debt and request explicit merge authorization; phase 01 requires separate authorization. Prefer a minimal lawful reproducible data-engineering increment next, not another governance-only PR unless a concrete blocker warrants it. No acquisition, merge or deployment authorized by this lesson.



## B06.4 boundary
See [checkpoint 58](reference-verification.md). No SSDF certification, measured context improvement or external FDE role validation implied.

## Evidence-based activity decision gates
GO means applicable prerequisites are satisfied, evidence is sufficient and authority exists for the specified activity. CONDITIONAL GO permits only an explicitly bounded subset under enforceable conditions; it never waives mandatory gates. NO-GO blocks the affected activity when a mandatory prerequisite, critical evidence or authorization is missing, failed or unknown. Unaffected authorized work may continue. Lifecycle state and decision are independent; VALIDATING does not authorize merge.
Record significant decisions in the existing task, PR or ADR with unique task-local decision ID, activity, scope, evidence, rationale, conditions, blockers, authority, revision/date and review trigger. Reuse the same record rather than duplicate it. The agent may assess gates and execute routine approved work, but cannot grant owner-reserved authority. Reevaluate on changed scope, revision, evidence, risk, conditions or authorization; stop affected work if a condition fails. See [quality gates](quality-gates.md).
This is a local HAEF policy, not a claim of external certification or measured productivity.

## Provider-specific execution profile
See the [OpenAI execution profile](execution-profiles/openai.md) for advisory tool allocation, quota recovery and measurement. Provider-specific preferences do not change HAEF mandatory gates or owner authorization.
