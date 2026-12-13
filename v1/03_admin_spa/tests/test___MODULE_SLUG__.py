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


class Test__MODULE_PASCAL__Crud(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.engine = create_async_engine("sqlite+aiosqlite:///:memory:")
        async with self.engine.begin() as conn:
            await conn.run_sync(__MODULE_ENTITY_PASCAL__Model.__table__.create)
        self.app = SimpleNamespace(db=_FakeDB(self.engine))
        self.mod = SimpleNamespace(name="__MODULE_SLUG__", app=self.app)
        self.svc = __MODULE_ENTITY_PASCAL__Service(self.mod)

    async def asyncTearDown(self):
        await self.engine.dispose()

    async def test_crud_and_duplicate_code_business_error(self):
        created = await self.svc.save_item({"code": "REF-01", "name": "Premier élément"})
        self.assertEqual(created["code"], "REF-01")

        listed = await self.svc.list_items(query="Premier")
        self.assertEqual(listed["total"], 1)

        with self.assertRaises(MelodiBusinessError):
            await self.svc.save_item({"code": "REF-01", "name": "Doublon"})

        updated = await self.svc.save_item({"code": "REF-01", "name": "Modifié"}, item_id=created["id"])
        self.assertEqual(updated["name"], "Modifié")

        self.assertTrue(await self.svc.delete_item(created["id"]))
        self.assertEqual((await self.svc.list_items())["total"], 0)


if __name__ == "__main__":
    unittest.main()
