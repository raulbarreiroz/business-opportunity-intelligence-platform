---
id: BOIP-DOC-016
title: Customer Discovery Privacy and Storage Protocol
version: 1.0.0
status: proposed
type: protocol
owner: repository-maintainer
---
# Privacy and storage protocol
T007 design only. Official sources reviewed 2026-12-08: [SPDP normative overview](https://www.spdp.gob.ec/docs/proteccion-de-datos-personales/general/normativa/), [Registro Oficial reproduction of LOPDP art. 12](https://www.registroficial.gob.ec/267223-2/), [SPDP consultation on retention, RGLOPDP arts. 8, 9, 11](https://www.spdp.gob.ec/docs/consultas-absueltas/2026-2/oficio-n-spdp-ird-2026-0001-o/), [DINARP rights and channels](https://www.registrospublicos.gob.ec/base-legal-ejercicio-de-los-derechos-de-proteccion-de-datos-personales/). Consultation context is not a binding project-specific opinion. Review applicable current secondary rules, lawful basis, controller/processor roles, risk assessment, delegate and transfer obligations before collection; no legal certification.
## Controls
Use [notice and consent checklist](../../templates/customer-privacy-notice.md) before collection. Establish rights channel and response deadlines per applicable law; log requests privately, verify identity proportionately, escalate incidents and assess notification duties. No automated individual decisions, recordings by default, sensitive data or unapproved transfers. Consent must be freely given and revocable when relied on; refusal has no penalty. Separate optional follow-up and recording. Do not treat public availability as permission.
## Storage decision proposal
Local encrypted storage outside repository and synced folders, on owner-controlled device, is preferred at zero incremental cash assuming existing suitable equipment. Private GitHub is not a personal-data vault; cloud storage requires processor/transfer review; local database adds unnecessary complexity now. Separate identity/consent mapping from coded notes, least privilege, device lock, encryption at rest, protected recovery keys and encrypted backup. No raw notes in AI services, logs, commits or public issues. Verify encryption enabled, access denial, backup restore and deletion using synthetic files before approval. No device access or actual configuration performed here. Retain only as necessary; proposed maximum 30 days after synthesis subject to justified legal retention and approved notice, review periodically and securely delete or anonymize including backups on documented expiry schedule. Publish only reviewed non-identifying aggregates; assess reidentification risk. No collection until owner approves controller identity/contact, notice, lawful basis, risk review, storage tests and outreach scope.
