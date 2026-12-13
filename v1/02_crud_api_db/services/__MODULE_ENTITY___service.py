from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any

from core.error_tracking import MelodiBusinessError
from core.service import Service
from modules.__MODULE_SLUG__.config import MODULE_NAME
from modules.__MODULE_SLUG__.models import __MODULE_ENTITY_PASCAL__Model
from modules.__MODULE_SLUG__.repositories import __MODULE_ENTITY_PASCAL__Repository


class __MODULE_ENTITY_PASCAL__Service(Service):
    """Logique métier CRUD pour __MODULE_TITLE__."""

    def _repo(self) -> __MODULE_ENTITY_PASCAL__Repository:
        return __MODULE_ENTITY_PASCAL__Repository(self.module)

    @staticmethod
    def to_dict(row: __MODULE_ENTITY_PASCAL__Model) -> dict[str, Any]:
        return {
            "id": row.id,
            "code": row.code,
            "name": row.name,
            "description": row.description,
            "is_active": bool(row.is_active),
            "created_at": row.created_at.isoformat() if row.created_at else None,
            "updated_at": row.updated_at.isoformat() if row.updated_at else None,
        }

    async def list_items(self, *, query: str | None = None, active_only: bool = False, limit: int = 50, offset: int = 0) -> dict[str, Any]:
        rows, total = await self._repo().list_items(query=query, active_only=active_only, limit=limit, offset=offset)
        return {
            "items": [self.to_dict(r) for r in rows],
            "total": total,
            "limit": limit,
            "offset": offset,
        }

    async def get_item(self, item_id: str) -> dict[str, Any]:
        row = await self._repo().get_by_id(item_id)
        if row is None:
            raise MelodiBusinessError(
                "Élément introuvable.",
                code=f"{MODULE_NAME}.__MODULE_ENTITY__.not_found",
                http_status=404,
            )
        return self.to_dict(row)

    async def save_item(self, data: dict[str, Any], item_id: str | None = None) -> dict[str, Any]:
        name = str(data.get("name") or "").strip()
        code = str(data.get("code") or "").strip().upper()
        if not name:
            raise MelodiBusinessError("Le nom est obligatoire.", code=f"{MODULE_NAME}.__MODULE_ENTITY__.name_required", http_status=400)
        if not code:
            code = f"__MODULE_UPPER__-{uuid.uuid4().hex[:6].upper()}"

        now = datetime.now(timezone.utc)
        async with self.app.db.get_session() as session:
            if item_id:
                row = await session.get(__MODULE_ENTITY_PASCAL__Model, item_id)
                if row is None:
                    raise MelodiBusinessError("Élément introuvable.", code=f"{MODULE_NAME}.__MODULE_ENTITY__.not_found", http_status=404)
                row.code = code
                row.name = name
                row.description = str(data.get("description") or "")
                if "is_active" in data:
                    row.is_active = bool(data["is_active"])
                row.updated_at = now
            else:
                existing = await self._repo().get_by_code(code)
                if existing is not None:
                    raise MelodiBusinessError(
                        f"Le code '{code}' existe déjà.",
                        code=f"{MODULE_NAME}.__MODULE_ENTITY__.duplicate_code",
                        http_status=409,
                    )
                row = __MODULE_ENTITY_PASCAL__Model(
                    id=str(uuid.uuid4()),
                    code=code,
                    name=name,
                    description=str(data.get("description") or ""),
                    is_active=bool(data.get("is_active", True)),
                    created_at=now,
                    updated_at=now,
                )
                session.add(row)
            await session.commit()
            return self.to_dict(row)

    async def delete_item(self, item_id: str) -> bool:
        async with self.app.db.get_session() as session:
            row = await session.get(__MODULE_ENTITY_PASCAL__Model, item_id)
            if row is None:
                raise MelodiBusinessError("Élément introuvable.", code=f"{MODULE_NAME}.__MODULE_ENTITY__.not_found", http_status=404)

            if hasattr(self.module, "execute_filter"):
                payload = {
                    "entity": row,
                    "entity_id": row.id,
                    "session": session,
                    "allowed": True,
                    "reason": None,
                }
                res = await self.module.execute_filter(f"{MODULE_NAME}.__MODULE_ENTITY__.before_delete", payload)
                if isinstance(res, dict) and not res.get("allowed", True):
                    raise MelodiBusinessError(
                        str(res.get("reason") or "Suppression bloquée par une contrainte d'intégrité."),
                        code=f"{MODULE_NAME}.__MODULE_ENTITY__.delete_vetoed",
                        http_status=409,
                    )

            await session.delete(row)
            await session.commit()
            return True
