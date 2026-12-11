---
id: BOIP-DOC-026
title: DS-001 SCVS source validation
version: 0.1.17
status: proposed
type: specification
owner: repository-maintainer
---
# BOIP-P01-T002 — source validation

## Decision and scope
Owner authorized CONDITIONAL GO for research only on 2026-12-10. No acquisition of business records, scraping, database loading, redistribution or commercial exploitation. T001 merged via PR #16 at b8d1b3420b8aa6687a6edce671abbbf1de4b5f59; [reconciliation](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/pull/16#issuecomment-7598772891). TD-003/005 remain open.

## Controlling evidence status
All E01–E10 are unverified candidate references. Earlier claims of direct retrieval, consultation dates, confirmed fields, formulas and page locations lack reproducible retrieval evidence in the available record and are withdrawn. Historical notes below are hypotheses only, not verified publisher statements. No reliance for acquisition, legal interpretation or formal attribution. The documentary deliverable is a proposed design and a conservative operational NO-GO, not source validation.

## Evidence inventory
Candidate official landing page: https://appscvsmovil.supercias.gob.ec/ranking/reporte.html (user-provided locator; exact resource links and current conditions require verification). Prior conversation identified candidate filenames bi_compania.csv, bi_ranking.csv, bi_ciu.csv, bi_segmento.csv and referencia_indicadores.pdf. Treat these as unverified until exact official locators and evidence are recorded. Prior legal interpretations of LOTAIP and LOPDP are hypotheses pending primary-text verification; no legal clearance claimed.

## Research contract
Record publisher, exact resource locator, publication/revision and consultation dates, terms, permitted purpose, privacy classification, restrictions and evidence for each resource. Distinguish consultation, acquisition, storage, transformation, publication and commercial reuse. Candidate fields, keys, units, CIIU version, encoding, delimiter and grain remain hypotheses. Do not infer uniqueness or join cardinality. Financial aggregation is blocked until grain and units are established.

## Acquisition design (not authorized)
Prefer publisher-provided files over scraping. Future acquisition requires separate owner decision, verified rights and privacy/security controls, bounded transfer and storage, immutable snapshot and checksum, T001 profiling, schema and semantic acceptance. No raw records in public Git. Empirical checks requiring actual records are deferred to a separately authorized task.

## Acceptance
Evidence-backed resource-specific GO, CONDITIONAL GO or NO-GO for a defined purpose; unresolved prerequisites explicitly block affected operations. Research-only conditional permission is not acquisition permission. Record exact sources and limitations, review diff and knowledge dimensions, run applicable CI, and obtain explicit merge authorization. No empirical or commercial validation claimed.

## L01–L02 — candidate references and rights gaps
E01: https://appscvsmovil.supercias.gob.ec/ranking/reporte.html
E02–E04: candidate SCVS annual reports and ranking announcement; E05–E09: candidate LOTAIP, LOPDP and SPDP references. Exact locators and historical assertions remain in prior Git revisions for audit only; no verified consultation or legal conclusion. Candidate resources R01 bi_compania.csv, R02 bi_ranking.csv, R03 bi_ciiu.csv (possible historical spelling bi_ciu.csv), R04 bi_segmento.csv, R05 referencia_indicadores.pdf, R06 annual rankings, R07 sector indicators. All names and endpoints provisional. Rights for acquisition, storage, transformation, redistribution and commercial use unresolved.

## L03 — privacy and security design (2026-12-10)
Design only; no controls implemented or empirically verified. E05–E09 are unverified legal leads, not resource-specific clearance.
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
Contract DS-001 v0.1.0, research only. E01 is a candidate documentary reference; the following selected field names come from prior documentary notes and require exact dictionary reconciliation. Not a complete schema, not an approved allowlist, no actual records inspected.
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


## L07a — candidate dictionary and methodology
The historical 63-field inventory is a hypothesis, not a confirmed dictionary. E10 candidate locator: https://appscvsmovil.supercias.gob.ec/ranking/recursos/referencia_indicadores.pdf . All formulas, token mappings, median rules and possible discrepancies require verification. No CSV headers or records inspected.

## L07b — pilot scope hypothesis
Candidate 20 field occurrences: R01 expediente, tipo, pro_codigo, provincia; R02 anio, expediente, id_estado_financiero, ingresos_ventas, ingresos_totales, activos, patrimonio, utilidad_neta, n_empleados, cod_segmento, ciiu_n1, ciiu_n6; R03 ciiu, descripcion; R04 id_segmento, segmento. All provisional, not an approved allowlist. Full-file privacy review precedes transfer; projection is not authorization. No anonymization claim.

## L07c — consolidated decision candidate (2026-12-10)
All resource locators and publisher claims remain provisional. R01–R04 transfer blocked; R05 documentary research only; R06–R07 deferred.
Proposed research outcome: CONDITIONAL GO for documentary research; operational NO-GO for real-record acquisition until all pre-transfer gates are met. This is not a rejection of DS-001 or legal prohibition. Outstanding gates: exact approved endpoints; purpose-specific rights decision; full-file privacy assessment; approved storage/retention; transfer limits; explicit owner acquisition authorization. Post-transfer empirical checks remain mandatory before staging or metrics. No commercial or redistribution clearance.
Recommend a separately scoped and authorized T003 synthetic-only implementation increment, with no SCVS network access, to test acquisition controls without waiting on external evidence. This is a proposal, not an approved roadmap change. L07 consolidated; L08 semantic review, Redocument, CI and Draft PR still pending. No final acceptance or merge authorization. TD-003/005 open. No real records acquired.

## L08 — final bounded semantic decision
Conceptual and learning: design accepted; mathematical, computational and engineering: hypotheses and design only; business: purpose proposed, rights and value unverified; implementation: outside scope; validation: documentary design review only, CI required on final HEAD. All E01–E10 excluded from reliance. Operational NO-GO; no acquisition, staging, commercial clearance or T003 authorization. TD-003/005 open. Owner merge approval required on new HEAD. Prior acceptance comment and PR description must be superseded.

## Subsequent lifecycle reconciliation
The earlier lifecycle statements above are historical pre-merge records, not current authorization status. PR #17 merged at baa253a71f770361cf73aae5bf19962efc1acf7c; [post-merge reconciliation](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/pull/17#issuecomment-7601418991). The owner subsequently authorized T003 synthetic-only design, implementation, tests, documentation, draft PR and CI; see [BOIP-DOC-027](synthetic-acquisition.md) and [PR #18](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/pull/18). This supersedes earlier T003 authorization and T002 lifecycle statements only. E01–E10 remain unverified, real acquisition and deployment remain NO-GO, TD-003/005 remain open. No real-source, legal or commercial clearance is implied.

## Evidence closure acceptance criteria
For each E01–E10 recover the original candidate identity from history before assigning a replacement. Record exact official locator, publisher, title, edition or publication date (or explicitly unknown), actual retrieval date, relevant section/page, supported claim, limitations and reviewer. An accessible URL alone is insufficient. Unavailable or ambiguous evidence stays open; supersession requires explicit traceability and withdrawal of unsupported reliance.

| Evidence | Required acceptance evidence |
|---|---|
| E01 | Official ranking landing page and observed resource links; distinguish observed links from inferred filenames. |
| E02–E04 | Individually identify each historical report or announcement; verify publisher, period, scope and exact claim against the primary publication. |
| E05–E09 | Individually identify each legal or regulatory instrument; verify official text, effective version, relevant articles and applicability limits; distinguish legal text from interpretation and resource-specific clearance. |
| E10 | Official methodology edition and relevant pages; reconcile formula numerator, denominator, units, scaling, null/zero and aggregation policy where specified; independently recalculate synthetic examples; explicitly retain unspecified semantics. |

Acceptance requires reviewed evidence for each individual ID, not a group-level pass. Documentary verification does not grant acquisition, storage, redistribution or commercial rights. Operational NO-GO remains until separate resource-specific rights, privacy, security and owner authorization gates pass. No CSV transfer or personal data collection is authorized.
## Direct evidence execution — 2026-12-11
E01: direct official landing page retrieval failed; resource links remain unverified. E10: directly retrieved official 16-page PDF at https://appscvsmovil.supercias.gob.ec/ranking/recursos/referencia_indicadores.pdf, credited to Dirección Nacional de Investigación y Estudios; edition/publication date unknown. Page 1 summary supports ROE=net income/equity, ROA=net income/assets, current ratio=current assets/current liabilities, debt ratio=liabilities/assets; page 3 confirms quick ratio excluding inventory. Synthetic recalculation: 20/200=.10, 20/500=.04, 150/100=1.5, 300/500=.6, (150-50)/100=1. Ratios dimensionless; CSV scale unverified. Page 2 footnote excludes zero indicators from branch/subbranch medians. Material discrepancy: page 1 payment-period denominator purchases versus page 10 section 3.5 inventories; section formula also mislabeled collection period. Block implementation of payment-period metric until clarified. Null/zero denominator handling and current dataset correspondence unverified. Reviewer implementation agent; E10 partial, E01 open, E02–E09 historical identities not yet recovered. No real records transferred.

## Supplemental institutional and legal research — 2026-12-11
Reviewer: implementation agent (self-review). Retrieved indexed excerpts of institutional publications, not full-document or current consolidated-law verification. Original E02–E09 individual historical identity has not been recovered; the following supplemental evidence is not silently assigned to those IDs.
| Supplemental evidence | Observed section and scope | BOIP implication |
|---|---|---|
| [SCVS ranking 2024 announcement](https://www.supercias.gob.ec/portalscvs/Noticias/Noticias.php?seccion=noticia-16052025), 2025-05-16 | Announcement body: filing cutoff and progressive updates | Coverage is conditional on filing and publication cut; no population-wide inference. |
| [SCVS ranking 2025 announcement](https://www.supercias.gob.ec/portalscvs/Noticias/Noticias.php?seccion=noticia-130520261), 2026-05-13 | Announcement body: financial variables and intended analytical consultation | Supports research purpose, not blanket commercial license. |
| [SCVS preliminary accountability report 2024](https://www.supercias.gob.ec/portalscvs/doc/institucion/rc/RendicionCuentas2024/INFORME_DE_RENDICION_DE_CUENTAS_PRELIMINAR_2024_NACIONAL.pdf#page=14) | Page 14, institutional management scope | Distinguish preliminary management report from ranking dataset. |
| [LOTAIP, RO 245 second supplement, 2023-02-07](https://www.gob.ec/sites/default/files/regulations/2023-10/Lotaip-2023.pdf#page=6) | Art. 4 definitions; [institutional Art. 7 excerpt](https://institutodemocracia.gob.ec/lotaip/) | Open-data reuse and public-information access have legal conditions; resource-specific classification still required. |
| [LOPDP, RO 459, 2021-05-26](https://www.gob.ec/sites/default/files/regulations/2025-01/01%20Ley%20Org%C3%A1nica%20de%20Protecci%C3%B3n%20de%20Datos%20Personales.pdf) | Arts. 2 and 7, government-hosted compilation pp. 5, 8 | Distinguish corporate identifiers from natural-person data; lawful basis required where applicable. |
| [RGLOPDP decree 904, RO 435, 2023-11-13](https://seguraep.gob.ec/images/Seguridad_Informacion/REGLAMENTO-GENERAL-A-LA-LEY-ORGAuNICA-DE-PROTECCION-DE-DATOS-PERSONALES_compressed-1.pdf) | Page 1, arts. 1–2; art. 7(4) quoted in SPDP opinion below | Public-source personal-data processing must respect compatible purpose. |
| [SPDP resolution 2025-0041-R](https://www.spdp.gob.ec/wp-content/uploads/2026/11/41.01.01-SPSP-SPD-2025-0041-R-Normativa-general-para-la-aplicacion-del-interes-legitimo-signed.pdf#page=5) | Page 5, arts. 3–5 | Prior documented balancing assessment for legitimate-interest processing; no such assessment completed. |
| [SPDP opinion IRD-2026-0242-O](https://www.spdp.gob.ec/docs/consultas-absueltas/2026-2/oficio-n-spdp-ird-2026-0242-o/) | Analysis and pronouncement on public-source data and transfers between public entities | Purpose compatibility and minimization; opinion context differs from BOIP private analytics. |
E01 retry: indexed official portal https://appscvsmovil.supercias.gob.ec/ranking/reporte.html now returned description of four CSV buttons (bi_compania.csv, bi_segmento.csv, bi_ciiu.csv, bi_ranking.csv), announced daily refresh and annual summary buttons 2010–2025. Actual download endpoints, bytes and observed refresh remain unverified. E01 partial. E02–E09 remain open pending historical identity reconciliation and claim-level review; current legal amendments and resource-specific rights not established. No CSV acquisition. Operational NO-GO unchanged.

## Historical identity reconciliation — 2026-12-11
Recovered all eight original E02–E09 assignments from BOIP-DOC-026 v0.1.1 at [63caf63](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/blob/63caf631cfc4860a529c19649dd069eb10ba58d7/docs/data/scvs-source-validation.md) and v0.1.2 at [b7dda3f](https://github.com/raulbarreiroz/business-opportunity-intelligence-platform/blob/b7dda3fdc2c73ed3d80d5ed1f4aa4115a14fab14/docs/data/scvs-source-validation.md). The following historical entries are preserved as identity evidence only; their consultation and factual assertions are not freshly verified by Git retrieval.

- E02: SCVS, Informe de rendición de cuentas preliminar 2024 nacional, p.99, https://www.supercias.gob.ec/portalscvs/doc/institucion/rc/RendicionCuentas2024/INFORME_DE_RENDICION_DE_CUENTAS_PRELIMINAR_2024_NACIONAL.pdf#page=99 , consulted 2026-12-10. Corroborates resource inventory and spelling bi_ciiu.csv.
- E03: SCVS, Informe final de rendición de cuentas nacional 2023, p.76, https://www.supercias.gob.ec/portalscvs/doc/institucion/rc/RendicionCuentas2023/INFORME_FINAL_DE_RENDICION_DE_CUENTAS_NACIONAL_2023.pdf#page=76 , consulted 2026-12-10. Historical spelling bi_ciu.csv differs from E01/E02; no byte identity or alias assumed.
- E04: SCVS, La SCVS difunde informe actualizado del Ranking Empresarial 2025, 2026-05-13, https://www.supercias.gob.ec/portalscvs/Noticias/Noticias.php?seccion=noticia-130520261 , consulted 2026-12-10. Reports 149165 filings against 172641 active companies at the stated cut; arithmetic ratio about 86.40%, not verified current coverage or a census of all Ecuadorian enterprises. Progressive revisions explicitly expected.
- E05: LOTAIP, Registro Oficial segundo suplemento 245, 2023-02-07, art. 4, https://www.gob.ec/sites/default/files/regulations/2023-08/LOTAIP-2023.pdf#page=3 . Open data definition includes technical and legal conditions for reuse.
- E06: Instituto de la Democracia, LOTAIP art. 7, https://institutodemocracia.gob.ec/lotaip/ . Access, analysis, reprocessing and redistribution rights subject to applicable law.
- E07: LOPDP art. 2(g), government-hosted text, https://www.gob.ec/sites/default/files/regulations/2025-01/01%20Ley%20Org%C3%A1nica%20de%20Protecci%C3%B3n%20de%20Datos%20Personales.pdf#page=5 . Corporate identifiers excluded from material scope; this does not exempt natural-person data in corporate datasets.
- E08: SPDP consultation Oficio SPDP-IRD-2026-0242-O, https://www.spdp.gob.ec/docs/consultas-absueltas/2026-2/oficio-n-spdp-ird-2026-0242-o/ . Context: inter-public-institution communication. General interpretive caution: public accessibility does not remove purpose limitation or other personal-data obligations. Not a BOIP-specific ruling.
- E09: SPDP normative overview, https://www.spdp.gob.ec/docs/proteccion-de-datos-personales/general/normativa/ . Identifies LOPDP RO 459 (2021-05-26), regulation decree 904 RO 435 (2023-11-13), and evolving secondary rules.

Identity recovery: PASS 8/8. Supersedes the missing-identity finding above, not the controlling reliance restriction. E02 supplemental page 14 is not the original page 99; E05 alternate PDF is not the original locator; E06 is not a separate regulation; E08 is the specific opinion, E09 the normative index, not the legitimate-interest resolution. No substitutions. Fresh claim-level verification and legal applicability review remain open. Reviewer: implementation agent. No operational authorization.

## Exact-source contrast — 2026-12-11
All eight original locators in the preceding historical identity record reopened directly. Reviewer: implementation agent, not independent. Findings supersede historical claim assertions only within the following scope.
| ID | Directly inspected location and finding | Disposition |
|---|---|---|
| E02 | 191-page preliminary 2024 report, printed p.99, illustration 18; visual inspection after failed text search confirms four CSV labels including bi_ciiu.csv and announced daily refresh. | Documentary PASS; no actual endpoints or bytes verified. |
| E03 | 189-page final 2023 report, printed p.76, illustration 21; visual inspection shows bi_ciiu.csv, not historical claimed bi_ciu.csv. Introductory paragraph describes public downloads for research. | Documentary PASS with correction: withdraw alleged spelling difference; no alias inferred. |
| E04 | Announcement body and date 2026-05-13; 149165 filings and 172641 active companies; ratio 86.4018%; progressive updates and analytical use stated. | Documentary PASS; historical cut only. |
| E05 | Exact government-hosted 24-page Ediciones Legales compilation, p.3 art.4(1), RO 245 second supplement 2023-02-07; open data definition includes legal and technical conditions. | Textual PASS; consolidated current law not independently checked. |
| E06 | Exact IDD page art.7, cross-checked E05 PDF p.6 art.7; reuse and redistribution subject to applicable law. | Textual PASS; not blanket resource clearance. |
| E07 | Exact government-hosted 38-page Lexis compilation, p.5 art.2(g), RO 459 2021-05-26; corporate identifiers excluded; subsequent paragraph specifies conditions for public professional/contact data. | Textual PASS; natural-person data not categorically exempt. |
| E08 | Exact SPDP opinion, Analysis and Pronouncement; RGLOPDP art.7 quoted; purpose compatibility, minimization and separate transfer basis discussed in GAD context. | Documentary PASS for scoped caution, not a private BOIP ruling. |
| E09 | Exact SPDP Normativa page, LOPDP and RGLOPDP sections; RO 459 2021-05-26 and decree 904 RO 435 2023-11-13 confirmed; secondary rules evolve. | Documentary PASS for inventory, not exhaustive current-law review. |
Eight exact sources contrasted; historical spelling claim E03 corrected. E02–E04 documentary criteria satisfied subject to final PR review. E05–E09 textual correspondence satisfied; current amendments and resource-specific legal applicability remain open. No independent legal opinion, raw data transfer, operational permission or final closure claimed.
