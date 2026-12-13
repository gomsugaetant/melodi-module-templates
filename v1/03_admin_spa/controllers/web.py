from __future__ import annotations

from core.page_builder import Component, Page
from core.routing import Request, Response, require_permission
from core.utils import _url
from base.components import admin_layout
from modules.__MODULE_SLUG__.config import MODULE_NAME, MODULE_TITLE


class __MODULE_PASCAL__WebController:
    """Contrôleur Web SPA Shell (zéro requête SQL, hydratation MelodiJS)."""

    @staticmethod
    @require_permission("__MODULE_SLUG__.__MODULE_ENTITY__s:read")
    async def index(request: Request, response: Response):
        content = Component(module_name=MODULE_NAME, name="__MODULE_SLUG___shell")
        content.add_template("spa/shell.html")
        content.require_css(
            _url("static", {"module": MODULE_NAME, "path": ["spa", MODULE_NAME, f"{MODULE_NAME}.css"]}),
            priority=20,
        )
        content.require_js(
            _url("static", {"module": MODULE_NAME, "path": ["spa", MODULE_NAME, "app.js"]}),
            priority=25,
            type="module",
        )
        page = Page(MODULE_TITLE, admin_layout(content))
        return await response.render_page(page)
