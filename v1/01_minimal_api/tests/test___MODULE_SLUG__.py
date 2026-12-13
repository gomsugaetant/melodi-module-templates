from __future__ import annotations

import json
import pathlib
import unittest

from modules.__MODULE_SLUG__.module import __MODULE_PASCAL__Module


class Test__MODULE_PASCAL__Minimal(unittest.TestCase):
    def test_manifest_and_permissions(self):
        mod_dir = pathlib.Path(__file__).resolve().parent.parent
        infos = json.loads((mod_dir / "infos.json").read_text(encoding="utf-8"))
        self.assertEqual(infos["name"], "__MODULE_SLUG__")
        self.assertTrue((mod_dir / "langs" / "fr" / "messages.json").exists())
        self.assertTrue((mod_dir / "langs" / "en" / "messages.json").exists())

        mod = __MODULE_PASCAL__Module()
        perms = mod._get_permissions()
        self.assertTrue(any(p.name == "access:read" for p in perms))


if __name__ == "__main__":
    unittest.main()
