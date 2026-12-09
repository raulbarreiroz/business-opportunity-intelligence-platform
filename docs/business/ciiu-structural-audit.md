---
id: BOIP-DOC-024
title: CIIU Structural Audit
version: 1.0.0
status: proposed
type: report
owner: repository-maintainer
---

# CIIU structural comparison — BOIP-GOV-007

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
