from __future__ import annotations

from core.module import ApplicationModule, Permission
from modules.__MODULE_SLUG__.controllers import __MODULE_PASCAL__APIController


class __MODULE_PASCAL__Module(ApplicationModule):
    """__MODULE_DESCRIPTION__"""

    def __init__(self) -> None:
        super().__init__(name="__MODULE_SLUG__", router_name="__MODULE_SLUG__")

    def _get_permissions(self) -> list[Permission]:
        return [
            Permission(self, "access:read", description="Consulter les endpoints de __MODULE_TITLE__"),
        ]

    def _register_routes(self) -> None:
        for router in (self.api_router, self.api_admin_router):
            router.add_route("/ping", __MODULE_PASCAL__APIController.ping, methods=["GET"])
            router.add_route("/info", __MODULE_PASCAL__APIController.info, methods=["GET"])

    async def load(self) -> None:
        self.permissions = self._get_permissions()
        self._register_routes()


module = __MODULE_PASCAL__Module()
