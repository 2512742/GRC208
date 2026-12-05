# Regulatory and control mapping

This mapping follows the live app. The codes on each risk are the references in the application catalogue (`WS1-development/app/backend/app/reference/catalogue.py`). The risk lists below are the codes stored on the 22 seeded risks.

CBN and SEC are cited at framework level. The catalogue does not quote a clause number from a CBN circular or an SEC rule. CBN requirements reach The Alajo through partner banks and payment partners. SEC applies because The Alajo offers investment products.

Every treatment action cites a NIST CSF 2.0 function and an ISO/IEC 27001:2022 control. Some actions also cite a CIS control.

Proposed changes to scores, titles, and which rows are accepted are in `docs/methodology.md` under "Version 2: proposed improvements". They are not the submission baseline.

## NDPA sections

The app stores short codes. These are the sections of the Nigeria Data Protection Act 2023 those codes stand for.

| Code | Act | What the section covers |
|---|---|---|
| NDPA-01 | Sections 24 and 25 | Data protection principles and lawful basis. |
| NDPA-05 | Section 29 | Processors. A processor is bound by a written agreement. |
| NDPA-04 | Sections 34 to 38 | Data subject rights, including access, correction, and erasure. No seeded risk carries NDPA-04. |
| NDPA-02 | Section 39 | Security of personal data. |
| NDPA-03 | Section 40 | Notification of a qualifying breach to the NDPC. |

## Obligations on the seeded register

| Code | Duty | Risks |
|---|---|---|
| NDPA-01 | Process personal data lawfully and only for a stated purpose (ss. 24–25) | R-018 |
| NDPA-02 | Apply appropriate technical and organisational security (s. 39) | R-003, R-005, R-007, R-011, R-013, R-016, R-020 |
| NDPA-03 | Notify the NDPC of a qualifying personal-data breach (s. 40) | R-003 |
| NDPA-05 | Bind processors and vendors in writing (s. 29) | R-019 |
| CBN-01 | Keep a board-overseen cyber programme and a risk register | R-001, R-012, R-015, R-016 |
| CBN-02 | Manage payment-partner and other third-party security | R-002, R-004 |
| CBN-05 | Protect customer authentication and the integrity of transactions | R-001, R-007, R-010, R-013, R-017, R-021 |
| SEC-01 | Protect and segregate investor assets and client funds | R-004, R-009 |
| SEC-02 | Keep pricing, valuation, and investor records accurate | R-006, R-022 |
| SEC-03 | Keep the investment platform and fund-manager links resilient | R-014 |
| PCI-03 | Protect stored account data | R-008 |
| PCI-06 | Build and maintain secure systems | R-002, R-008 |

Market risk, credit risk, and physical premises risk are out of scope. R-012 stays in the cyber register because it is a failure of the transaction-monitoring control, not a credit decision.

## Decisions on the live register

| Decision | What the seeded row does | Where |
|---|---|---|
| Reduce | The stored strategy is Reduce, with a target likelihood and impact. | R-001 to R-007, R-009, R-011 to R-013, R-016, R-018, R-020, R-021. R-012's justification also names crime insurance. The stored strategy is still Reduce. |
| Avoid | Card capture leaves the web app for hosted payment fields. No target score is stored. | R-008. |
| Transfer | Another party carries the loss under a contract. | R-017, a DDoS protection service, target 2×3. R-019, contract clauses and cyber insurance, target 2×4. |
| Accept | The score stays. The request needs a justification, an expiry, and an approver who is not the owner. | R-010 at 9, approved. R-014 at 12, expired. R-015 at 10, pending, and only the CRO can decide because the CISO owns it. R-022 at 6, pending. |

R-002's treatment is complete. The score stays 20 until an analyst reassesses it. R-013 keeps its opening score of 12 beside a residual of 4.
