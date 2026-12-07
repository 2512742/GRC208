# Demonstration kit

Files to use when recording the video or showing RiskTrack live. Everything here is **fictional**: The Alajo is an invented company, and each PDF says so at the top.

The files pass the app's checks: every PDF is accepted as evidence; `bad-files/renamed-program.pdf` is refused. To rebuild them: `WS1-development/app/backend/.venv/bin/python WS5-presentation/demo-kit/make_demo_kit.py`.

## What is in it

| Folder | Files | Use |
|---|---|---|
| `evidence/actions/` | One PDF per treatment action, `T-001` to `T-018` | Upload with **Complete with evidence** on that action |
| `evidence/reassessments/` | `R-001`, `R-002`, `R-005`, `R-007` | Upload when **reassessing** that risk |
| `evidence/risk/` | `R-015-compensating-controls-memo.pdf` | Upload on R-015's **Evidence** tab before requesting acceptance |
| `csv/` | `assets_demo_valid.csv` (3 rows), `risks_demo_valid.csv` (2 rows), `risks_demo_with_errors.csv` | **CSV import** |
| `bad-files/` | `renamed-program.pdf` (a program disguised as a PDF) | Show that bad uploads are refused |

## Scenarios

Sign in at https://thealajo.tinex.tech. The password is in the private link Ocen shared. The scenarios assume the demo data as seeded (see "Before recording" below).

| # | Who signs in | What to do | File | What the viewer should see |
|---|---|---|---|---|
| 1 | `omotayo` (GRC analyst) | Dashboard: heat map (Residual and Inherent tabs), above-appetite count, overdue T-003 | - | The register at a glance |
| 2 | `omotayo` | New risk, likelihood 4 and impact 5 | - | 4×5=20, Critical, above appetite, with the calculation and "View scoring rubric" |
| 3 | `emmanuel` (risk owner) | Treatment actions → T-001 → Complete with evidence | `evidence/actions/T-001-load-test-report.pdf` | Action completed; R-001 stays at 20, "Awaiting reassessment" |
| 4 | `omotayo` | R-001 → Reassess now → likelihood 1, impact 5 | `evidence/reassessments/R-001-reassessment-evidence.pdf` | Inherent 20, Residual 5 (was 20), after T-001; both kept in the history |
| 5 | `adeola` (CISO) | Acceptances → R-015 (her own risk) → Approve or reject | - | Refused: "You own this risk, so another approver must decide" |
| 6 | `kelechi` (CRO) | Approve R-015 | (optional) `evidence/risk/R-015-compensating-controls-memo.pdf` on R-015's Evidence tab first | Approved with an expiry date |
| 7 | `omotayo` | Acceptances → Expired: R-014 | - | Expired acceptance flagged for review |
| 8 | `kelechi` | Reports → filter → PDF and CSV | - | Report stamped with who generated it and when |
| 9 | `omotayo` | CSV import → Risks → upload, preview | `csv/risks_demo_with_errors.csv` | 1 valid, 4 rejected with reasons, 1 duplicate; cancel |
| 10 | `omotayo` | CSV import → Assets → upload, preview, commit | `csv/assets_demo_valid.csv` | 3 assets added; the file is kept as evidence |
| 11 | `emmanuel` | Any open action → Complete with evidence | `bad-files/renamed-program.pdf` | Refused: "The file's content is not a valid PDF file" |
| 12 | `ernestina` (auditor) | Audit log → Verify integrity; try to open New risk | - | Chain intact; "Not available for your role" |

Spare evidence for every other action (T-002 to T-018) lets you complete any action on camera if a scene changes.

## Before recording

Testing has changed the live data: R-015 and R-022 have been approved, R-023 and R-024 were added by the import and manual tests, and T-020 is a duplicate. Scenes 5 and 6 need R-015 pending again. Reseeding the live site restores every seeded state with dates relative to that day (it is a group decision, see the WS1 notes in the meeting summary). Record soon after the reseed so the overdue and expiry examples hold.
