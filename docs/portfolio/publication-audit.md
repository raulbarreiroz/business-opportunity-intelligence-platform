---
id: BOIP-DOC-034
title: Portfolio publication audit
version: 1.0.0
status: proposed
type: specification
owner: repository-maintainer
---
# PF-06 — publication audit
2026-12-11; Issue #38 / PR #40. Reviewer: assistant self-review, not independent assurance. Initial inspected HEAD 64e35d26a12789cf35bed58bd15184c710f00c80; base cdce63a74b3e1f469c675eb49b02cd2eaf7dfb0f. Repository metadata reports public visibility. No visibility change made.
## Evidence and limitations
- Full eight-file PR diff reviewed. Demo uses built-in synthetic fixtures and temporary workspace, no external acquisition, network or credentials. No apparent sensitive records or secrets in inspected diff; this is not a repository-wide scan.
- LICENSE and LICENSE.md exact reads returned 404. Indexed searches for LICENSE, COPYING, .env, pem, csv, xlsx, sqlite3, BEGIN PRIVATE KEY, api_key and password returned no matches. Search index coverage unknown; negative results do not prove absence. No license grant inferred.
- .gitignore includes .env and some local secret paths; ignore rules do not protect already tracked files or history.
- Full tree, all refs/history, secret scanning alerts, personal-data inventory and third-party attribution/rights have not been verified. Existing reference verification debt remains open. No external legal clearance.
- CI236 passed 125 tests at initial HEAD; subsequent documentation changes require fresh CI. No performance, customer impact, official SCVS equivalence or real-data claims.
## Decisions
GO for bounded synthetic technical review; NO-GO for claiming comprehensive publication clearance, open-source licensing, external promotion or new release until mandatory privacy, secrets and rights checks pass. Existing public visibility is a risk requiring owner review, not authorization to change settings. Merge requires exact-revision CI, semantic acceptance and owner approval separately.
## Remaining controls
Owner to establish license intent and rights inventory; perform full tracked-tree and reachable-history secret/privacy scan (including branches and tags), review alert settings and remediate findings without exposing values; verify third-party materials and attribution. Reassess publication after evidence is recorded. No paid tools or real acquisition authorized.

## CI239 baseline and classification
See [frozen inventory](publication-inventory.md): 113 paths classified by function, 34 visible refs, 1981 objects, 565 blobs, zero exclusions and pattern matches. CI239 passed 125 tests. Targeted provenance review identifies unresolved upstream template, external references, CIIU derived material and owner account context. Full individual content and rights review remains open. License is conditional for open-source distribution, not required merely to show own work. No public promotion clearance or independent assurance.
