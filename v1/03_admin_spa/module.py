from __future__ import annotations

from core.module import ApplicationModule, Permission
from modules.__MODULE_SLUG__.controllers import __MODULE_PASCAL__APIController, __MODULE_PASCAL__WebController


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

    def _register_routes(self) -> None:
        for router in (self.api_router, self.api_admin_router):
            router.add_route("/__MODULE_ENTITY__s", __MODULE_PASCAL__APIController.list_items, methods=["GET"])
            router.add_route("/__MODULE_ENTITY__s", __MODULE_PASCAL__APIController.save_item, methods=["POST"])
            router.add_route("/__MODULE_ENTITY__s/<item_id>", __MODULE_PASCAL__APIController.get_item, methods=["GET"])
            router.add_route("/__MODULE_ENTITY__s/<item_id>", __MODULE_PASCAL__APIController.save_item, methods=["PUT"])
            router.add_route("/__MODULE_ENTITY__s/<item_id>", __MODULE_PASCAL__APIController.delete_item, methods=["DELETE"])

        self.admin_router.add_route("", __MODULE_PASCAL__WebController.index, methods=["GET"])
        self.admin_router.add_route("/", __MODULE_PASCAL__WebController.index, methods=["GET"])

    def _register_navigation(self) -> None:
        perm_read = "__MODULE_SLUG__.__MODULE_ENTITY__s:read"
        self.register_navigation(
            id="__MODULE_SLUG___root",
            label="__MODULE_TITLE__",
            icon="name=extension&fill=white",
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
        self._register_routes()
        self._register_navigation()


module = __MODULE_PASCAL__Module()
