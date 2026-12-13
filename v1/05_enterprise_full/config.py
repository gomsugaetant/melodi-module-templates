from __future__ import annotations

from core import get_prefix_table
from core.db.base_module_tables import BaseModuleTables

MODULE_NAME = "__MODULE_SLUG__"
MODULE_TITLE = "__MODULE_TITLE__"
PREFIX_TABLE = get_prefix_table(MODULE_NAME)


class __MODULE_PASCAL__Tables(BaseModuleTables):
    """Tables SQL dynamiquement préfixées pour __MODULE_SLUG__."""

    ITEMS = f"{PREFIX_TABLE}__MODULE_ENTITY__s"


class __MODULE_PASCAL__Config:
    DEFAULT_LIMIT = 50
    MAX_LIMIT = 200
    CACHE_TAG = f"{MODULE_NAME}.__MODULE_ENTITY__s"
