# Risk management methodology

The method follows NIST SP 800-39: frame, assess, respond and monitor. Sections 1 and 4 are owned by the WS2 lead. Sections 2 and 3 (risk criteria, scales, bands and deadlines) are added in the next step.

## 1 Frame: context, appetite, capacity and tolerance

### 1.1 Context
The organisation, its services, assets, regulators and objectives are described in docs/org-profile.md.

### 1.2 Risk appetite
The Alajo has a low appetite for loss of customer funds, exposure of customer data and regulatory breach. Any risk scoring 10 or more (likelihood times impact, each rated 1 to 5) is above appetite and must be treated or formally accepted by an authorised approver, with a justification and an expiry date. Risks scoring below 10 may be managed by the risk owner within the review cycle for their band.

### 1.3 Risk capacity
The Alajo holds capital reserves of ₦3 billion and customer funds of ₦85 billion under management, held with partner banks. Capital reserves are the buffer available to absorb losses, so financial impact levels are set as a share of that figure. A loss above ₦600 million, which is 20% of capital, is rated Severe.

### 1.4 Risk tolerance
Scores below 10 are tolerated and managed by the risk owner. Scores of 10 or more are not tolerated without action: the risk must be treated within the time limit for its band (section 3) or formally accepted with a justification, an independent approver and an expiry date. When an acceptance expires, the risk is flagged for review and must be treated or accepted again.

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
