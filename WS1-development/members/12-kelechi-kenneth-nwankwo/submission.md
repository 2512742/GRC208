# Kelechi Kenneth Nwankwo (2025/GCR/12814) · WS1 Development

Paste section 1 into the E-Campus "Additional information / your contribution" box and section 2 into the AI-use declaration. Edit both so every sentence is true for you.

## 1. Additional information / your contribution

I was a member of WS1 Development, responsible for the demo data and tests. I checked the demo data in sample_data/ (18 assets in 3 services, 22 scored risks, 18 treatment actions) against the brief's minimums and confirmed that each required state exists: an overdue action (T-003), an expired acceptance (R-014), a risk awaiting reassessment (R-002) and a reassessed risk with history (R-013). I reviewed the automated tests (480 backend tests on SQLite and PostgreSQL) and suggested missing cases. One decision I influenced was to keep every demo date relative to the day the data is loaded, so the overdue and expired examples always hold on demo day. For peer verification, I checked Ouabo's CSV import results against the sample error file.

Evidence: WS1-development/app/sample_data/; test T30; report section 4

## 2. AI-use declaration

[Keep one] I did not use an AI tool for my part of this work. / I used [tool] to [what for]; I checked the result by [how].
