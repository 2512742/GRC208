# Edna Moraa Maburi (2025/GCR/12688) · WS2 Risk framework

Paste section 1 into the E-Campus "Additional information / your contribution" box and section 2 into the AI-use declaration. Edit both so every sentence is true for you.

## 1. Additional information / your contribution

I was a member of WS2 Risk framework. I documented the scoring method, the risk register, the treatment plan, and the regulatory mapping.

I wrote docs/methodology.md, sections 1 to 5, to match the live app. Likelihood is the 12-month probability bands. Impact uses the words on How scoring works. Score equals likelihood times impact. Bands are Low 1 to 4, Medium 5 to 9, High 10 to 14, and Critical 15 to 25. Appetite is 10. A score of 10 or more must be treated or formally accepted. Medium is treated within 180 days. The same file lists the 22 seeded risks, including an overdue action, an expired acceptance, a completed action still awaiting reassessment, and risks above appetite. The sample files load those rows, so a reseed does not change the live register.

I wrote docs/regulatory-mapping.md for the obligation codes on that register, including the NDPA sections the codes stand for, and the statement that CBN and SEC are cited at framework level, with CBN requirements reaching The Alajo through partner banks.

I also recorded a proposed later method in docs/methodology.md under "Version 2: proposed improvements". The app does not load it.

Evidence: docs/methodology.md; docs/regulatory-mapping.md; WS1-development/app/sample_data/alajo_risks.csv; alajo_decisions.csv; alajo_treatments.csv

## 2. AI-use declaration

I used Cursor (Grok) to draft the scoring method and the regulatory mapping. I checked sections 1 to 5 against the live How scoring works page and the seeded register: score is likelihood times impact, appetite is 10, R-002 stays at 20 after the action is completed, and R-013 keeps 12 beside a residual of 4.
