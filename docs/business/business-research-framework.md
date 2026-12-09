---
id: BOIP-DOC-006
title: Business Research Framework
version: 1.1.0
status: proposed
type: framework
owner: repository-maintainer
---
# Business Research Framework
Task BOIP-P00B-T002; E00.02. Supports BOIP-OBJ-001 and BOIP-OBJ-003 in the [charter](../governance/project-charter.md).
## Purpose and boundaries
Convert questions into traceable evidence, hypotheses and decisions before spending on implementation. Initial geography Ecuador; additional budget USD 0. Apply to both A (BOIP as a commercial intelligence product) and B (separate solutions discovered using BOIP). This is a research protocol, not completed research, a market ranking or a validated business model.
## Research questions
| Level | Questions | Expected output |
|---|---|---|
| Macro | What economic, regulatory, social and technological changes affect demand? | Context and uncertainties |
| Industry | How large, concentrated, growing and competitive is the sector? | Industry map, value chain and comparable metrics |
| Company | Which measurable changes or process bottlenecks warrant investigation? | Company signals and limitations |
| Customer | Who experiences the problem, who buys, how often and what alternatives exist? | Buyer and job hypotheses |
| Commercial | What value, willingness to pay, acquisition channels, costs and constraints exist? | Testable economics and decision |
For A, examine existing intelligence tools, public portals, manual spreadsheets, consulting and non-consumption; test research time saved, trust, repeat usage and paid alternatives. For B, investigate operational jobs and pain, current workarounds, buyer authority, integration feasibility and measurable improvement. Keep evidence and decisions separate by path.
## Reproducible workflow
1. Specify question, objective ID, path, geography, population, period, definitions, decision and timebox; predefine evidence needed and stopping criteria.
2. Choose only relevant [methodologies](research-methodologies.md). Record search terms, source selection and exclusion rationale.
3. Check access, terms, reuse rights and privacy before collection. Candidate sources SUPERCIAS, SRI, INEC, BCE, SERCOP; availability and rights not verified here. Prefer original official statistics and filings, then direct customer evidence, credible industry studies and secondary sources. Authority depends on question: customer behavior is not established by government financial data.
4. Record each source using [evidence record](../../templates/evidence-record.md): publisher, URL, access date, publication/reference period, geography, population, methodology, units, limitations, rights and exact claim locator. Preserve permitted snapshots or hashes and reproducible queries when appropriate; do not publish restricted data.
5. Assess relevance, provenance, recency relative to question, coverage, methodology, independence and consistency as adequate/limited/unknown with rationale. Do not average these into false precision. Seek independent corroboration for material claims; distinguish duplicated reporting from independent evidence. Record conflicts and missingness, do not silently resolve.
6. Normalize definitions, currencies, periods and denominators; document transformations, selection bias, missing values and uncertainty. Do not infer causation from correlation or treat a financial signal as customer demand.
7. Classify claims: FACT (verifiable supported claim), OBSERVATION (measured pattern), ASSUMPTION (unverified premise), HYPOTHESIS (testable proposition), INFERENCE (reasoned interpretation), UNKNOWN (insufficient information). Hypothesis status separately unvalidated/supported/rejected/inconclusive. Record counterevidence.
8. Formulate hypotheses with segment, problem, proposed mechanism, expected outcome, alternative explanation, falsification criterion and linked evidence. Define test, threshold, sample rationale, budget and duration before execution; owner approves consequential commitments.
9. Synthesize using [research report](../../templates/research-report.md) and [market analysis](../../templates/market-analysis.md). Separate observed values, estimates, assumptions and scenarios; disclose uncertainty and reproducibility limits.
10. Decide continue/reformulate/discard/defer and record rationale, owner, date, next test and review trigger. Update canonical records through approved PRs.
## Decision rules
Continue to the next bounded research step when evidence supports the predefined criterion and constraints are satisfied; this does not authorize product development. Reformulate if credible evidence contradicts the segment, problem or mechanism but suggests a testable alternative. Discard if a predefined falsification criterion is met or a non-remediable constraint prevents feasibility. Defer if evidence is missing, contradictory, inaccessible or rights are unclear. No positive score overrides privacy, legal, cost or approval gates. Numerical scoring belongs to T005; interview execution protocol to T007; no invented thresholds or results here.
## Worked dry run (synthetic)
A: hypothesis that analysts pay for faster company comparisons. Unknown: current research time, alternatives and willingness to pay. Proposed test: interview target users and offer a manual report; no actual interview or result. Decision: defer commercial commitment.
B: hypothetical revenue rises from 100 to 120 units and operating profit falls from 20 to 18; margin falls from 20% to 15%. Observation only within synthetic data; possible explanations include input prices, product mix or inefficient processes. Hypothesis: a specific administrative bottleneck increases cost; test with process evidence and buyer interviews. Decision: investigate, not build automation. Neither example is Ecuador market evidence.
## Traceability, validation and handoff
Link objective → question → evidence → hypothesis → experiment → decision → future requirement/task. Use unique stable record IDs within each research report and qualify with report ID; no new global naming policy. Keep private interview material out of public GitHub; publish only safe aggregates. Review templates and skill against both synthetic paths, verify links and governance CI. Structural CI cannot establish research accuracy. Next T003 Industry Map; T004 source catalog, T005 scoring, T006 hypothesis matrix, T007 customer discovery, T008 synthesis. See [phase plan](../roadmap/phase-00b-business-discovery.md).

## Analytical foundations
Operating margin is operating profit divided by revenue for the same period and accounting scope, multiplied by 100 for percent; undefined when revenue is zero. In the synthetic example 20/100 = 20%, 18/120 = 15%, a decline of five percentage points (25% relative decline). Revenue growth is (120-100)/100 = 20%. Neither ratio identifies a causal mechanism. Compare consistent accounting definitions and inspect costs and process evidence before attributing changes. Independent corroboration requires distinct underlying observations, not multiple articles reproducing one filing. Evidence adequacy is question-specific; missing evidence remains unknown rather than a zero score. These calculations are illustrative, not a company analysis.
