"""Build the demonstration kit: fictional evidence PDFs and CSV files for RiskTrack demos.

Run from the repository root with the backend's Python (it has fpdf2):
    WS1-development/app/backend/.venv/bin/python WS5-presentation/demo-kit/make_demo_kit.py

Everything produced is fictional and marked as such: The Alajo is an invented company.
"""

from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

from fpdf import FPDF

KIT = Path(__file__).resolve().parent
ROOT = KIT.parents[1]
SAMPLE = ROOT / "WS1-development" / "app" / "sample_data"
TODAY = date(2026, 12, 8)

PEOPLE = {
    "emmanuel": "Emmanuel Teye Adjei, Head of Engineering",
    "anita": "Anita Ojimba, Head of Investment Operations",
    "gilbert": "Gilbert Obichere, Head of Customer Support",
    "adeola": "Adeola Bamigboye, CISO",
    "omotayo": "Omotayo Akinola, GRC Analyst",
}

# What each action's completion evidence shows: document type, then the checks and results.
ACTIONS: dict[str, tuple[str, list[tuple[str, str]]]] = {
    "T-001": ("Load test report", [
        ("10,000 concurrent withdrawals on 500 test wallets", "0 negative balances"),
        ("Replay of the same request ID 50 times", "Processed once; 49 rejected as duplicates"),
        ("Row locking on ledger debit and credit", "Enabled on all 6 mutation endpoints"),
        ("Reconciliation of test ledger after the run", "Balanced to the kobo")]),
    "T-002": ("Configuration and test record", [
        ("HMAC signature check on gateway webhooks", "Enabled; unsigned calls rejected (HTTP 401)"),
        ("Forged webhook sent with a valid payload", "Rejected; no wallet credited"),
        ("Re-query of settlement before crediting", "On for all deposit callbacks"),
        ("Two weeks of production webhooks reviewed", "0 credits without settlement")]),
    "T-003": ("Cloud storage security review", [
        ("Public access block on the identity-document bucket", "On at account and bucket level"),
        ("Encryption with customer-managed keys", "Enabled; key rotation every 365 days"),
        ("Anonymous download attempt from outside", "Access denied (HTTP 403)"),
        ("Access logging to the security account", "Enabled")]),
    "T-004": ("Secrets management change record", [
        ("Fund manager API tokens moved to the vault", "3 of 3 tokens migrated"),
        ("Automatic rotation", "Every 24 hours; first rotation verified"),
        ("Mutual TLS to the fund manager API", "Enabled; client certificate pinned"),
        ("Old static tokens", "Revoked by the fund manager on request")]),
    "T-005": ("Code review and access test", [
        ("Savings goal IDs", "Sequential IDs replaced with UUIDs"),
        ("Ownership check on every goal endpoint", "Added to 9 endpoints"),
        ("Test: user A requests user B's goal", "Refused (HTTP 404); attempt logged"),
        ("Penetration retest of BOLA/IDOR finding", "Closed")]),
    "T-006": ("Market data control test", [
        ("Price variance circuit breaker", "Trips at 2.5 percent versus a second source"),
        ("Simulated poisoned T-bill yield feed", "Publishing halted; alert raised in 40 s"),
        ("Second independent price source", "Connected and compared every 5 minutes"),
        ("Manual approval to resume publishing", "Required from Investment Operations")]),
    "T-007": ("Support process change record", [
        ("Tier-1 agents' ability to override 2FA", "Removed"),
        ("Liveness check before any account recovery", "Enforced"),
        ("24-hour cooling-off after recovery", "Withdrawals blocked for 24 hours"),
        ("Agent training completed", "42 of 42 agents")]),
    "T-008": ("PCI DSS scope review", [
        ("Custom card form", "Replaced with the processor's hosted fields"),
        ("Card numbers in web storage or logs", "None found in a 30-day log scan"),
        ("Client-side script inventory on payment pages", "Approved scripts only (PCI DSS 6.4.3)"),
        ("Quarterly external scan", "Passed")]),
    "T-009": ("Access control change record", [
        ("Maker-checker on portfolio admin changes", "Enabled for all price and holding edits"),
        ("Self-approval attempt", "Refused by the portal"),
        ("Admin accounts reviewed", "11 reviewed; 3 removed"),
        ("Monthly report of admin changes", "Sent to Internal Audit")]),
    "T-010": ("Fraud monitoring deployment report", [
        ("30-day velocity rules", "Deployed on deposits and withdrawals"),
        ("AML screening integration", "Live; sanctions and PEP lists updated daily"),
        ("Structured micro-deposit test pattern", "Flagged within one business day"),
        ("Alert review procedure", "Approved by the CRO")]),
    "T-011": ("WAF and rate limiting test", [
        ("Rate limit on the KYC and BVN lookup API", "10 requests per minute per account"),
        ("Bot protection rules", "Enabled in blocking mode"),
        ("Credential stuffing replay (5,000 attempts)", "4,991 blocked; 9 challenged"),
        ("Two weeks of WAF logs reviewed", "No successful automated lookups")]),
    "T-012": ("Backup and restore test record", [
        ("Immutable offline backup of the customer database", "Daily; 35 days retained"),
        ("Quarterly restore test", "Full restore in 3 h 20 min"),
        ("Restored data checked against production", "Row counts and checksums match"),
        ("Backup credentials", "Separate from the production domain")]),
    "T-013": ("Service contract summary", [
        ("DDoS protection service (fictional provider: ShieldNet Ltd)", "Contract signed for 12 months"),
        ("Always-on scrubbing for mobile and web traffic", "Active"),
        ("Simulated 20 Gbps flood in the provider's test window", "Apps stayed available"),
        ("Provider liability and notification terms", "Included in the contract")]),
    "T-014": ("Contract amendment record", [
        ("Breach liability clause with the support SaaS vendor", "Added"),
        ("Breach notification to The Alajo", "Within 24 hours"),
        ("Right to audit", "Annual, plus after any breach"),
        ("NDPA data processing agreement", "Signed")]),
    "T-015": ("Email and SMS sender protection report", [
        ("Sender IDs registered with the mobile operators", "4 of 4"),
        ("DMARC policy on alajo domains", "Reject"),
        ("Spoofed test email to staff mailboxes", "Rejected"),
        ("Customer awareness message sent", "In-app and SMS")]),
    "T-016": ("Data masking test", [
        ("PII columns in the reporting replica", "Masked (names, BVN, phone, address)"),
        ("Analyst query for unmasked BVN", "Returns masked values only"),
        ("Access to unmasked data", "Limited to 2 named data protection staff"),
        ("NDPA data minimisation review", "Passed")]),
    "T-017": ("Onboarding control test", [
        ("Device fingerprinting at sign-up", "Enabled"),
        ("Stronger liveness check", "Passive and active checks"),
        ("Synthetic identity test set (50 profiles)", "48 blocked; 2 sent to manual review"),
        ("False rejections in a 1,000 genuine sign-ups sample", "0.4 percent")]),
    "T-018": ("Batch job change record", [
        ("Scheduled debit jobs", "Made idempotent with a run ID"),
        ("Job re-run after a simulated crash", "No double debits"),
        ("Missed-run alert", "Raised within 15 minutes"),
        ("Reconciliation of 30 days of debits", "No missed or doubled debits")]),
}

# Actions created on the live site after seeding (not in sample_data): code -> (risk, title, owner, controls).
LIVE_ONLY = {
    "T-019": ("R-024", "Weak passwords on administrator accounts", "Enforce MFA for Admin accounts", "emmanuel",
              "PR.AA;A.5.17"),
}
ACTIONS["T-019"] = ("Administrator MFA rollout record", [
    ("Administrator accounts in scope (portal, cloud console, database)", "14 accounts"),
    ("Multi-factor authentication enforced", "14 of 14; sign-in without MFA refused"),
    ("Password policy for administrators", "16+ characters; breached-password check on"),
    ("Test sign-in with the password only", "Refused; event logged"),
    ("Shared administrator accounts", "2 found and disabled; named accounts issued")])

# Evidence for reassessments likely to be shown on video: risk, follows action, new score note.
REASSESSMENTS: dict[str, tuple[str, str, list[tuple[str, str]]]] = {
    "R-001": ("T-001", "Likelihood reduced from 4 to 1", [
        ("Double-spend attempts after the fix (30 days)", "0 successful"),
        ("Ledger reconciliation exceptions", "0"),
        ("Load test evidence", "T-001 report attached to the action")]),
    "R-002": ("T-002", "Likelihood reduced from 4 to 1", [
        ("Forged webhook attempts after the fix (14 days)", "3 seen, 3 rejected"),
        ("Deposits credited without settlement", "0"),
        ("Gateway HMAC check", "Enabled for all callbacks")]),
    "R-005": ("T-005", "Likelihood reduced from 4 to 2", [
        ("Retest of the BOLA/IDOR finding", "Closed"),
        ("Unauthorised goal access attempts logged", "12, all refused"),
        ("Remaining exposure", "Endpoints added in future releases")]),
    "R-007": ("T-007", "Likelihood reduced from 4 to 2", [
        ("Account takeovers through support (30 days)", "0"),
        ("Recovery requests stopped by liveness check", "17"),
        ("Remaining exposure", "Social engineering of customers directly")]),
}


# Risks added on the live site during testing (not in sample_data).
LIVE_RISKS = [
    {"risk_code": "R-023", "title": "Loyalty points fraud through API abuse", "asset_codes": "A-001;A-004",
     "owner_username": "emmanuel", "likelihood": "3", "impact": "3", "category": "fraud", "obligations": "NDPA-02",
     "threat": "Bots farming referral points", "vulnerability": "No rate limits on the referral API",
     "business_impact": "Financial loss and customer complaints",
     "rationale": "Seen in two peer fintechs this year; our API has the same gap.",
     "source": "Added through the CSV import"},
    {"risk_code": "R-024", "title": "Weak passwords on administrator accounts", "asset_codes": "A-001",
     "owner_username": "emmanuel", "likelihood": "4", "impact": "5", "category": "data protection",
     "obligations": "", "threat": "Attackers guessing or reusing administrator passwords",
     "vulnerability": "Administrator accounts protected by passwords only, with no MFA",
     "business_impact": "Full control of production systems and customer data",
     "rationale": "Admin passwords are weak, so an attack is likely and the damage severe.",
     "source": "Raised during the access review"},
    {"risk_code": "R-025", "title": "Shared administrator account on the reporting database",
     "asset_codes": "A-012", "owner_username": "adeola", "likelihood": "2", "impact": "5", "category": "access",
     "obligations": "NDPA-02",
     "threat": "Misuse of the shared administrator account by an insider or someone who learns the password",
     "vulnerability": "The account is shared, so actions cannot be traced to one person, and the password is "
     "rarely changed",
     "business_impact": "Unauthorised access to customer reporting data, with no way to tell who did it; NDPA breach",
     "rationale": "Only three trusted administrators know the password, so misuse is unlikely, but the database "
     "holds all customer reporting data, so the impact would be severe.",
     "source": "Raised by the CISO; acceptance requested until PAM is funded"},
]

# Records for reassessments made on the live site whose original files were test screenshots.
LIVE_REASSESSMENTS = {
    "R-001-reassessment-1": ("R-001", "Reassessment review note", "Residual reassessment 1 (21 Nov 2026)", [
        ("Treatment action T-001 (row locking and idempotency keys)", "In progress; not yet deployed"),
        ("Change in likelihood since the inherent assessment", "None: endpoints still unprotected"),
        ("Change in impact", "None"),
        ("Score held", "4 x 5 = 20, Critical")],
        "No change: the score stays at 20 until T-001 is completed with evidence."),
    "R-001-reassessment-2": ("R-001", "Control test result", "Residual reassessment 2 (29 Nov 2026)", [
        ("Concurrent withdrawal test against the ledger (500 parallel requests)", "Negative balance reproduced: FAIL"),
        ("Idempotency key check on repeated requests", "Not present: FAIL"),
        ("Treatment action T-001", "In progress, due 9 Dec 2026"),
        ("Score held", "4 x 5 = 20, Critical")],
        "Not compliant on 29 Nov 2026. The score stays at 20; retest after T-001 is completed."),
    "R-024-reassessment-1": ("R-024", "Reassessment evidence", "Residual reassessment 1 (30 Nov 2026), after T-019", [
        ("MFA on administrator accounts (T-019)", "14 of 14 accounts enforced"),
        ("Sign-in with password only", "Refused"),
        ("Shared administrator accounts", "Removed"),
        ("New score", "Likelihood 4 to 2, impact 5 to 4: 2 x 4 = 8, Medium")],
        "Recommendation: record 8 as the residual risk; inherent 20 is kept in the history."),
}


class Doc(FPDF):
    def header(self) -> None:
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 6, "FICTIONAL DEMO EVIDENCE - The Alajo (GRC208 capstone). Not a real record.",
                  new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(2)


def pdf(path: Path, title: str, ref: str, meta: list[tuple[str, str]], intro: str,
        rows: list[tuple[str, str]], conclusion: str, signer: str) -> None:
    d = Doc()
    d.set_title(title)
    d.add_page()
    d.set_font("Helvetica", "B", 15)
    d.multi_cell(0, 8, f"The Alajo - {title}", new_x="LMARGIN", new_y="NEXT")
    d.set_font("Helvetica", size=10)
    d.cell(0, 6, f"Reference {ref}", new_x="LMARGIN", new_y="NEXT")
    d.ln(2)
    for k, v in meta:
        d.set_font("Helvetica", "B", 10)
        d.cell(42, 6, k)
        d.set_font("Helvetica", size=10)
        d.multi_cell(0, 6, v, new_x="LMARGIN", new_y="NEXT")
    d.ln(3)
    d.multi_cell(0, 6, intro, new_x="LMARGIN", new_y="NEXT")
    d.ln(3)
    d.set_font("Helvetica", "B", 10)
    d.set_fill_color(235, 235, 235)
    d.cell(110, 7, "Check", border=1, fill=True)
    d.cell(0, 7, "Result", border=1, fill=True, new_x="LMARGIN", new_y="NEXT")
    d.set_font("Helvetica", size=10)
    for check, result in rows:
        y = d.get_y()
        d.multi_cell(110, 6, check, border=1)
        h = d.get_y() - y
        d.set_xy(d.l_margin + 110, y)
        d.multi_cell(0, h, result, border=1, new_x="LMARGIN", new_y="NEXT")
    d.ln(4)
    d.multi_cell(0, 6, conclusion, new_x="LMARGIN", new_y="NEXT")
    d.ln(8)
    d.cell(0, 6, f"Signed: {signer}", new_x="LMARGIN", new_y="NEXT")
    d.cell(0, 6, f"Date: {TODAY:%d %b %Y}", new_x="LMARGIN", new_y="NEXT")
    path.parent.mkdir(parents=True, exist_ok=True)
    d.output(str(path))


def slug(text: str) -> str:
    return "".join(c if c.isalnum() else "-" for c in text.lower()).strip("-")[:40].rstrip("-")


def main() -> None:
    risks = {r["risk_code"]: r for r in csv.DictReader(open(SAMPLE / "alajo_risks.csv", encoding="utf-8"))}
    actions = {a["action_code"]: a for a in csv.DictReader(open(SAMPLE / "alajo_treatments.csv", encoding="utf-8"))}
    for code, (rcode, rtitle, title, owner, controls) in LIVE_ONLY.items():
        actions[code] = {"risk_code": rcode, "title": title, "owner_username": owner, "controls": controls}
        risks.setdefault(rcode, {"risk_code": rcode, "title": rtitle})
    made = []
    for i, (code, (kind, rows)) in enumerate(ACTIONS.items(), start=1):
        a = actions[code]
        r = risks[a["risk_code"]]
        out = KIT / "evidence" / "actions" / f"{code}-{slug(kind)}.pdf"
        pdf(out, kind, f"EV-2026-{1100 + i}", [
            ("Treatment action", f"{code}: {a['title']}"),
            ("Risk", f"{r['risk_code']}: {r['title']}"),
            ("Action owner", PEOPLE.get(a["owner_username"], a["owner_username"])),
            ("Controls", a["controls"].replace(";", ", ")),
        ], f"This record shows that treatment action {code} was carried out and checked. "
           "It is attached as evidence when the action is completed in RiskTrack.",
            rows, "Result: the action is complete. The risk should now be reassessed by the GRC "
            "analyst, citing this evidence.", PEOPLE.get(a["owner_username"], a["owner_username"]))
        made.append(out)
    for i, (rcode, (acode, change, rows)) in enumerate(REASSESSMENTS.items(), start=1):
        r = risks[rcode]
        out = KIT / "evidence" / "reassessments" / f"{rcode}-reassessment-evidence.pdf"
        pdf(out, "Reassessment evidence", f"RA-2026-{200 + i}", [
            ("Risk", f"{rcode}: {r['title']}"),
            ("Follows action", acode),
            ("Proposed change", change),
        ], f"Monitoring after {acode} was completed. Use this file when reassessing {rcode} "
           "in RiskTrack.", rows, "Recommendation: record the reduced score as the residual risk.",
            PEOPLE["omotayo"])
        made.append(out)
    out = KIT / "evidence" / "risk" / "R-015-compensating-controls-memo.pdf"
    pdf(out, "Compensating controls memo", "MEMO-2026-031", [
        ("Risk", f"R-015: {risks['R-015']['title']}"),
        ("Purpose", "Supports the request to accept this risk until PAM is in place"),
    ], "Until a privileged access management tool is funded, these controls limit the risk:",
        [("Database administrators with ledger write access", "2 named people"),
         ("Query logging on the ledger database", "On; reviewed weekly by Internal Audit"),
         ("Break-glass account", "Sealed; use raises an alert to the CRO"),
         ("PAM rollout", "Budgeted for next financial year")],
        "Requested: acceptance for 6 months, decided by the CRO (the CISO owns this risk).",
        PEOPLE["adeola"])
    made.append(out)

    assets = {a["asset_code"]: a["name"] for a in csv.DictReader(open(SAMPLE / "alajo_assets.csv", encoding="utf-8"))}
    bands = lambda s: "Critical" if s >= 15 else "High" if s >= 10 else "Medium" if s >= 5 else "Low"  # noqa: E731
    for i, r in enumerate(list(risks.values())[:22] + LIVE_RISKS, start=1):
        if r["risk_code"] in ("R-023", "R-024", "R-025") and r not in LIVE_RISKS:
            continue
        lk, im = int(r["likelihood"]), int(r["impact"])
        score = lk * im
        linked = [f"{c} {assets.get(c, '')}".strip() for c in r["asset_codes"].split(";") if c]
        out = KIT / "evidence" / "risks" / f"{r['risk_code']}-risk-assessment-record.pdf"
        pdf(out, "Risk assessment record", f"RAR-2026-{300 + i}", [
            ("Risk", f"{r['risk_code']}: {r['title']}"),
            ("Risk owner", PEOPLE.get(r["owner_username"], r["owner_username"])),
            ("Category", r["category"] or "-"),
            ("Assets", ", ".join(linked) or "-"),
            ("Obligations", r["obligations"].replace(";", ", ") or "-"),
            ("Identified through", r.get("source", "Risk workshop with the risk owner")),
        ], f"Threat: {r['threat']}. Vulnerability: {r['vulnerability']}. Business impact: {r['business_impact']}.",
            [("Likelihood (1 to 5)", str(lk)), ("Impact (1 to 5)", str(im)),
             ("Score and band", f"{lk} x {im} = {score}, {bands(score)}"),
             ("Against appetite (threshold 10)", "Above appetite" if score >= 10 else "Within appetite"),
             ("Basis for the scores", r["rationale"])],
            "This record supports the inherent assessment in RiskTrack. Later changes are recorded as "
            "residual reassessments, each with its own evidence.", PEOPLE["omotayo"])
        made.append(out)
    for name, (rcode, kind, which, rows, conclusion) in LIVE_REASSESSMENTS.items():
        title = next(r["title"] for r in list(risks.values()) + LIVE_RISKS if r["risk_code"] == rcode)
        out = KIT / "evidence" / "reassessments" / f"{name}-record.pdf"
        pdf(out, kind, f"RA-{name}", [("Risk", f"{rcode}: {title}"), ("Assessment", which)],
            f"Record supporting {which.split(' (')[0].lower()} of {rcode} in RiskTrack.", rows, conclusion,
            PEOPLE["omotayo"])
        made.append(out)

    csvdir = KIT / "csv"
    csvdir.mkdir(parents=True, exist_ok=True)
    with open(csvdir / "assets_demo_valid.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["asset_code", "name", "asset_type", "service_code", "owner_username", "classification",
                    "obligations", "description"])
        w.writerow(["", "Referral bonus engine", "application", "S1", "emmanuel", "internal", "NDPA-02",
                    "Calculates referral bonuses for new savers"])
        w.writerow(["", "Investment statements generator", "application", "S2", "anita", "confidential",
                    "NDPA-02;SEC-02", "Monthly statements for investment customers"])
        w.writerow(["", "Call recording archive", "data_store", "S3", "gilbert", "confidential", "NDPA-02",
                    "Recorded support calls kept for 2 years"])
    header = ["risk_code", "title", "asset_codes", "owner_username", "likelihood", "impact", "category",
              "obligations", "threat", "vulnerability", "business_impact", "rationale", "description"]
    with open(csvdir / "risks_demo_valid.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerow(["", "Referral bonus abuse through fake sign-ups", "A-001", "gilbert", "3", "3", "fraud", "CBN-05",
                    "Fraudsters create fake accounts to claim referral bonuses",
                    "Bonuses are paid before the new account is verified",
                    "Direct loss from bonus payouts and inflated customer numbers",
                    "Two referral rings were found last quarter", "Referral bonus abuse"])
        w.writerow(["", "Statement emails sent to the wrong customer", "A-002", "anita", "2", "4", "data protection",
                    "NDPA-02", "A mapping error sends one customer's statement to another",
                    "No check that the email address matches the account holder",
                    "Personal data breach reportable to the NDPC within 72 hours",
                    "One near miss in testing", "Misdirected investment statements"])
    with open(csvdir / "risks_demo_with_errors.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerow(["", "Valid row: weak passwords on staff laptops", "A-001", "emmanuel", "3", "3", "access",
                    "NDPA-02", "Attackers guess staff laptop passwords", "No password policy enforced on laptops",
                    "Access to internal systems", "Audit finding", "Weak laptop passwords"])
        w.writerow(["", "Likelihood out of range", "A-001", "emmanuel", "6", "3", "access", "", "t", "v", "b", "r",
                    "Likelihood 6 is not allowed"])
        w.writerow(["", "Unknown owner", "A-001", "nobody", "2", "2", "access", "", "t", "v", "b", "r",
                    "Owner does not exist"])
        w.writerow(["", "No asset linked", "", "gilbert", "2", "2", "access", "", "t", "v", "b", "r",
                    "Every risk needs an asset"])
        w.writerow(["", "Unknown asset code", "A-999", "gilbert", "2", "2", "access", "", "t", "v", "b", "r",
                    "A-999 does not exist"])
        w.writerow(["", "Valid row: weak passwords on staff laptops", "A-001", "emmanuel", "3", "3", "access",
                    "NDPA-02", "Duplicate of row 2", "v", "b", "r", "Same title as row 2"])
    # Files for the recorded video (Omotayo's script): scenes 4, 5 and 9.
    scenes = KIT / "video"
    risk_title = "Insider abuse of the wallet adjustment tool"
    pdf(scenes / "scene-4-dual-approval-configuration-record.pdf", "Dual approval configuration record",
        "EV-2026-1201", [
            ("Treatment action", "Require a second approver for wallet adjustments"),
            ("Risk", f"{risk_title} (created in scene 3)"),
            ("Action owner", PEOPLE["emmanuel"]),
            ("Controls", "ISO 27001 A.5.3 (separate conflicting duties), NIST CSF PR.AA"),
        ], "Change record showing that wallet adjustments now need a second approver.",
        [("Second approver required for every wallet adjustment", "On; the requester cannot approve"),
         ("Test: one administrator posts and approves the same adjustment", "Refused"),
         ("Adjustments above N100,000", "Also need the Head of Finance"),
         ("Daily adjustment report", "Sent to Internal Audit")],
        "Result: the action is complete. The risk should now be reassessed by the GRC analyst.",
        PEOPLE["emmanuel"])
    pdf(scenes / "scene-5-reassessment-evidence.pdf", "Reassessment evidence", "RA-2026-210", [
        ("Risk", f"{risk_title} (created in scene 3)"),
        ("Follows action", "Require a second approver for wallet adjustments"),
        ("Proposed change", "Likelihood 4 to 2; impact stays 5"),
    ], "Review of the approval setting after the action was completed.",
        [("Approval setting in production", "Second approver enforced"),
         ("Self-approval attempts in 7 days", "3, all refused"),
         ("Why impact stays at 5", "One approved adjustment can still move a large balance")],
        "Recommendation: record 2 x 5 = 10 as the residual risk.", PEOPLE["omotayo"])
    with open(scenes / "scene-9-assets-with-errors.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["asset_code", "name", "asset_type", "service_code", "owner_username", "classification",
                    "obligations", "description"])
        w.writerow(["", "Wallet adjustment tool", "application", "S1", "emmanuel", "confidential", "NDPA-02",
                    "Back-office tool for correcting customer wallet balances"])
        w.writerow(["", "Core banking mainframe", "mainframe", "S1", "emmanuel", "confidential", "",
                    "Asset type that does not exist"])
        w.writerow(["", "", "application", "S2", "anita", "internal", "", "Name missing"])
        w.writerow(["", "Partner bank settlement API", "api", "S9", "emmanuel", "confidential", "",
                    "Service S9 does not exist"])
        w.writerow(["", "Wallet ledger", "database", "S1", "emmanuel", "confidential", "",
                    "Already in the register"])
        w.writerow(["", "Wallet adjustment tool", "application", "S1", "emmanuel", "confidential", "NDPA-02",
                    "Repeats row 2"])
    made += sorted(scenes.iterdir())

    bad = KIT / "bad-files"
    bad.mkdir(parents=True, exist_ok=True)
    # An executable header in a file named .pdf: the upload check must refuse it. Harmless bytes.
    (bad / "renamed-program.pdf").write_bytes(b"MZ\x90\x00" + b"\x00" * 60 + b"This is not a PDF.\n")
    made += sorted(csvdir.glob("*.csv")) + [bad / "renamed-program.pdf"]
    for m in made:
        print(m.relative_to(ROOT))


if __name__ == "__main__":
    main()
