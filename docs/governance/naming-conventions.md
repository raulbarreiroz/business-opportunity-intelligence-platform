---
id: BOIP-DOC-002
title: Repository Naming Conventions
version: 1.0.3
status: proposed
type: governance
owner: repository-maintainer
---
# Naming conventions

**Controlling evidence status (PR #15, checkpoint 61):** External-source assertions, consultation dates, numeric observations and license descriptions in this document are historical provisional leads, not independently authenticated evidence. Earlier verification wording does not establish reliance. Apply the reference verification register before formal attribution, quantitative reliance or resource use. Local design rules remain in force; no operational authorization.
Use Conventional Commits-inspired titles for commits and PRs: type(scope): imperative description. This project extends the specification to PRs and branches; research and data are local types. Use English, lowercase type/scope, concise description, optional ! before colon for breaking changes and a BREAKING CHANGE footer when applicable. Types: feat, fix, docs, refactor, test, ci, build, perf, style, chore, revert, research, data. Scopes: governance, context, documentation, architecture, business, ingestion, database, analytics, bi, ai, api, frontend, security, deployment, quality, agents. New scopes require a reviewed policy change.
Branches: type/BOIP-GOV-NNN-short-description or type/BOIP-Pxx-TNNN-short-description (phase suffix A/B allowed). Use lowercase kebab-case slug. PR body must include Task ID: followed by the matching ID on its own line. PR type must match branch type; individual commits may use other allowed types. Generated merge commits are exempt only when they have multiple parents. Existing merged history is grandfathered; do not rewrite it.
Identifiers: BOIP, P00B, E00.01, BOIP-P00B-T001, BOIP-GOV-003, BOIP-OBJ-001, BOIP-BR-001, BOIP-FR-001, BOIP-SPEC-001, ADR-0001, RFC-0001, BOIP-DOC-001. Use kebab-case filenames except conventional names (README, AGENTS, CONTRIBUTING, SKILL, PROJECT_HANDBOOK, ADR prefixes and tool-required names). Release tags use vMAJOR.MINOR.PATCH when releases exist; no release is implied.
Example: docs(governance): standardize repository naming and traceability; branch docs/BOIP-GOV-003-naming-conventions; Task ID: BOIP-GOV-003.
## Why and validation
Consistent names aid navigation, automation and traceability without encoding every detail in titles. CI checks PR title, branch, matching task ID and PR commit subjects; metadata edits retrigger validation. IDs, filenames and release tags are reviewed manually for now. Structural checks do not prove semantic correctness. Branch protection is separate and must be verified.
Reference: [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/). Local extensions are not claims of upstream requirements.

Source correspondence checked 2026-12-09: [REF-005](reference-verification.md). Mandatory scope, lowercase, imperative wording and PR/branch rules are BOIP-specific.


## B06.1 source boundary
[Checkpoint 55](reference-verification.md) freshly verifies REF-005. Upstream scope is optional and case-insensitive except the uppercase breaking-change token; local mandatory scope, lowercase and imperative English plus branch/PR rules are extensions. Validator coverage and branch protection remain separate checks.
