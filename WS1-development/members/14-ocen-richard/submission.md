# Ocen Richard (2025/GCR/12742) · WS1 Development

Paste section 1 into the E-Campus "Additional information / your contribution" box and section 2 into the AI-use declaration. Edit both so every sentence is true for you.

## 1. Additional information / your contribution

I was the WS1 Development lead and co-coordinator of the group. I set up the repository and its continuous integration, and built RiskTrack's FastAPI backend and React interface. This covers scoring, treatment, residual-risk reassessment linked to completed actions, acceptance with server-side segregation of duties, evidence handling, a hash-chained audit log, the dashboard and PDF/CSV reports, CSV import, and account security. The app has 480 automated backend tests and 29 interface tests, run on SQLite and PostgreSQL. I deployed it at https://thealajo.tinex.tech with HTTPS, daily file backups and a daily copy to Neon PostgreSQL with a tested restore. I wrote first drafts of the report, slides, abstract, video script and test record for the group to edit. One decision I made was to store assessments as insert-only rows with a hash-chained audit log, so residual-risk history can never be lost or silently changed. For peer verification, I checked Ebere's manual results for T01 to T11 against the automated tests.

Evidence: github.com/2512742/GRC208 (commits by 2512742); WS1-development/app/; screenshots E01 to E22; report sections 2 to 5

## 2. AI-use declaration

I used Claude Code (Anthropic) as a coding and drafting assistant for the application, tests, deployment and the first drafts of the group documents. I reviewed, ran and tested everything it produced before committing it; each change is in the repository history and the use is logged in docs/ai-use-log.md.
