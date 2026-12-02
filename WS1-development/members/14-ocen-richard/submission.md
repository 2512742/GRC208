# E-Campus submission: Ocen Richard

| | |
|---|---|
| Registration number | 2025/GCR/12742 |
| Workstream | WS1 Development |
| Assigned role | Technical lead, full-stack developer |

Shared items (the same for everyone) are listed in `docs/submission-guide.md`. This file holds **your personal fields only**. Write them yourself, in your own words.

## 1. Additional information / your contribution

Paste into the E-Campus rich-text field. Describe your tasks, decisions and contribution. It must match your row in report section 6.2 and in `docs/contributions.md`.

*Draft written by Ocen in the style of our earlier labs. Change anything that is not true for you, add what is missing, keep it short, then paste the paragraph (and the evidence line) into the "Additional information / your contribution" box.*

I was the WS1 Development lead and co-coordinator of the group. I set up the repository and its continuous integration, and built RiskTrack's FastAPI backend and React interface. This covers scoring, treatment, residual-risk reassessment linked to completed actions, acceptance with server-side segregation of duties, evidence handling, a hash-chained audit log, the dashboard and PDF/CSV reports, CSV import, and account security. The app has 480 automated backend tests and 29 interface tests, run on SQLite and PostgreSQL. I deployed it at https://thealajo.tinex.tech with HTTPS, daily file backups and a daily copy to Neon PostgreSQL with a tested restore. I wrote first drafts of the report, slides, abstract, video script and test record for the group to edit. One decision I made was to store assessments as insert-only rows with a hash-chained audit log, so residual-risk history can never be lost or silently changed. For peer verification, I checked Ebere's manual results for T01 to T11 against the automated tests.

Evidence: github.com/2512742/GRC208 (commits by 2512742); WS1-development/app/; screenshots E01 to E22; report sections 2 to 5

## 2. AI-use declaration

- [x] I used an AI-enabled tool while preparing this work. (Tick only if true for **you**.)

**Tools used:** Claude Code (Anthropic Claude Opus 5.5), an AI coding assistant.

**How you used them** (purpose, what was produced, and how you checked the output):
*Draft; rewrite in your own words.* I used Claude Code to write and refine the application code, tests, deployment configuration and first drafts of the documentation, under my direction and review. I checked the output by running the automated tests on SQLite and PostgreSQL, clicking through every required demonstration step in a browser, testing the hosted site, and reviewing changes before committing them. Each use is logged in `docs/ai-use-log.md`.

Keep this consistent with report section 6.3 and `docs/ai-use-log.md`.

## 3. Pre-submission checklist

- [ ] Abstract pasted from `WS5-presentation/abstract.md` (frozen version)
- [ ] Project documentation PDF uploaded (frozen version)
- [ ] Section 1 above pasted into "Additional information / your contribution"
- [ ] Slides PDF uploaded
- [ ] Video HTTPS link pasted and opens for the instructor
- [ ] AI-use declaration completed (section 2 above)
- [ ] Draft saved and saved evidence reviewed on E-Campus
- [ ] Wallet has at least NGN 1,000

## 4. Submission receipt

| Final submitted (date, time WAT) | Receipt / reference | Checked by WS6 |
|---|---|---|
| | | |
