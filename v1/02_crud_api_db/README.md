# Niveau 2 — `02_crud_api_db` (CRUD API & Base de Données)

## À quoi sert ce template ?
Squelette API-First complet avec persistance PostgreSQL/SQLite asynchrone, idéal pour :
- un **module de base** ou **référentiel de données** réutilisable par d'autres modules ;
- une **brique backend métier** consommée par une app mobile, une API externe ou d'autres modules MELODI.

## Fonctionnalités MELODI incluses
- Tables SQL dynamiquement préfixées via `BaseModuleTables` (`config.py`)
- Modèle SQLAlchemy async (`models/__MODULE_ENTITY___model.py`)
- Repository asynchrone utilisant `get_read_session()` (compatible **Read Replica** & **PgBouncer**)
- Service CRUD asynchrone avec :
  - Validation métier via `MelodiBusinessError` (`reportable=False`)
  - Filter Hook transactionnel `__MODULE_SLUG__.__MODULE_ENTITY__.before_delete` (intégrité `VirtualFK`)
- Contrôleur REST avec `@require_permission`, `@cache_response` (`ETag`/`304`) et `@invalidate_cache`
- Tests unitaires async sur SQLite en mémoire (`tests/test___MODULE_SLUG__.py`)

## Quand choisir un niveau supérieur ?
- Besoin d'une interface d'administration SPA MelodiJS (TypeScript/SCSS) → niveau 3 (`03_admin_spa`).
