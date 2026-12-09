---
id: BOIP-DOC-018
title: Founder Swing Weighting
version: 1.0.0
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
