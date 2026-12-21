"""add campaign operations modules

Revision ID: 20261220_core
Revises: 20261220_initial
Create Date: 2026-12-20
"""
from alembic import op
import sqlalchemy as sa

revision = "20261220_core"
down_revision = "20261220_initial"
branch_labels = None
depends_on = None


def _columns(table: str):
    return {column["name"] for column in sa.inspect(op.get_bind()).get_columns(table)}


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    tables = set(inspector.get_table_names())

    if "council_members" in tables:
        existing = _columns("council_members")
        for name, column in (
            ("public_profile", sa.Column("public_profile", sa.Boolean(), nullable=False, server_default=sa.false())),
            ("reference_record", sa.Column("reference_record", sa.Boolean(), nullable=False, server_default=sa.true())),
            ("source_note", sa.Column("source_note", sa.Text(), nullable=True)),
            ("updated_at", sa.Column("updated_at", sa.DateTime(), nullable=True)),
        ):
            if name not in existing:
                op.add_column("council_members", column)

    if "directorates" in tables:
        existing = _columns("directorates")
        if "updated_at" not in existing:
            op.add_column("directorates", sa.Column("updated_at", sa.DateTime(), nullable=True))

    if "memberships" in tables:
        existing = _columns("memberships")
        for name, column in (
            ("reference", sa.Column("reference", sa.String(30), nullable=True)),
            ("application_status", sa.Column("application_status", sa.String(30), nullable=False, server_default="Application Submitted")),
            ("correction_notes", sa.Column("correction_notes", sa.Text(), nullable=True)),
            ("reviewed_by_id", sa.Column("reviewed_by_id", sa.Integer(), nullable=True)),
            ("approved_at", sa.Column("approved_at", sa.DateTime(), nullable=True)),
            ("updated_at", sa.Column("updated_at", sa.DateTime(), nullable=True)),
        ):
            if name not in existing:
                op.add_column("memberships", column)

    if "tasks" in tables:
        existing = _columns("tasks")
        for name, column in (
            ("directorate_id", sa.Column("directorate_id", sa.Integer(), nullable=True)),
            ("priority", sa.Column("priority", sa.String(20), nullable=False, server_default="Normal")),
            ("created_by_id", sa.Column("created_by_id", sa.Integer(), nullable=True)),
            ("created_at", sa.Column("created_at", sa.DateTime(), nullable=True)),
            ("updated_at", sa.Column("updated_at", sa.DateTime(), nullable=True)),
        ):
            if name not in existing:
                op.add_column("tasks", column)

    table_definitions = {
        "roles": [
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("name", sa.String(100), nullable=False),
            sa.Column("description", sa.Text(), nullable=True),
            sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        ],
        "permissions": [
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("code", sa.String(100), nullable=False),
            sa.Column("description", sa.Text(), nullable=True),
        ],
        "role_permissions": [
            sa.Column("role_id", sa.Integer(), nullable=False),
            sa.Column("permission_id", sa.Integer(), nullable=False),
        ],
        "directorate_officers": [
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("directorate_id", sa.Integer(), nullable=False),
            sa.Column("user_id", sa.Integer(), nullable=False),
            sa.Column("position", sa.String(150), nullable=True),
            sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        ],
        "meetings": [
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("title", sa.String(200), nullable=False),
            sa.Column("description", sa.Text(), nullable=True),
            sa.Column("starts_at", sa.DateTime(), nullable=False),
            sa.Column("ends_at", sa.DateTime(), nullable=True),
            sa.Column("venue", sa.String(200), nullable=True),
            sa.Column("directorate_id", sa.Integer(), nullable=True),
            sa.Column("status", sa.String(30), nullable=False, server_default="Scheduled"),
            sa.Column("agenda", sa.Text(), nullable=True),
            sa.Column("minutes", sa.Text(), nullable=True),
            sa.Column("created_by_id", sa.Integer(), nullable=False),
            sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")),
            sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")),
        ],
        "task_comments": [
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("task_id", sa.Integer(), nullable=False),
            sa.Column("user_id", sa.Integer(), nullable=False),
            sa.Column("body", sa.Text(), nullable=False),
            sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")),
        ],
        "documents": [
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("title", sa.String(200), nullable=False),
            sa.Column("description", sa.Text(), nullable=True),
            sa.Column("category", sa.String(100), nullable=True),
            sa.Column("directorate_id", sa.Integer(), nullable=True),
            sa.Column("reference", sa.String(100), nullable=True),
            sa.Column("storage_name", sa.String(255), nullable=False),
            sa.Column("original_name", sa.String(255), nullable=False),
            sa.Column("mime_type", sa.String(100), nullable=False),
            sa.Column("size_bytes", sa.Integer(), nullable=False),
            sa.Column("status", sa.String(30), nullable=False, server_default="Draft"),
            sa.Column("uploader_id", sa.Integer(), nullable=False),
            sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")),
        ],
        "notifications": [
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("user_id", sa.Integer(), nullable=False),
            sa.Column("title", sa.String(200), nullable=False),
            sa.Column("body", sa.Text(), nullable=False),
            sa.Column("type", sa.String(50), nullable=False, server_default="System"),
            sa.Column("is_read", sa.Boolean(), nullable=False, server_default=sa.false()),
            sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")),
        ],
        "geography": [
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("level", sa.String(20), nullable=False),
            sa.Column("name", sa.String(150), nullable=False),
            sa.Column("parent_id", sa.Integer(), nullable=True),
            sa.Column("source", sa.String(255), nullable=True),
            sa.Column("verified_date", sa.String(20), nullable=True),
            sa.Column("is_verified", sa.Boolean(), nullable=False, server_default=sa.false()),
        ],
    }
    for table_name, columns in table_definitions.items():
        if table_name not in tables:
            op.create_table(table_name, *columns)

    for table_name in ("finance_budgets", "financial_requests", "financial_transactions"):
        if table_name not in tables:
            if table_name == "finance_budgets":
                op.create_table(table_name,
                    sa.Column("id", sa.Integer(), primary_key=True),
                    sa.Column("name", sa.String(150), nullable=False),
                    sa.Column("fiscal_period", sa.String(50), nullable=False),
                    sa.Column("amount", sa.Numeric(14, 2), nullable=False),
                    sa.Column("status", sa.String(30), nullable=False, server_default="Draft"),
                    sa.Column("created_by_id", sa.Integer(), nullable=False),
                    sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")))
            elif table_name == "financial_requests":
                op.create_table(table_name,
                    sa.Column("id", sa.Integer(), primary_key=True),
                    sa.Column("reference", sa.String(30), nullable=False),
                    sa.Column("description", sa.Text(), nullable=False),
                    sa.Column("amount", sa.Numeric(14, 2), nullable=False),
                    sa.Column("category", sa.String(100), nullable=False),
                    sa.Column("requested_by_id", sa.Integer(), nullable=False),
                    sa.Column("approver_id", sa.Integer(), nullable=True),
                    sa.Column("status", sa.String(30), nullable=False, server_default="Submitted"),
                    sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")),
                    sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")))
            else:
                op.create_table(table_name,
                    sa.Column("id", sa.Integer(), primary_key=True),
                    sa.Column("reference", sa.String(30), nullable=False),
                    sa.Column("description", sa.Text(), nullable=False),
                    sa.Column("amount", sa.Numeric(14, 2), nullable=False),
                    sa.Column("category", sa.String(100), nullable=False),
                    sa.Column("transaction_date", sa.DateTime(), nullable=False),
                    sa.Column("request_id", sa.Integer(), nullable=True),
                    sa.Column("recorded_by_id", sa.Integer(), nullable=False),
                    sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")))


def downgrade() -> None:
    raise RuntimeError("Downgrade is disabled: campaign data must not be destructively removed.")
