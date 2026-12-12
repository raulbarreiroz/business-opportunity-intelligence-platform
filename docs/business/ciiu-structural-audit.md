---
id: BOIP-DOC-024
title: CIIU Structural Audit
version: 1.0.8
status: proposed
type: report
owner: repository-maintainer
---

# CIIU structural comparison — BOIP-GOV-007

**Controlling evidence status (PR #15, checkpoint 61):** External-source assertions, consultation dates, numeric observations and license descriptions in this document are historical provisional leads, not independently authenticated evidence. Earlier verification wording does not establish reliance. Apply the reference verification register before formal attribution, quantitative reliance or resource use. Local design rules remain in force; no operational authorization. Workbook counts and hashes are reported historical local results, not rerun in the final review; all mapping candidates remain quarantined.

2026-12-09. User-supplied workbooks, locally inspected with Python/openpyxl; no upstream authenticity or redistribution clearance. No raw files committed.

| File | SHA-256 | Bytes | Sheet |
|---|---|---:|---|
| ciiu.xlsx | a23971af7b2c7bf652716cb170a31db01aae0117789ea98afb296bd32504c3d1 | 196454 | Hoja1 |
| ciiu 4.1 v2.xlsx | f5e6c7ddb03dde33adeb05537783277a3f9366fe8b0f4dde4e71a85ffa2b582c | 224665 | CIIU 4.1 V2 |

Hoja2 and Hoja3 excluded: comparison targets main classifier sheet only. First workbook version designation inherited from user context, not independently authenticated. Second workbook shares description and level across both code columns.

## Reproduction
With openpyxl available locally, load data_only=True; read first worksheet values, skip header. For first workbook map column 0 to normalized column 1 and level column 2. For second workbook independently map columns 0 and 1 to normalized column 2 and level column 3, excluding '-' and None. Normalize descriptions with ' '.join(unicodedata.normalize('NFC', str(value)).upper().split()). Preserve code strings. Compare key intersection, set differences and tuple equality. Dictionary/set operations expected O(n+m) time and space excluding text length and workbook loading. Duplicate keys would overwrite: validate uniqueness before operational use. This is a reproduction recipe, not an installed production engine.

| Metric | 4.0 to 4.1 | 4.0 to 4.1 v2 |
|---|---:|---:|
| Source unique codes | 3043 | 3043 |
| Target unique codes | 3051 | 3101 |
| Common codes | 3042 | 3030 |
| Target-only | 9 | 71 |
| Source-only | 1 | 13 |
| Common code with equal normalized description and level | 3038 | 3019 |

Historical local recalculation reported agreement with the aggregate counts, one missing parent category and eight candidate recodings. Detailed codes, activity descriptions, product correspondences and observation-level breakdowns are withheld from the current public document pending provenance and rights review. Counts are structural observations, not semantic equivalence. Shared description column cannot reconstruct original 4.1 descriptions independently.

## Decision
Preserve version plus code as candidate unique key; versioned many-to-many crosswalk with evidence and validation status. Block cross-version joins until mapping validated. Do not repair the affected hierarchy node automatically. Official concordance, full semantic review, provenance and rights pending. No data ingestion or schema implementation authorized. Learning: hashing, set comparison, hierarchy integrity and semantic drift.

## Independent reproduction — checkpoint 16
2026-12-09: actual second execution using Python standard library zipfile, xml.etree.ElementTree, unicodedata and collections. Read xl/sharedStrings.xml and xl/worksheets/sheet1.xml, resolve shared string cells by index, skip header, map columns by cell reference. SHA-256 independently recalculated with sha256sum: both match table above. Physical row counts including header 3044 and 3102. Recomputed all six table metrics for both target columns, observation histogram, the affected hierarchy node absence/the affected hierarchy node presence, and all eight reused-code pairs: exact agreement. This is independent parser reproduction by the same reviewer, not independent human review. No upstream provenance, semantic equivalence or redistribution clearance established. No permanent executable script added in this increment.

## Integration prerequisites
Before integration verify publisher release identity, resource-specific rights, uniqueness of version/code keys, hierarchy integrity and reviewed mapping cardinalities. Quarantine unresolved mappings and reconcile counts before and after joins. Candidate official source locators for later verification: https://aplicaciones2.ecuadorencifras.gob.ec/SIN/ and https://anda.inec.gob.ec/anda5/index.php/catalog/1103/related-materials . Not retrieved in this increment; no authenticity or license inferred. See [reference verification](../governance/reference-verification.md).


## B04 — publication-minimized evidence boundary

H-PUB-03 remediation, 2026-12-12. Historical detailed evidence is referenced by frozen revision `5d6d6510dcdc4318e46cc210edef9f7d2807767e`, not republished here. No new workbook processing or source retrieval. The eight candidate mappings remain quarantined; zero accepted. Local v2 is not an authenticated official release. No rights clearance or official concordance established. Historical Git objects remain accessible; current-tree minimization is not historical erasure. Any private retention requires authorized access and resource rights.

## B04.4 — hierarchy controls

Require authenticated release identity, unique non-null release/code keys, explicit levels and parent relations, parent existence within release, allowed adjacent levels, acyclicity and root reachability. Distinguish partial extracts from complete classifiers. Quarantine orphan nodes and descendants; never silently synthesize missing parents. Reconcile counts by level, preserve lineage, and test duplicate, missing parent, wrong level, cross-release parent, cycle, valid root and partial extract cases. These are proposed controls, not implemented software.

## B04.5 — semantic acceptance protocol (proposed, mandatory gate upon approval)

Purpose: prevent false equivalence and double counting when comparing economic activities across releases. Applies to every mapping, including unchanged labels. Canonical location: BOIP-DOC-024; evidence history: BOIP-DOC-023. No new external retrieval or workbook reproduction in this increment; earlier source assertions are historical records, not independently authenticated here.

### Evidence and decision contract
Record mapping ID, source and target publisher/resource/release IDs, vintage, hashes or authenticated publication identifiers, codes, levels, parent paths, definitions and inclusion/exclusion notes with exact page/section locators and access dates, official correspondence if available, direction, complete mapping group and cardinality, scope comparison rationale, conflicting evidence, reviewer/date, decision/status, permitted use, and supersession history. A missing official crosswalk requires documented comparison of both authenticated definitions and boundaries and independent review; identical code/label, CPC correspondence or search absence alone is insufficient. Keep raw evidence immutable and distinguish local labels from publisher releases.

| State | Entry criterion | Permitted use |
|---|---|---|
| Candidate | Structural or documentary hypothesis | Review only |
| Quarantined | Missing, conflicting or unauthenticated evidence, invalid hierarchy or unknown cardinality | No cross-release join |
| Rejected | Positive evidence contradicts proposed relation | Preserve reason; no join |
| Semantically accepted | Authenticated endpoints, complete scope and cardinality review, hierarchy valid, independent reviewer and owner approval | Conceptual correspondence only |
| Operationally approved | Semantic acceptance plus resource rights, intended use, quantitative allocation where needed, reconciliation tests and separate owner authorization | Only approved use |
| Superseded | New release or evidence invalidates prior decision | Historical audit only; re-review dependent uses |

### Cardinality and quantitative safeguards
1:1 requires equal scope in both directions, not just matching labels. 1:N split, N:1 merge and N:M redistribution require explicit mapping groups and coverage of all affected activities; partial overlap must be labeled, never treated as equivalence. New/retired activities may be unmapped only with positive evidence; unknown is distinct from no correspondence. A conceptual split does not supply allocation weights. Quantitative allocation requires measure-specific, vintage-specific evidence, compatible units/grain, nonnegative weights summing to one per source for exhaustive allocation, explicit residuals for partial coverage, and reconciliation of totals within a documented tolerance. Never sum duplicated source measures after a many-to-many join. No default equal weights.

### Conflicting publications and validation
Compare exact release identifiers, dates, errata, scope and publisher statements; do not prefer a newer file merely by filename or date. Preserve both claims and quarantine affected mapping until authoritative clarification or documented review resolves conflict. Apply B04.4 hierarchy controls before mapping; do not synthesize the affected hierarchy node. Test missing endpoint, duplicate mapping edge, invalid level, cross-release parent, incomplete split, contradictory scope, missing weights, duplicated measures, residuals and superseded mapping. Tests are specifications, not implemented software. Independent review and owner approval remain pending; CI validates repository governance, not semantic truth.

### B04 consolidation and exit
B04.1–4 historical findings retained with their stated limitations; B04.5 protocol documented. REF-034 publication evidence and REF-039 structural evidence remain scoped, not definitive acceptance. Eight recodings remain quarantined (historically reported 8 origin definitions, 0 target definitions; 0 accepted); all other unreviewed mappings remain unvalidated. Local v2 provenance, official national crosswalk, resource rights, the affected hierarchy node root cause/remediation and conflicting descendant definitions remain open. No new evidence authentication in this increment. TD-003/005 remain open. B05 documentary research may proceed after CI success without lifting any operational gate. No acquisition, implementation, deployment or merge authorized.
