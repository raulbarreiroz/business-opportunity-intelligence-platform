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

## Finding dispositions — 2026-12-11
| Finding | Disposition | Remaining gate |
|---|---|---|
| H-PUB-01 | Upstream Python template and CC0 verified; provenance note added without changing exclusion rules. | Scoped remediation implemented; exact historical revision unknown; fresh CI and semantic acceptance pending. |
| H-PUB-02 | Existing 46-reference register and reliance restrictions retained. Portfolio claims limited to synthetic implementation. | Claim-specific verification and attribution remain open; no external-source reliance authorized. |
| H-PUB-03 | Current-tree minimization of detailed CIIU mappings and duplicated descriptions in BOIP-DOC-024/023; aggregate structural findings and engineering controls retained. | Historical exposure, workbook authenticity, resource rights and residual corpus review unresolved; no redistribution clearance. |
| H-PUB-04 | Removed account-specific subscription/dashboard details from current execution profile. | Historical copies remain; owner review before history rewrite or visibility change. |
| H-PUB-05 | No open-source license asserted; license choice not mandatory for presenting own work. | Owner decision required before licensing distribution; third-party rights independent. |
| H-PUB-06 | Reject shallow Git checkout; reduce future CI logs to counts and redacted findings. CI239 baseline 565 blobs, no matches. | Pattern screening not exhaustive; specialized scanner, binary and metadata review not executed. Fresh CI required. |
| H-PUB-07 | Functional classification and targeted provenance reads recorded; no authorship certification claimed. | Full file-level content/provenance review remains open. |

Proportional methodology: establish frozen initial baseline, then review changed files, new reachable objects, new dependencies and claims; repeat baseline after incident, visibility change, real-source enablement or deployment. Mandatory gates remain activity-specific; no external promotion clearance, no real acquisition, no merge authorization. Current-tree mitigation is not historical erasure.

## Direct provenance evidence
2026-12-11: github/gitignore Python.gitignore upstream blob 2a58ecc113325340e28eaeb5cca80d48740f4006; 182 nonempty local lines match upstream lines, historical exact revision unknown. Upstream license CC0 1.0 verified from LICENSE. Attribution: https://github.com/github/gitignore/blob/main/Python.gitignore. actions/checkout pinned 3d3c42e5aac5ba805825da76410c181273ba90b1 LICENSE directly read, MIT, GitHub Inc. and contributors, 2018; https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE. Dependency invoked, not vendored. INEC SIN https://aplicaciones2.ecuadorencifras.gob.ec/SIN/ indexed official page inspected, offers CIIU 4.0/4.1 and states all rights reserved. No resource-specific derivative reuse permission established; no workbook retrieved. CI243 exact prior head passed workflow, 114 files, 34 refs, 2009 objects, 571 blobs, zero matches/exclusions. New audit regression tests require fresh CI. No blanket clearance.

## H-PUB-01 remediation checkpoint
Direct recheck 2026-12-11: upstream Python.gitignore blob `2a58ecc113325340e28eaeb5cca80d48740f4006` and LICENSE blob `670154e3538863b2d9891fd5483160fbdfc89164` (CC0 1.0 Universal). The pre-remediation local template portion equals the reference template after removing only the upstream db.sqlite3-wal and db.sqlite3-shm lines and normalizing trailing whitespace. BOIP-specific exclusions are separate. Added provenance comments only; no ignore rule changed. CC0 permits reuse and adaptation within its scope; attribution is retained for traceability, not as a CC0 condition. Exact historical import revision remains unknown. No repository-wide license or third-party clearance inferred. Scoped H-PUB-01 remediation implemented, pending exact-head CI and semantic acceptance; overall publication NO-GO unchanged.

## H-PUB-03 remediation checkpoint
2026-12-12. Scoped document changes: `docs/business/ciiu-structural-audit.md` and `docs/governance/reference-verification.md` checkpoints 46–48. Detailed candidate pairs, activity descriptions and CPC correspondence tables withheld from current versions; aggregate counts, methodological recipe, quarantine, hierarchy and semantic acceptance controls retained. Frozen evidence revision 5d6d6510dcdc4318e46cc210edef9f7d2807767e. No new workbook processing, legal permission, history rewrite or private storage created. Residual mentions elsewhere, historical Git objects, source authenticity and rights require review. No claim that code identifiers are inherently protected; minimization is precautionary. H-PUB-03 remains blocking for publication clearance and real-source exploitation; exact-head CI and semantic review pending.

## H-PUB-03 local revalidation and residual correction
Owner-provided BOIP-H-PUB-03-revalidation.tar.gz, timestamp 2026-12-12T14:43:05Z, base 5d6d6510dcdc4318e46cc210edef9f7d2807767e, head 4fc9427cfbad50f1f0d613c2c1181355cd9a83ea: 115 tracked paths, six residual code-pattern matching lines in industry-map (2) and reference-verification (4), 91 classification-reference lines, 13 cross-reference lines, empty diff-check output. CI run 48986729311 passed at that head. Corrected six residual lines and ambiguous parent/child wording; clarified historical checkpoint scope. Text-pattern scan is bounded, not rights clearance or binary inspection. Fresh CI and final-tree verification pending. Historical exposure and resource rights remain blocking; no acquisition or merge authorized.


## Resource rights matrix — 2026-12-12
Documentary decision only. A=access to documentation, S=storage, T=transformation, I=integration, C=commercial use, R=redistribution. D=documentary consultation only; P=permission evidence scoped to license, subject to privacy and other gates; U=unverified; B=blocked by BOIP policy pending specific evidence or permission. P is not operational approval. Historical catalog assertions are not fresh verification. All real transfers remain NO-GO.
| Resource (local matrix key) | A | S | T | I | C | R | Evidence / remaining gate |
|---|---|---|---|---|---|---|---|
| SCVS R01 bi_compania.csv | D | U | U | U | U | U | DS-001; exact endpoint, corporate/person field review |
| SCVS R02 bi_ranking.csv | D | U | U | U | U | U | filing scope, revision, license |
| SCVS R03 bi_ciiu.csv | D | U | U | U | U | U | classification provenance and rights |
| SCVS R04 bi_segmento.csv | D | U | U | U | U | U | endpoint, terms |
| SCVS R05 indicator methodology PDF | D | U | U | U | U | U | documentary formulas only; no reproduction grant |
| SCVS R06 annual ranking archives | D | U | U | U | U | U | identify exact edition and terms |
| SCVS R07 sector indicators | D | U | U | U | U | U | identify exact resource |
| INEC CIIU 4.0 / 4.1 official releases | D | U | U | B | U | U | H-PUB-03; separate edition-specific decisions required |
| INEC local v2 workbook | D | B | B | B | B | B | unauthenticated, no operational use |
| INEC REEM published aggregate tables | D | U | U | U | U | U | release-specific reuse and scope |
| INEC REEM ANDA 1312 microdata | D | U | U | B | B | B | historical catalog reports research-only aggregate terms; exact terms not freshly retrieved |
| INEC REEM ANDA 1314 microdata | D | U | U | B | B | B | separate terms required |
| INEC ENESEM 2024 aggregate tables | D | U | U | U | U | U | weights, release, rights |
| INEC ENESEM 2024 microdata | D | U | U | B | B | B | confidentiality and exact access terms |
| BCE national accounts series | D | U | U | U | U | U | exact series, vintage, license |
| BCE quarterly report 2024 | D | U | U | U | U | U | historical attribution permission not freshly verified; not dataset license |
| SRI multidimensional statistics CSV | D | U | U | U | U | U | guide license not automatically dataset license |
| SERCOP OCDS bulk JSON | D | P | P | P | P | P | official policy section 6 CC BY 3.0 Ecuador; attribution/source link, privacy |
| SERCOP OCDS bulk CSV | D | P | P | P | P | P | same policy sections 2.2 and 6; exact archive and privacy gate |
| SERCOP OCDS API records | D | P | P | P | P | P | API documentation license; no live API call |
| SENAE historical import files | D | U | U | U | U | U | identify file, grain and license |
| SENAE current open-data catalog | D | U | U | U | U | U | identify exact dataset |
| World Bank WDI NV.SRV.TOTL.ZS | D | U | U | U | U | U | default CC BY 4.0 with additional terms verified; exact series exception check pending |
| World Bank WDI agriculture/industry series | D | U | U | U | U | U | identify exact indicator codes and exceptions |
Fresh primary documentary evidence: SERCOP https://datosabiertos.compraspublicas.gob.ec/PLATAFORMA/documentos/politica-publicacion-SERCOP-OCDS.pdf sections 2.2, 3.1, 6 (bulk JSON/CSV, exclusions, CC BY 3.0 Ecuador commercial and republication permission with source link); https://datosabiertos.compraspublicas.gob.ec/PLATAFORMA/datos-abiertos/api (documented license field, not live execution). World Bank https://data.worldbank.org/summary-terms-of-use (default CC BY 4.0 commercial/adaptation/distribution with additional terms unless metadata says otherwise). Exact INEC 1312 terms search did not retrieve matching resource; do not substitute other surveys. No dataset downloads or record processing. Prioritize SERCOP license-supported candidate for pre-transfer gates; retain SCVS as business priority pending rights. Resolve duplicate DS-003 BCE/ENESEM catalog identifier in later controlled increment; matrix keys do not silently renumber canonical IDs. H-PUB-03 editorial correction deferred unless included in this increment. No legal certification, no merge authorization.
