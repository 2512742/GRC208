# Risk management methodology

The method follows NIST SP 800-39: frame, assess, respond and monitor. This document is owned by the WS2 lead.

## 1 Frame: context, appetite, capacity and tolerance

### 1.1 Context

The organisation, its services, assets, regulators and objectives are described in docs/org-profile.md.

### 1.2 Risk appetite

The Alajo has a low appetite for loss of customer funds, exposure of customer data and regulatory breach. Any risk scoring 10 or more (likelihood times impact, each rated 1 to 5) is above appetite and must be treated or formally accepted by an authorised approver, with a justification and an expiry date. Risks scoring below 10 may be managed by the risk owner within the review cycle for their band.

### 1.3 Risk capacity

The Alajo holds capital reserves of ₦3 billion and customer funds of ₦85 billion under management, held with partner banks. Capital reserves are the buffer available to absorb losses, so financial impact levels are set as a share of that figure. A loss above ₦600 million, which is 20% of capital, is rated Severe.

### 1.4 Risk tolerance

Scores below 10 are tolerated and managed by the risk owner. Scores of 10 or more are not tolerated without action: the risk must be treated within the time limit for its band (section 3) or formally accepted with a justification, an independent approver and an expiry date. When an acceptance expires, the risk is flagged for review and must be treated or accepted again.

## 2 Assess: risk criteria

### 2.1 Score

Risk score = likelihood x impact, each rated 1 to 5, giving a score from 1 to 25. The analyst picks a likelihood and an impact level using the definitions below. The platform calculates the score, band and appetite result and stores them with a plain language explanation, for example: Likelihood 4 (Likely) x Impact 5 (Severe) = 20, Critical, above appetite (threshold 10), remediation due within 30 days.

### 2.2 Likelihood scale (12 month view)

5 Almost certain: expected to occur (over 80%); an exposed weakness or a recurring incident.

4 Likely: will probably occur (51% to 80%); active scanning or attack campaigns have been seen.

3 Possible: might occur (21% to 50%); known exploit patterns exist and exposure is moderate.

2 Unlikely: could occur at some time (5% to 20%); needs a targeted attacker and several control failures.

1 Rare: may occur only in exceptional circumstances (under 5% chance in 12 months).

### 2.3 Impact scale

Financial impact levels are set as a share of The Alajo's capital reserves of ₦3 billion, the buffer available to absorb losses. Customer bands are based on 650,000 registered customers. A risk takes the highest impact level reached on any one dimension. A value on a boundary belongs to the lower level.

**Impact 1, Negligible**

Financial loss: under ₦3 million (under 0.1% of capital)

Customers affected: under 100

Service disruption: under 1 hour

Effect: negligible financial loss, no regulatory or customer impact

**Impact 2, Minor**

Financial loss: ₦3 million to ₦30 million (0.1% to 1% of capital)

Customers affected: 100 to 1,000

Service disruption: 1 to 4 hours

Effect: local service degradation, fixed internally

**Impact 3, Moderate**

Financial loss: ₦30 million to ₦150 million (1% to 5% of capital)

Customers affected: 1,000 to 10,000

Service disruption: 4 to 24 hours

Effect: significant disruption to a business unit, reportable incident

**Impact 4, Major**

Financial loss: ₦150 million to ₦600 million (5% to 20% of capital)

Customers affected: 10,000 to 65,000 (up to 10% of customers)

Service disruption: 24 to 72 hours

Effect: critical outage, regulatory inquiry and customer churn

**Impact 5, Severe**

Financial loss: above ₦600 million (over 20% of capital)

Customers affected: over 65,000

Service disruption: over 72 hours

Effect: systemic failure, major data breach, sanctions or licence risk

## 3 Evaluate: bands, appetite and deadlines

### 3.1 Rating bands and deadlines

Critical: score 15 to 25, above appetite, treat within 30 days, review every 30 days.

High: score 10 to 14, above appetite, treat within 90 days, review every 90 days.

Medium: score 5 to 9, within appetite, treat within 180 days, review every 180 days.

Low: score 1 to 4, within appetite, managed by the owner, review every 365 days.

The remediation deadline is the due date for treatment actions. A review warning appears 30 days before the next review date. Deadlines, review dates and acceptance expiry are evaluated in Lagos time (Africa/Lagos).

### 3.2 Link between appetite and score

The Alajo has a low appetite for loss of customer funds, exposure of customer data and regulatory breach. For all three, the line is the same: a score of 10 or more is above appetite. This is where the High band begins, so every High and Critical risk must be treated or formally accepted, while Low and Medium risks may be managed by the risk owner.

Loss of customer funds: low appetite, above appetite at a score of 10 or more.

Exposure of customer data: low appetite, above appetite at a score of 10 or more.

Regulatory breach: low appetite, above appetite at a score of 10 or more.

## 4 Respond and monitor: governance, approval rules and reporting

### 4.1 Governance roles

Board and management: receive the dashboard and management report and set the appetite.

GRC analyst: runs the register, creates and assesses risks, performs reassessments with evidence, and imports data.

Risk owners (heads of Engineering, Investments and Customer Onboarding and Support): own the risks and treatment actions for their service, complete actions with evidence and request acceptances.

Approvers (CISO and CRO): decide risk acceptances.

Internal auditor: read only access to all records, exports reports and verifies the audit log.

System administrator: manages users, settings and register data. Cannot assess or approve.

### 4.2 Treatment and reassessment rules

A treatment decision is one of reduce, accept, transfer or avoid. Actions have an owner, a due date, a cost and a status. Completing an action needs an evidence file and does not change the risk score. The risk moves to awaiting reassessment. Only an analyst's reassessment, with its own evidence and rationale, records a new residual score. The inherent assessment is kept unchanged, and assessments cannot be edited or deleted.

### 4.3 Approval rules for risk acceptance

An acceptance request needs a justification of at least 30 characters and an expiry date in the future. An approver (CISO or CRO) decides it, and records the decision date. An approver can never decide on a risk they own or on a request they made. When the CISO owns the risk, the CRO decides. Refused attempts are recorded in the audit log. After the expiry date the acceptance shows as expired and the risk is flagged for review.

### 4.4 Reporting and monitoring

The dashboard shows the risk heat map (residual and inherent), risks above appetite, overdue treatment actions, expired and pending acceptances, upcoming reviews, open treatment cost and regulatory exposure. The management report can be filtered and exported as PDF or CSV, and each export is stamped with who generated it and when, and logged. Every important change is recorded in a hash chained audit log, and the auditor can verify its integrity.
