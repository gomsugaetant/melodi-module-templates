"""
Contrats publics (Actions, Filters, Events) exposés par __MODULE_SLUG__.
Tout module externe doit s'appuyer sur ces constantes et payloads sans import direct de modèles.
"""
from __future__ import annotations

MODULE_SLUG = "__MODULE_SLUG__"

# Actions exposées sur le namespace "__MODULE_SLUG__"
ACTION_LIST = "__MODULE_ENTITY__s.list"
ACTION_GET = "__MODULE_ENTITY__s.get"
ACTION_SAVE = "__MODULE_ENTITY__s.save"

# Filters déclenchés par __MODULE_SLUG__
FILTER_BEFORE_DELETE = f"{MODULE_SLUG}.__MODULE_ENTITY__.before_delete"

# Events émis par __MODULE_SLUG__
EVENT_SAVED = "__MODULE_ENTITY__.saved"
EVENT_DELETED = "__MODULE_ENTITY__.deleted"
