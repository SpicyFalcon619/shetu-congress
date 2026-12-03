"""return fit: return needs on leaves, phase_until on return items

Revision ID: c3e8f0a1d2b4
Revises: b7d41c2e9a10
Create Date: 2026-12-04 10:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "c3e8f0a1d2b4"
down_revision: str | Sequence[str] | None = "b7d41c2e9a10"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("leaves", sa.Column("return_hours", sa.Float(), nullable=True))
    op.add_column(
        "leaves",
        sa.Column("return_phase_weeks", sa.Integer(), nullable=False, server_default="0"),
    )
    op.add_column(
        "leaves",
        sa.Column("return_no_travel", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.add_column(
        "leaves",
        sa.Column("return_phase_approved", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.add_column("return_items", sa.Column("phase_until", sa.Date(), nullable=True))


def downgrade() -> None:
    op.drop_column("return_items", "phase_until")
    op.drop_column("leaves", "return_phase_approved")
    op.drop_column("leaves", "return_no_travel")
    op.drop_column("leaves", "return_phase_weeks")
    op.drop_column("leaves", "return_hours")
