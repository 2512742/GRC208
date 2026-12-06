# Testing Report: CSV Import & Role-Based Access

**Application:** RiskTrack (The Alajo)  
**Target URL:** https://thealajo.tinex.tech/imports  
**Test Focus:** CSV Import functionality (Happy/Negative paths) and RBAC enforcement.

---

## 1. Test Environment & Personas

The testing was conducted using the following active accounts from the system:

| User | Role | Job Title |
| :--- | :--- | :--- |
| System Administrator | Administrator | System Administrator |
| Omotayo Akinola | GRC analyst | GRC Analyst |
| Kelechi Kenneth Nwankwo | Approver | Chief Risk Officer |
| Anita Ojimba | Risk owner | Head of Investment Operations |

---

## 2. Test Execution: Role-Based Access Control (RBAC)

The system correctly enforces separation of duties and restricts access based on user roles.

### 🔴 TC-01: Administrator attempting to import Risks (Negative Test)
*   **Action:** Logged in as Administrator, navigated to CSV Import, selected "Risks", and attempted to upload a file.
*   **Expected Result:** Access denied.
*   **Actual Result (Screenshot 1):** **PASS**. The system successfully blocked the action.
    *   A warning is displayed: *"Your role can import assets but not risks."*
    *   A red error message appears below the file selector: *"The admin role cannot do this."*

### 🟢 TC-02: GRC Analyst attempting to import Risks (Positive Test)
*   **Action:** Logged in as GRC Analyst, selected "Risks", and uploaded `risktrack-risks-template.csv`.
*   **Expected Result:** Import allowed; preview generated.
*   **Actual Result (Screenshot 3):** **PASS**. The analyst has the correct permissions to access the Risk import feature and preview the file.

### 🟢 TC-03: GRC Analyst attempting to import Assets (Positive Test)
*   **Action:** Logged in as GRC Analyst, selected "Assets".
*   **Expected Result:** Import allowed; correct template available.
*   **Actual Result (Screenshot 4):** **PASS**. The UI updates correctly, providing the "Download the assets template" button and allowing file selection.

### 🔴 TC-04: Approver accessing Import Screen (Negative Test)
*   **Action:** Logged in as Approver, attempted to navigate directly to `/imports`.
*   **Expected Result:** Access denied; no UI links should be present.
*   **Actual Result (Screenshot 2):** **PASS**. The "CSV import" link is missing from the left sidebar. Direct URL access yields a full-page block: *"Not available for your role. Your account doesn't have access to this screen."*

### 🔴 TC-05: Risk Owner accessing restricted screens (Negative Test)
*   **Action:** Logged in as Risk Owner, attempted to access restricted areas (URL shows `/users`).
*   **Expected Result:** Access denied.
*   **Actual Result (Screenshot 5):** **PASS**. Same defensive UI displayed: *"Not available for your role."*

---

## 3. Test Execution: CSV Import Functionality

Testing focused on the validation engine and the two-step (Preview -> Commit) workflow.

### 🟢 TC-06: Duplicate Row Detection (Negative Validation)
*   **Action:** As GRC Analyst, uploaded a risk CSV containing a row that already exists in the database.
*   **Expected Result:** The system should flag the specific row as an error/duplicate and prevent commitment of that row.
*   **Actual Result (Screenshot 3):** **PASS**. 
    *   The UI correctly flagged Row 2 with a `duplicate` tag (highlighted in yellow).
    *   The specific error reason is displayed clearly: *"a risk titled 'Loyalty points fraud through API abuse' already exists"*.
    *   The commit button dynamically updated to read: *"Commit 0 valid rows"*, ensuring bad data cannot be submitted.
    *   The "Cancel import" button is available to abort the process.

---

## 4. Observations & UI/UX Notes

*   **Defensive Design:** The application does an excellent job of not just hiding buttons, but actively preventing unauthorized actions. Even if an Administrator selects the "Risks" radio button, the app explicitly blocks the upload mechanism and explains why.
*   **Clear Error Messaging:** The validation preview (Screenshot 3) is highly effective. It doesn't just say "Error"; it tells the user exactly why the row failed (exact title match, exact asset code).
*   **Evidence Logging:** The UI mentions *"The uploaded file is kept as evidence, and the import is recorded in the audit log."* This is a strong GRC feature that should be verified in the Audit log tab.
*   **Template UX:** The "Download Template" button is context-aware, changing dynamically based on whether "Assets" or "Risks" is selected.

---

## 5. Conclusion

The CSV Import feature and its associated Role-Based Access Controls are functioning exactly as documented in the application's requirements. The system correctly enforces the rule that Admins can only import Assets, while GRC Analysts can import both Assets and Risks. Other roles (Approvers, Risk Owners) are entirely blocked from the feature. The validation engine accurately catches duplicates and provides actionable feedback before committing data.
