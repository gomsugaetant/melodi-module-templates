from __future__ import annotations

from datetime import datetime, timezone
from core.orm.model import BaseModel, Mapped, mapped_column, String, Text, Boolean, DateTime
from modules.__MODULE_SLUG__.config import __MODULE_PASCAL__Tables


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class __MODULE_ENTITY_PASCAL__Model(BaseModel):
    __tablename__ = __MODULE_PASCAL__Tables.ITEMS

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    code: Mapped[str] = mapped_column(String(64), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(180), index=True, nullable=False)
    description: Mapped[str] = mapped_column(Text, default="", nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, index=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, onupdate=_utc_now, nullable=False)
