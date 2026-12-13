# Niveau 5 — `05_enterprise_full` (Fullstack Enterprise)

## À quoi sert ce template ?
Squelette **le plus complet** de l'écosystème MELODI, conçu pour un **produit majeur** combinant back-office d'administration, portail public multilingue, traitements lourds asynchrones et observabilité complète.

## Fonctionnalités MELODI incluses
- **Tout le niveau 4** : SQL préfixé (`BaseModuleTables`), `get_read_session()` (Read Replica / PgBouncer), CRUD, `VirtualFK` + `before_delete`, `integration_with_module`, `contracts.py`, Actions/Filters/Events, `app.storage`, Admin SPA MelodiJS (TypeScript/SCSS Mobile-First, SWR, `window.melodi.errorTracker`), RBAC, i18n FR/EN.
- **Portail Public localisé** : `register_webSite(...)`, routes `/lg-fr/` et `/lg-en/`, template public Mobile-First (`templates/public/home.html`).
- **Tâches d'arrière-plan (`app.task_manager`)** : endpoint `POST /api/__MODULE_SLUG__/export` qui lance un export asynchrone non bloquant.
- **Cache multi-niveaux** : `@cache_response` / `@invalidate_cache` + `app.cache.aremember(...)` (JSON strict) pour les statistiques agrégées.
- **Seeder de démo** : `POST /api/__MODULE_SLUG__/seed` + action `__MODULE_SLUG__.seed`.
- **Observabilité complète** : `error_tracker.collect_context` + écouteur ciblé `error_tracker.captured.__MODULE_SLUG__`.
- **Suite de tests complète** (`tests/test___MODULE_SLUG__.py`) : CRUD, veto `before_delete`, seeder, cache stats et permissions RBAC.
