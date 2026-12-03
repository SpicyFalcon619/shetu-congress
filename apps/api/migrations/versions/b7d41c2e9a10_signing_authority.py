"""signing authority: people.signing_limit and duties.signing_needed

Revision ID: b7d41c2e9a10
Revises: ac133c829249
Create Date: 2026-12-03 14:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "b7d41c2e9a10"
down_revision: str | Sequence[str] | None = "ac133c829249"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "people", sa.Column("signing_limit", sa.Integer(), nullable=False, server_default="0")
    )
    op.add_column("duties", sa.Column("signing_needed", sa.Integer(), nullable=True))


def downgrade() -> None:
    op.drop_column("duties", "signing_needed")
    op.drop_column("people", "signing_limit")
