"""interview language: the language Shetu asks in, chosen by the employee

Revision ID: d5a1c9e7b3f2
Revises: c3e8f0a1d2b4
Create Date: 2026-12-04 16:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "d5a1c9e7b3f2"
down_revision: str | Sequence[str] | None = "c3e8f0a1d2b4"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "leaves",
        sa.Column(
            "interview_language", sa.String(length=32), nullable=False, server_default="auto"
        ),
    )


def downgrade() -> None:
    op.drop_column("leaves", "interview_language")
