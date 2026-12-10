---
id: BOIP-DOC-026
title: DS-001 SCVS source validation
version: 0.1.7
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


## L05 — financial grain and semantic acceptance design (2026-12-10)
No new primary formula evidence obtained in this batch. E01/E04 are previously recorded documentary references, not proof of actual row grain. Candidate keys: expediente for company; (expediente, anio), id_estado_financiero, (expediente, anio, id_estado_financiero) for financial records. Test completeness, uniqueness and functional dependencies within and across snapshots. Never choose latest declaration by maximum identifier without documented ordering and revision policy. Distinguish fiscal period, filing date, revision date and acquisition timestamp. Consolidated versus standalone statements and reporting population remain unresolved.
Aggregation policy: revenue and profit are conditionally additive across nonoverlapping entities and periods with compatible currency, scope and accounting definitions; assets and equity are stock measures, not additive across time; employee count is not automatically additive across time or overlapping entities; ranks and ratios are nonadditive. ROE/ROA formulas, denominator basis and ratio/percent scale require official verification. Ratio of sums is a distinct aggregate from arithmetic mean of company ratios; negative or zero denominators require explicit policy. No silent zero imputation. CIIU joins require verified version and grain; company current attributes must not silently overwrite historical classifications.
Synthetic acceptance cases (proposed, not executed): FIN-01 two versions of one company-year with revenues 100 and 120 must not yield 220 as annual revenue; unresolved revision policy blocks metric. FIN-02 two financial rows joined to two matching dimension rows produce four rows; reject unexpected fanout and reconcile pre/post counts and sums. FIN-03 profit/equity pairs (10,100),(20,400) yield mean individual ratio 7.5% versus ratio of sums 6%; neither labeled official sector ROE without verified definition. FIN-04 assets 100 and 120 across successive years must not be reported as 220 period-end assets. FIN-05 missing denominator or zero denominator must not silently produce zero ratio. FIN-06 distinguish coverage at published cut from current coverage and population-wide inference.
L05 design partial: official formulas, units, revision policy, statement scope, temporal coverage and empirical cardinalities remain unresolved. No acquisition or executable tests; research-only gate unchanged. Next L06 bounded acquisition design and consolidated blockers; TD-003/005 remain open.


## L06 — reproducible acquisition design (2026-12-10)
Design only. Authorization remains research-only. No network acquisition code, transfer, database or executable tests added.
State machine: BLOCKED -> AUTHORIZED -> TRANSFERRING -> VERIFIED_BYTES -> PROFILED -> CONTRACT_ACCEPTED -> ELIGIBLE_FOR_STAGING. Any failure stops downstream transitions; acquisition authorization is resource-, purpose- and time-scoped, and does not imply staging authorization. Persist failure metadata without raw values or secrets. No automatic retry on rights, privacy, schema, certificate or origin failure.
Proposed manifest fields: manifest_version, resource_id, approved_source_url (no credentials), authorization_reference, retrieved_at_utc, byte_count, sha256, content_type_observed, contract_version, profiler_version, acquisition_status, profile_report_reference. Optional observed ETag/Last-Modified are hints, not identity or authenticity. Record failed attempts separately; never fabricate successful digest or timestamp. Exact-byte hash plus resource ID identifies a snapshot within the authorized storage scope; acquisition events remain distinct even for identical bytes. No overwrite; concurrent writers need exclusive publication or locking. Revalidate authorization before reuse. Manifest publication and file publication require recoverable consistency; no claim of cross-file atomicity.
Transfer: approved HTTPS endpoint only, validate TLS, block unapproved redirects, bounded streaming into restricted temporary storage, enforce time/size/disk limits, verify complete transfer, compute digest, publish immutable-by-policy snapshot only after checks. No automatic decompression unless separately approved and bounded. Numeric limits, retry budget and retention remain TBD; T001 default limits are not production sizing evidence. Retry only transient failures with bounded backoff and respect provider policy. No scraping fallback without separate approval.
T001 integration: run existing local profiler against approved snapshot, reconcile report hash with manifest, fail on mismatch or profiler limits; profiler output may itself require restricted handling. Contract validation and semantic gates remain separate. No raw data in Git or CI. PostgreSQL staging requires separate approval and validated schema.
Proposed synthetic acceptance cases ACQ-01 denied authorization causes zero network calls; ACQ-02 invalid TLS/redirect rejected; ACQ-03 interrupted/oversized transfer never published; ACQ-04 identical bytes deduplicate snapshot but retain event provenance; ACQ-05 changed bytes produce new snapshot; ACQ-06 concurrent attempts cannot overwrite; ACQ-07 hash mismatch blocks profiling/staging; ACQ-08 schema/privacy failure blocks downstream processing; ACQ-09 crash recovery detects orphan manifest/file and fails closed; ACQ-10 logs and CI contain no raw values or secrets. Not executed.
L06 design recorded, implementation deferred. L07 must consolidate existing blockers rather than add speculative controls: direct endpoints, resource-specific rights, complete dictionary, formulas and revision policy, privacy review, retention and infrastructure limits. Empirical grain checks require separately authorized acquisition. TD-003/005 remain open. No merge authorization.


## L07a — documentary blocker resolution (2026-12-10)
E01 directly reopened: https://appscvsmovil.supercias.gob.ec/ranking/reporte.html . Documented field inventory (not observed CSV headers):
R01 (6): expediente, ruc, nombre, tipo, pro_codigo, provincia.
R03 (2): ciiu, descripcion.
R04 (2): id_segmento, segmento.
R02 (53): anio, expediente, posicion_general, cia_imvalores, id_estado_financiero, ingresos_ventas, activos, patrimonio, utilidad_an_imp, impuesto_renta, n_empleados, ingresos_totales, utilidad_ejercicio, utilidad_neta, cod_segmento, ciiu_n1, ciiu_n6, liquidez_corriente, prueba_acida, end_activo, end_patrimonial, end_activo_fijo, end_corto_plazo, end_largo_plazo, cobertura_interes, apalancamiento, apalancamiento_financiero, end_patrimonial_ct, end_patrimonial_nct, apalancamiento_c_l_plazo, rot_cartera, rot_activo_fijo, rot_ventas, per_med_cobranza, per_med_pago, impac_gasto_a_v, impac_carga_finan, margen_bruto, margen_operacional, rent_neta_ventas, rent_ope_patrimonio, rent_ope_activo, roe, roa, fortaleza_patrimonial, gastos_financieros, gastos_admin_ventas, depreciaciones, amortizaciones, costos_ventas_prod, deuda_total, deuda_total_c_plazo, total_gastos.
cia_imvalores documented mapping 1=yes, 0=no. Physical token encoding unknown. Annual summary population described as active companies with submitted financial statements; historical status timing unresolved. No explicit resource license on inspected page; citation requested and personalized report purpose stated. No CSV link followed.
E10: SCVS Dirección Nacional de Investigación y Estudios, https://appscvsmovil.supercias.gob.ec/ranking/recursos/referencia_indicadores.pdf , 16 pages, consulted 2026-12-10. R05 direct documentary URL confirmed. Page 1: ROE=net profit/equity; ROA=net profit/total assets; current ratio=current assets/current liabilities; gross margin=(sales-cost of sales)/sales; leverage=assets/equity. Formula evidence does not establish CSV scaling, rounding or actual implementation. Page 1 payment period denominator purchases conflicts with section 3.5 (PDF page 10) denominator inventories and mislabeled equation. Block reproduction of per_med_pago pending clarification. Page 2 footnote excludes zero indicators from branch/subbranch medians; do not generalize to all statistics or silently discard zeros. Preserve source methodology separately from BOIP metrics.
L04 documentary inventory reconciled (63 fields across four resources); physical schema, privacy review and allowlist remain open. L05 selected formulas documented, discrepancy and revision/grain remain open. L01 R05 endpoint resolved; CSV endpoints still unresolved. L02 rights still unresolved. No real business records acquired. Next prioritize resource-specific terms and remaining endpoint metadata; no acquisition authorization. TD-003/005 open.
