---
id: BOIP-DOC-031
title: Synthetic financial contract
version: 1.0.0
status: approved
type: specification
owner: repository-maintainer
---
# BOIP-P01-T007 — FIN-SYN-v1
Issue #33 owner authorized implementation. Roadmap phase 01; exact issue/code/branch searches found no prior P01-T007, not exhaustive. Assign sequential ID for this increment; reconcile conflicting canonical evidence if found.

Separate SQLite database, no migration of T004–T006. Synthetic-only built-in fixtures, explicit authorization, trusted quiescent workspace, no network. UTF-8 CSV LF fixed header; empty numeric field null, canonical ASCII integer cents, absolute bound 10^12, employees 0–10^6. USD, standalone, SYN-SECTOR-v1, SYN-F001–006, SYN-A/B, years 2023–25. Revenue/assets/liabilities nonnegative, profit/equity signed. Complete balance identity assets=liabilities+equity; missing components NOT_EVALUABLE. No imputation. Snapshot digest identifies exact bytes; explicit selection; facts key snapshot/entity/year/scope, sector assignment per fact. Foreign keys, transaction, replay idempotence, revision isolation. 64 KiB, 18 rows, two snapshots. Reject unknown fields, duplicate keys, orphan dimensions, malformed values and incompatible units. Deterministic ordered read and missingness report. No real CIIU or official SCVS semantics.

Baseline revenue USD A1–A5/B1: 2023 100/80/60/40/20/50; 2024 120/80/60/40/20/50; 2025 144/80/60/40/20/50. Assets twice revenue, liabilities and equity each revenue, profit tenth revenue, employees ten. Revision changes one row; edge fixture includes null, zero, loss, negative equity and reassignment. Invalid fixtures test rejection. Baseline A 2023 total 300, HHI 11/45, CR4 280/300; A1 CAGR 20%, ROA 5%, ROE 10%, margin 10%, debt 50%. Metrics implementation deferred.

Knowledge C/M/A/E/B/I/V/L: grain and lineage; exact cents and balance identity; bounded parsing and joins; isolated transactional schema; synthetic analyst inputs only; Python/SQLite; independent expected values and negative tests; reproduce CI and explain revisions (mastery not assessed). No benchmark or real acquisition. Final acceptance requires exact revision CI and review.

Accepted via PR #35, merge fd60221a41426506031b3dd91e1f3750f9514b6d; see project state. Earlier pending language is historical.
