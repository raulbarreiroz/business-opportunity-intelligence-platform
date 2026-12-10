---
id: BOIP-DOC-024
title: CIIU Structural Audit
version: 1.0.7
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

Actual local recalculation confirmed these counts, C322 absent in both target columns while C3220 remains, and eight reused source codes: C1430.03→C1430.04; C1512.03→C1512.04; C1520.03→C1520.06; C2220.3→C2220.4; C2220.30→C2220.40; C3211.06→C3211.08; C3212.02→C3212.03; G4641.32→G4641.34. Observation counts: 3027 blank, 48 new activity, 19 recoding, 4 description modification, 2 new subclass, 1 recoding and description modification. Counts are structural observations, not semantic equivalence. Shared description column cannot reconstruct original 4.1 descriptions independently.

## Decision
Preserve version plus code as candidate unique key; versioned many-to-many crosswalk with evidence and validation status. Block cross-version joins until mapping validated. Do not repair C322 automatically. Official concordance, full semantic review, provenance and rights pending. No data ingestion or schema implementation authorized. Learning: hashing, set comparison, hierarchy integrity and semantic drift.

## Independent reproduction — checkpoint 16
2026-12-09: actual second execution using Python standard library zipfile, xml.etree.ElementTree, unicodedata and collections. Read xl/sharedStrings.xml and xl/worksheets/sheet1.xml, resolve shared string cells by index, skip header, map columns by cell reference. SHA-256 independently recalculated with sha256sum: both match table above. Physical row counts including header 3044 and 3102. Recomputed all six table metrics for both target columns, observation histogram, C322 absence/C3220 presence, and all eight reused-code pairs: exact agreement. This is independent parser reproduction by the same reviewer, not independent human review. No upstream provenance, semantic equivalence or redistribution clearance established. No permanent executable script added in this increment.

## Integration prerequisites
Before integration verify publisher release identity, resource-specific rights, uniqueness of version/code keys, hierarchy integrity and reviewed mapping cardinalities. Quarantine unresolved mappings and reconcile counts before and after joins. Candidate official source locators for later verification: https://aplicaciones2.ecuadorencifras.gob.ec/SIN/ and https://anda.inec.gob.ec/anda5/index.php/catalog/1103/related-materials . Not retrieved in this increment; no authenticity or license inferred. See [reference verification](../governance/reference-verification.md).


## B04 — official-source contrast
Observed indexed official sources 2026-12-09: INEC SIN https://aplicaciones2.ecuadorencifras.gob.ec/SIN/ciiu4.php (turn994916search2) lists national 4.0 and 4.1 PDF/Excel releases, not a separately labeled v2; INEC 4.1 cover https://aplicaciones2.ecuadorencifras.gob.ec/SIN/descargas/ciiu1.pdf#page=1 (turn994916search25) dated July 2023; REESS March 2024 guide table 6 p.14 https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Economicas/Estadistica_empleo_seguridad_social/2024/Marzo/03_2024_REESS_Guia_uso_BDD.pdf#page=14 (turn994916search27) documents 4.1 variables at four aggregation levels, not REEM adoption. UNSD ISIC Rev.4 manual para195 https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_publication_English.pdf#page=56 (turn994916search24) explains need for correspondence tables. UNSD Rev4–5 technical note 25 Oct 2024 paras1–2 https://unstats.un.org/unsd/classifications/Meetings/UNCEISC2024_2nd/Session_6_Bk_2_Technical_Note.pdf#page=1 (turn994916search26) describes class-level mapping, change types and content descriptions; international Rev5 is distinct from Ecuador 4.1. No national crosswalk retrieved, no workbook downloaded or rehashed, no rights clearance. Historical counts and hashes above were read from repository, not recalculated. Keep all local mapping candidates unvalidated, including equal code/label/level and eight reported recodings; C322 hierarchy anomaly remains unresolved. Require publisher/version identity, official definitions including inclusions/exclusions, direction/cardinality, evidence locator, reviewer and status for each mapping; splits/merges require allocation evidence before quantitative joins. Quarantine unknown mappings; no automatic hierarchy repair or cross-version joins. See [checkpoint 44](../governance/reference-verification.md).


## B04.2 — publication identity
2026-12-09 indexed official metadata actually inspected: INEC SIN https://aplicaciones2.ecuadorencifras.gob.ec/SIN/ (turn265893search0) lists official 4.0 and 4.1 PDF/Excel, no separate v2 label; direct open of ciiu4.php failed (turn265893view0), indexed result turn265893search1 available. 4.1 cover July 2023, Unidad de Analisis de Sintesis https://aplicaciones2.ecuadorencifras.gob.ec/SIN/descargas/ciiu1.pdf#page=1 (turn265893search8). INEC presentation hosted by UNSD https://unstats.un.org/unsd/classifications/Workshops/Santiago2025/Session8.4_Ecuador_CIIU_CPC.pdf#page=12 (turn265893search9) corroborates menu labels. Historical ANDA ENESEM 2017 https://anda.inec.gob.ec/anda5/index.php/catalog/781/related-materials (turn265893search5) lists ZIP metadata date 2012-05-08 and member CIIU4 2012-05-18.xlsx; distinct dates not reconciled. REEM 2023 definitive https://anda.inec.gob.ec/anda5/index.php/catalog/1103/variable/V893 (turn265893search3) identifies CIIU4.1 section for establishments, catalog ID ending v2.1, created June 10 2025 modified June 11; REEM 2024 definitive https://anda.inec.gob.ec/anda5/index.php/catalog/1312/variable/V1131 (turn265893search4) labels enterprise series 2012–2024 section CIIU4.0 and 4.1, catalog ID ending v2.1, created/modified June 24 2026. Catalog version is not classifier version. No exact transition year inferred from mixed label. No binary acquisition or checksum comparison. Historical ciiu.xlsx (196454 bytes) and ciiu 4.1 v2.xlsx (224665 bytes), sheet labels and hashes in BOIP-DOC-024, do not establish publisher identity. Keep v2 as local label, not official revision; no semantic or rights clearance. Require official resource URL, release identifier, retrieval date and publisher checksum or authorized byte comparison before authentication. See [checkpoint 45](../governance/reference-verification.md). Cross-version joins remain blocked.


## B04.3 — individual recoding dispositions
Actual search results inspected 2026-12-09: INEC SIN https://aplicaciones2.ecuadorencifras.gob.ec/SIN/ (turn856758search0) and official 4.1 PDF excerpts https://aplicaciones2.ecuadorencifras.gob.ec/SIN/descargas/ciiu1.pdf#page=39 (turn856758search5), https://aplicaciones2.ecuadorencifras.gob.ec/SIN/descargas/ciiu1.pdf#page=115 (turn856758search8). Three source codes directly observed, zero target definitions established, five pairs without code-specific evidence. No full PDF or dataset acquired. No official crosswalk or complete inclusion/exclusion comparison established. Local v2 is not authenticated. All eight pairs remain quarantined; no cross-version joins.

| Historical source | Local candidate | Observed evidence | Cardinality | Semantic status |
|---|---|---|---|---|
| C1430.03 | C1430.04 | No code-specific excerpt retrieved | 1:1 candidate only | Unvalidated |
| C1512.03 | C1512.04 | Official 4.1 p39 source code: contracted support for luggage and saddlery manufacturing; target not established | 1:1 candidate only | Unvalidated |
| C1520.03 | C1520.06 | Official 4.1 p39 source code: contracted footwear manufacturing support; target not established | 1:1 candidate only | Unvalidated |
| C2220.3 | C2220.4 | No code-specific excerpt retrieved; parent mapping cannot be inferred from child | 1:1 candidate only | Unvalidated |
| C2220.30 | C2220.40 | No code-specific excerpt retrieved | 1:1 candidate only | Unvalidated |
| C3211.06 | C3211.08 | No code-specific excerpt retrieved | 1:1 candidate only | Unvalidated |
| C3212.02 | C3212.03 | No code-specific excerpt retrieved | 1:1 candidate only | Unvalidated |
| G4641.32 | G4641.34 | Official 4.1 printed p120 PDF index page115 source code: wholesale fur-bearing leather articles; target not established | 1:1 candidate only | Unvalidated |

See [checkpoint 46](../governance/reference-verification.md). Require both version-specific definitions and reviewed cardinality before acceptance.


## Checkpoint 47 — B04.3 individual search follow-up
2026-12-09; parent d359c2d0f5346febe1472bf8142df3b574f7cd53; Governance CI 48402173932 success. Actual web batch of 16 individual exact-code searches restricted to ecuadorencifras.gob.ec returned official 4.0 origin evidence for all eight (SIN correspondence or CPC technical sheets). No target definition retrieved; absence from results is not proof of nonexistence. CPC links are product correspondences, not cross-version activity mappings. No full inclusion/exclusion comparison. G4641.32 has matching scope in official [4.0 PDF](https://www.ecuadorencifras.gob.ec/wp-content/uploads/downloads/2022/05/ciiu-1.pdf#page=121) and [4.1 PDF](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/descargas/ciiu1.pdf#page=115), with class-level exclusion G4649.94 observed in both. This challenges the local recoding but does not authenticate v2. C2220.3 parent and C2220.30 child require separate validation. [4.0 CPC correspondence PDF](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/descargas/ciiu4-cpc2.pdf#page=274) also explicitly lists C322 and C3220; this is preliminary evidence for B04.4, not a repair authorization.

| Origin 4.0 | Local target | Origin scope (paraphrase) | Official evidence | CPC 2.0 | Disposition |
|---|---|---|---|---|---|
| C1430.03 | C1430.04 | Knitwear contract support | [INEC](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/co_apo_manufactura.php?id=88223.00.00) | 88223.00.00 | Target unverified; 1:1 candidate only |
| C1512.03 | C1512.04 | Luggage and handbag manufacturing support | [INEC](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/co_apo_manufactura.php?id=88232.00.00) | 88232.00.00 | Target unverified; 1:1 candidate only |
| C1520.03 | C1520.06 | Footwear manufacturing support | [INEC](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/resul_correspondencia.php?ciiu=12&id=C1520.03) | 88233.00.00 | Target unverified; 1:1 candidate only |
| C2220.3 | C2220.4 | Plastic manufacturing support parent category | [INEC](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/resul_correspondencia.php?ciiu=12&id=C2220.3) | None listed | Target unverified; 1:1 candidate only |
| C2220.30 | C2220.40 | Contract plastic manufacturing support | [INEC](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/resul_correspondencia.php?ciiu=12&id=C2220.30) | 88520.00.00; 89200.00.01–04 | Target unverified; 1:1 candidate only |
| C3211.06 | C3211.08 | Jewelry manufacturing support including engraving | [INEC](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/resul_correspondencia.php?ciiu=12&id=C3211.06) | 88902.00.00 | Target unverified; 1:1 candidate only |
| C3212.02 | C3212.03 | Imitation jewelry manufacturing support | [INEC](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/resul_correspondencia.php?ciiu=12&id=C3212.02) | 88903.00.00 | Target unverified; 1:1 candidate only |
| G4641.32 | G4641.34 | Wholesale fur-bearing leather articles | [INEC](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/resul_correspondencia.php?ciiu=12&id=G4641.32) | 61156.00.01 | Target unverified; 1:1 candidate only |

8/8 origin definitions supported, 0/8 targets supported, 0/8 semantic equivalences accepted. All mappings quarantined. REF-034/039 remain scoped; TD-003/005 open. No dataset acquisition, merge or deployment. CI pending.


## B04.4 — C322 hierarchy and integration controls
2026-12-09 actual indexed primary-source excerpts observed: [INEC ANDA CIIU 4.0 p87](https://anda.inec.gob.ec/anda/index.php/catalog/586/download/9347#page=87) (turn967148search4), [INEC SIN CIIU 4.1 p89](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/descargas/ciiu1.pdf#page=89) (turn967148search7), [INEC CIIU 4.0/CPC 2.0 p274–275](https://aplicaciones2.ecuadorencifras.gob.ec/SIN/descargas/ciiu4-cpc2.pdf#page=274) (turn967148search6, turn967148search8). Both classifier excerpts explicitly contain group C322, class C3220 and subclass C3220.0. Historical audit reports C322 missing in both target columns while C3220 remains; not rerun this turn. Thus historical omission conflicts with complete official hierarchy; orphan class if treated as complete classifier. Cause and workbook provenance unknown; no automatic repair. ANDA 4.0 vs SIN 4.1 descriptions differ for C3220.03–06 and .09 (accordion vs wind including accordion; wind vs percussion; percussion vs parts; electronic vs support; other vs other including electronic). SIN CPC correspondence labeled 4.0 p275 instead aligns with several 4.1 descriptions; exact release identity unresolved. Do not infer version-wide mappings or accept semantic equivalence.

Proposed mandatory integration controls (not implemented): immutable source manifest with publisher, resource URL, release/vintage, hash and rights; unique non-null (release_id, code), explicit level and parent relation from authenticated release; validate parent existence in same release, allowed adjacent level, acyclicity and root reachability; distinguish intentionally partial extracts from full classifiers and require explicit coverage manifest; reject or quarantine orphan nodes and descendants before aggregation, never silently synthesize parents; reconcile counts by level, record exceptions and evidence, require reviewer/owner approval for derived corrections with lineage and unchanged raw bytes; test duplicate, missing parent, wrong level, cross-release parent, cycle, valid root and partial extract cases; no cross-version joins without validated mapping and allocation evidence.

See [checkpoint 48](../governance/reference-verification.md).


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
Compare exact release identifiers, dates, errata, scope and publisher statements; do not prefer a newer file merely by filename or date. Preserve both claims and quarantine affected mapping until authoritative clarification or documented review resolves conflict. Apply B04.4 hierarchy controls before mapping; do not synthesize C322. Test missing endpoint, duplicate mapping edge, invalid level, cross-release parent, incomplete split, contradictory scope, missing weights, duplicated measures, residuals and superseded mapping. Tests are specifications, not implemented software. Independent review and owner approval remain pending; CI validates repository governance, not semantic truth.

### B04 consolidation and exit
B04.1–4 historical findings retained with their stated limitations; B04.5 protocol documented. REF-034 publication evidence and REF-039 structural evidence remain scoped, not definitive acceptance. Eight recodings remain quarantined (historically reported 8 origin definitions, 0 target definitions; 0 accepted); all other unreviewed mappings remain unvalidated. Local v2 provenance, official national crosswalk, resource rights, C322 root cause/remediation and conflicting descendant definitions remain open. No new evidence authentication in this increment. TD-003/005 remain open. B05 documentary research may proceed after CI success without lifting any operational gate. No acquisition, implementation, deployment or merge authorized.
