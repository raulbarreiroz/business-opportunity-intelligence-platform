---
id: BOIP-DOC-001
title: Documentation Standard
version: 1.2.8
status: proposed
type: governance
owner: repository-maintainer
---
# Documentation standard

**Controlling evidence status (PR #15, checkpoint 61):** External-source assertions, consultation dates, numeric observations and license descriptions in this document are historical provisional leads, not independently authenticated evidence. Earlier verification wording does not establish reliance. Apply the reference verification register before formal attribution, quantitative reliance or resource use. Local design rules remain in force; no operational authorization.
Docs as Code is mandatory: version Markdown, diagrams and relevant evidence with the change, review through PRs, validate in CI and obtain owner authorization. Use English for repository documentation. GitHub is the project record; chat is not authoritative.
## Organization
Apply Diátaxis: tutorials teach by doing, how-to guides solve tasks, reference describes facts and interfaces, explanation builds understanding. Use domain folders for canonical business, architecture, data and governance records; cross-link rather than duplicate. Create directories only when content exists. Use progressive arc42 architecture sections and C4 context/container diagrams when justified; Mermaid is preferred for versioned diagrams. ADRs record decisions, RFCs propose consequential changes. Use BPMN for business processes, data contracts and lineage for data, runbooks for operations, specifications for requirements.
## Document contract
Normative documents, significant research and specifications use stable ID, title, version, status, type and owner; add review date, sources, related IDs and supersession where applicable. Use [template](../../templates/document.md). Lifecycle: draft/proposed → in review → approved/active → superseded or archived. Approval is evidenced by authorized PR merge; proposed metadata alone does not establish approval. Do not fabricate dates or approvals. Existing documents migrate progressively.
## Quality
Explain purpose, rationale, operation, location, limitations and validation proportionate to significance. Update affected documentation in the same PR. Separate actual, proposed and unknown state; cite primary sources with access date when consulted. Do not publish secrets, confidential interviews or employer IP. Use [explanation standard](engineering-explanation-standard.md), [knowledge management](knowledge-management.md) and [traceability](traceability-standard.md).
## References
- [Docs as Code](https://www.writethedocs.org/guide/docs-as-code/)
- [Diátaxis](https://diataxis.fr/)
- [arc42](https://arc42.org/overview)
- [C4](https://c4model.com/)
These four references are checked for the specific documentation claims in the [reference verification register](reference-verification.md); no claim of full compliance.

## Knowledge coverage
Apply the [Technical and Methodological Knowledge Standard](engineering-explanation-standard.md) to significant items. Plan applicability, canonical explanations and evidence at specification; review semantic coverage before readiness. Record non-applicability with rationale and historical gaps separately. No duplicate normative standard.

## Documentation design rationale
Docs as Code versions knowledge with code so changes can be reviewed and reverted together. Diataxis separates tutorial (learning), how-to (task), reference (facts) and explanation (understanding); a single canonical fact may be linked from each. arc42 organizes architecture concerns; C4 distinguishes system context, containers, components and code; use only useful levels. Mermaid stores diagrams as text for review, not proof of runtime topology. BPMN describes process activities, decisions and handoffs; data contracts specify expected schema/semantics and lineage records origin and transformations. Runbooks describe operational actions and recovery. ADRs preserve decisions; RFCs propose alternatives. These are local applications, not full standards compliance. Wiki-only or chat-only documentation is easier to edit but can diverge from reviewed revisions; duplication increases drift. No full architecture or operational runbook is required before the corresponding system exists. The four listed references were consulted on 2026-12-09; other methods remain subject to the reference audit.

Mermaid text-based diagrams verified in REF-015; BPMN standard identity and gateway/sequence-flow semantics checked in REF-014; full notation and handoff semantics not audited. See [reference verification](reference-verification.md).


## B06.1 source boundary
[Checkpoint 55](reference-verification.md) freshly verifies REF-001–004. Local PR/CI/owner requirements, folder layout, progressive architecture adoption and Mermaid preference are local choices. Review document purpose and architecture applicability separately; distinguish proposed diagrams from observed topology. No corpus-wide compliance or branch protection established.


## B06.3 source boundary
[Checkpoint 57](reference-verification.md) supports lightweight ADRs and text-defined Mermaid diagrams. Internal RFCs are local proposals; BPMN normative specification identity is confirmed, detailed notation semantics remain provisional. Use diagrams only where useful; verify actual notation/rendering when required, not before a relevant deliverable exists.


## Evidence and lifecycle reconciliation
Checkpoint 61 of [reference verification](reference-verification.md) controls reliance over historical checked labels, including those above. At handoff verify actual base/head, PR state and merge SHA via GitHub; record accepted revision and authorization only after actual merge. Proposed metadata is not approval; reconcile affected canonical status at the next authorized change, preserving supersession history. Do not predict a merge SHA or create recursive self-referential commits. The historical TD-005 closure condition is post-merge handoff demonstration; consult the [technical debt register](technical-debt.md) and [project state](../context/project-state.md) for current disposition and evidence. This rule continues to apply to future handoffs regardless of debt status.
