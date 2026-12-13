from __future__ import annotations

from core.routing import Request, Response, require_permission, cache_response, invalidate_cache
from modules.__MODULE_SLUG__.config import __MODULE_PASCAL__Config
from modules.__MODULE_SLUG__.services import __MODULE_ENTITY_PASCAL__Service


class __MODULE_PASCAL__APIController:
    """Contrôleur REST CRUD avec cache HTTP et invalidation par tags."""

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
