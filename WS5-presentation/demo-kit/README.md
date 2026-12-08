# Demonstration kit

Files to use when recording the video or showing RiskTrack live. Everything here is **fictional**: The Alajo is an invented company, and each PDF says so at the top.

The files pass the app's checks: every PDF is accepted as evidence; `bad-files/renamed-program.pdf` is refused. To rebuild them: `WS1-development/app/backend/.venv/bin/python WS5-presentation/demo-kit/make_demo_kit.py`.

## What is in it

| Folder | Files | Use |
|---|---|---|
| `evidence/actions/` | One PDF per treatment action, `T-001` to `T-019` (see the table below) | Upload with **Complete with evidence** on that action |
| `evidence/risks/` | One risk assessment record per risk, `R-001` to `R-024` | **Already attached** to each risk on the live site (Evidence tab); nothing to do |
| `evidence/reassessments/` | `R-001`, `R-002`, `R-005`, `R-007` evidence files; plus `R-001-reassessment-1/2-record` and `R-024-reassessment-1-record` | Upload the first four when **reassessing** that risk; the three records are **already attached** to past reassessments |
| `evidence/risk/` | `R-015-compensating-controls-memo.pdf` | **Already attached** to R-015 (it supports its approved acceptance) |
| `csv/` | `assets_demo_valid.csv` (3 rows), `risks_demo_valid.csv` (2 rows), `risks_demo_with_errors.csv` | **CSV import** |
| `bad-files/` | `renamed-program.pdf` (a program disguised as a PDF) | Show that bad uploads are refused |

## Which file belongs to which action

Each file name starts with the **action code** you see on the action's card under **Treatment actions** (and on the risk's Treatment tab). To complete an action: sign in as its owner, open **Treatment actions**, find the card with that code, click **Complete with evidence**, write a short note and choose the file.

| Action (as on its card) | What the action is | Risk | Sign in as (owner) | Evidence file | Status on the live site |
|---|---|---|---|---|---|
| **T-001** | Add row locking and idempotency keys to ledger endpoints | R-001: Double-spend through a wallet ledger race condition | `emmanuel` | `T-001-load-test-report.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-002** | Verify HMAC webhook signatures and re-query settlement before crediting | R-002: Fake deposits via spoofed payment gateway webhooks | `emmanuel` | `T-002-configuration-and-test-record.pdf` | Completed: **file already attached**, nothing to do |
| **T-003** | Block public access and encrypt the identity bucket with customer-managed keys | R-003: Exposure of BVN and identity images from document storage | `gilbert` | `T-003-cloud-storage-security-review.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-004** | Move fund manager tokens to a vault with 24-hour rotation and mutual TLS | R-004: Unauthorised redemptions via leaked fund manager API credentials | `anita` | `T-004-secrets-management-change-record.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-005** | Replace sequential goal IDs with UUIDs and enforce object ownership checks | R-005: Customers viewing or unlocking others' savings goals (BOLA/IDOR) | `emmanuel` | `T-005-code-review-and-access-test.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-006** | Add a 2.5 percent price variance circuit breaker with manual verification | R-006: Mispriced T-bill yields from a poisoned or stale pricing feed | `anita` | `T-006-market-data-control-test.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-007** | Remove Tier-1 2FA overrides; add liveness check and 24-hour cooling-off | R-007: Account takeover through social engineering of support agents | `gilbert` | `T-007-support-process-change-record.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-008** | Replace the custom card form with PCI-certified hosted payment fields | R-008: Card data captured in web app storage or error logs | `emmanuel` | `T-008-pci-dss-scope-review.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-009** | Introduce maker-checker approval for portfolio changes and bulk exports | R-009: Insider abuse of the investment admin portal | `anita` | `T-009-access-control-change-record.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-010** | Deploy 30-day velocity rules and AML screening integration | R-012: Money laundering through structured micro-deposits | `gilbert` | `T-010-fraud-monitoring-deployment-report.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-011** | Rate limiting and WAF bot protection on the KYC endpoints | R-013: Credential stuffing and BVN lookup abuse on the KYC API | `gilbert` | `T-011-waf-and-rate-limiting-test.pdf` | Completed: **file already attached**, nothing to do |
| **T-012** | Immutable offline backups with quarterly restore tests | R-016: Ransomware encrypting the customer database and backups | `emmanuel` | `T-012-backup-and-restore-test-record.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-013** | Sign a DDoS protection service contract for the apps | R-017: DDoS against the mobile and web apps at peak savings hours | `emmanuel` | `T-013-service-contract-summary.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-014** | Add breach liability and notification clauses to the vendor contract | R-019: Data breach at the customer support SaaS vendor | `gilbert` | `T-014-contract-amendment-record.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-015** | Register sender IDs and enforce DMARC reject on the email domain | R-020: Sender-ID spoofing used to phish Alajo customers | `gilbert` | `T-015-email-and-sms-sender-protection-report.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-016** | Mask PII columns in the reporting replica | R-011: Unmasked customer PII in the reporting database | `anita` | `T-016-data-masking-test.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-017** | Device fingerprinting and stronger liveness checks at onboarding | R-018: Fake account creation with synthetic identities | `gilbert` | `T-017-onboarding-control-test.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-018** | Make scheduled debit jobs idempotent | R-021: Missed or double scheduled debits in the savings engine | `emmanuel` | `T-018-batch-job-change-record.pdf` | Open: upload this file with **Complete with evidence** when you complete it |
| **T-019** | Enforce MFA for Admin accounts | R-024: Weak passwords on administrator accounts (added during testing) | `emmanuel` | `T-019-administrator-mfa-rollout-record.pdf` | Completed: **file already attached** (it supersedes the screenshot uploaded in testing), nothing to do |

T-020 (on R-024) is a duplicate created in testing and is cancelled.

## Scenarios

Sign in at https://thealajo.tinex.tech. The password is in the private link Ocen shared. The scenarios use the live data as it is now (no reseed).

| # | Who signs in | What to do | File | What the viewer should see |
|---|---|---|---|---|
| 1 | `omotayo` (GRC analyst) | Dashboard: heat map (Residual and Inherent tabs), above-appetite count, overdue T-003 | - | The register at a glance |
| 2 | `omotayo` | New risk, likelihood 4 and impact 5 | - | 4×5=20, Critical, above appetite, with the calculation and "View scoring rubric" |
| 3 | `emmanuel` (risk owner) | Treatment actions → T-001 → Complete with evidence | `evidence/actions/T-001-load-test-report.pdf` | Action completed; R-001 stays at 20, "Awaiting reassessment" |
| 4 | `omotayo` | R-002 (already awaiting reassessment after T-002) → Reassess now → likelihood 1, impact 5 | `evidence/reassessments/R-002-reassessment-evidence.pdf` | Inherent 20, Residual 5 (was 20), after T-002; both kept in the history. (R-001 can be reassessed the same way after scene 3, with the R-001 file.) |
| 5 | `omotayo`, then `adeola` (CISO) | Omotayo creates a risk owned by **Adeola**, e.g. "Shared administrator account on the reporting database", likelihood 2, impact 5. Adeola opens it → Acceptance tab → Request risk acceptance (30+ character justification, expiry in 3 to 6 months), then Acceptances → Approve or reject | (optional) `evidence/risk/R-015-compensating-controls-memo.pdf` on the risk's Evidence tab | Adeola is refused: "You own this risk, so another approver must decide" |
| 6 | `kelechi` (CRO) | Acceptances → approve that request | - | Approved with an expiry date |
| 7 | `omotayo` | Acceptances → Expired: R-014 | - | Expired acceptance flagged for review |
| 8 | `kelechi` | Reports → filter → PDF and CSV | - | Report stamped with who generated it and when |
| 9 | `omotayo` | CSV import → Risks → upload, preview | `csv/risks_demo_with_errors.csv` | 1 valid, 4 rejected with reasons, 1 duplicate; cancel |
| 10 | `omotayo` | CSV import → Assets → upload, preview, commit | `csv/assets_demo_valid.csv` | 3 assets added; the file is kept as evidence |
| 11 | `emmanuel` | Any open action → Complete with evidence | `bad-files/renamed-program.pdf` | Refused: "The file's content is not a valid PDF file" |
| 12 | `ernestina` (auditor) | Audit log → Verify integrity; try to open New risk | - | Chain intact; "Not available for your role" |

Spare evidence for every other action (T-002 to T-018) lets you complete any action on camera if a scene changes.

## Before recording

We are **not** reseeding: the live data keeps its dates, the testers' records and the 24 risks (22 seeded, R-023 added by the CSV import test and R-024 in manual testing). The test duplicate T-020 has been cancelled and R-024 renamed, both through the app.

1. Tell Ocen the recording time: he takes a backup just before. If a take goes wrong, that backup can be restored as a whole (records are never edited one by one, so the audit log stays verifiable).
2. Each scene changes the live data (that is the point of a demo), so do each one once, in the order above.
3. Previewing a CSV and then cancelling it changes nothing. Committing `assets_demo_valid.csv` adds 3 assets; skip that commit unless you want to show it.
