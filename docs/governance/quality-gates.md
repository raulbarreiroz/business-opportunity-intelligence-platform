# Quality gates
## Ready
Objective, context, bounded scope, dependencies, acceptance criteria, validation plan and authorization are available.
## Done
Acceptance criteria verified; applicable checks actually executed and passed on current revision; diff reviewed; no known critical defects; security, documentation and evidence addressed; owner authorization and merge verified where applicable. Record limitations, not fabricated success.
## Current checks
Governance CI checks required files, local Markdown links in governance documents, and skill headers. It does not prove policy semantics, business accuracy or security. Human review remains required. Future Python, SQL, data, API, frontend and AI checks are added only when components exist. Documentation-only changes omit unrelated application tests. Missing required checks block readiness.

## Documentation gate
Update affected canonical records and handbook as applicable in the same PR. Review rationale, evidence, source attribution, factual status, links, confidentiality and traceability. Explain non-applicability. CI checks structure, not semantic accuracy.

Naming CI validates PR title, branch, task ID and commit subjects; unit tests exercise positive and negative cases. Other naming rules remain review checks.

## Technical and methodological knowledge gate
Ready requires a scoped inventory of significant items, applicable explanation dimensions, canonical destinations and acceptance evidence. Before Ready for Review and Done, verify applicable dimensions against [knowledge standard](engineering-explanation-standard.md), review worked examples and source/claim correspondence, record reviewer, revision, findings and justified non-applicability. Missing required explanations or unsupported critical claims block readiness. Historical out-of-scope gaps are tracked separately. CI structural success is necessary but not semantic approval.

## Inspection gate
For exhaustive audits apply [inspection protocol](repository-inspection-protocol.md). Require complete scoped file coverage and applicable semantic coverage, persisted checkpoints and current diff review; incomplete reads block readiness.
