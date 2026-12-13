from __future__ import annotations

from core.error_tracking import MelodiBusinessError
from core.routing import Request, Response, require_permission
from modules.__MODULE_SLUG__.config import MODULE_NAME, MODULE_TITLE


class __MODULE_PASCAL__APIController:
    """Contrôleur API minimal pour __MODULE_SLUG__."""

    @staticmethod
    async def ping(request: Request, response: Response):
        return response.render_json({
            "success": True,
            "module": MODULE_NAME,
            "status": "ok",
        })

    @staticmethod
    @require_permission("__MODULE_SLUG__.access:read")
    async def info(request: Request, response: Response):
        q = getattr(request, "query", None) or {}
        if q.get("simulate_business_error") == "1":
            raise MelodiBusinessError(
                "Action métier refusée (exemple non reportable).",
                code=f"{MODULE_NAME}.info.refused",
                http_status=400,
            )
        return response.render_json({
            "success": True,
            "data": {
                "module": MODULE_NAME,
                "title": MODULE_TITLE,
            },
        })
