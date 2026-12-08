"""evidence file removal for data protection

An administrator can erase an evidence file's bytes (for example a screenshot containing personal
data uploaded by mistake). The row stays as a tombstone with who, when and why. The insert-only
guard on evidence is narrowed to allow exactly that one change; DELETE and every other UPDATE stay
blocked on both databases.

Revision ID: c3e9f1a2b4d6
Revises: 84070bc4c4e0
Create Date: 2026-12-08 09:00:00
"""

from __future__ import annotations

import sqlalchemy as sa
from alembic import op

revision = "c3e9f1a2b4d6"
down_revision = "84070bc4c4e0"
branch_labels = None
depends_on = None

UNCHANGED = (
    "id",
    "target_type",
    "target_id",
    "original_name",
    "mime_type",
    "size_bytes",
    "sha256",
    "storage_path",
    "description",
    "supersedes_id",
    "uploaded_by_id",
    "uploaded_at",
)


def _allowed(same: str, length: str) -> str:
    """The only permitted UPDATE: a first removal that empties content and records who and why."""
    kept = " AND ".join(f"NEW.{c} {same} OLD.{c}" for c in UNCHANGED)
    return (
        "OLD.removed_at IS NULL AND NEW.removed_at IS NOT NULL AND NEW.removed_by_id IS NOT NULL "
        f"AND {length}(NEW.removed_reason) >= 10 AND {length}(NEW.content) = 0 AND {kept}"
    )


def upgrade() -> None:
    with op.batch_alter_table("evidence") as batch:
        batch.add_column(sa.Column("removed_at", sa.DateTime(timezone=True), nullable=True))
        batch.add_column(sa.Column("removed_by_id", sa.Integer(), nullable=True))
        batch.add_column(sa.Column("removed_reason", sa.String(length=500), nullable=True))
    if op.get_bind().dialect.name == "postgresql":
        op.execute("DROP TRIGGER IF EXISTS trg_evidence_insert_only ON evidence")
        op.execute(
            "CREATE TRIGGER trg_evidence_no_delete BEFORE DELETE ON evidence "
            "FOR EACH ROW EXECUTE FUNCTION risktrack_block_modification()"
        )
        op.execute(
            "CREATE TRIGGER trg_evidence_no_update BEFORE UPDATE ON evidence FOR EACH ROW "
            f"WHEN (NOT ({_allowed('IS NOT DISTINCT FROM', 'octet_length')})) "
            "EXECUTE FUNCTION risktrack_block_modification()"
        )
    else:
        op.execute("DROP TRIGGER IF EXISTS trg_evidence_no_update")
        op.execute(
            "CREATE TRIGGER trg_evidence_no_update BEFORE UPDATE ON evidence "
            f"WHEN NOT ({_allowed('IS', 'length')}) BEGIN SELECT RAISE(ABORT, "
            "'table evidence is insert-only: UPDATE is not allowed (except a recorded file "
            "removal)'); END"
        )


def downgrade() -> None:
    postgres = op.get_bind().dialect.name == "postgresql"
    if postgres:
        op.execute("DROP TRIGGER IF EXISTS trg_evidence_no_update ON evidence")
        op.execute("DROP TRIGGER IF EXISTS trg_evidence_no_delete ON evidence")
    else:
        op.execute("DROP TRIGGER IF EXISTS trg_evidence_no_update")
    with op.batch_alter_table("evidence") as batch:  # SQLite rebuilds the table: guards go too
        batch.drop_column("removed_reason")
        batch.drop_column("removed_by_id")
        batch.drop_column("removed_at")
    if postgres:
        op.execute(
            "CREATE TRIGGER trg_evidence_insert_only BEFORE UPDATE OR DELETE ON evidence "
            "FOR EACH ROW EXECUTE FUNCTION risktrack_block_modification()"
        )
    else:
        for operation in ("UPDATE", "DELETE"):
            op.execute(f"DROP TRIGGER IF EXISTS trg_evidence_no_{operation.lower()}")
            op.execute(
                f"CREATE TRIGGER trg_evidence_no_{operation.lower()} BEFORE {operation} ON evidence "
                "BEGIN SELECT RAISE(ABORT, "
                f"'table evidence is insert-only: {operation} is not allowed'); END"
            )
