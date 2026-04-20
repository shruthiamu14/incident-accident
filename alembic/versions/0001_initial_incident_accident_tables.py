"""initial incident accident tables

Revision ID: 0001_initial_incident
Revises:
Create Date: 2026-04-20
"""

from alembic import op
import sqlalchemy as sa


revision = "0001_initial_incident"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "incident_reports",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("incident_no", sa.String(length=100), nullable=True),
        sa.Column("schedule_id", sa.Integer(), nullable=True),
        sa.Column("vehicle_number", sa.String(length=64), nullable=True),
        sa.Column("fleet_type", sa.String(length=64), nullable=True),
        sa.Column("incident_date", sa.Date(), nullable=True),
        sa.Column("location", sa.String(length=255), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("level1_status", sa.String(length=32), nullable=False, server_default="pending"),
        sa.Column("approval_status", sa.String(length=32), nullable=False, server_default="pending"),
        sa.Column("action_undertaken", sa.Text(), nullable=True),
        sa.Column("assigned_to", sa.String(length=128), nullable=True),
        sa.Column("extended_due_date", sa.Date(), nullable=True),
        sa.Column("approved_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("photo_urls", sa.JSON(), nullable=False, server_default="[]"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )

    op.create_index("ix_incident_reports_id", "incident_reports", ["id"])

    op.create_table(
        "incident_first_party_details",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("incident_id", sa.Integer(), sa.ForeignKey("incident_reports.id", ondelete="CASCADE"), nullable=False),
        sa.Column("details", sa.Text(), nullable=True),
        sa.Column("injured_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("incident_id", name="uq_first_party_incident_id"),
    )

    op.create_table(
        "incident_third_party_details",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("incident_id", sa.Integer(), sa.ForeignKey("incident_reports.id", ondelete="CASCADE"), nullable=False),
        sa.Column("details", sa.Text(), nullable=True),
        sa.Column("injured_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("incident_id", name="uq_third_party_incident_id"),
    )

    op.create_table(
        "incident_root_causes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("incident_id", sa.Integer(), sa.ForeignKey("incident_reports.id", ondelete="CASCADE"), nullable=False),
        sa.Column("cause", sa.Text(), nullable=True),
        sa.Column("remarks", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("incident_id", name="uq_root_cause_incident_id"),
    )


def downgrade() -> None:
    op.drop_table("incident_root_causes")
    op.drop_table("incident_third_party_details")
    op.drop_table("incident_first_party_details")
    op.drop_index("ix_incident_reports_id", table_name="incident_reports")
    op.drop_table("incident_reports")
