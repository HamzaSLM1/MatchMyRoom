"""Store structured lifestyle signals with the profile that produced them.

Revision ID: d4e5f6a7b8c9
Revises: c3d4e5f6a7b8
"""

import sqlalchemy as sa
from alembic import op

revision = "d4e5f6a7b8c9"
down_revision = "c3d4e5f6a7b8"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # The baseline creates fresh databases from current ORM metadata.
    columns = sa.inspect(op.get_bind()).get_columns("users")
    if not any(column["name"] == "bio_signals" for column in columns):
        op.add_column("users", sa.Column("bio_signals", sa.JSON(none_as_null=True), nullable=True))


def downgrade() -> None:
    op.drop_column("users", "bio_signals")
