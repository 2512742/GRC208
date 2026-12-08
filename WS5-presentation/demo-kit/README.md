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

Sign in at https://thealajo.tinex.tech. The password is in the private link Ocen shared. The scenarios use the live data as it is now (no reseed).

| # | Who signs in | What to do | File | What the viewer should see |
|---|---|---|---|---|
| 1 | `omotayo` (GRC analyst) | Dashboard: heat map (Residual and Inherent tabs), above-appetite count, overdue T-003 | - | The register at a glance |
| 2 | `omotayo` | New risk, likelihood 4 and impact 5 | - | 4×5=20, Critical, above appetite, with the calculation and "View scoring rubric" |
| 3 | `emmanuel` (risk owner) | Treatment actions → T-001 → Complete with evidence | `evidence/actions/T-001-load-test-report.pdf` | Action completed; R-001 stays at 20, "Awaiting reassessment" |
| 4 | `omotayo` | R-002 (already awaiting reassessment after T-002) → Reassess now → likelihood 1, impact 5 | `evidence/reassessments/R-002-reassessment-evidence.pdf` | Inherent 20, Residual 5 (was 20), after T-002; both kept in the history. (R-001 can be reassessed the same way after scene 3, with the R-001 file.) |
| 5 | `omotayo`, then `adeola` (CISO) | Omotayo creates a risk owned by **Adeola**, e.g. "Shared administrator account on the reporting database", likelihood 2, impact 5. Adeola opens it → Acceptance tab → Request risk acceptance (30+ character justification, expiry in 3 to 6 months), then Acceptances → Approve or reject | (optional) `evidence/risk/R-015-compensating-controls-memo.pdf` on the risk's Evidence tab | Adeola is refused: "You own this risk, so another approver must decide" |
| 6 | `kelechi` (CRO) | Acceptances → approve that request | - | Approved with an expiry date |
| 7 | `omotayo` | Acceptances → Expired: R-014 | - | Expired acceptance flagged for review |
| 8 | `kelechi` | Reports → filter → PDF and CSV | - | Report stamped with who generated it and when |
| 9 | `omotayo` | CSV import → Risks → upload, preview | `csv/risks_demo_with_errors.csv` | 1 valid, 4 rejected with reasons, 1 duplicate; cancel |
| 10 | `omotayo` | CSV import → Assets → upload, preview, commit | `csv/assets_demo_valid.csv` | 3 assets added; the file is kept as evidence |
| 11 | `emmanuel` | Any open action → Complete with evidence | `bad-files/renamed-program.pdf` | Refused: "The file's content is not a valid PDF file" |
| 12 | `ernestina` (auditor) | Audit log → Verify integrity; try to open New risk | - | Chain intact; "Not available for your role" |

Spare evidence for every other action (T-002 to T-018) lets you complete any action on camera if a scene changes.

## Before recording

We are **not** reseeding: the live data keeps its dates, the testers' records and the 24 risks (22 seeded, R-023 added by the CSV import test and R-024 in manual testing). The test duplicate T-020 has been cancelled and R-024 renamed, both through the app.

1. Tell Ocen the recording time: he takes a backup just before. If a take goes wrong, that backup can be restored as a whole (records are never edited one by one, so the audit log stays verifiable).
2. Each scene changes the live data (that is the point of a demo), so do each one once, in the order above.
3. Previewing a CSV and then cancelling it changes nothing. Committing `assets_demo_valid.csv` adds 3 assets; skip that commit unless you want to show it.
