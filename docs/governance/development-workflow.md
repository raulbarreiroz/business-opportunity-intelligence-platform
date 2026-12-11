# Development workflow

**Controlling evidence status (PR #15, checkpoint 61):** External-source assertions, consultation dates, numeric observations and license descriptions in this document are historical provisional leads, not independently authenticated evidence. Earlier verification wording does not establish reliance. Apply the reference verification register before formal attribution, quantitative reliance or resource use. Local design rules remain in force; no operational authorization.
## Repository profile
Base branch: master. Strategy: CI_FIRST. GitHub Actions standard hosted runners; local testing optional. No additional paid services, runners or infrastructure.

## Procedure
1. Load context and inspect actual repository state. Identify task, scope, dependencies, acceptance criteria and risks.
2. Present a plan; obtain approval for scope and significant decisions. Routine work inside approved scope needs no repeated approval.
3. Create a short-lived branch from current base; implement only approved changes. Use conventional commits and inspect diff.
4. Push branch and open a Draft PR with task ID, scope, acceptance criteria and validation plan.
5. Observe applicable CI checks and inspect logs. Record workflow URL, run ID, tested revision, conclusion and limitations. A missing, cancelled or unexpectedly skipped required check is not a pass.
6. Fix failures within scope, push and repeat. Never weaken checks to pass. New commits invalidate prior evidence and merge authorization; if ready, return to draft or report inability and block merge.
7. When applicable checks and acceptance criteria pass on current revision, mark Ready for Review. If unable to verify or change state, report and keep draft where possible.
8. Owner reviews and explicitly authorizes merge for the current revision. Recheck head, base compatibility and required checks; never merge on stale authorization. No direct push to master or automatic merge.
9. Record final evidence, decisions and handoff; verify merged state. Update durable state through the same authorized workflow when necessary.

## Documentation exception
Informational Markdown-only changes need only applicable documentation/governance checks and source review, not unrelated application tests. Normative rules, skills, executable examples affecting behavior, workflows, configuration and mixed changes require relevant additional review/checks. All changes retain Draft PR, review and explicit merge authorization. Do not classify by extension alone.

## Failure and cost policy
If CI is unavailable or required evidence cannot be obtained, remain draft and report. No paid runners, external paid APIs, persistent services or new dependencies without approval. Prefer minimal permissions and bounded runtime. Do not expose secrets in logs or run untrusted PR code with privileged tokens. Branch protection is recommended but must be verified separately.
Use [naming conventions](naming-conventions.md) for every new branch, commit and PR; metadata edits retrigger CI. Recheck metadata as well as HEAD before merge.

## Knowledge review
At steps 1–3 plan and maintain the explanation inventory; at steps 5–7 review semantic coverage against current diff and evidence, including representative recalculation where feasible. Record gaps and justified non-applicability in the PR. Apply the [knowledge standard](engineering-explanation-standard.md) and quality gates; new revisions require renewed applicable review. No relaxation of CI or owner authorization.

For multi-batch repository audits, apply the [repository inspection protocol](repository-inspection-protocol.md), including frozen scope, durable checkpoints and invalidation of changed evidence.

GitHub Flow and Actions conceptual references: REF-009–010 in [reference verification](reference-verification.md). Local mandatory gates remain unchanged.

## Tool-constrained execution
Apply adaptive batching and tool-budget rules in the [repository inspection protocol](repository-inspection-protocol.md) to multi-step work, not only audits. Separate bounded retrieval from persistence, reserve mutation/readback capacity, reconcile ambiguous writes before retry, and record last confirmed remote HEAD. No tool limit waives evidence, CI or authorization gates.


## B06.2 evidence boundary
[Checkpoint 56](reference-verification.md) verifies GitHub Flow and Actions and inspects the actual governance workflow and prior job. Draft and explicit owner approval are local gates; branch protection and required-check enforcement remain unverified. No workflow change or deployment authorized.

## Decision checkpoints
At steps 1–2 record proposed activity decisions and owner-reserved approvals; at steps 3–6 execute only authorized scope and stop affected work on failed conditions; at step 7 record readiness separately from merge permission; at step 8 require explicit current-revision merge GO from the owner; at step 9 persist outcome and remaining restrictions. Use existing task/PR/ADR records and link evidence rather than duplicating logs. A recommendation or CI pass is not authorization. Recheck material changes per [quality gates](quality-gates.md).

## Provider-specific execution profile
See the [OpenAI execution profile](execution-profiles/openai.md) for advisory tool allocation, quota recovery and measurement. Provider-specific preferences do not change HAEF mandatory gates or owner authorization.
