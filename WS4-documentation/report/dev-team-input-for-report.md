# Development team input for the report (WS1 → WS4)

For Ponsel, from Ocen (WS1), 12 Dec 2026. Text and tables ready to paste, arranged by the ICDFA template (`docs/reference/ICDFA-Technical-Project-and-Seminar-Template.docx`). Our report already has most sections; the template asks for a few we lack. Each heading says whether to **add**, **replace** or **update**.

---

## Cover: assessment details (update)

| Field | Value |
|---|---|
| Project or seminar title | Cyber Risk Register and Treatment Management Platform (RiskTrack) |
| Programme and course | [Programme], GRC208 [course title] |
| Assessment and group | Capstone Project, Group 1 |
| Academic period | [Cohort or semester] |
| Supervisor or instructor | [Name and official contact] |
| Student submitting this copy | Each member puts their own name and registration number |
| Submission date and version | [Date] WAT, version 1.0 |

## Project links (update)

| Resource | Location or reference |
|---|---|
| Source code and working files | https://github.com/2512742/GRC208 (folder `WS1-development/app`); final version tagged `v1.0` before submission |
| Demonstration recording | [HTTPS link from Farida] |
| Deployment | https://thealajo.tinex.tech. Demo accounts are listed in Appendix C; the password is shared with the instructor privately, never in the report |
| Presentation slides | `consolidated-GRC208_Group1_Slides.pdf` (exported from `WS5-presentation/slides/consolidated-GRC208_Group1_Slides.pptx`) |

## 2.3 Technologies (update: the template wants a version column)

| Component | Version or configuration | Reason for selection |
|---|---|---|
| Backend | Python 3.12, FastAPI 0.165, SQLModel 0.0.50 (SQLAlchemy 2.1), Pydantic 2.14 | Typed validation and an automatically documented API |
| Database migrations | Alembic 1.20 | Every schema change is versioned and repeatable on both databases |
| Live database | SQLite 3, in a Docker volume | Nothing to install for graders; one file to back up |
| Remote backup | PostgreSQL 18 on Neon, refreshed daily | An off-site copy in a second database engine; restore tested |
| Frontend | React 19, TypeScript 5.9, Vite 7, Tailwind CSS 3.4, TanStack Query 5 | Fast, type-checked interface that also installs as a phone app |
| File viewer | PDF.js 4.10 (legacy build) | Shows PDF evidence inside the app on any phone, without running the file |
| PDF reports | fpdf2 2.9 | Stamped management report generated on the server |
| Hosting | Ubuntu 24.04 on Azure, Docker Compose, Caddy (HTTPS with Let's Encrypt) | One container behind a shared HTTPS front door; 384 MB memory limit |

## 2.4 Data and security design (add, or extend "Roles and security controls")

- **Data:** all data is fictional (The Alajo is invented). Risks, assets, actions, decisions, acceptances, evidence files and the audit log are stored in one SQLite database; evidence files are stored in the database with their SHA-256 fingerprint.
- **Access control:** five roles (GRC analyst, risk owner, approver, internal auditor, administrator), checked on the server for every request, not only on screen. Segregation of duties: nobody approves their own risk or request; when the CISO owns a risk, the CRO decides.
- **Authentication:** passwords hashed with Argon2; 5 failed sign-ins pause the account for 15 minutes; sessions end after 12 hours or 2 hours idle; HttpOnly session cookie with CSRF protection; one-time recovery codes instead of email.
- **Integrity:** assessments, decisions, evidence and the audit log are insert-only, enforced by database triggers. The audit log is hash-chained: "Verify integrity" detects any edited or deleted entry.
- **Transport and browser:** HTTPS only (HSTS); a strict Content-Security-Policy, no framing, nosniff. Evidence downloads are always attachments with a sandbox policy; the in-app viewer draws files itself, so an uploaded file cannot run in the app.
- **Uploads:** PDF, PNG, JPG, CSV, TXT, XLSX or DOCX up to 4 MB, checked by content (not only by name); disguised programs are refused.
- **Retention and removal:** a daily file backup (kept 14 days) and a daily full copy to Neon PostgreSQL. For personal data uploaded by mistake, an administrator can erase a file's content with a reason; the record stays as a tombstone and the removal is audited (used on 8 Dec for five test screenshots).

## 2.5 Risks and mitigation (add: the template asks for this table)

| Risk or limitation | Potential effect | Mitigation and owner |
|---|---|---|
| 17-person group with uneven availability | Weak contribution record; uneven defence | Five workstreams with a lead each; contribution record in `docs/contributions.md` (Omotayo, Ocen) |
| Only two confident developers | Core features late | Ocen built the critical path; self-contained tasks for others (CSV import testing, demo data checks) |
| Data loss on the hosted server | Demo and evidence lost | Daily file backup plus a daily copy to Neon, with a tested restore (Ocen) |
| Testing changes the live demo data | Demonstration states used up | Testers used their own TEST records; a backup before the rehearsal is restored afterwards (Ocen) |
| Personal data in a test upload | Privacy breach | Administrator file removal with a reason and audit entry (Ocen) |
| Late E-Campus submission or empty wallet | Zero marks for that member | Submit by 14 Dec with ₦1,000 in the wallet (coordinators) |

## 3.1 Environment (update the "Testing" and "Hosting" rows)

| Item | Details |
|---|---|
| Development | Linux, Python 3.13, Node.js 20, local SQLite |
| Testing | 491 automated backend tests on SQLite and PostgreSQL 18, 31 interface tests, run on every change by GitHub Actions; manual tests on the live site (`WS3-testing/test-record.md`) |
| Hosting | Azure Ubuntu 24.04 server, Docker Compose, HTTPS at thealajo.tinex.tech; daily backups to a file and to Neon PostgreSQL |
| Demo data | 18 assets, 22 seeded risks and 18 actions, loaded by one command; 2 risks added during testing |

## 3.2 Work completed (add these lines: built after the 26 Nov draft)

- **Remote backup:** the live database is copied in full to Neon PostgreSQL every day; row counts and the audit chain are checked on the copy, and a restore from Neon was tested.
- **In-app file viewer:** evidence opens inside the app (PDFs page by page, images, CSV as a table), and every upload shows a preview first.
- **Data-protection removal:** an administrator can erase a file uploaded by mistake, with a reason; the record and the audit entry stay.
- **Action cancellation:** an open action that is no longer needed (for example a duplicate) can be cancelled with a recorded reason.
- **Phones:** checked on every page at 320, 360 and 390 px wide; iPhone fixes (no zoom on tap, notch-safe headers).

## 3.3 Key decisions (add these rows)

| Decision | Alternatives considered | Reason and consequence |
|---|---|---|
| Keep the live data instead of resetting it before the video | Reset (reseed) the database | Testers' records and screenshots stay consistent with the live app; a backup and restore makes the rehearsal repeatable |
| Erase a file's content rather than delete its record | Delete the row; leave the file | Personal data is removed, but the history and audit trail stay complete and verifiable |
| SQLite live with a PostgreSQL copy | PostgreSQL as the live database (Vercel + Neon) | Simple single-server operation, with an off-site copy in a second engine |

## 3.5 Evidence register (add: the template asks for this table)

All files are in `WS3-testing/evidence/` (screenshots taken 26 Nov on a freshly seeded copy).

| Evidence ID | Description |
|---|---|
| D1 | Architecture diagram (source `D1-architecture.mmd`) |
| D2 | Entity-relationship diagram (source `D2-er-diagram.mmd`) |
| E01 | Sign-in page |
| E02 | Dashboard |
| E03, E03b | Heat map: residual (current) and inherent |
| E04 | Risk register |
| E05 | New risk form with likelihood 4 × impact 5 |
| E06 | Risk created with score 20 |
| E07 | Completing an action with evidence |
| E08 | Score unchanged, awaiting reassessment |
| E09 | Reassessment with evidence |
| E10 | Assessment history: inherent and residual |
| E11 | Acceptances: segregation of duties |
| E12 | Overdue action |
| E13 | Expired acceptance |
| E14 | Management report |
| E15 | Auditor refused ("Not available for your role") |
| E16 | Audit log integrity check |
| E17 | CSV import preview with rejected rows |
| E18 | Account security |
| E19, E19b | Phone: dashboard (dark) and menu |
| E20 | Sample management report, page 1 |
| E21 | How scoring works page |
| E22 | Scoring rubric in the reassessment form |
| Manual test screenshots | `WS3-testing/members/06-ebere-emilia-ikechukwu/` (T01 to T11) and `WS3-testing/manual-evidence/` (Anita, T12 to T21) |
| Automated checks | `WS3-testing/automated-checks-T12-T14-T19-T20-T22.txt` (33 tests, all pass) |

## 4.1 Validation approach (add, before the results table)

We tested in three ways. (1) **Automated tests:** 491 backend tests (95% code coverage) call the API and the database directly, on SQLite and on PostgreSQL 18, and 31 interface tests check the screens; GitHub Actions runs them on every change. (2) **Manual tests:** the 32 planned test cases were run by hand on the live site by WS3, each with a screenshot (`WS3-testing/test-record.md`). (3) **Browser runs:** scripted runs of the full demonstration at desktop and phone sizes. Where the screen hides an action (for example a disabled Approve button), the browser cannot see the server's refusal, so those cases (T12, T14, T19, T20) were confirmed by the automated tests, which check for the HTTP 403 and the DENIED audit entry. T22 needs direct database access to tamper with an entry, so it was confirmed the same way.

## 4.4 Security and operational checks (add)

- **Access control:** every role's permissions are tested against the plan's role table; refused attempts return 403 and are recorded in the audit log as DENIED.
- **Audit integrity:** "Verify integrity" checked after every data change on the live site (chain intact, 583 entries on 8 Dec).
- **Backup and recovery:** daily file backup (14 days) and daily copy to Neon; a full restore from Neon was rebuilt on 26 Nov and matched the live database exactly (20 tables, 722 rows at the time).
- **Security headers:** Content-Security-Policy, HSTS, X-Frame-Options, nosniff and Permissions-Policy on every response (T29).
- **Upload checks:** disguised programs and files over 4 MB refused (T27); evidence downloads need a signed-in session (T28).
- **Remaining weaknesses:** no multi-factor authentication or single sign-on; the audit log detects tampering by someone with database access but cannot prevent it.

## 4.5 Acceptance and limitations (add a short comparison)

| Objective | Result |
|---|---|
| One register linking services, assets and risks | Met (T05, T30) |
| Consistent scoring with the calculation shown | Met (T01 to T04) |
| Honest residual risk | Met (T07 to T11) |
| Governed acceptance | Met (T12 to T16) |
| Management visibility | Met (T17, T18) |
| Accountable access | Met (T19 to T23) |
| Safe import | Met (T24 to T26) |

## 5.2 Using and operating (add these points)

- **Daily checks:** the backup log (`~/backups/risktrack-backup.log` on the server) shows "backup ok" and "remote backup ok" every day.
- **Integrity:** the auditor can run Verify integrity at any time from the Audit log page.
- **Recovery:** restore from the newest backup file, or rebuild from Neon with `restore-from-backup` (steps in `WS1-development/app/deploy/vps/README.md`).
- **Known issues:** first load after a long idle period can take a few seconds; phones may show the previous version until the app is reopened.

## 5.3 Delivery inventory (add: the template asks for this table)

| Deliverable | Version or location | Handover notes |
|---|---|---|
| Report and slides | `consolidated-GRC208_Group1_Project_Documentation.pdf`, `consolidated-GRC208_Group1_Slides.pdf` | [Final date] |
| Source and configuration | https://github.com/2512742/GRC208, tag `v1.0` | Installation in `WS1-development/app/README.md`; deployment in `deploy/vps/README.md` |
| Evidence | `WS3-testing/evidence/`, `WS3-testing/test-record.md`, `WS3-testing/manual-evidence/` | All data fictional; no passwords or personal data |
| Video demonstration | [HTTPS link] | Viewing access checked from a signed-out browser |

## Appendix B: configuration and reproducibility (add)

Install and run locally: `WS1-development/app/README.md`. Server deployment, backups and restore: `WS1-development/app/deploy/vps/README.md`. Diagram sources: `WS3-testing/evidence/D1-architecture.mmd` and `D2-er-diagram.mmd`. Demonstration files: `WS5-presentation/demo-kit/`.
