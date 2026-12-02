# E-Campus submission: Kelechi Kenneth Nwankwo

| | |
|---|---|
| Registration number | 2025/GCR/12814 |
| Workstream | WS1 Development |
| Assigned role | Demo data, fixtures, automated tests |

Shared items (the same for everyone) are listed in `docs/submission-guide.md`. This file holds **your personal fields only**. Write them yourself, in your own words.

## 1. Additional information / your contribution

Paste into the E-Campus rich-text field. Describe your tasks, decisions and contribution. It must match your row in report section 6.2 and in `docs/contributions.md`.

*Draft written by Ocen in the style of our earlier labs. Change anything that is not true for you, add what is missing, keep it short, then paste the paragraph (and the evidence line) into the "Additional information / your contribution" box.*

I was a member of WS1 Development, responsible for the demo data and tests. I checked the demo data in sample_data/ (18 assets in 3 services, 22 scored risks, 18 treatment actions) against the brief's minimums and confirmed that each required state exists: an overdue action (T-003), an expired acceptance (R-014), a risk awaiting reassessment (R-002) and a reassessed risk with history (R-013). I reviewed the automated tests (480 backend tests on SQLite and PostgreSQL) and suggested missing cases. One decision I influenced was to keep every demo date relative to the day the data is loaded, so the overdue and expired examples always hold on demo day. For peer verification, I checked Ouabo's CSV import results against the sample error file.

Evidence: WS1-development/app/sample_data/; test T30; report section 4

## 2. AI-use declaration

- [ ] I used an AI-enabled tool while preparing this work. (Tick only if true for **you**.)

**Tools used:**

**How you used them** (purpose, what was produced, and how you checked the output):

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
