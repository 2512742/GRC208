# The Alajo scoring methodology

The group agreed on 5 December 2026 that the submission follows the live app at https://thealajo.tinex.tech. This file has two parts.

**Current method.** Sections 1 to 5 are the method on that app: the 12-month likelihood bands, the impact words on the How scoring works page, Medium treated within 180 days, and the 22 seeded risks with the scores and titles the app shows.

**Version 2.** The rescored method is kept at the end, under "Version 2: proposed improvements", so that work stays on record. It is not the submission baseline.

The sample CSV files in the repository still carry the Version 2 scores. They are to be brought into line with the live app. Until that update, sections 1 to 5 describe the app, not those files.

Capital figures for The Alajo, used in Version 2, are ₦3 billion of capital reserves, ₦85 billion of customer funds, and 650,000 registered customers.

## 1. What a score is

Score = likelihood × impact. Each scale is 1 to 5, so the score is 1 to 25.

The products of 1 to 5 are 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 20, and 25. Scores such as 7, 11, 13, and 14 cannot occur. High is therefore 10 and 12. Critical is 15, 16, 20, and 25.

The opening score is the first assessment, before treatment. The register calls it inherent and keeps it unchanged, so it can be compared with a later score. The target is the score the treatment decision aims for. The residual score is the score after treatment. Completing an action does not write that residual score. The owner completes the action with evidence, and the risk waits for an analyst to reassess it. The reassessment records the new score, the evidence, and the action it followed. Until then the risk shows "Inherent, not yet reassessed".

## 2. Likelihood

Likelihood is a probability band over the next 12 months. This is the scale on How scoring works.

| Level | Label | When to use it |
|---|---|---|
| 1 | Rare | May occur only in exceptional circumstances (under 5% chance in 12 months). |
| 2 | Unlikely | Could occur at some time (5% to 20%). It needs a targeted attacker and several control failures. |
| 3 | Possible | Might occur (21% to 50%). Known exploit patterns exist and exposure is moderate. |
| 4 | Likely | Will probably occur (51% to 80%). Active scanning or attack campaigns have been seen. |
| 5 | Almost certain | Expected to occur (over 80%). An exposed weakness or a recurring incident. |

## 3. Impact

Impact is the consequence described on How scoring works. The live page does not use a naira ladder.

| Level | Label | When to use it |
|---|---|---|
| 1 | Negligible | Minimal disruption (under 1 hour). Negligible financial loss. No regulatory or customer impact. |
| 2 | Minor | Local service degradation (1 to 4 hours). Minor financial loss. Fixed internally. |
| 3 | Moderate | Significant disruption to a business unit (4 to 24 hours). Moderate financial loss. A reportable incident. |
| 4 | Major | Critical outage (24 to 72 hours). Major financial loss. A regulatory inquiry and customer churn. |
| 5 | Severe | Systemic failure (over 72 hours). Severe financial loss. A major data breach, sanctions, or licence risk. |

## 4. Bands, appetite, and clocks

| Score | Band | Appetite | What management does | Review |
|---|---|---|---|---|
| 1–4 | Low | Within | Managed by the owner. | 365 days |
| 5–9 | Medium | Within | Treat within 180 days. | 180 days |
| 10–14 | High | Above | Treat within 90 days. | 90 days |
| 15–25 | Critical | Above | Treat within 30 days. | 30 days |

The Alajo has a low appetite for loss of customer funds, exposure of customer data, and regulatory breach. Any score of 10 or more is above appetite and must be treated or formally accepted. Lower scores may be managed by the risk owner.

Appetite is on the score, not on impact alone. Likelihood 1 × impact 5 = 5 is inside the line. Likelihood 2 × impact 5 = 10 is above it.

The live register does record formal acceptance below 10. R-010 at 3×3 = 9 has an approved acceptance. R-022 at 2×3 = 6 has a pending acceptance. R-014 at 12 has an acceptance that has expired. R-015 at 10 is pending, and only the CRO can decide it, because the CISO owns that risk.

Approval does not lower the score. When an acceptance expires, the risk is back with management at the same score.

## 5. The 22 seeded risks on the live app

The demonstration register is these 22 risks. R-024 on the hosted site is a manual-test risk ("TEST Ebere: weak admin passwords") and is not part of this table. R-023 is the code a newly imported or newly created test row can receive. It is not a seeded scenario.

Current score means the latest assessment. R-013 is the only seeded row with a second assessment: inherent 3×4 = 12 kept, residual 1×4 = 4. R-002's action is complete and the score stays 20 until an analyst reassesses it.

| Risk | Opening | Current | Decision |
|---|---|---|---|
| R-001 Double-spend through a wallet ledger race condition | 4×5=20 | 20 | Reduce, target 1×5=5. Above appetite. |
| R-002 Fake deposits via spoofed payment gateway webhooks | 4×5=20 | 20 | Reduce, target 1×5=5. Completed action awaiting reassessment. Score stays 20. |
| R-003 Exposure of BVN and identity images from document storage | 3×5=15 | 15 | Reduce, target 1×5=5. Overdue action. |
| R-004 Unauthorised redemptions via leaked fund manager API credentials | 3×5=15 | 15 | Reduce, target 1×5=5. Above appetite. |
| R-005 Customers viewing or unlocking others' savings goals | 4×4=16 | 16 | Reduce, target 1×4=4. Above appetite. |
| R-006 Mispriced T-bill yields from a poisoned or stale pricing feed | 3×4=12 | 12 | Reduce, target 2×3=6. |
| R-007 Account takeover through social engineering of support agents | 4×4=16 | 16 | Reduce, target 2×4=8. Above appetite. |
| R-008 Card data captured in web app storage or error logs | 2×5=10 | 10 | Avoid. No target score is stored. Above appetite. |
| R-009 Insider abuse of the investment admin portal | 3×4=12 | 12 | Reduce, target 1×4=4. |
| R-010 SMS OTP interception or delay through a single aggregator | 3×3=9 | 9 | Accept, valid. |
| R-011 Unmasked customer PII in the reporting database | 2×4=8 | 8 | Reduce, target 1×4=4. Within appetite. |
| R-012 Money laundering through structured micro-deposits | 4×4=16 | 16 | Reduce, target 2×4=8. The justification also names crime insurance. Above appetite. |
| R-013 Credential stuffing and BVN lookup abuse on the KYC API | 3×4=12 | 1×4=4 | Reduce, target 1×4=4. Reassessed. The original 12 is kept. |
| R-014 Fund manager API downtime delaying unit allocations | 3×4=12 | 12 | Accept, expired. |
| R-015 Privileged insider manipulation of ledger balances | 2×5=10 | 10 | Accept, pending. The CISO owns it, so only the CRO can decide. |
| R-016 Ransomware encrypting the customer database and backups | 3×5=15 | 15 | Reduce, target 2×5=10. Above appetite. |
| R-017 DDoS against the mobile and web apps at peak savings hours | 3×3=9 | 9 | Transfer, target 2×3=6. A DDoS protection service under contract. |
| R-018 Fake account creation with synthetic identities | 3×3=9 | 9 | Reduce, target 2×3=6. |
| R-019 Data breach at the customer support SaaS vendor | 2×4=8 | 8 | Transfer, target 2×4=8. Contract clauses and cyber insurance. |
| R-020 Sender-ID spoofing used to phish Alajo customers | 4×3=12 | 12 | Reduce, target 2×3=6. |
| R-021 Missed or double scheduled debits in the savings engine | 2×4=8 | 8 | Reduce, target 1×4=4. |
| R-022 Stale portfolio data after failed synchronisation | 2×3=6 | 6 | Accept, pending. |

Fourteen current scores are 10 or above. Eight of those are Critical: R-001, R-002, R-003, R-004, R-005, R-007, R-012, and R-016. Two acceptances are pending: R-015 and R-022.

## Version 2: proposed improvements

This part is not the submission baseline. It is the method prepared in pull request 5, kept so the group can defend it as a later improvement. The live app, the screenshots, and the report were not built on these scores.

### What would change

The opening score would be the risk with the controls that exist on the assessment day, not a world with no controls. The vulnerability line already describes what is missing. The register would still call that row inherent, with this justification written beside the word: textbook inherent risk is the score before any controls, and this register cannot score a platform The Alajo does not have.

Likelihood would answer how often the event is expected over the coming years, with those controls. It would not answer how sure the analyst is that the weakness exists. A weakness reproduced in a test would be evidence for the vulnerability. It would become Likely only when the event itself is expected several times a year.

| Level | Label | When to use it |
|---|---|---|
| 1 | Rare | Less than once in 5 years. The event has not been seen, and it would take exceptional circumstances. |
| 2 | Unlikely | Once in 2 to 5 years. It would take a targeted effort, or a few people who are in a position to cause it. |
| 3 | Possible | About once a year. There is some exposure, a known attempt, or one similar event in the past year. |
| 4 | Likely | Several times a year. The event is already happening, or the asset is actively targeted. |
| 5 | Almost certain | Expected monthly, or it is happening now. |

Impact would be the highest level reached on any one of money, customers materially harmed, hours of disruption, or regulatory effect. Severe would start at 20% of capital (₦600 million). "Customers harmed" would mean people whose money, data, or access is actually affected, not everyone who holds an account.

| Level | Label | Money | Customers | Time and regulatory effect |
|---|---|---|---|---|
| 1 | Negligible | Under ₦3 million (under 0.1% of capital) | Under 100 | Under 1 hour. No regulatory notice and no loss of customer funds. |
| 2 | Minor | ₦3 million to ₦30 million (0.1% to 1%) | 100 to 1,000 | 1 to 4 hours. Fixed internally. |
| 3 | Moderate | ₦30 million to ₦150 million (1% to 5%) | 1,000 to 10,000 | 4 to 24 hours. A reportable incident in one service. |
| 4 | Major | ₦150 million to ₦600 million (5% to 20%) | 10,000 to 65,000 | 24 to 72 hours. A regulatory inquiry, or exposure of financial or identity data. |
| 5 | Severe | Over ₦600 million (over 20%) | Over 65,000 | Over 72 hours. Systemic failure, a major data breach, sanctions, or licence risk. Direct loss of customer funds at book level is severe. |

A score under 10 would not be sent for acceptance. Medium would stay inside appetite: the owner would monitor it, and 180 days would be an optional action date, not a remediation order. High would still be due in 90 days and Critical in 30 days.

A treatment would usually cut likelihood. It would cut impact only when the consequence itself changes: the activity stops, the sensitive data leaves the platform, insurance caps the loss, or a restore cuts the outage from days to hours. A target still at 10 or more would need its own acceptance. One row would carry one strategy. Insurance would be a transfer. A control that reduces how often the event happens would be a reduce. Avoid would mean the activity stops.

### The 22 risks under Version 2

| Risk | Opening | Current | Decision | Why this score |
|---|---|---|---|---|
| R-001 Double-spend race | 3×5=15 | 15 | Reduce, target 1×5=5 | Reproduced in test, not booked in production. A hit is book-level fund loss. |
| R-002 Forged webhooks | 3×5=15 | 15 | Reduce, target 1×5=5 | Action complete. Score stays 15 until reassessment. |
| R-003 Open identity bucket | 4×5=20 | 20 | Reduce, target 1×5=5 | Bucket is open and scanners run continuously. Action is overdue. |
| R-004 Fund-manager token | 3×5=15 | 15 | Reduce, target 1×5=5 | No leak booked. Tokens never rotated. A redemption is severe. |
| R-005 Savings-goal access | 3×4=12 | 12 | Reduce, target 1×4=4 | Reproduced in test, not reported in production. |
| R-006 Stale price feed | 4×4=16 | 16 | Reduce, target 2×3=6 | Failed twice last quarter. One event only: a stale feed. |
| R-007 Support-agent takeover | 4×4=16 | 16 | Reduce, target 2×4=8 | Attempts are already a pattern. One wallet is major, not the whole book. |
| R-008 Card data in the browser | 2×5=10 | 10 | Avoid, target 1×2=2 | Not seen in logs. Hosted fields remove the card data, so impact falls. |
| R-009 Admin portal insider | 2×4=8 | 8 | Reduce, target 1×4=4 | Inside appetite. Three super-admins, no recorded abuse. Owner still treating. |
| R-010 SMS interception | 2×5=10 | 10 | Accept, valid | One event: SIM swap or SS7. Not an outage. Score is on the line, so it is accepted until expiry. |
| R-011 Unmasked reporting replica | 2×4=8 | 8 | Reduce, target 1×2=2 | Inside appetite. Masking changes the impact. |
| R-012 Structured micro-deposits | 3×4=12 | 12 | Reduce, target 2×4=8 | No confirmed case. One strategy: the velocity control. |
| R-013 KYC credential stuffing | 4×3=12 | 1×3=3 | Reduce, target 1×3=3 | Spikes were seen. Reassessment kept 12 and recorded 3. Impact stayed moderate. |
| R-014 Fund-manager API disruption | 3×4=12 | 12 | Accept, expired | A cyber stop of allocations, not a plain vendor outage. The short acceptance has lapsed. |
| R-015 Ledger changes by a DBA | 2×5=10 | 10 | Accept, pending | On the line. The CISO owns it, so only the CRO can decide. |
| R-016 Ransomware | 3×5=15 | 15 | Reduce, target 2×4=8 | Restores cut the outage below 72 hours, so the target is inside appetite. |
| R-017 DDoS at peak hour | 3×3=9 | 9 | Reduce, target 2×2=4 | Inside appetite. Scrubbing is a control, not a transfer of loss. |
| R-018 Synthetic accounts | 3×3=9 | 9 | Reduce, target 2×3=6 | Some sign-ups already caught. Moderate, not book-level. |
| R-019 Support-vendor breach | 2×4=8 | 8 | Transfer, target 2×3=6 | Insurance caps the money. Likelihood stays 2. |
| R-020 Phishing that looks like Alajo | 5×4=20 | 20 | Reduce, target 2×4=8 | Customers report it every month. Victims are a slice of the book. |
| R-021 Unauthorised debit-job change | 2×3=6 | 6 | Reduce, target 1×3=3 | A stolen token, not a job fault. Inside appetite. |
| R-022 Tampered portfolio sync | 2×4=8 | 8 | Reduce, target 1×4=4 | Inside appetite, so it is not an acceptance. |

Under Version 2, fourteen current scores would still be 10 or above, and eight would still be Critical: R-001, R-002, R-003, R-004, R-006, R-007, R-016, and R-020. R-010 would be the only valid acceptance, because its score would sit on the line at 10. R-022 would not be an acceptance.
