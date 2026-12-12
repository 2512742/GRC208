# RiskTrack demonstration video: recording script

GRC208 Group 1. Script by Omotayo Akinola, checked against the live app by Ocen Richard (12 Dec 2026). Target length 10 minutes (the brief allows 8 to 12). It follows the seven required steps of the brief, in order.

**Changes from Omotayo's draft** (everything else is hers, word for word):

1. No reset of the demo data. The live app keeps the testers' records, so instead Ocen backs up before the rehearsal and restores that backup after it (see "Preparation").
2. Scene 6: R-015 was approved during testing (T14), so it can no longer show the block. A prepared risk owned by Adeola, with a pending request, takes its place.
3. Scene 8: Adeola's blocked attempt does not add a DENIED entry, because the screen disables the button and nothing reaches the server. The log already holds a refused attempt to open.
4. Scene 9: the valid row of `assets_import_with_errors.csv` was imported during testing, so it would now show as a duplicate. A new file is used.
5. Scenes 4 and 5 have ready evidence files, and scene 10 has the agreed test wording.

## How it is recorded

- Farida starts a Microsoft Teams meeting and presses Record.
- Ocen shares his screen and drives the app for every scene. Speakers do not click anything.
- Speakers stay on mute until their scene, and say their name and role when they start.
- The password never appears on screen.
- Screen at 1080p, browser zoom 110 to 125 percent, light theme, notifications off.
- Files: `WS5-presentation/demo-kit/video/` on GitHub (Ocen has them on his machine).

## Preparation (Ocen, before the rehearsal)

1. **Done 12 Dec (R-025).** Create the risk for scene 6: as `omotayo`, a new risk **"Shared administrator account on the reporting database"**, owner **Adeola Bamigboye**, asset A-012 Reporting database, likelihood 2, impact 5 (score 10). As `adeola`, on that risk: Acceptance tab, Request risk acceptance (justification of 30+ characters, expiry in 3 months). It stays pending.
2. Take a backup (file and Neon). **Done 12 Dec: `risktrack-20261212-0326`.**
3. After the rehearsal, restore that backup, so the final recording starts from the same state.
4. Before the final recording, check the five sign-ins: `omotayo`, `emmanuel`, `adeola`, `kelechi`, `ernestina`.

## Scene 1, 0:00 to 0:45: Omotayo

On screen (Ocen drives): the sign-in page, then slide 1.

Omotayo says: Hello, we are GRC208 Group 1. I'm Omotayo Akinola, the group coordinator. Today we will show RiskTrack, a cyber risk register we built for The Alajo, a fictional Lagos savings and investment company. The Alajo used to keep its risks in separate spreadsheets. Owners missed deadlines, scoring was inconsistent, and management could not see which risks were above its appetite. RiskTrack puts the risks, assets, fixes, evidence and approval decisions in one place, with a full audit trail. In the next ten minutes you will hear from Emmanuel, Ocen, Ernestina, Ouabo and Ebere, and we will follow the seven steps in the brief.

## Scene 2, 0:45 to 1:45: Emmanuel. Signed in as `omotayo` (GRC analyst)

On screen (Ocen drives): the dashboard tiles, the heat map, a click on the cell for R-013 (likelihood 1, impact 4), the switch from **Residual (current)** to **Inherent**, the above appetite list, the overdue panel, the acceptances and the reviews due.

Emmanuel says: I'm Emmanuel Teye Adjei, head of engineering. This is the dashboard management sees first. The tiles show how many risks we track, how many are above our appetite, how many actions are overdue and how many acceptances have expired. Our appetite line is a score of 10. The heat map plots every risk by likelihood and impact. This cell shows R-013, and when we switch from residual to inherent, you can see where it started and where it is now. Below are the risks above appetite, the overdue actions, the acceptances and the reviews coming due. In one screen, management sees what needs attention.

## Scene 3, 1:45 to 3:00: Omotayo (required step 1). Signed in as `omotayo`

On screen (Ocen drives): Risk register, then New risk. He types:

- Title: Insider abuse of the wallet adjustment tool
- Owner: Emmanuel Teye Adjei
- Threat: A privileged operations user misusing the wallet adjustment tool.
- Vulnerability: Wallet adjustments need no second approval and have no limit.
- Business impact: Direct loss of customer funds and CBN scrutiny.
- Asset: A-003 Wallet ledger
- Likelihood 4, impact 5. He points at the live score preview.
- Rationale: The tool is used daily by several administrators, so abuse is likely, and one adjustment can move a large balance, so the impact is severe.

Then he clicks Create risk.

Omotayo says: I'm Omotayo, the GRC Analyst, and I'm logging a new risk. The threat is a privileged operations user misusing the wallet adjustment tool. The weakness is that adjustments need no second approval. The impact is direct loss of customer funds. It is linked to the wallet ledger. Now I choose likelihood 4, Likely, and impact 5, Severe. Look at the preview: the score is 20. I do not type the score. The system calculates it, likelihood times impact, so everyone scores the same way. A score of 20 is Critical, above our appetite of 10, so it must be treated within 30 days. I also write why I chose these levels, so the reasoning is on record.

## Scene 4, 3:00 to 4:15: Ocen (required steps 2 and 3). Signed in as `emmanuel` (risk owner)

On screen (Ocen drives and speaks): the new risk, then the Treatment tab.

- Record decision: Reduce, target likelihood 2 and impact 5.
- Add action: title "Require a second approver for wallet adjustments", owner Emmanuel, estimated cost 1,500,000 naira, controls ISO 27001 A.5.3 and NIST CSF PR.AA.
- Complete with evidence: a short note and the file `scene-4-dual-approval-configuration-record.pdf` (its preview appears under the file picker).
- Then the risk page: the score is still 20, and the status reads Awaiting reassessment.

Ocen says: I'm Ocen Richard, the technical lead, and I'm signed in as Emmanuel, the risk owner. On the new risk I record the decision: reduce, with a target of likelihood 2 and impact 5. I add an action with an owner, a cost in naira and a control: require a second approver for wallet adjustments. When the work is done, I complete the action and upload the evidence. Now look at the score: it is still 20, and the risk says awaiting reassessment. Finishing the work does not lower the risk. The score changes only when an analyst reviews the evidence.

## Scene 5, 4:15 to 5:15: Omotayo (required step 4). Signed in as `omotayo`

On screen (Ocen drives): the Awaiting reassessment notice, then Reassess now. The form lists the completed action and its evidence. He opens View scoring rubric, sets likelihood 2 and impact 5, and attaches `scene-5-reassessment-evidence.pdf`. He saves, then shows the score box (inherent 20, residual 10) and the assessment history.

- Rationale: A second approver makes misuse less likely, so likelihood falls from 4 to 2. Impact stays at 5 because one adjustment could still move a large balance.

Omotayo says: I'm back as the analyst. The system tells me this risk is waiting for reassessment, so I open it. The form shows the completed action and its evidence. A second approver makes misuse less likely, so likelihood drops from 4 to 2. The impact stays at 5, because if misuse did happen, one adjustment could still move a large balance. I write that reason, attach the evidence and save. The score is now 10, still on our appetite line. In the history, the original assessment of 20 is still there, then the reassessment of 10, linked to the action it followed, with who did it and when. The original is never edited.

## Scene 6, 5:15 to 6:45: Ocen (required steps 5 and 7). Signed in as `emmanuel`, then `adeola`

On screen (Ocen drives and speaks):

- As Emmanuel, on the new risk: Acceptance tab, Request risk acceptance, with the justification "Dual approval is in place. The remaining risk is monitored by the Head of Engineering and reviewed quarterly." and an expiry date.
- Then he signs in as Adeola and opens Acceptances.
- On the prepared request for **R-025 "Shared administrator account on the reporting database"**, a risk Adeola owns, the Approve button is disabled with the message "You own this risk, so another approver must decide".
- Then she approves Emmanuel's new request with a comment.

Ocen says: A score of 10 is still above appetite, so Emmanuel, the owner, requests a formal acceptance, with a justification and an expiry date. Now I sign in as Adeola, the CISO. Here is a request on a risk she owns, and the system blocks her from deciding it, saying another approver must decide. When the CISO owns a risk, the CRO decides instead. For Emmanuel's request, Adeola is a different, authorised person, so she approves it with a comment. Nobody approves their own risk, and the server enforces this, not just the screen.

## Scene 7, 6:45 to 7:45: Emmanuel (required step 6). Signed in as `kelechi` (CRO)

On screen (Ocen drives): Treatment actions, Overdue (for example T-003, with days overdue). Risk R-014 with the expired acceptance notice. Reports: filters, preview, download the PDF and open it.

Emmanuel says: I'm signed in as Kelechi, the CRO. Deadlines are judged in Lagos time for everyone. Here are the overdue actions, with the days overdue. Here is R-014, where an earlier acceptance has expired, so the risk is back with management. In Reports I can filter, preview and download the management report as a PDF. It is stamped with who generated it and when, and the export is recorded in the audit log.

## Scene 8, 7:45 to 8:45: Ernestina (required step 7). Signed in as `ernestina` (internal auditor)

On screen (Ocen drives): no edit or approve buttons anywhere; typing `/users` shows "Not available for your role"; then the Audit log filtered by DENIED, one entry opened, and Verify integrity showing the chain intact.

Ernestina says: I'm Ernestina Lamiorkor Tawiah, the internal auditor. I can read everything and change nothing. There are no edit or approve buttons, and the Users page says not available for your role. The audit log records every change, approval, export, sign-in and refused attempt. I filter by DENIED to see the refusals, and open one. Now I click Verify integrity: chain intact. Every entry is linked to the one before it, so editing or deleting any entry would break the chain.

## Scene 9, 8:45 to 9:30: Ouabo. Signed in as `omotayo`

On screen (Ocen drives): CSV import, download the template, upload `scene-9-assets-with-errors.csv`, show each row's result and reason (1 valid, 3 rejected, 2 duplicates), commit the valid row (the Wallet adjustment tool).

Ouabo says: I'm Ouabo Kamdem Derrick Arnaud, and I built the CSV import. I download the template and upload a file with deliberate mistakes. The preview shows each row's result, with a reason for every rejected row and every duplicate. Nothing is created until I confirm. I commit the valid row. Even if the same file is uploaded twice, duplicates are blocked.

## Scene 10, 9:30 to 10:15: Ebere. Screen: slide 10 (tests), then slide 11 (value and limits)

On screen (Ocen drives): slide 10, then slide 11.

Ebere says: I'm Ebere Emilia Ikechukwu, the QA lead. We ran the 32 planned test cases on the live site and with 491 automated tests, and all 32 pass. Where the screen simply hides an action from a user, the automated tests call the server directly and confirm it refuses and records the attempt. Every result and correction is in the test record. For The Alajo, the value is one register, one scoring method and traceable decisions. We also know the limits: the audit log shows tampering but cannot prevent it, appetite is a single threshold, and the naira impact scale is a proposal for a later version. Thank you for watching.

If the final test record changes, Ebere's figures must change with it.

## After recording

- Farida checks the length (8 to 12 minutes), trims the start and end if needed, and sets sharing to "anyone with the link can view".
- Open the link in a private browser window to check that it plays.
- Paste the link into `WS5-presentation/video/demo-video-link.md`, with the host, date and duration.
- Ocen takes a backup. The recorded changes stay on the live app, so the app matches the video.
