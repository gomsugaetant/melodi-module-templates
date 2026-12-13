from __future__ import annotations

from typing import Any

from core.module import ApplicationModule, Permission
from modules.__MODULE_SLUG__.config import __MODULE_PASCAL__Tables
from modules.__MODULE_SLUG__.contracts import ACTION_GET, ACTION_LIST, ACTION_SAVE
from modules.__MODULE_SLUG__.controllers import __MODULE_PASCAL__APIController, __MODULE_PASCAL__WebController
from modules.__MODULE_SLUG__.services import __MODULE_ENTITY_PASCAL__Service


class __MODULE_PASCAL__Module(ApplicationModule):
    """__MODULE_DESCRIPTION__"""

    def __init__(self) -> None:
        super().__init__(name="__MODULE_SLUG__", router_name="__MODULE_SLUG__")

    def _get_permissions(self) -> list[Permission]:
        return [
            Permission(self, "__MODULE_ENTITY__s:read", description="Consulter les éléments de __MODULE_TITLE__"),
            Permission(self, "__MODULE_ENTITY__s:write", description="Créer, modifier et supprimer dans __MODULE_TITLE__"),
        ]

    async def run_dev_migrations(self) -> None:
        from modules.__MODULE_SLUG__.models import __MODULE_ENTITY_PASCAL__Model
        await self.app.db.create_all([__MODULE_ENTITY_PASCAL__Model])

    def _register_actions(self) -> None:
        self.add_action(ACTION_LIST, self.action_list_items)
        self.add_action(ACTION_GET, self.action_get_item)
        self.add_action(ACTION_SAVE, self.action_save_item)
        self.add_action("seed", self.action_seed)

    async def action_list_items(self, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        p = payload or {}
        return await __MODULE_ENTITY_PASCAL__Service(self).list_items(
            query=p.get("query"),
            active_only=bool(p.get("active_only", False)),
            limit=int(p.get("limit", 50) or 50),
            offset=int(p.get("offset", 0) or 0),
        )

    async def action_get_item(self, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        return await __MODULE_ENTITY_PASCAL__Service(self).get_item(str((payload or {}).get("id") or ""))

    async def action_save_item(self, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        p = payload or {}
        return await __MODULE_ENTITY_PASCAL__Service(self).save_item(p, item_id=p.get("id"))

    async def action_seed(self, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        svc = __MODULE_ENTITY_PASCAL__Service(self)
        created = 0
        for idx in (1, 2):
            try:
                await svc.save_item({"code": f"__MODULE_UPPER__-SEED-{idx:02d}", "name": f"Seed #{idx}"})
                created += 1
            except Exception:
                pass
        return {"created": created}

    def _register_error_tracking_hooks(self) -> None:
        self.add_filter("core", "error_tracker.collect_context", self._collect_error_context)
        self.add_event_listener("core", f"error_tracker.captured.{self.dirname}", self._on_module_error_captured)

    async def _collect_error_context(self, payload: dict[str, Any]) -> dict[str, Any]:
        if isinstance(payload, dict) and payload.get("module_slug") == self.dirname:
            payload.setdefault("context", {})["module_template"] = "05_enterprise_full"
        return payload

    async def _on_module_error_captured(self, event_payload: dict[str, Any]) -> None:
        # Point d'extension pour réagir aux erreurs critiques propres à __MODULE_SLUG__
        _ = event_payload

    async def _integrate_contacts(self) -> None:
        await self.register_virtual_fk(
            target_module="melodi_contacts",
            hook_name="melodi_contacts.contact.before_delete",
            source_table=__MODULE_PASCAL__Tables.ITEMS,
            source_column="contact_id",
            on_delete="SET_NULL",
        )

    async def _integrate_branches(self) -> None:
        await self.register_virtual_fk(
            target_module="melodi_branches",
            hook_name="melodi_branches.branch.before_delete",
            source_table=__MODULE_PASCAL__Tables.ITEMS,
            source_column="branch_id",
            on_delete="SET_NULL",
        )

    def _register_routes(self) -> None:
        for router in (self.api_router, self.api_admin_router):
            router.add_route("/stats", __MODULE_PASCAL__APIController.stats, methods=["GET"])
            router.add_route("/__MODULE_ENTITY__s", __MODULE_PASCAL__APIController.list_items, methods=["GET"])
            router.add_route("/__MODULE_ENTITY__s", __MODULE_PASCAL__APIController.save_item, methods=["POST"])
            router.add_route("/__MODULE_ENTITY__s/<item_id>", __MODULE_PASCAL__APIController.get_item, methods=["GET"])
            router.add_route("/__MODULE_ENTITY__s/<item_id>", __MODULE_PASCAL__APIController.save_item, methods=["PUT"])
            router.add_route("/__MODULE_ENTITY__s/<item_id>", __MODULE_PASCAL__APIController.delete_item, methods=["DELETE"])
            router.add_route("/seed", __MODULE_PASCAL__APIController.seed_defaults, methods=["POST"])
            router.add_route("/export", __MODULE_PASCAL__APIController.export_async, methods=["POST"])

        self.admin_router.add_route("", __MODULE_PASCAL__WebController.index, methods=["GET"])
        self.admin_router.add_route("/", __MODULE_PASCAL__WebController.index, methods=["GET"])

        if getattr(self, "router", None):
            self.router.add_route("/", __MODULE_PASCAL__WebController.public_home, methods=["GET"])
            for lang in ("fr", "en"):
                self.router.add_route(f"/lg-{lang}/", __MODULE_PASCAL__WebController.public_home, methods=["GET"])

    def _register_navigation(self) -> None:
        perm_read = "__MODULE_SLUG__.__MODULE_ENTITY__s:read"
        self.register_navigation(
            id="__MODULE_SLUG___root",
            label="__MODULE_TITLE__",
            icon="name=workspace_premium&fill=white",
            url="/admin/__MODULE_SLUG__/#/list",
            priority=50,
            required_permission=perm_read,
            children=[
                {
                    "id": "__MODULE_SLUG___list",
                    "label": "__MODULE_TITLE__",
                    "icon": "name=list_alt&fill=white",
                    "url": "/admin/__MODULE_SLUG__/#/list",
                    "required_permission": perm_read,
                }
            ],
        )

    async def load(self) -> None:
        self.permissions = self._get_permissions()
        await self.run_dev_migrations()
        self._register_actions()
        self._register_error_tracking_hooks()
        self._register_routes()
        self._register_navigation()
        self.register_webSite(infos={
            "name": "__MODULE_TITLE__",
            "title": "__MODULE_TITLE__",
            "description": "__MODULE_DESCRIPTION__",
        })
        await self.integration_with_module("melodi_contacts", self._integrate_contacts)
        await self.integration_with_module("melodi_branches", self._integrate_branches)


module = __MODULE_PASCAL__Module()
