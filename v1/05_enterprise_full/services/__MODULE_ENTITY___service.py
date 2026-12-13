from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any

from core.error_tracking import MelodiBusinessError, MelodiTechnicalError
from core.service import Service
from modules.__MODULE_SLUG__.config import MODULE_NAME
from modules.__MODULE_SLUG__.contracts import EVENT_DELETED, EVENT_SAVED, FILTER_BEFORE_DELETE
from modules.__MODULE_SLUG__.models import __MODULE_ENTITY_PASCAL__Model
from modules.__MODULE_SLUG__.repositories import __MODULE_ENTITY_PASCAL__Repository


class __MODULE_ENTITY_PASCAL__Service(Service):
    """Service métier orchestrateur (CRUD + app.storage + Events + VirtualFK)."""

    def _repo(self) -> __MODULE_ENTITY_PASCAL__Repository:
        return __MODULE_ENTITY_PASCAL__Repository(self.module)

    @staticmethod
    def to_dict(row: __MODULE_ENTITY_PASCAL__Model) -> dict[str, Any]:
        return {
            "id": row.id,
            "code": row.code,
            "name": row.name,
            "description": row.description,
            "contact_id": row.contact_id,
            "branch_id": row.branch_id,
            "attachment_path": row.attachment_path,
            "is_active": bool(row.is_active),
            "created_at": row.created_at.isoformat() if row.created_at else None,
            "updated_at": row.updated_at.isoformat() if row.updated_at else None,
        }

    async def list_items(self, *, query: str | None = None, active_only: bool = False, limit: int = 50, offset: int = 0) -> dict[str, Any]:
        rows, total = await self._repo().list_items(query=query, active_only=active_only, limit=limit, offset=offset)
        return {"items": [self.to_dict(r) for r in rows], "total": total, "limit": limit, "offset": offset}

    async def get_item(self, item_id: str) -> dict[str, Any]:
        row = await self._repo().get_by_id(item_id)
        if row is None:
            raise MelodiBusinessError("Élément introuvable.", code=f"{MODULE_NAME}.__MODULE_ENTITY__.not_found", http_status=404)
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
                if "contact_id" in data:
                    row.contact_id = data.get("contact_id") or None
                if "branch_id" in data:
                    row.branch_id = data.get("branch_id") or None
                if "is_active" in data:
                    row.is_active = bool(data["is_active"])
                row.updated_at = now
            else:
                if await self._repo().get_by_code(code) is not None:
                    raise MelodiBusinessError(f"Le code '{code}' existe déjà.", code=f"{MODULE_NAME}.__MODULE_ENTITY__.duplicate_code", http_status=409)
                row = __MODULE_ENTITY_PASCAL__Model(
                    id=str(uuid.uuid4()),
                    code=code,
                    name=name,
                    description=str(data.get("description") or ""),
                    contact_id=data.get("contact_id") or None,
                    branch_id=data.get("branch_id") or None,
                    is_active=bool(data.get("is_active", True)),
                    created_at=now,
                    updated_at=now,
                )
                session.add(row)
            await session.commit()
            result = self.to_dict(row)

        if hasattr(self.module, "notify_event_listener"):
            await self.module.notify_event_listener(EVENT_SAVED, result)
        return result

    async def attach_bytes(self, item_id: str, filename: str, content: bytes) -> dict[str, Any]:
        """Enregistre une pièce jointe exclusivement via `app.storage` (jamais d'open() local direct)."""
        storage = getattr(self.app, "storage", None)
        if storage is None:
            raise MelodiTechnicalError("Service app.storage indisponible.", code=f"{MODULE_NAME}.storage.unavailable")
        rel_path = f"{MODULE_NAME}/{item_id}/{uuid.uuid4().hex[:8]}_{filename}"
        await storage.save(rel_path, content)
        async with self.app.db.get_session() as session:
            row = await session.get(__MODULE_ENTITY_PASCAL__Model, item_id)
            if row is None:
                raise MelodiBusinessError("Élément introuvable.", code=f"{MODULE_NAME}.__MODULE_ENTITY__.not_found", http_status=404)
            row.attachment_path = rel_path
            await session.commit()
            return self.to_dict(row)

    async def delete_item(self, item_id: str) -> bool:
        async with self.app.db.get_session() as session:
            row = await session.get(__MODULE_ENTITY_PASCAL__Model, item_id)
            if row is None:
                raise MelodiBusinessError("Élément introuvable.", code=f"{MODULE_NAME}.__MODULE_ENTITY__.not_found", http_status=404)

            if hasattr(self.module, "execute_filter"):
                res = await self.module.execute_filter(
                    FILTER_BEFORE_DELETE,
                    {"entity": row, "entity_id": row.id, "session": session, "allowed": True, "reason": None},
                )
                if isinstance(res, dict) and not res.get("allowed", True):
                    raise MelodiBusinessError(
                        str(res.get("reason") or "Suppression refusée par un module tiers."),
                        code=f"{MODULE_NAME}.__MODULE_ENTITY__.delete_vetoed",
                        http_status=409,
                    )

            attachment_path = row.attachment_path
            await session.delete(row)
            await session.commit()

        if attachment_path and getattr(self.app, "storage", None):
            try:
                await self.app.storage.delete(attachment_path)
            except Exception as exc:
                if getattr(self.app, "error_tracker", None):
                    await self.app.error_tracker.capture_exception(
                        exc,
                        module=MODULE_NAME,
                        error_code=f"{MODULE_NAME}.storage.delete_failed",
                        context={"item_id": item_id},
                    )

        if hasattr(self.module, "notify_event_listener"):
            await self.module.notify_event_listener(EVENT_DELETED, {"id": item_id})
        return True
