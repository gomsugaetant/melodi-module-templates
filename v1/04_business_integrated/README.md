# Niveau 4 — `04_business_integrated` (Métier Orchestrateur & Inter-Modules)

## À quoi sert ce template ?
Squelette conçu pour un **module métier vertical** qui orchestre plusieurs modules de base de façon **100 % découplée**, idéal pour :
- relier des entités métier à des contacts (`melodi_contacts`) ou agences (`melodi_branches`) via **VirtualFK** ;
- exposer des **Actions, Filters et Events** documentés (`contracts.py`) pour d'autres modules ;
- stocker des pièces jointes via `app.storage` sans jamais écrire directement sur le disque local ;
- personnaliser le **Bug Tracking universel** via les hooks natifs du Core.

## Fonctionnalités MELODI incluses
- **Tout le niveau 3** (SQL préfixé, Read Replica, CRUD, Cache HTTP/SWR, Admin SPA MelodiJS TS/SCSS, RBAC, i18n).
- **`contracts.py`** : contrats de payloads documentés (Actions, Filters, Events).
- **Intégration découplée** : `await self.integration_with_module("melodi_contacts", ...)` + `register_virtual_fk(...)` (`RESTRICT` / `SET_NULL`).
- **Actions & Events** : `__MODULE_SLUG__.__MODULE_ENTITY__s.list`, `__MODULE_SLUG__.__MODULE_ENTITY__s.get`, `__MODULE_SLUG__.__MODULE_ENTITY__s.save` + notification d'événements `saved` / `deleted`.
- **Stockage Core (`app.storage`)** : service prêt pour sauvegarder/lire/supprimer des fichiers attachés.
- **Hooks Bug Tracking** : `error_tracker.collect_context` et `error_tracker.captured.__MODULE_SLUG__`.
