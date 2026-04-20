from __future__ import annotations

from datetime import date, datetime

from sqlalchemy import JSON, Date, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from incident_accident.infrastructure.persistence.base import Base


class IncidentReport(Base):
    __tablename__ = "incident_reports"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    incident_no: Mapped[str | None] = mapped_column(String(100), nullable=True)
    schedule_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    vehicle_number: Mapped[str | None] = mapped_column(String(64), nullable=True)
    fleet_type: Mapped[str | None] = mapped_column(String(64), nullable=True)
    incident_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    location: Mapped[str | None] = mapped_column(String(255), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    level1_status: Mapped[str] = mapped_column(String(32), default="pending", nullable=False)
    approval_status: Mapped[str] = mapped_column(String(32), default="pending", nullable=False)
    action_undertaken: Mapped[str | None] = mapped_column(Text, nullable=True)
    assigned_to: Mapped[str | None] = mapped_column(String(128), nullable=True)
    extended_due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    approved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    photo_urls: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    first_party: Mapped[FirstPartyDetail | None] = relationship(back_populates="incident", uselist=False)
    third_party: Mapped[ThirdPartyDetail | None] = relationship(back_populates="incident", uselist=False)
    root_cause: Mapped[RootCause | None] = relationship(back_populates="incident", uselist=False)


class FirstPartyDetail(Base):
    __tablename__ = "incident_first_party_details"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    incident_id: Mapped[int] = mapped_column(ForeignKey("incident_reports.id", ondelete="CASCADE"), unique=True)
    details: Mapped[str | None] = mapped_column(Text, nullable=True)
    injured_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    incident: Mapped[IncidentReport] = relationship(back_populates="first_party")


class ThirdPartyDetail(Base):
    __tablename__ = "incident_third_party_details"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    incident_id: Mapped[int] = mapped_column(ForeignKey("incident_reports.id", ondelete="CASCADE"), unique=True)
    details: Mapped[str | None] = mapped_column(Text, nullable=True)
    injured_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    incident: Mapped[IncidentReport] = relationship(back_populates="third_party")


class RootCause(Base):
    __tablename__ = "incident_root_causes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    incident_id: Mapped[int] = mapped_column(ForeignKey("incident_reports.id", ondelete="CASCADE"), unique=True)
    cause: Mapped[str | None] = mapped_column(Text, nullable=True)
    remarks: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    incident: Mapped[IncidentReport] = relationship(back_populates="root_cause")
