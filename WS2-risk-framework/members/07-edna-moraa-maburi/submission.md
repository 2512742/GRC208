# Edna Moraa Maburi (2025/GCR/12688) · WS2 Risk framework

Paste section 1 into the E-Campus "Additional information / your contribution" box and section 2 into the AI-use declaration. Edit both so every sentence is true for you.

## 1. Additional information / your contribution

I was a member of WS2 Risk framework, responsible for risk identification and analysis. Adeola Bamigboye and Maria Nalima were not active, so I also closed their unfinished WS2 deliverables: one scoring method, and the treatment and regulatory mapping.

I wrote docs/methodology.md so the group has one scale. Likelihood is how often the event is expected with today's controls. Impact uses the naira ranges against ₦3 billion of capital, and the highest of money, customers harmed, downtime, or regulatory effect wins. Appetite stays at 10. Scores under 10 are monitored and are not sent for acceptance. Likelihood 1 times impact 5 is inside the line. Likelihood 2 times impact 5 is above it. Mandatory remediation applies only from 10 upward.

I revised the 22 demo risks in alajo_risks.csv so that each row is one cyber event scored with that method, and I aligned alajo_decisions.csv and alajo_treatments.csv. I rewrote R-010 so it is only SMS interception, at 2 times 5 = 10, with a valid acceptance. I rewrote R-014 as a cyber disruption of the fund-manager API so the expired acceptance sits on a score of 12. I replaced R-021 and R-022, which were job failures with no threat actor, with cyber events scored 6 and 8, so they are not acceptance requests. I rescored R-001 and R-002 to 3 times 5 = 15, because a weakness found in a test is not "several times a year," and R-002 stays at 15 after its action is completed. I raised R-006 to 4 times 4 = 16 and R-020 to 5 times 4 = 20 because those events are already happening. R-016's target is now 2 times 4 = 8, inside appetite. R-017 is reduce, not transfer. I wrote docs/regulatory-mapping.md so each obligation code on the register has a meaning, and each decision says whether it changes likelihood, impact, or neither.

One decision I made was that a score under 10 is monitored rather than formally accepted. For peer verification, Omotayo should read the appetite sentence in docs/methodology.md against the How scoring works page.

Evidence: docs/methodology.md; docs/regulatory-mapping.md; WS1-development/app/sample_data/alajo_risks.csv; alajo_decisions.csv; alajo_treatments.csv

## 2. AI-use declaration

I used Cursor (Grok) to draft the scoring method, the regulatory mapping, and the revised risk, decision, and treatment rows. I am checking them against docs/methodology.md before I submit: every score is likelihood times impact, acceptance is only used at 10 or above, R-002 stays at 15 after the action is completed, and R-013 keeps 12 beside a residual of 3.
