# ADR-0001: CI-first validation
Status: Proposed; acceptance requires owner approval of this PR.
Context: public repository, zero additional budget, agents may lack local runtime.
Alternatives: LOCAL_FIRST, CI_FIRST, HYBRID.
Decision: CI_FIRST with standard GitHub Actions hosted runner; local tests optional. Keep draft until required checks pass; explicit merge authorization.
Consequences: centralized evidence, remote execution dependency, potential queue delays. Avoid paid runners and unnecessary artifacts. Reconsider if visibility, cost, runner access or security constraints change.