"""add authentication metadata and login history

Revision ID: 20261221_auth
Revises: 20261220_directorates
Create Date: 2026-12-21
"""
from alembic import op
import sqlalchemy as sa

revision = "20261221_auth"
down_revision = "20261220_directorates"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if "users" in inspector.get_table_names():
        columns = {column["name"] for column in inspector.get_columns("users")}
        if "password_reset_token_hash" not in columns:
            op.add_column("users", sa.Column("password_reset_token_hash", sa.String(255), nullable=True))
        if "password_reset_expires_at" not in columns:
            op.add_column("users", sa.Column("password_reset_expires_at", sa.DateTime(), nullable=True))
        if "refresh_token_hash" not in columns:
            op.add_column("users", sa.Column("refresh_token_hash", sa.String(255), nullable=True))

    if "login_history" not in inspector.get_table_names():
        op.create_table(
            "login_history",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("user_id", sa.Integer(), nullable=True),
            sa.Column("email", sa.String(255), nullable=False),
            sa.Column("ip_address", sa.String(45), nullable=True),
            sa.Column("success", sa.Boolean(), nullable=False, server_default=sa.false()),
            sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")),
        )
        op.create_index("ix_login_history_email", "login_history", ["email"])


def downgrade() -> None:
    raise RuntimeError("Downgrade is disabled: campaign data must not be destructively removed.")
