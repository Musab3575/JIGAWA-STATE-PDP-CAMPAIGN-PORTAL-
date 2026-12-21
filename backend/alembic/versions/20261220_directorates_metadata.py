"""add directorate updated metadata

Revision ID: 20261220_directorates
Revises: 20261220_core
Create Date: 2026-12-20
"""
from alembic import op
import sqlalchemy as sa

revision = "20261220_directorates"
down_revision = "20261220_core"
branch_labels = None
depends_on = None


def upgrade() -> None:
    inspector = sa.inspect(op.get_bind())
    if "directorates" in inspector.get_table_names():
        columns = {column["name"] for column in inspector.get_columns("directorates")}
        if "updated_at" not in columns:
            op.add_column("directorates", sa.Column("updated_at", sa.DateTime(), nullable=True))


def downgrade() -> None:
    raise RuntimeError("Downgrade is disabled: campaign data must not be destructively removed.")
