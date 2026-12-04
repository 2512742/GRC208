# Regulatory and control mapping

The codes on each risk are the references in the application catalogue (`WS1-development/app/backend/app/reference/catalogue.py`). This page says what each code means and which demo risks use it. Every treatment action cites a NIST CSF 2.0 function and an ISO/IEC 27001:2022 control. Some actions also cite a CIS control.

## Obligations

| Code | Duty | Risks |
|---|---|---|
| NDPA-01 | Process personal data lawfully and only for a stated purpose | R-018 |
| NDPA-02 | Apply appropriate technical and organisational security | R-003, R-005, R-007, R-011, R-013, R-016, R-020 |
| NDPA-03 | Notify the NDPC of a qualifying personal-data breach | R-003 |
| NDPA-05 | Bind processors and vendors in writing | R-019 |
| CBN-01 | Keep a board-overseen cyber programme and a risk register | R-001, R-012, R-015, R-016 |
| CBN-02 | Manage payment-partner and other third-party security | R-002, R-004 |
| CBN-05 | Protect customer authentication and the integrity of transactions | R-001, R-007, R-010, R-013, R-017, R-021 |
| SEC-01 | Protect and segregate investor assets and client funds | R-004, R-009 |
| SEC-02 | Keep pricing, valuation, and investor records accurate | R-006, R-022 |
| SEC-03 | Keep the investment platform and fund-manager links resilient | R-014 |
| PCI-03 | Protect stored account data | R-008 |
| PCI-06 | Build and maintain secure systems | R-002, R-008 |

Market risk, credit risk, and physical premises risk are out of scope. R-012 stays in the cyber register because it is a failure of the transaction-monitoring control, not a credit decision.

## How a control is allowed to change the score

| Decision | What it is allowed to change | Example |
|---|---|---|
| Reduce | Usually likelihood. Impact only when the control limits the harm. | R-006: a circuit breaker cuts both how often a bad price is traded and how large the loss is. |
| Avoid | Both, because the activity stops. The target must say what remains. | R-008: hosted fields remove card data from the web app. Target 1×2. |
| Transfer | Impact, where the contract or insurance caps the money. Likelihood stays, unless a separate control also exists. | R-019: target likelihood stays 2. |
| Accept | Nothing. The score stays. The request needs a justification, an expiry, and an approver who is not the owner. | R-010 (valid), R-014 (expired), R-015 (pending, CRO only). |

Scores under 10 are not accepted. R-009, R-011, R-017, R-018, R-019, R-021, and R-022 are monitored or treated by the owner without an acceptance request.
