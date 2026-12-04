# The Alajo scoring methodology

This is the only scoring method for RiskTrack. The "How scoring works" page, the register, and the decisions use these words. Capital figures are The Alajo's: ₦3 billion of capital reserves, ₦85 billion of customer funds, 650,000 registered customers.

## 1. What a score is

Score = likelihood × impact. Each scale is 1 to 5, so the score is 1 to 25.

The opening score is the risk with the controls that exist on the assessment day. It is not a score for a world with no controls. The vulnerability line already describes what is missing. That opening row is kept. It is called inherent in the register so it can be compared with later scores.

Likelihood answers how often this event is expected over the coming years, with today's controls. It does not answer how sure the analyst is that the weakness exists. A weakness reproduced in a test is evidence for the vulnerability. It becomes Likely only when the event itself is expected several times a year.

Impact is the highest level reached on any one of these: money, customers materially harmed, hours of disruption, or regulatory effect. The rationale names the dimension that set the level and the figure used. "Customers harmed" means people whose money, data, or access is actually affected, not everyone who holds an account.

A treatment usually cuts likelihood. It cuts impact only when the consequence itself changes: the activity stops, the sensitive data leaves the platform, insurance caps the loss, or a restore cuts the outage from days to hours. Finishing an action does not change the score. Only a new assessment, with a reason and a file, does that. The original row stays.

## 2. Likelihood

| Level | Label | When to use it |
|---|---|---|
| 1 | Rare | Less than once in 5 years. The event has not been seen, and it would take exceptional circumstances. |
| 2 | Unlikely | Once in 2 to 5 years. It would take a targeted effort, or a few people who are in a position to cause it. |
| 3 | Possible | About once a year. There is some exposure, a known attempt, or one similar event in the past year. |
| 4 | Likely | Several times a year. The event is already happening, or the asset is actively targeted. |
| 5 | Almost certain | Expected monthly, or it is happening now. |

## 3. Impact

Severe starts at 20% of capital (₦600 million), a loss that would threaten the ability to keep operating. Customer counts use people materially harmed.

| Level | Label | Money | Customers | Time and regulatory effect |
|---|---|---|---|---|
| 1 | Negligible | Under ₦3 million (under 0.1% of capital) | Under 100 | Under 1 hour. No regulatory notice and no loss of customer funds. |
| 2 | Minor | ₦3 million to ₦30 million (0.1% to 1%) | 100 to 1,000 | 1 to 4 hours. Fixed internally. |
| 3 | Moderate | ₦30 million to ₦150 million (1% to 5%) | 1,000 to 10,000 | 4 to 24 hours. A reportable incident in one service. |
| 4 | Major | ₦150 million to ₦600 million (5% to 20%) | 10,000 to 65,000 | 24 to 72 hours. A regulatory inquiry, or exposure of financial or identity data. |
| 5 | Severe | Over ₦600 million (over 20%) | Over 65,000 | Over 72 hours. Systemic failure, a major data breach, sanctions, or licence risk. Direct loss of customer funds at book level is severe. |

## 4. Bands, appetite, and clocks

The products of 1 to 5 are 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 20, and 25. Scores such as 7, 11, 13, and 14 cannot occur. High is therefore 10 and 12. Critical is 15, 16, 20, and 25.

| Score | Band | Appetite | What management does | Review |
|---|---|---|---|---|
| 1–4 | Low | Within | The owner monitors. No formal acceptance. | 365 days |
| 5–9 | Medium | Within | The owner monitors. No formal acceptance. An optional action may carry a suggested due date of 180 days. That date is not a remediation order. | 180 days |
| 10–14 | High | Above | Reduce, transfer, avoid, or accept. Acceptance needs a justification, an expiry date, and the CISO or the CRO. The owner cannot approve their own request. | 90 days, and the action is due in 90 days |
| 15–25 | Critical | Above | The same decision, on a 30-day clock. | 30 days, and the action is due in 30 days |

The Alajo has a low appetite for loss of customer funds, exposure of customer data, and regulatory breach. Appetite is judged on the score, not on impact alone. Any score of 10 or more is above appetite and must be treated or formally accepted. A score under 10 is not sent for acceptance.

A rare severe event is inside the line: likelihood 1 × impact 5 = 5. The same severe event at likelihood 2 scores 10 and is above the line. The board will carry a severe outcome only while it is rare. Once it is merely unlikely, someone has to treat it or sign an acceptance.

Approval does not lower the score. When an acceptance expires, the risk is back with management at the same score.

If the planned target after treatment is still 10 or more, that remainder needs its own acceptance. The register does not record two strategies on one row. Insurance is a transfer. A control that reduces how often the event happens is a reduce. Avoid means the activity stops, and the target says what risk remains.

## 5. The 22 risks under this method

Current score means the latest assessment. R-013 is the only row with a second assessment.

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
| R-010 SMS interception | 2×5=10 | 10 | Accept, valid | One event: SIM swap or SS7. Not an outage. Score is on the line, so the CISO has accepted it until expiry. |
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

Fourteen current scores are 10 or above. Eight of those are Critical: R-001, R-002, R-003, R-004, R-006, R-007, R-016, and R-020.
