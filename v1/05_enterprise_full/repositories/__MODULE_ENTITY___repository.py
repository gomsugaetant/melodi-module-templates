from __future__ import annotations

from sqlalchemy import func, or_, select
from core.db.repository import Repository
from modules.__MODULE_SLUG__.models import __MODULE_ENTITY_PASCAL__Model


class __MODULE_ENTITY_PASCAL__Repository(Repository):
    """Accès données asynchrone pour __MODULE_ENTITY_PASCAL__Model (compatible Read Replica)."""

    async def list_items(
        self,
        *,
        query: str | None = None,
        active_only: bool = False,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[__MODULE_ENTITY_PASCAL__Model], int]:
        stmt = select(__MODULE_ENTITY_PASCAL__Model).order_by(__MODULE_ENTITY_PASCAL__Model.created_at.desc())
        count_stmt = select(func.count(__MODULE_ENTITY_PASCAL__Model.id))

        if active_only:
            stmt = stmt.where(__MODULE_ENTITY_PASCAL__Model.is_active.is_(True))
            count_stmt = count_stmt.where(__MODULE_ENTITY_PASCAL__Model.is_active.is_(True))
        if query and query.strip():
            q = f"%{query.strip()}%"
            cond = or_(
                __MODULE_ENTITY_PASCAL__Model.code.ilike(q),
                __MODULE_ENTITY_PASCAL__Model.name.ilike(q),
                __MODULE_ENTITY_PASCAL__Model.description.ilike(q),
            )
            stmt = stmt.where(cond)
            count_stmt = count_stmt.where(cond)

        async with self.get_read_session() as session:
            total = int((await session.execute(count_stmt)).scalar() or 0)
            rows = list((await session.execute(stmt.limit(limit).offset(offset))).scalars().all())
            return rows, total

    async def get_by_id(self, item_id: str) -> __MODULE_ENTITY_PASCAL__Model | None:
        async with self.get_read_session() as session:
            return await session.get(__MODULE_ENTITY_PASCAL__Model, item_id)

    async def get_by_code(self, code: str) -> __MODULE_ENTITY_PASCAL__Model | None:
        async with self.get_read_session() as session:
            res = await session.execute(
                select(__MODULE_ENTITY_PASCAL__Model).where(__MODULE_ENTITY_PASCAL__Model.code == code)
            )
            return res.scalar_one_or_none()
