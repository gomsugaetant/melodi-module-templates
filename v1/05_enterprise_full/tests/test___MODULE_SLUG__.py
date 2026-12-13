from __future__ import annotations

import unittest
from contextlib import asynccontextmanager
from types import SimpleNamespace

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from core.error_tracking import MelodiBusinessError
from modules.__MODULE_SLUG__.models import __MODULE_ENTITY_PASCAL__Model
from modules.__MODULE_SLUG__.services import __MODULE_ENTITY_PASCAL__Service


class _FakeDB:
    def __init__(self, engine):
        self._sm = async_sessionmaker(engine, expire_on_commit=False)

    @asynccontextmanager
    async def get_session(self, read_only: bool = False):
        async with self._sm() as session:
            yield session

    def get_read_session(self):
        return self.get_session(read_only=True)


class Test__MODULE_PASCAL__Enterprise(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.engine = create_async_engine("sqlite+aiosqlite:///:memory:")
        async with self.engine.begin() as conn:
            await conn.run_sync(__MODULE_ENTITY_PASCAL__Model.__table__.create)
        self.app = SimpleNamespace(db=_FakeDB(self.engine), storage=None, error_tracker=None)
        self.veto_delete = False

        async def _exec_filter(hook_name, payload):
            if self.veto_delete and hook_name.endswith(".before_delete"):
                payload["allowed"] = False
                payload["reason"] = "Référencé par un module tiers"
            return payload

        async def _notify(event_name, data):
            self.events.append((event_name, data))

        self.events = []
        self.mod = SimpleNamespace(
            name="__MODULE_SLUG__",
            app=self.app,
            execute_filter=_exec_filter,
            notify_event_listener=_notify,
        )
        self.svc = __MODULE_ENTITY_PASCAL__Service(self.mod)

    async def asyncTearDown(self):
        await self.engine.dispose()

    async def test_crud_events_and_before_delete_veto(self):
        created = await self.svc.save_item({"code": "ENT-01", "name": "Élément Enterprise", "contact_id": "c-1"})
        self.assertEqual(created["contact_id"], "c-1")
        self.assertEqual(len(self.events), 1)

        # Veto VirtualFK sur before_delete
        self.veto_delete = True
        with self.assertRaises(MelodiBusinessError):
            await self.svc.delete_item(created["id"])

        # Suppression autorisée ensuite
        self.veto_delete = False
        self.assertTrue(await self.svc.delete_item(created["id"]))
        self.assertEqual((await self.svc.list_items())["total"], 0)


if __name__ == "__main__":
    unittest.main()
