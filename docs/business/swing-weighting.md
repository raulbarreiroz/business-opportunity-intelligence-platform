---
id: BOIP-DOC-018
title: Founder Swing Weighting
version: 1.1.0
status: proposed
type: research
owner: repository-maintainer
---
# Founder Swing Weighting
Owner-approved experimental profile founder-initial-strategy-v1, 2026-12-09; repository integration pending PR review. Context: Ecuador, zero additional cash, 12 months, research prioritization across comparable decision contexts. All-worst to best swings use unchanged anchors in [framework](opportunity-discovery-framework.md). Owner selected differentiation first: "Saber que me diferencia del resto" (know what differentiates me from others). Initial order: differentiation, technical feasibility, problem intensity, reachable market, monetization, capital efficiency, risk manageability, scalability, automation value. Final owner-confirmed ties supersede strict order. No other stakeholder judgments collected.
| Criterion (canonical order) | Raw points | Exact weight (%) |
|---|---:|---:|
| Problem intensity | 80 | 8000/750 |
| Reachable market | 80 | 8000/750 |
| Monetization | 80 | 8000/750 |
| Differentiation | 100 | 10000/750 |
| Technical feasibility | 90 | 9000/750 |
| Capital efficiency | 80 | 8000/750 |
| Automation value | 80 | 8000/750 |
| Scalability | 80 | 8000/750 |
| Risk manageability | 80 | 8000/750 |
Total raw 750; exact normalized total 100. Display 13.33, 12.00 and seven 10.67 values (rounding total 100.02). Preserve original baseline and equal-weight comparator. Owner accepts linear scale and additive aggregation provisionally; preferential independence not demonstrated. Check overlapping dimensions and nonlinear value functions with evidence. No stakeholder consensus or empirical calibration claimed.
## Reproducible sensitivity
Run python scripts/validate_swing_weighting.py from repository root. Exact rational arithmetic, 18 individual perturbations, 512 joint endpoints and equal weights per fixture. A base 75.20, individual 74.66–75.72 (14/18 >=75), joint 72.95–77.19 (307/512 >=75 inclusive), equal 75.56; problem rating 4→3 yields 73.07. Corrects prior conversational count 306: exact inclusive threshold yields 307. A defer for instability. B base L60.27 U81.60 K78.67 A0; individual L59.01–61.58 U81.04–82.19 K77.02–80.38; joint L54.46–65.57 U78.41–84.84 K71.08–84.69; equal L60 U82.22 K77.78. B defer in all scenarios because A=0. Synthetic fixtures only; no probability interpretation. Original thresholds unchanged. Phase 04 prospective calibration and stakeholder review remain open under TD-007.

## Mathematical and computational explanation
Swing weighting compares value gained from worst to best performance, not abstract importance. A 100-point swing is the reference; 90 means nine tenths of that gain under the elicited context. For raw points v_i >= 0 with T=sum(v_i)>0, define w_i=100*v_i/T (percentage points). Then sum(w_i)=100*T/T=100 and w_i/w_j=v_i/v_j for v_j>0. Multiplying all raw points by the same positive constant leaves weights unchanged. Normalization preserves trade-offs and gives a common maximum of 100; it does not establish validity of preferences. Here T=750, differentiation=40/3, feasibility=12, others=32/3 each. Rounded display sums to 100.02; never renormalize rounded values for decisions.
Python is already available in CI and its standard library avoids dependencies. Fraction stores reduced integer numerator/denominator and performs rational operations exactly; F(4,5) and F(6,5) represent the perturbations without binary rounding. Construct from integers or exact strings, not approximate floats. Binary float is fast but 0.1+0.2 differs from 0.3; Decimal permits explicit decimal precision but 1/3 still needs rounding; scaled integers require a denominator/rounding policy. Fraction is appropriate for nine rational criteria, not a universal choice for monetary storage. The script converts to float only for display of extrema; threshold comparisons use exact values. The 307 inclusive count rather than 306 illustrates why boundary arithmetic matters.
For each weight multiply by 4/5 or 6/5 then normalize. Individual perturbations: 2n=18; joint endpoints: 2^n=512 via itertools.product, which enumerates the Cartesian product of two factors repeated n times. Equal weights add one comparator, not a distinct probabilistic observation. The ±20% band is a symmetric relative stress assumption chosen for exploration, not an estimated confidence interval; alternative widths require recorded rationale. Joint endpoints do not cover every possible model uncertainty. For a single score ratio with positive denominator, fixing other factors gives a monotone or constant linear-fractional function in one factor, so extrema over a rectangular factor domain occur at vertices; this does not prove every compound decision rule or rating uncertainty is covered.
The current evaluate function recomputes sum(raw) for each weight: O(n^2) arithmetic operations per evaluation, ignoring rational bit complexity; caching the sum could reduce it to O(n). Joint enumeration plus evaluation therefore O(n^2*2^n) in this implementation; materialized joint tuples use O(n*2^n) storage. Streaming and cached totals are future options, not implemented. Numerator/denominator growth adds cost. zip silently truncates mismatched lengths; zero totals raise division errors; no schema or range validation, gate evaluation or evidence adequacy calculation exists in this fixture verifier. Do not use as production engine.
Reproduce from root with python3 scripts/validate_swing_weighting.py or unittest discovery as in CI. The verifier asserts exact baseline tuples, counts and extreme ratings; printed ranges are not independently asserted. The script does not implement rating interval stress or original-profile comparisons. Synthetic results teach normalization, exact arithmetic, combinatorics and test design, not market forecasting. Reference starting points: Python standard library documentation for fractions, decimal and itertools; external verification deferred to TD-003.
