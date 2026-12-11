---
id: BOIP-DOC-009
title: Technical Debt Register
version: 1.1.5
status: proposed
type: register
owner: repository-maintainer
---
# Technical debt register
Canonical backlog for known engineering and documentation gaps. IDs TD-NNN are local to this register, not task IDs. Priority P1 high, P2 medium, P3 low; proposed relative urgency, not a deadline. Status open/deferred/in-progress/resolved. Owner repository-maintainer unless assigned. Review at task planning, handoff and phase gates; owner may schedule a dedicated approved maintenance PR at any time. Record new debt, reason, impact, mitigation, dependencies, acceptance evidence and closure PR; preserve resolved history. Do not close on intent alone.
| ID | Priority/status | Evidence and impact | Remediation and closure evidence |
|---|---|---|---|
| TD-001 | P1 deferred | master protected=false at baseline 154c988; owner deferred; direct pushes not technically prevented | Owner configures PR requirement, governance check, up-to-date branch, no bypass/force push/deletion; verify actual rules and successful compliant PR. Until then retain manual PR/CI/authorization. |
| TD-002 | P2 resolved | [PR5 CI](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48215248164) warns checkout v4 Node 20 deprecated; future compatibility risk | Verify supported checkout version and runner compatibility, update in dedicated CI PR, inspect logs and preserve permissions and checks. |
| TD-003 | P2 open | Documentation and research references are starting points, not fully verified | Verify primary references, editions, links and applicability; record access dates and corrections before formal reliance. |
| TD-004 | P2 resolved | Structural validator hardcodes six skills, omits business-research header check and does not require newer deliverables; incomplete coverage | Add appropriate discovery/required-file checks and positive/negative tests, without weakening existing gates. |
| TD-005 | P3 resolved | Project state can lag merge; proposed metadata remains after acceptance | Define reconciliation process using actual GitHub merge evidence, avoid self-referential SHA; test handoff and document lifecycle. |
| TD-006 | P3 open | Original KnowtrAI workflow not available for comparison; portability unverified | Obtain original authorized document, compare differences and run a cross-repository dry run; no employer IP. |
| TD-007 | P2 in-progress | T005 baseline weights and thresholds not elicited or empirically calibrated; synthetic robustness only | Owner/stakeholder swing elicitation before operational ranking; prospective outcome evaluation in phase 04 per [framework](../business/opportunity-discovery-framework.md); approved version and evidence required for closure. |
| TD-008 | P2 open | PR14 static review: absent metadata bypass, malformed extra Task ID line, limited event integration tests and unasserted swing extrema; bounded TD-004 closure unchanged | Separately approve maintenance; reproduce negative cases, strengthen checks and regression tests, verify current CI without weakening gates. See [validation design](governance-validation.md). |
No remediation is implemented by recording debt. TD-001 needs owner/admin capability; other items need separately approved scope. No paid services.

PR #11 merged at 646fec311b8a2106a7f4a1d1429a8d1ef190ec8d; TD-002/004 closure evidence: [CI run 48227088192](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48227088192), job 148041387462, tested head e97222b1f2e154167f749856fb406cbdff862658, 18 tests passed, no Node20 warning. Structural coverage remains bounded by manifest and flat metadata/link checks. TD-007 owner elicitation approved for experimental use; see [profile](../business/swing-weighting.md). Empirical calibration, independence and stakeholder review remain pending. See [validation design](governance-validation.md).


## PR15 reconciliation
TD-003 remains open: checkpoint 61 dispositions cover all 46 IDs, but historical source assertions are not independently authenticated. Owner repository-maintainer; verify specific claims and rights before reliance, not another blanket audit. TD-005 remains open: lifecycle procedure proposed in documentation standard; verify actual merge and handoff before closure. Neither debt blocks unrelated design, but mandatory PR acceptance and operational gates remain.

## Owner-authorized closure criteria
TD-003: freeze the reference register and active claim inventory at the maintenance base; for every in-scope claim record primary locator, edition/date, actual retrieval date, relevant section, correspondence, applicability and disposition. Correct or withdraw unsupported claims from active reliance; retain historical records. A withdrawn claim is not a verified claim. Closure requires no unresolved active reliance, reviewed coverage and accepted maintenance PR.
TD-005: demonstrate actual merged PR reconciliation using GitHub merge SHA, authorized HEAD/base, parent/tree comparison where available, final CI, issue disposition and canonical lifecycle update. Missing evidence remains explicit; no predicted SHA or direct master push. Closure requires reviewed handoff and accepted maintenance PR.
E01–E10: apply the resource-specific criteria in [DS-001 validation](../data/scvs-source-validation.md). Reference verification and operational clearance are separate decisions. No item is resolved by this criteria definition alone.

## PR29 reconciliation — 2026-12-11
TD-003 OPEN: frozen base 3cf171a5ab7c67185d67e3065aeacb8ae40281fb, reference-verification checkpoint 61 inventories 46 IDs and checkpoint 62 qualifies historical claims. No fresh claim-level coverage of all 46 or complete active claim inventory demonstrated. Existing reliance restrictions remain mandatory; DS-001 evidence review does not close global debt. TD-005 OPEN: actual PR28 merge and CI206 reconciled in project-state; issue26 confirmed open on 2026-12-11, parent/tree evidence unavailable and canonical lifecycle handoff incomplete. Do not represent as resolved. E01/E10 partial; E02–E09 bounded documentary candidates, see DS-001 controlling reconciliation. PR29 is a maintenance increment, not full debt closure. No real acquisition or T006. Final acceptance requires current CI and owner review of residual scope.


## TD-005 handoff acceptance candidate
PR28 actual merge, authorized revisions, CI206 and both ancestry/content comparisons recorded in project-state. Issue26 closed completed; handbook and BOIP-DOC-029 lifecycle reconciled. Direct parent/tree IDs unavailable; comparison evidence retained instead. TD-005 closure criteria substantively satisfied subject to review and acceptance of PR29; remains open until actual authorized merge. TD-003 remains open independently. No automatic closure of other debt.

## TD-005 closure reconciliation — 2026-12-11
Proposed register transition for owner review: PR #29 merged at `fad2eff587c5ec3c962639f0a5034f99e9bef5ec` with the reviewed HEAD and base recorded in [project state](../context/project-state.md). The prior handoff acceptance condition is satisfied by the integrated maintenance PR; issue #26 is closed, BOIP-DOC-029 lifecycle and handbook were reconciled, and CI220/221 jobs report success. Direct parent/tree identifiers remain unavailable; comparison evidence supports ancestry and content equivalence without claiming tree-ID inspection. This supersedes earlier open status statements for TD-005 only upon acceptance of this reconciliation. TD-003 and other debts retain their independent dispositions. No new operational authorization or T006 scope change.
