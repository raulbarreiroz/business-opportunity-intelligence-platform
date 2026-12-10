---
id: BOIP-DOC-026
title: DS-001 SCVS source validation
version: 0.1.4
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


## L02 — legal research (2026-12-10)
- E05: LOTAIP, Registro Oficial segundo suplemento 245, 2023-02-07, art. 4, https://www.gob.ec/sites/default/files/regulations/2023-08/LOTAIP-2023.pdf#page=3 . Open data definition includes technical and legal conditions for reuse.
- E06: Instituto de la Democracia, LOTAIP art. 7, https://institutodemocracia.gob.ec/lotaip/ . Access, analysis, reprocessing and redistribution rights subject to applicable law.
- E07: LOPDP art. 2(g), government-hosted text, https://www.gob.ec/sites/default/files/regulations/2025-01/01%20Ley%20Org%C3%A1nica%20de%20Protecci%C3%B3n%20de%20Datos%20Personales.pdf#page=5 . Corporate identifiers excluded from material scope; this does not exempt natural-person data in corporate datasets.
- E08: SPDP consultation Oficio SPDP-IRD-2026-0242-O, https://www.spdp.gob.ec/docs/consultas-absueltas/2026-2/oficio-n-spdp-ird-2026-0242-o/ . Context: inter-public-institution communication. General interpretive caution: public accessibility does not remove purpose limitation or other personal-data obligations. Not a BOIP-specific ruling.
- E09: SPDP normative overview, https://www.spdp.gob.ec/docs/proteccion-de-datos-personales/general/normativa/ . Identifies LOPDP RO 459 (2021-05-26), regulation decree 904 RO 435 (2023-11-13), and evolving secondary rules.
All consulted 2026-12-10 via documentary search excerpts. No exhaustive amendment or legal review claimed.

Rights matrix: documentary research permitted by owner; acquisition, local storage, transformation of real records remain blocked pending resource-specific review and owner authorization; aggregate publication, raw redistribution and commercial derived products unresolved and not authorized; natural-person profiling excluded. General statutory support is not proof of resource-specific licensing. No explicit SCVS resource license or terms verified in this batch. L02 partial, not legal clearance. Next: resource-specific terms and L03 field-level privacy/security design. No real records acquired. TD-003/005 unchanged.


## L03 — privacy and security design (2026-12-10)
Design only; no controls implemented or empirically verified. E05–E09 provide preliminary legal context, not resource-specific clearance.
Field policy: deny by default. Candidate corporate expediente, verified corporate RUC, corporate financial measures, province, CIIU and aggregate employee count require explicit approval; company name requires review for natural-person information. Exclude personal identifiers, representatives, natural-person shareholders, private addresses and contacts. Unknown fields block ingestion. Corporate status cannot be inferred solely from identifier format. No personal profiling.
Control / future acceptance test:
- SEC-01: resource-specific approved HTTPS origin and endpoint; reject unapproved hosts, redirects, invalid certificates; test with synthetic transport.
- SEC-02: explicit byte, time, disk and decompression limits; abort oversized or malformed inputs; test boundary and interrupted transfer. Numeric limits TBD, not inherited automatically from T001.
- SEC-03: isolated restricted staging outside repository; no public raw artifacts, secrets or record values in logs; test access and artifact exclusions.
- SEC-04: SHA-256 of exact acquired bytes, source URL, UTC retrieval timestamp, size and contract version; verify mismatch detection. Digest alone does not prove publisher authenticity.
- SEC-05: approved header allowlist and field classification; reject unknown, duplicate or disallowed fields before downstream persistence; test synthetic schema drift. Initial transfer itself requires privacy clearance; filtering is not a substitute.
- SEC-06: least-privilege DB roles and parameterized loading; test unauthorized reads/writes and hostile CSV values. No DB implementation in T002.
- SEC-07: retention, deletion and incident procedure approved before acquisition; minimize temporary copies; test cleanup on failure; do not promise secure erasure. Retention period TBD.
- SEC-08: no external transmission of raw data or personal fields; synthetic fixtures only in CI; test logging and export boundaries, review aggregate disclosure risk before publication.
- SEC-09: acquisition authorization gate defaults closed; fail if resource rights, privacy, storage and owner approval are absent; test negative cases.
- SEC-10: verify storage encryption and key management against actual deployment threat model before real data; TLS in transit does not replace at-rest protection. No FDE or TLS implementation claim.
No raw quarantine is authorized; if unexpected personal data is encountered in a future authorized transfer, stop processing, restrict access, follow approved incident/deletion procedure. L03 design recorded; actual field inventory, retention, infrastructure and tests unresolved. L01 direct endpoints and L02 resource-specific rights remain open. Research-only conditional GO unchanged; TD-003/005 open.


## L04 — provisional data contract (2026-12-10)
Contract DS-001 v0.1.0, research only. E01 is the documentary reference; the following selected field names come from prior documentary notes and require exact dictionary reconciliation. Not a complete schema, not an approved allowlist, no actual records inspected.
| Resource | Candidate source fields | Candidate target type | Validation hypothesis |
|---|---|---|---|
| R01 | expediente, ruc | TEXT | preserve original representation; corporate identity review; uniqueness unknown |
| R01 | nombre, tipo, pro_codigo, provincia | TEXT | privacy review; code-description consistency |
| R02 | anio | SMALLINT | parse integer; period meaning and supported range TBD |
| R02 | expediente, id_estado_financiero | TEXT | candidate identifiers; grain and uniqueness TBD |
| R02 | ingresos_ventas, ingresos_totales, activos, patrimonio, utilidad_neta | NUMERIC | exact decimal parsing; currency, scale, sign and null conventions TBD |
| R02 | roe, roa | NUMERIC | ratio versus percentage, formula and denominator TBD |
| R02 | n_empleados, posicion_general | INTEGER | nonnegative employee count hypothesis; rank ties and missingness TBD |
| R02 | cia_imvalores | BOOLEAN | source token mapping TBD; never coerce arbitrary strings |
| R02 | cod_segmento, ciiu_n1, ciiu_n6 | TEXT | versioned classification and referential integrity hypotheses |
| R03 | ciiu, descripcion | TEXT | classification version, level and uniqueness TBD |
| R04 | id_segmento, segmento | TEXT | code uniqueness and temporal validity TBD |

Contract rules DCV-01–08: (01) preserve source bytes and raw identifiers only after acquisition authorization; (02) validate encoding, delimiter, quoting, header order policy and duplicate headers before parsing; unknown schema blocks downstream load; (03) distinguish absent, empty, whitespace, explicit null tokens and zero; no imputation by default; (04) exact decimal arithmetic, no float conversion for money; no currency/percentage conversion without verified units; (05) retain negative financial values unless a verified domain rule rejects them; (06) profile candidate keys and join multiplicities before constraints; no automatic deduplication or summing across versions; (07) preserve classification version and snapshot provenance; no implicit CIIU crosswalk; (08) synthetic tests for malformed rows, overflow, ambiguous numeric tokens, duplicate keys, orphan joins and schema drift; no real data in CI.
All field nullability, precision, scale, source formats, actual cardinalities and complete header allowlists unresolved. R05 methodological reference, R06 annual archives and R07 sector indicators need separate contracts if selected. T001 profiler supports structural observations but does not establish semantic validity. L04 partial; L05 documentary grain and formula review next. No acquisition, DDL, implementation or CI claim. TD-003/005 open.
