from __future__ import annotations

from core.module import ApplicationModule, Permission
from modules.__MODULE_SLUG__.controllers import __MODULE_PASCAL__APIController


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

    async def load(self) -> None:
        self.permissions = self._get_permissions()
        await self.run_dev_migrations()
        self._register_routes()


module = __MODULE_PASCAL__Module()
