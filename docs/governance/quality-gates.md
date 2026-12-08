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
