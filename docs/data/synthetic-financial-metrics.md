---
id: BOIP-DOC-032
title: Synthetic financial metric contract
version: 1.0.0
status: approved
type: specification
owner: repository-maintainer
---
# BOIP-P02-T001 — MET-SYN-v1
Issue #36; roadmap phase 02 BI, bounded synthetic increment only. Exact issue/code/branch searches found no conflicting ID, not exhaustive. Phase 01 real-source gates remain open.
Use FIN-SYN-v1 read with explicit authorization and digest; no direct unvalidated source access. Stage validated rows in an in-memory SQLite table with unique entity/year key. SQL aggregates integer cents and counts; Python Fraction returns exact ratios as numerator/denominator, CAGR decimal rounded half-even to 12 decimal places at precision 50. No floats. Outputs identify snapshot, sector version, USD, standalone, year and synthetic source. No official SCVS definitions.
Sector/year: count distinct entities; observed revenue sum (null if no observations), observed/expected counts, PARTIAL when missing. HHI, CR4 and company revenue share require complete nonnegative revenue and positive sector total; HHI on 0–1 scale, CR4 includes up to four entities. Company/year ratios: net income/closing assets, net income/positive closing equity, net income/revenue, liabilities/assets, revenue cents/period-end employee count; all require positive denominator and observed numerator. Null is not zero; negative net income allowed. No sector ratio averages. Revenue per employee unit cents/person.
Growth and CAGR: explicit start/end years, same snapshot, matched entities in same sector at both endpoints with observed revenues; report endpoint counts and eligible cohort count. Growth requires positive starting sum, CAGR both positive sums; annual growth only when interval one year, CAGR for any positive interval. No imputation or claim of population coverage. Cohort result is PARTIAL if any endpoint entity excluded. No intermediate-year continuity claim.
C/M/A/E/B/I/V/L: grain and lineage; exact arithmetic and denominator policy; bounded SQL and rational operations; read-only source and ephemeral staging; synthetic analyst evidence only; standard library; independent expected values and edge tests; reproduce CI, mastery not assessed. No network, paid services, benchmark or real acquisition.

Accepted synthetic scope via PR #37, merge cdce63a74b3e1f469c675eb49b02cd2eaf7dfb0f, CI235 124 tests. No real-source acceptance.
