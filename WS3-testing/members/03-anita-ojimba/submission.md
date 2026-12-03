# Anita Ojimba (2025/GRC/10120) · WS3 QA and testing

Paste section 1 into the E-Campus "Additional information / your contribution" box and section 2 into the AI-use declaration. Edit both so every sentence is true for you.

1. Additional information / your contribution

WS3 Testing Report – RiskTrack Cyber Risk Register and Treatment Management Platform

Tester:Anita Ojimba  
Testing Group: WS3 – Testing  
Role: Testing Team Member  
Test Environment: RiskTrack live site  
Testing Period: 2–3 December 2026

1. Testing Overview

As a member of WS3 – Testing, I carried out assigned test scenarios T12 to T22 on the RiskTrack platform. The testing focused on risk acceptance, approval permissions, dashboard reporting, role-based access control and audit log integrity.

The purpose of the testing was to assess whether the platform correctly enforced approval restrictions, validated risk acceptance requests, displayed relevant risk information and protected records against unauthorised access or modification.

## 2. Test Execution and Results

The following test scenarios were carried out:

- T12 – Owner attempts to approve their own acceptance request: I submitted a risk acceptance request using Anita's risk-owner account. When I accessed the request again using the same account, the approval button was greyed out. The application did not display an HTTP 403 response or provide confirmation of a corresponding DENIED audit entry. Although the interface prevented the action, backend enforcement could not be confirmed. Status: Partial.

- T13 – Different approver approves an acceptance request:Adeola, using the CISO account, successfully approved a risk acceptance request submitted by Anita. This confirmed that an authorised independent approver could approve another user's acceptance request. Status: Pass.

- T14 – CISO attempts to approve a CISO-owned risk (R-015): When logged in as Adeola, the approval button for R-015 was greyed out. Kelechi, using the CRO account, was subsequently able to approve the risk successfully. The independent approval requirement was demonstrated, but the expected HTTP 403 response for the CISO's attempt was not verified. Status: Partial.

- T15 – Invalid risk acceptance request: The application prevented submission when the acceptance requirements being tested were not met. The request could not be submitted, demonstrating that the system enforced the relevant validation conditions. Status: Pass.

- T16 – Expired risk acceptance: The test confirmed that an acceptance that had passed its expiry date was identified as expired and flagged for review on the dashboard. Status: Pass.

- T17 – Dashboard displays risk information: The dashboard was tested using the available demonstration data. The relevant risk information and dashboard indicators were displayed as expected. Status: Pass.

- T18 – Filter and export reports: The report filtering and export functionality was tested. The application successfully generated the requested report, with the expected filtered information and report details. Status: Pass.

- T19 – Auditor attempts to edit a risk or approve an acceptance:When logged in using Ernestina's Internal Auditor account, the option to edit a risk was unavailable, and the approval option was also unavailable. Although the interface restricted these actions, direct API attempts and the expected HTTP 403 responses were not verified. Status: Partial.

- T20 – Analyst attempts to approve a risk acceptance: When logged in using Omotayo's GRC Analyst account, the option to approve or accept a risk was unavailable. The interface prevented the action, but the expected HTTP 403 response from the backend was not independently verified. Status: Partial.

- T21 – Risk owner attempts to access another owner's treatment action: The test was carried out to verify that changing a record ID would not allow one risk owner to access another owner's restricted treatment action. The application enforced the expected access restriction. Status: Pass.

- T22 – Audit log integrity verification: I could view the audit records but could not modify or tamper with any database entries through the application. The test required database-level modification followed by an integrity verification check. Since I did not have the necessary database access, I could not execute the tampering portion.
- Status: Blocked.

3. Summary of Results

| Test ID | Test scenario | Status |
|---|---|---|
| T12 | Owner attempts own approval | Partial |
| T13 | Independent approver approval | Pass |
| T14 | CISO-owned risk approval restriction | Partial |
| T15 | Invalid acceptance request | Pass |
| T16 | Expired risk acceptance | Pass |
| T17 | Dashboard risk information | Pass |
| T18 | Report filtering and export | Pass |
| T19 | Auditor access restrictions | Partial |
| T20 | Analyst approval restriction | Partial |
| T21 | Cross-owner treatment action access | Pass |
| T22 | Audit log integrity | Blocked |

Overall result:6 Pass, 4 Partial and 1 Blocked.

4. Findings and Recommendations

The testing demonstrated that RiskTrack successfully supported the independent risk acceptance approval process, rejected invalid acceptance submissions, identified expired acceptances, displayed dashboard information, generated filtered reports and enforced the tested cross-owner access restriction.

However, T12, T14, T19 and T20 were only partially verified because the application made the relevant buttons or options unavailable rather than displaying the HTTP 403 responses specified in the test cases. Further backend/API verification is recommended to confirm that these restrictions are enforced beyond the user interface.

T22 remains blocked because database-level access was unavailable. Assistance from the developer or an authorised database tester is required to modify a test audit entry and run the integrity verification.

5. Conclusion

Overall, the testing provided evidence that the RiskTrack platform's core approval, validation, dashboard, reporting and access-control functions operated as expected across the scenarios completed.

The observations and results were recorded for review, with screenshots used as supporting evidence where available. Further technical verification is recommended for the partially completed access-control tests, while T22 requires developer assistance before it can be concluded.

Peer Verification: [EBERE]

Prepared by:Anita Ojimba  
Role: WS3 Testing Team Member
Evidence: WS3-testing/test-record.md (my rows); WS3-testing/manual-evidence/ (my screenshots)


## 2. AI-use declaration

[Keep one] I did not use an AI tool for my part of this work. / I used [tool] to [what for]; I checked the result by [how].
