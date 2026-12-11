# HAEF — OpenAI execution profile

Status: proposed; version 1.0.0; owner: repository-maintainer; task: BOIP-GOV-009.

## Purpose and boundary
This advisory profile applies to OpenAI tools under the owner's ChatGPT Plus subscription. [HAEF](../engineering-methodology.md) remains provider-neutral. Other providers require separately evaluated profiles. No mandatory gate or authority changes.

## Allocation
Prefer conversational ChatGPT for BACKLOG, DISCOVERY, SPECIFIED, PLANNED and evidence review; Codex for IN_PROGRESS, VALIDATING and implementation REWORK; Work for multidisciplinary extended tasks when useful. APPROVED and merge remain owner-reserved; DONE requires reconciliation. BLOCKED is handled by the environment suited to the blocker. These are preferences, not restrictions. CI remains required where applicable.

An initial 70/30 conversational/agent activity split is a planning hypothesis, not a quota, time measurement or mandatory target. Choose the least resource-intensive available model and reasoning effort sufficient for acceptance; escalate for complexity or risk. Prefer standard speed. Verify actual account capabilities rather than hardcoding model names.

## Budget and quota
Incremental expenditure: USD 0. No purchases, automatic recharge, upgrades or paid services without owner approval. The owner-provided dashboard observed on 2026-12-10 excludes Chat conversations from the shared agent quota and includes Codex, Work, Workspace Agents and ChatGPT for Excel. It displays five-hour and weekly limits. This is an account-specific observation, not a universal entitlement or evidence of unlimited chat. Verify current limits in the account dashboard before relying on them. Do not publish private account screenshots.

On exhaustion, persist task ID, lifecycle, branch, confirmed HEAD, evidence, unresolved findings and next action. Continue unaffected authorized work in available environments; resume after renewal. Do not weaken checks or assume background execution. Reuse valid evidence and reconcile ambiguous writes before retrying.

## Autonomy and measurement
Within approved scope iterate implementation, tests, fixes, documentation and CI without repeated routine approvals. Stop affected work at material blockers, unavailable capability, scope expansion or owner-reserved decisions. Ready for Review is not merge permission. Follow [workflow](../development-workflow.md) and [quality gates](../quality-gates.md).

Use T004 as an initial measurement case: record starting and ending quota percentages and renewal events, elapsed time to readiness, routine human interventions, accepted deliverables, CI failures, rework, post-acceptance defects and incremental expenditure. Separate unrelated usage and renewal effects; if attribution is impossible report unknown. No measured productivity improvement is claimed. Review allocation after the pilot or material changes in provider capabilities, costs, privacy, project requirements or measured outcomes.

Other providers must be assessed for execution capabilities, autonomy, cost, privacy, recovery and validation before selecting their own profile. No OpenAI commercial constraint becomes a universal HAEF rule.
