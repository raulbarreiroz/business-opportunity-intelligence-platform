# ADR-0001: CI-first validation
Status: Accepted (authorized PR #1, merge 55465074ea099f8e331f6e6f27923f21fbc9cd34).
Context: public repository, zero additional budget, agents may lack local runtime.
Alternatives: LOCAL_FIRST, CI_FIRST, HYBRID.
Decision: CI_FIRST with standard GitHub Actions hosted runner; local tests optional. Keep draft until required checks pass; explicit merge authorization.
Consequences: centralized evidence, remote execution dependency, potential queue delays. Avoid paid runners and unnecessary artifacts. Reconsider if visibility, cost, runner access or security constraints change.
Evidence: [PR #1](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/pull/1), [CI](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/actions/runs/48167241443).
