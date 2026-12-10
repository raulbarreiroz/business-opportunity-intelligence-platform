---
id: BOIP-DOC-007
title: Research Methodologies
version: 1.1.8
status: proposed
type: reference
owner: repository-maintainer
---
# Research methodologies

**Controlling evidence status (PR #15, checkpoint 61):** External-source assertions, consultation dates, numeric observations and license descriptions in this document are historical provisional leads, not independently authenticated evidence. Earlier verification wording does not establish reliance. Apply the reference verification register before formal attribution, quantitative reliance or resource use. Local design rules remain in force; no operational authorization.
Use the smallest useful combination, not a mandatory checklist. These are BOIP adaptations of established approaches, not claims of certification or exact upstream compliance.
| Method | What and why | When/how | Output and limitation |
|---|---|---|---|
| PESTEL | Political, economic, social, technological, environmental, legal context | Scan material external changes at macro/sector level | Context map; not a demand forecast |
| Porter's Five Forces | Rivalry, entrants, substitutes, buyer and supplier power | Define industry boundaries and investigate each force | Competitive structure; qualitative judgments need evidence |
| Value Chain Analysis | Activities that create value and cost | Map primary/support activities and handoffs with stakeholders | Bottleneck hypotheses; financial ratios do not locate process causes |
| Jobs to Be Done | Progress customers seek in context | Interview about actual past behavior, triggers and alternatives | Job hypotheses; stated preferences may not predict purchase |
| TAM/SAM/SOM | Total, serviceable and realistically obtainable market | Define buyer units, geography, price and reach; bottom-up estimates and scenarios | Market size range; avoid arbitrary share or double counting |
| Lean Startup | Build-measure-learn and hypothesis testing | Define falsifiable assumption and smallest lawful experiment | Learning and decision; MVP need not be software |
| Customer Development | Discover and validate customer/problem/business model | Interview, test offers and observe behavior before scaling | Buyer evidence; convenience samples and intent are limited |
| Business Model Canvas | Nine blocks of value creation, delivery and capture | Map segments, value, channels, relationships, revenue, resources, activities, partners, costs | Business model hypotheses, not proof |
| CRISP-DM | Business understanding, data understanding, preparation, modeling, evaluation, deployment | Use iteratively when a data question warrants analysis; modeling optional for descriptive work | Reproducible analysis plan; deployment requires separate approval |
| Unit Economics | Revenue and variable cost per meaningful unit | Define customer/report/service unit, contribution, acquisition and support cost; scenario-test | Contribution and break-even estimates; retention and fixed costs may be unknown |
## Selection examples
Path A: JTBD and Customer Development for analyst needs; Five Forces for substitutes; TAM/SAM/SOM and unit economics only with defensible inputs. Path B: PESTEL and industry forces for context, value chain for process hypotheses, CRISP-DM for data questions, Lean Startup for testing. Avoid treating a method as evidence.
## Reference starting points
Porter, Competitive Strategy (1980) and Competitive Advantage (1985); Christensen et al., Competing Against Luck (2016); Ries, The Lean Startup (2011); Blank, The Four Steps to the Epiphany (2005); Osterwalder and Pigneur, Business Model Generation (2010); Chapman et al., CRISP-DM 1.0 (2000). PESTEL, market sizing and unit economics are general analytical conventions with varying definitions. Bibliographic starting points were not independently consulted or verified in this task; verify primary references before attributing specific claims or applying formal methods. No external market research is represented here.

## Worked method selection (synthetic)
For a distributor reconciliation hypothesis, PESTEL scans regulatory/economic context; Five Forces examines buyer bargaining, suppliers, rivalry, substitutes and entrants within a defined market; value chain maps order-to-cash handoffs and rework; JTBD asks what progress the buyer sought on the last reconciliation. A Business Model Canvas links customer segments, value proposition, channels, relationships, revenue, key resources, activities, partners and costs. None establishes demand. Lean Startup and Customer Development test a falsifiable problem before solution and price; CRISP-DM iterates business understanding, data understanding, preparation, modeling, evaluation and deployment, with descriptive analysis instead of predictive modeling where appropriate. Use manual service as a comparator rather than assume software or AI.
Market sizing: define annual buyers N and annual spend p (USD/buyer/year). TAM=N_total*p, SAM=N_serviceable*p under same assumptions, SOM=N_obtainable*p constrained by acquisition and delivery capacity. Synthetic 1000 total, 200 serviceable, 20 obtainable at USD120/year gives USD120000, 24000, 2400/year. Not a forecast; price, conversion and reach need evidence, avoid double counting buyers and mixing periods. Unit contribution and break-even are explained in [customer discovery](customer-discovery-framework.md). Top-down sector revenue is not addressable software spend. Methods have different purposes: qualitative context, process diagnosis, hypothesis testing and quantitative estimation; choose by question, not popularity. Original references above remain starting points for PR15, not newly verified.

Source correspondence for PESTEL, Five Forces, value chain, JTBD and Lean Startup: REF-020–024 in [reference verification](../governance/reference-verification.md). Institutional/practitioner explanations consulted 2026-12-09; original books remain unverified; the primary/support taxonomy is supported by Porter's 2013 presentation, slide 5 (rechecked in checkpoint 22). No market validation inferred.

REF-025–029 verify Customer Development, Canvas, CRISP-DM, market sizing and basic break-even concepts; REF-022 update verifies primary/support taxonomy from Porter's 2013 slide. See [reference verification](../governance/reference-verification.md). Original books remain bibliographic starting points. No universal interview thresholds, market forecast or empirical validation inferred.

## Checkpoint 21 reconciliation
REF-020–024 directly rechecked on 2026-12-09; Porter Agrivision slide 5 explicitly distinguishes primary and support activities, resolving the earlier pending taxonomy note. CIPD also warns against excessive data collection and unsupported assumptions. See [reference verification](../governance/reference-verification.md). No empirical demand evidence or reproduction permission inferred.


## B06.4 boundary
[Checkpoint 58](../governance/reference-verification.md) directly corroborates the six PESTLE factors using CIPD. The worked example remains synthetic; no demand or market validation inferred.


## B06.5 boundary
[Checkpoint 59](../governance/reference-verification.md) corroborates five conceptual methods. Value-chain primary/support taxonomy is historical and provisional, not freshly verified; use activity mapping without relying on that taxonomy until needed. JTBD includes functional, social and emotional dimensions. Customer Development has four iterative stages; local methods are selective adaptations, not empirical findings.


## B06.6 boundary
[Checkpoint 60](../governance/reference-verification.md) supports Canvas and bottom-up market sizing conceptually. IBM and SBA pages were inaccessible; CRISP-DM attribution remains provisional and break-even arithmetic is independently derived, not externally verified. No real market estimate, template reuse clearance or formal method adoption.
