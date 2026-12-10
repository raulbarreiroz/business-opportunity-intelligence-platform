---
id: BOIP-DOC-026
title: DS-001 SCVS source validation
version: 0.1.1
status: proposed
type: specification
owner: repository-maintainer
---
# BOIP-P01-T002 — source validation

## Decision and scope
Owner authorized CONDITIONAL GO for research only on 2026-12-10. No acquisition of business records, scraping, database loading, redistribution or commercial exploitation. T001 merged via PR #16 at b8d1b3420b8aa6687a6edce671abbbf1de4b5f59; [reconciliation](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/pull/16#issuecomment-7598772891). TD-003/005 remain open.

## Evidence inventory
Candidate official landing page: https://appscvsmovil.supercias.gob.ec/ranking/reporte.html (user-provided locator; exact resource links and current conditions require verification). Prior conversation identified candidate filenames bi_compania.csv, bi_ranking.csv, bi_ciu.csv, bi_segmento.csv and referencia_indicadores.pdf. Treat these as unverified until exact official locators and evidence are recorded. Prior legal interpretations of LOTAIP and LOPDP are hypotheses pending primary-text verification; no legal clearance claimed.

## Research contract
Record publisher, exact resource locator, publication/revision and consultation dates, terms, permitted purpose, privacy classification, restrictions and evidence for each resource. Distinguish consultation, acquisition, storage, transformation, publication and commercial reuse. Candidate fields, keys, units, CIIU version, encoding, delimiter and grain remain hypotheses. Do not infer uniqueness or join cardinality. Financial aggregation is blocked until grain and units are established.

## Acquisition design (not authorized)
Prefer publisher-provided files over scraping. Future acquisition requires separate owner decision, verified rights and privacy/security controls, bounded transfer and storage, immutable snapshot and checksum, T001 profiling, schema and semantic acceptance. No raw records in public Git. Empirical checks requiring actual records are deferred to a separately authorized task.

## Acceptance
Evidence-backed resource-specific GO, CONDITIONAL GO or NO-GO for a defined purpose; unresolved prerequisites explicitly block affected operations. Research-only conditional permission is not acquisition permission. Record exact sources and limitations, review diff and knowledge dimensions, run applicable CI, and obtain explicit merge authorization. No empirical or commercial validation claimed.

## L01 — primary documentary evidence (2026-12-10)
- E01: SCVS, Ranking de Compañías, https://appscvsmovil.supercias.gob.ec/ranking/reporte.html , publisher citation dated 2023-02-16, consulted 2026-12-10. Sections Descripción de datos, Concepto y fórmula de los indicadores, Archivos resumen ranking, Referencia y cita. Confirms named resources, published field descriptions, download controls, declared 24-hour refresh and annual rankings 2010–2025 inclusive. Does not establish actual refresh, file bytes, direct endpoint, license or uniqueness.
- E02: SCVS, Informe de rendición de cuentas preliminar 2024 nacional, p.99, https://www.supercias.gob.ec/portalscvs/doc/institucion/rc/RendicionCuentas2024/INFORME_DE_RENDICION_DE_CUENTAS_PRELIMINAR_2024_NACIONAL.pdf#page=99 , consulted 2026-12-10. Corroborates resource inventory and spelling bi_ciiu.csv.
- E03: SCVS, Informe final de rendición de cuentas nacional 2023, p.76, https://www.supercias.gob.ec/portalscvs/doc/institucion/rc/RendicionCuentas2023/INFORME_FINAL_DE_RENDICION_DE_CUENTAS_NACIONAL_2023.pdf#page=76 , consulted 2026-12-10. Historical spelling bi_ciu.csv differs from E01/E02; no byte identity or alias assumed.
- E04: SCVS, La SCVS difunde informe actualizado del Ranking Empresarial 2025, 2026-05-13, https://www.supercias.gob.ec/portalscvs/Noticias/Noticias.php?seccion=noticia-130520261 , consulted 2026-12-10. Reports 149165 filings against 172641 active companies at the stated cut; arithmetic ratio about 86.40%, not verified current coverage or a census of all Ecuadorian enterprises. Progressive revisions explicitly expected.

Internal resource IDs: R01 bi_compania.csv; R02 bi_ranking.csv; R03 bi_ciiu.csv (corrected current documentary name); R04 bi_segmento.csv; R05 referencia_indicadores.pdf; R06 annual rankings; R07 indicators by economic activity (new candidate; format unknown). All share DS-001 prefix. E01 confirms published download controls but the text extraction does not expose target URLs. No download links followed, no record acquisition. L01 documentary inventory verified; direct endpoints remain unresolved. Next: inspect link metadata without retrieving data, and verify resource-specific rights. Research-only decision unchanged.
