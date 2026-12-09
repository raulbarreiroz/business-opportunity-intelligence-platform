---
id: BOIP-DOC-012
title: Opportunity Discovery Framework
version: 1.0.0
status: proposed
type: framework
owner: repository-maintainer
---
# Opportunity Discovery Framework
BOIP-P00B-T005 / E00.05; objectives BOIP-OBJ-001/003. A transparent weighted-sum MCDA research prioritization protocol, not a validated predictive model. Applies to A (commercial BOIP) and B (separate solutions). Compare within a common geography, buyer segment, horizon and decision stage; cross-path comparisons require identical definitions and explicit trade-offs. No actual market ranking or product commitment.
## Workflow
Define opportunity, buyer, job, alternatives, mechanism, falsification criterion, next experiment and linked evidence using the [research framework](business-research-framework.md). Check [source catalog](data-sources-catalog.md) and rights. Record gates before scoring. Score independent dimensions, record counterevidence and ranges, calculate, perturb weights, decide and review. Financial signals are not customer demand.
## Eligibility gates
Record pass/fail/unknown with evidence for lawful data use for the proposed step, privacy/security, zero additional budget for the next experiment, owner authorization and practical access. Fail or unknown blocks that step regardless of score; defer or reformulate, discard only if non-remediable or falsified. Distinguish research permission from commercial release permission. No paid commitments or customer contact without approval.
## Criteria and weights
Proposed v1 baseline, not empirically calibrated. Weights sum to 100; higher is always more favorable. Rate 0–5 integer; 0/3/5 anchors below, 1/2/4 intermediate with rationale. Unknown is null, not zero or midpoint. Score only with linked evidence or explicit synthetic/scenario assumption; real unsupported claims remain unknown.
| Criterion | Weight | 0 / 3 / 5 anchors |
|---|---:|---|
| Problem intensity | 20 | negligible / recurring material pain / severe frequent measurable pain |
| Reachable market | 10 | no reachable buyers / plausible bounded segment / substantial reachable segment evidenced |
| Monetization | 15 | no viable payer / credible payer and pricing hypothesis / repeated paid evidence |
| Differentiation | 10 | no advantage over alternatives / specific plausible advantage / demonstrated buyer preference |
| Technical feasibility | 10 | infeasible / bounded prototype feasible / demonstrated feasible integration |
| Capital efficiency | 10 | unaffordable / plausible low-cost path / evidenced low incremental cost |
| Automation value | 5 | no process benefit / plausible measurable benefit / demonstrated benefit (AI not required) |
| Scalability | 10 | effort grows disproportionately / repeatable delivery plausible / demonstrated repeatability |
| Risk manageability | 10 | material unmanageable risk / mitigations plausible / material risks controlled |
Problem and monetization emphasize buyer value; feasibility and capital reflect zero budget; remaining criteria balance delivery and market. Avoid double counting: market measures reachable buyers not revenue, monetization measures payer/economics not pain, capital measures cash not technical complexity, risk excludes risks already scored and hard gates. Evidence quality is separate from desirability, not another weighted benefit.
## Calculation and uncertainty
For known ratings r_i and weights w_i, contribution = w_i*r_i/5. Lower bound L = sum known contributions; upper U = L + sum unknown weights. Coverage K = sum known weights. Complete score S=L=U only when K=100; optional known-only normalized score 100*L/K is diagnostic only, undefined if K=0. Do not rank by it. For uncertain known ratings record integer low/base/high and compute additional interval using low/high and unknown [0,5]. No probabilistic confidence claim.
Evidence adequacy per criterion: adequate/limited/unknown using research protocol; adequate weight A=sum weights of known ratings with adequate evidence. Unknown rating cannot be adequate. Evidence coverage A is not probability. Retain source dates, rationale, conflicts and independent corroboration limitations.
Proposed research bands: high >=75, medium >=55 and <75, low <55. Continue to bounded research only if gates pass, K>=80, A>=60, conservative lower interval >=75 and sensitivity stable; otherwise defer if missing evidence or instability, reformulate if credible alternative, discard only with falsification/non-remediable gate. Medium/low scores alone do not discard. Thresholds are owner-reviewable heuristics, not validated cutoffs. T006 can still register unvalidated hypotheses regardless of scores.
Sensitivity: independently multiply each weight by 0.8 and 1.2 then renormalize all weights to 100; also test recorded rating intervals. Recompute bounds, coverage and adequate weight for each scenario. Stable means continue criteria hold in every scenario; for comparative ranking require non-overlapping intervals across scenarios, otherwise report unresolved order. Use unrounded values for decisions, display two decimals. Version weights, thresholds and evidence; no retroactive tuning to favor an idea.
## Economics and alternatives
Record bottom-up reachable buyers, price, frequency, conversion assumptions and time horizon; revenue = paying customers * price per period. Contribution = revenue minus variable delivery, payment, data/model and support costs; break-even customers = fixed cost / positive per-customer contribution rounded up. If contribution <=0 or inputs unknown, break-even unavailable. Separate cash outlay from owner time; include opportunity cost scenario. No invented TAM, CAC, retention or pricing. Compare manual service, non-AI automation, SaaS, existing tools and doing nothing. Weighted sum chosen for auditability; AHP/pairwise and outranking deferred due to complexity and uncalibrated inputs. Compensatory scoring cannot override gates.
## Synthetic verification cases
Order follows table. A: ratings [4,3,4,3,4,5,3,4,4], all adequate and gates pass, score 77, K=A=100; point ratings only. Weight perturbation range 76.53–77.45 remains above 75; continue bounded research in synthetic scenario only. B: [5,unknown,unknown,3,4,5,4,3,3], known evidence limited, L=60, U=85, K=75, A=0; defer. If A has unknown rights gate, defer regardless of score. All unknown gives [0,100], K=A=0. All 0 gives 0; all 5 gives 100. Boundary 75 inclusive, 55 medium inclusive. These are invented fixtures, not Ecuador observations or validation.
## Handoff and implementation
Use [assessment template](../../templates/opportunity-assessment.md) and [skill](../../.agents/skills/opportunity-discovery/SKILL.md). Trace objective → hypothesis → evidence → ratings/gates → model version → decision → experiment. T006 hypothesis matrix uses this contract; T007 customer discovery tests assumptions. Future engine must separate pure calculation from AI evidence extraction, validate input schema and reject invalid weights/ratings, retain audit history, test fixtures and deterministic arithmetic. No production scoring engine or dependencies in this task. References: weighted-sum MCDA and sensitivity analysis are general methodological concepts; local weights and thresholds are design choices, not externally validated. See [research methodologies](research-methodologies.md).
