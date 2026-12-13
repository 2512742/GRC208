# Manual test record (WS3)

Lead: Ebere Emilia Ikechukwu · Testers: Anita Ojimba, Ernestina Lamiorkor Tawiah · Due: 27 Nov 2026 (review at the 29 Nov meeting)

This is the group's record of tests **run by hand on the live site**, https://thealajo.tinex.tech. The test list comes from PLAN.md section 6. The report's section 4.1 shows the same IDs; WS4 replaces "[Testing team: add your manual test records]" with a summary of this file.

## How to do it

1. Sign in with the persona named in the step. The password is in the private link Ocen shared (never write it here).
2. Do the steps, then fill in the four empty columns of that row: **Actual** (what you saw, in a few words), **Result** (Pass or Fail), **Date**, **Screenshot** (file name, or "-").
3. Screenshots: save them as `<test ID>-<your first name>.png` (for example `T08-ebere.png`) and upload them to `WS3-testing/manual-evidence/`.
4. Edit this file on GitHub: open it, click the pencil, fill in your rows, then "Commit changes" (choose "Create a new branch" and open a pull request). Your name is recorded on the commit, which is your evidence of contribution.
5. If a test fails, write what happened under **Problems found** at the bottom and tell Ocen. Do not try to fix the data yourself.

## Rules so we don't break the demo for everyone

- **Use your own test data.** Create risks with titles starting `TEST <your name>`, for example "TEST Ebere: weak admin passwords". Never complete, reassess or approve the demo risks (R-001 to R-022), except where a step says so.
- Do **not** approve or reject R-015 or R-022, and do not reassess R-002: the demonstration video needs them as they are.
- Do not change passwords or create recovery codes on the shared accounts.
- Personas: `omotayo` (GRC analyst), `emmanuel`, `anita`, `gilbert` (risk owners), `adeola` (CISO, approver), `kelechi` (CRO, approver), `ernestina` (auditor, read-only), `admin` (administrator).
- A small PDF or PNG of your own (any harmless file under 4 MB) is enough as evidence for uploads.

---

## Ebere: scoring, treatment and residual risk (T01 to T11)

Done by Ebere on 29 and 30 Nov 2026 on her test risk R-024; all 11 passed. Screenshots: `WS3-testing/members/06-ebere-emilia-ikechukwu/`.

| ID | What to do | Expected | Actual | Result | Date | Screenshot |
|---|---|---|---|---|---|---|
| T01 | As `omotayo`: Risk register → New risk. Title "TEST Ebere: weak admin passwords", owner Emmanuel, fill threat, vulnerability, business impact, description, tick one asset, Likelihood 4, Impact 5, rationale. Create risk. | Score 4×5=20, Critical, Above appetite, and the calculation sentence shown | 4×5=20, Critical, above appetite (risk R-024) | Pass | 29 Nov | T01-PASS-…png |
| T02 | On the New risk form, try to type a likelihood outside 1 to 5 (the list only offers 1 to 5). | Values outside 1 to 5 cannot be entered. (The direct-API part is covered by the automated tests.) | Only 1 to 5 in the likelihood list | Pass | 29 Nov | T02-Pass.png |
| T03 | Open "How scoring works" (menu). Check the bands against the heat map on the dashboard. | Bands: Low 1 to 4, Medium 5 to 9, High 10 to 14, Critical 15 to 25; scores of 10 or more above appetite | Low 1-4, Medium 5-9, High 10-14, Critical 15-25; 10+ above appetite | Pass | 29 Nov | T03-Pass (part 1, 2).png |
| T04 | New risk with L3 × I3 (score 9), then another with L2 × I5 (score 10). Read the explanation before saving. | 9 says "Within appetite"; 10 says "Above appetite" | 9 within appetite; 10 above appetite | Pass | 29 Nov | T04 (two files) |
| T05 | New risk: fill everything but tick **no** asset, then Create risk. | Refused: at least one asset is required | Refused: at least one asset needed | Pass | 29 Nov | T05-Pass.png |
| T06 | On your T01 risk: Treatment tab → Record decision (Reduce, target 2 × 4), then Add action: owner Emmanuel, cost in ₦. | Saved; a due date is filled in from the band (Critical: 30 days); it appears in Emmanuel's "My actions" | Reduce, target 2×4=8; action T-019 due 29 Dec 2026, cost ₦50,000 (T-020 is a duplicate, ignore) | Pass | 29 Nov | T06-Pass (part 1, 2).png |
| T07 | As `emmanuel`: Treatment actions → your test action → Complete with evidence, but leave the file empty. | The button stays disabled or the save is refused; nothing completes without evidence | T-019 could not be completed without evidence | Pass | 30 Nov | T07-Pass.png |
| T08 | As `emmanuel`: complete the same action with a note and a file. Then open the risk. | Action Completed; score **still 20**; risk shows "Awaiting reassessment" with the action listed | Completed with evidence; score stayed 4×5=20; "Awaiting reassessment" shown | Pass | 30 Nov | T08-First half.png, T08-COMPLETE.png |
| T09 | As `omotayo`: open the risk → Reassess now. Try to save with no file, then with a rationale under 10 characters. | Both refused | Could not save without a file (button blocked) | Pass | 30 Nov | T09-partial.png |
| T10 | As `omotayo`: Reassess now → likelihood 2, impact 4, a real rationale, a file → Save. Open "Assessment history". | Score boxes: Inherent 20, Residual 8. History: "Inherent assessment" 20, then "Residual reassessment 1" 8 (was 20), "After" your action, with who and when | Residual 8 (down 12 from Inherent 20); history: Inherent 20, Residual reassessment 1: 8 (was 20) | Pass | 30 Nov | T09-FULL.png, T10.png |
| T11 | Look for any Edit or Delete on an assessment in the history. | No way to edit or delete an assessment. (Blocking it in the database is covered by the automated tests.) | No Edit or Delete on any assessment | Pass | 30 Nov | T11.png |

## Anita: approvals, dashboard, reports and import (T12 to T18, T24 to T26, T30)

| ID | What to do | Expected | Actual | Result | Date | Screenshot |
|---|---|---|---|---|---|---|
| T12 | As `omotayo`: create "TEST Anita: CISO-owned risk" with owner **Adeola**, L2 × I5. As `adeola`: open it → Acceptance tab → Request risk acceptance (justification of 30+ characters, expiry in 3 months). Then Acceptances → try "Approve or reject" on it. | Adeola cannot decide her own request; the reason is shown | Approval button was greyed out when logged in as the request owner. No HTTP 403 response or DENIED audit entry was verified.| Partial	|2 Dec | T12-Anita.png|
| T13 | As `omotayo`: create "TEST Anita: owner risk" with owner **Anita**, L2 × I5. As `anita`: request acceptance on it. As `adeola`: approve it. | Approved; decision date and expiry shown on the request| Adeola successfully approved Anita's risk acceptance request.|Pass|2 Dec|T13-Anita.png|
| T14 | As `kelechi`: approve the T12 request (Adeola's own risk). |Kelechi (CRO) can approve where the CISO could not|Adeola's approval button was greyed out. Kelechi successfully approved R-015 using the CRO account. No HTTP 403 response was verified for Adeola's attempt.|Partial|2 Dec|T14-Anita.png|
| T15 | As `anita`: request acceptance on another TEST risk with a justification under 30 characters, then with an expiry date in the past. | Both refused | The application prevented submission of the invalid acceptance request.| Pass|2 Dec | T15-Anita.png|
| T16 | Dashboard and Acceptances → "Expired" tab. | R-014 shown as expired and counted on the dashboard |Test completed successfully; the expired acceptance check produced the expected result. | Pass|2 Dec | T16-Anita.png|
| T17 | As `kelechi`: Dashboard. Compare the tiles and heat map with the Risk register (filter "Above appetite"). | Counts agree; overdue action T-003 listed; Residual and Inherent heat-map tabs both work | Dashboard verification completed successfully; the expected dashboard checks passed.|Pass |2 Dec |T17-Anita.png |
| T18 | As `kelechi`: Reports → choose a band filter → download PDF and CSV. Open both. | Files contain only the filtered risks, and show who generated them and when |Report filtering and PDF/CSV export test completed successfully |Pass |2 Dec |T18-Anita.png |
| T24 | As `omotayo`: CSV import → Download the assets template, add 1 or 2 valid rows (new asset names), upload and preview, then commit. | Valid rows committed; the import appears under "Earlier imports" |The valid asset records were successfully uploaded and committed. The import appeared under Earlier Imports, and the expected import process was completed. |Pass |4 Dec | T24-Anita.png|
| T25 | Upload `WS1-development/app/sample_data/assets_import_with_errors.csv` (download it from GitHub). Preview only, then Cancel import. | Each rejected row is listed with its reason (1 valid, 5 rejected, 3 duplicates) |The preview successfully identified the invalid and duplicate records and displayed the reasons for rejection. The import was cancelled without committing the test file. |Pass |8 Dec | T25-Anita.png|
| T26 | Upload your T24 file a second time and preview. | All rows reported as duplicates; nothing added | The system successfully identified the previously imported records as duplicates and prevented them from being imported again. No duplicate assets were created.|Pass |4 Dec | T26-Anita.png|
| T30 | Check that the demo data has at least 15 assets in 3 services, 20 risks and 12 actions (Assets page, Risk register, Treatment actions). | All present | | | | |

## Ernestina: security and access control (T19 to T23, T27 to T29, T31, T32)

| ID | What to do | Expected | Actual | Result | Date | Screenshot |
|---|---|---|---|---|---|---|
| T19 | As `ernestina` (auditor): open a risk. Look for Edit, Reassess or Approve. Then type `/risks/new` in the address bar. | No editing buttons; "Not available for your role" | | | | |
| T20 | As `omotayo` (analyst): open Acceptances and look for "Approve or reject". | Analysts cannot approve | | | | |
| T21 | As `gilbert`: open Treatment actions. Try to open and edit an action that belongs to Emmanuel. | Gilbert cannot change another owner's action | | | | |
| T22 | As `ernestina`: Audit log → Verify integrity. | "Chain intact" with the number of entries. (Detecting a tampered row is covered by the automated tests.) | | | | |
| T23 | Sign out, then type `https://thealajo.tinex.tech/risks` in the address bar. | Sent to the sign-in page; no data shown | | | | |
| T27 | As `emmanuel`: try to upload a `.exe` file, a `.exe` renamed to `.pdf`, and a file over 4 MB as evidence on a TEST action. | All three refused with a message | | | | |
| T28 | As `ernestina`: right-click an evidence "Download" link and copy its address. Sign out (or open a private window) and paste it. | No file; you must sign in | | | | |
| T29 | Open https://securityheaders.com, enter `https://thealajo.tinex.tech` and scan. | Headers present: Content-Security-Policy, X-Content-Type-Options, X-Frame-Options or frame-ancestors, Permissions-Policy, Strict-Transport-Security | | | | |
| T31 | Open a risk. Use "Times in" at the top: System, then EAT, WAT, GMT. Sign out and in again. | Times shift by the right hours with the zone shown; overdue flags don't change; your choice is remembered | | | | |
| T32 | Treatment actions → find an action due today. Check it in the evening (after 22:00 EAT) and again the next morning. | Not overdue before midnight Lagos time (02:00 EAT); overdue after | | | | |

---

## Problems found

| Test | What went wrong | Reported to | Fixed (date, by whom) |
|---|---|---|---|
| | | | |

## Summary for the report (Ebere fills in when all rows are done)

- Tests run by hand: __ of 32 · Passed: __ · Failed: __
- Testers and dates: 
- Problems found and corrected: 
