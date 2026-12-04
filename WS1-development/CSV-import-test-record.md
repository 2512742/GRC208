### CSV Import & RBAC Testing (Date: 04 Dec 2026)
*Executed by: OUABO KAMDEM Derrick Arnaud*

| Test ID | Description | Expected Result | Actual Result | Status | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Admin attempts Risk import | Blocked with error message | Blocked as expected | PASS | [View Screenshot](../evidence/csv-import/admin-risk-block.png) |
| TC-02 | Analyst imports Risks | Preview generated | Preview generated | PASS | [View Screenshot](../evidence/csv-import/analyst-risk-import.png) |
| TC-03 | Analyst imports Assets | Preview generated | Preview generated | PASS | [View Screenshot](../evidence/csv-import/analyst-asset-import.png) |
| TC-04 | Approver accesses Imports | Access Denied screen | Access Denied screen | PASS | [View Screenshot](../evidence/csv-import/approver-block.png) |
| TC-05 | Risk Owner accesses Users | Access Denied screen | Access Denied screen | PASS | [View Screenshot](../evidence/csv-import/risk-owner-block.png) |
| TC-06 | Duplicate Row Validation | Row flagged as duplicate | Row 2 flagged & blocked | PASS | [View Screenshot](../evidence/csv-import/duplicate-error.png) |
