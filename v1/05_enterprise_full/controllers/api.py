from __future__ import annotations

from core.routing import Request, Response, require_permission, cache_response, invalidate_cache
from modules.__MODULE_SLUG__.config import MODULE_NAME, __MODULE_PASCAL__Config
from modules.__MODULE_SLUG__.services import __MODULE_ENTITY_PASCAL__Service


async def _background_export_task(module_slug: str, count: int) -> dict:
    """Exemple de tâche asynchrone exécutée par `app.task_manager`."""
    return {"module": module_slug, "exported_count": count, "status": "completed"}


class __MODULE_PASCAL__APIController:
    """Contrôleur REST Enterprise : CRUD + Cache + Stats + Seeder + Tâches Async."""

    @staticmethod
    @require_permission("__MODULE_SLUG__.__MODULE_ENTITY__s:read")
    @cache_response(ttl=60, scope="user", tags=[__MODULE_PASCAL__Config.CACHE_TAG])
    async def stats(request: Request, response: Response):
        svc = __MODULE_ENTITY_PASCAL__Service(request.module)
        cache = getattr(request.app, "cache", None)
        cache_key = f"{MODULE_NAME}:stats:v1"

        async def _compute():
            data = await svc.list_items(limit=1, offset=0)
            active = await svc.list_items(active_only=True, limit=1, offset=0)
            return {"total": data["total"], "active": active["total"]}

        if cache is not None and hasattr(cache, "aremember"):
            stats_data = await cache.aremember(cache_key, _compute, ttl=60)
        else:
            stats_data = await _compute()
        return response.render_json({"success": True, "data": stats_data})

    @staticmethod
    @require_permission("__MODULE_SLUG__.__MODULE_ENTITY__s:read")
    @cache_response(ttl=60, scope="user", tags=[__MODULE_PASCAL__Config.CACHE_TAG])
    async def list_items(request: Request, response: Response):
        q = getattr(request, "query", None) or {}
        limit = min(__MODULE_PASCAL__Config.MAX_LIMIT, max(1, int(q.get("limit", __MODULE_PASCAL__Config.DEFAULT_LIMIT) or 50)))
        offset = max(0, int(q.get("offset", 0) or 0))
        active_only = str(q.get("active_only", "")).lower() in ("1", "true", "yes")
        data = await __MODULE_ENTITY_PASCAL__Service(request.module).list_items(
            query=q.get("q"),
            active_only=active_only,
            limit=limit,
            offset=offset,
        )
        return response.render_json({"success": True, **data})

    @staticmethod
    @require_permission("__MODULE_SLUG__.__MODULE_ENTITY__s:read")
    async def get_item(request: Request, response: Response):
        item_id = (request.params or {}).get("item_id", "")
        item = await __MODULE_ENTITY_PASCAL__Service(request.module).get_item(item_id)
        return response.render_json({"success": True, "data": item})

    @staticmethod
    @require_permission("__MODULE_SLUG__.__MODULE_ENTITY__s:write")
    @invalidate_cache(tags=[__MODULE_PASCAL__Config.CACHE_TAG])
    async def save_item(request: Request, response: Response):
        item_id = (request.params or {}).get("item_id")
        body = request.json or request.form or {}
        item = await __MODULE_ENTITY_PASCAL__Service(request.module).save_item(body, item_id=item_id)
        return response.render_json({"success": True, "data": item}, status_code=200 if item_id else 201)

    @staticmethod
    @require_permission("__MODULE_SLUG__.__MODULE_ENTITY__s:write")
    @invalidate_cache(tags=[__MODULE_PASCAL__Config.CACHE_TAG])
    async def delete_item(request: Request, response: Response):
        item_id = (request.params or {}).get("item_id", "")
        await __MODULE_ENTITY_PASCAL__Service(request.module).delete_item(item_id)
        return response.render_json({"success": True})

    @staticmethod
    @require_permission("__MODULE_SLUG__.__MODULE_ENTITY__s:write")
    @invalidate_cache(tags=[__MODULE_PASCAL__Config.CACHE_TAG])
    async def seed_defaults(request: Request, response: Response):
        svc = __MODULE_ENTITY_PASCAL__Service(request.module)
        created = []
        for idx in (1, 2, 3):
            code = f"__MODULE_UPPER__-DEMO-{idx:02d}"
            try:
                created.append(await svc.save_item({"code": code, "name": f"Démo __MODULE_TITLE__ #{idx}"}))
            except Exception:
                pass
        return response.render_json({"success": True, "created": len(created), "items": created})

    @staticmethod
    @require_permission("__MODULE_SLUG__.__MODULE_ENTITY__s:read")
    async def export_async(request: Request, response: Response):
        data = await __MODULE_ENTITY_PASCAL__Service(request.module).list_items(limit=1, offset=0)
        tm = getattr(request.app, "task_manager", None)
        if tm is None:
            return response.render_json({"success": False, "error": "TaskManager indisponible"}, status_code=503)
        task_id = await tm.run_task(_background_export_task, MODULE_NAME, data["total"])
        return response.render_json({"success": True, "task_id": task_id, "status": "queued"}, status_code=202)
