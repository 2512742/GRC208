"""Data-protection removal of an evidence file: administrators only, recorded, and the narrowest
possible exception to the insert-only guard (DELETE and every other UPDATE stay blocked)."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app.models import AuditLog, Evidence
from tests.conftest import sign_in

REASON = "Screenshot contains personal data uploaded by mistake."


def first_evidence(db: Session) -> Evidence:
    row = db.exec(select(Evidence).order_by(col(Evidence.id))).first()
    assert row is not None and row.content
    return row


def test_admin_removes_a_file_and_it_is_recorded(seeded_api: TestClient, seeded: Session) -> None:
    ev = first_evidence(seeded)
    sign_in(seeded_api, "admin")
    response = seeded_api.post(f"/api/evidence/{ev.id}/remove", json={"reason": REASON})
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["removed_reason"] == REASON and body["removed_by"] == "System Administrator"
    assert body["removed_at"] and body["sha256"] == ev.sha256  # what existed stays on record

    seeded.expire_all()
    row = seeded.get(Evidence, ev.id)
    assert row is not None and row.content == b""
    assert seeded_api.get(f"/api/evidence/{ev.id}/download").status_code == 410
    entry = seeded.exec(select(AuditLog).order_by(col(AuditLog.id).desc())).first()
    assert entry is not None and entry.object_type == "evidence" and REASON in (entry.detail or "")
    assert (
        seeded_api.post(f"/api/evidence/{ev.id}/remove", json={"reason": REASON}).status_code == 409
    )
    sign_in(seeded_api, "ernestina")
    assert seeded_api.get("/api/audit/verify").json()["ok"] is True


@pytest.mark.parametrize("who", ["omotayo", "emmanuel", "ernestina", "kelechi"])
def test_only_administrators_can_remove(seeded_api: TestClient, seeded: Session, who: str) -> None:
    ev = first_evidence(seeded)
    sign_in(seeded_api, who)
    assert (
        seeded_api.post(f"/api/evidence/{ev.id}/remove", json={"reason": REASON}).status_code == 403
    )


def test_a_reason_is_required(seeded_api: TestClient, seeded: Session) -> None:
    ev = first_evidence(seeded)
    sign_in(seeded_api, "admin")
    assert (
        seeded_api.post(f"/api/evidence/{ev.id}/remove", json={"reason": "oops"}).status_code == 422
    )
