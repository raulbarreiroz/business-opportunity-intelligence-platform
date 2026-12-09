---
id: BOIP-DOC-020
title: Technical and Methodological Knowledge Standard
version: 2.0.0
status: proposed
type: governance
owner: repository-maintainer
---
# Technical and Methodological Knowledge Standard
BOIP-GOV-005. Expands the existing engineering explanation standard at its canonical path. Applies to all phases, human and AI contributions, research, data, software and governance. The objective is reproducible understanding, not documentation volume. English repository records; no significant rationale only in chat.
## Applicability and depth
Inventory significant concepts, formulas, algorithms, business rules, transformations, dependencies, technology choices and decisions during specification. Significant means affects correctness, interpretation, reproducibility, security, cost, architecture, business decisions or learning objectives. For each item link a canonical explanation and evidence; mark applicable dimensions complete, missing or not applicable with rationale. Routine syntax and trivial edits need only relevant explanation. Reuse canonical records rather than duplicate. High-risk or novel items require deeper explanation, worked examples and independent review where available. Unresolved required explanations block readiness; pre-existing gaps outside scope remain tracked, not silently waived.
## Required explanation dimensions
1. Conceptual: definition, terminology, theory, origin, assumptions, applicability and primary references.
2. Mathematical: explicit formula, symbols, domains, units, preconditions, derivation or justification, worked example, boundary cases, uncertainty, rounding and interpretation. Distinguish proof, heuristic and empirical claim.
3. Computational: algorithm/pseudocode, inputs/outputs, data structures, numerical representation, precision, time/space complexity with assumptions, failure modes and edge cases. Explain library selection and alternatives (including no dependency).
4. Engineering: purpose, location, when/how used, architecture, versions, dependencies, interfaces, security/privacy, cost, alternatives, trade-offs and review triggers. Use ADR for consequential decisions; do not imply proposed architecture is implemented.
5. Business: decision supported, stakeholder, problem, units/economics, assumptions, expected value versus observed impact, limitations and falsifiers.
6. Implementation: link code, configuration, schema or process; explain execution, prerequisites, commands, input/output examples, data lineage and recovery where relevant. Never publish restricted data or secrets.
7. Validation: link acceptance criteria, tests, expected versus actual results, exact revision, evidence, limitations and reproduction instructions. Separate synthetic, empirical and commercial validation; missing evidence is not success.
8. Learning: explain transferable concepts, skills practiced, application elsewhere and limitations; distinguish planned from demonstrated competency.
## Source and claim discipline
For each significant externally grounded claim record source title, author/publisher, edition/version/date, exact locator, access date when actually consulted, claim supported, applicability and limitations. Mark unverified references explicitly; do not invent access or citations. Separate FACT, OBSERVATION, ASSUMPTION, HYPOTHESIS, INFERENCE and UNKNOWN. Record license and permitted purpose for data/code where applicable. Critical unsupported claims block reliance; defer unrelated historical reference audit to approved maintenance.
## Lifecycle and review
Ready: inventory explanation items, applicable dimensions, canonical destinations, acceptance criteria and validation plan. Implementation: update explanations alongside affected code/research, preserve decision history, link [traceability](traceability-standard.md). Review: inspect explanations against implementation and evidence, independently recompute representative examples where feasible, check units, assumptions, alternatives, source correspondence and confidentiality. Record reviewer and revision, findings and unresolved gaps. Done: applicable dimensions complete, evidence current, no unresolved required explanation, explicit non-applicability rationale, applicable CI and owner merge authorization. A checklist or CI pass alone cannot prove semantic quality. No new automated semantic validator is introduced here.
## Illustrative example (not new empirical evidence)
Normalize positive relative points v_i by w_i = 100*v_i/sum(v). This preserves ratios and yields sum(w)=100 by distributivity; require nonnegative values and positive total. With 100,90 and seven 80s, sum=750, first weight=40/3 percent. Display rounding is distinct from decision arithmetic. Rational arithmetic can preserve exact inclusive thresholds; binary float is approximate, Decimal has configurable precision and repeating fractions require rounding. This example demonstrates expected depth, not a replacement for the canonical [founder profile](../business/swing-weighting.md) or its forthcoming detailed audit.
## Operational use
Use [explanation template](../../templates/explanation.md), [documentation skill](../../.agents/skills/documentation/SKILL.md), [quality gates](quality-gates.md) and [handbook](../PROJECT_HANDBOOK.md). The approved consolidation plan schedules retrospective 00A/00B audit separately; this standard does not certify historical coverage, close TD-003/005/007 or authorize Data Foundation. No new dependency or cost.
