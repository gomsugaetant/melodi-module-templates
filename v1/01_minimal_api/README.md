# Niveau 1 — `01_minimal_api` (Minimal API & RBAC)

## À quoi sert ce template ?
Squelette ultra-léger sans table SQL ni interface web, idéal pour :
- un **connecteur externe** ou un **webhook** ;
- un **micro-service interne** exposant quelques routes REST ;
- un **module utilitaire** léger à faible empreinte.

## Fonctionnalités MELODI incluses
- Manifest `infos.json` et nommage normalisé `__MODULE_SLUG__`
- Permissions RBAC (`__MODULE_SLUG__.access:read`) + `@require_permission`
- Routes REST sur `APIRouter` (`/api/__MODULE_SLUG__/ping`, `/api/__MODULE_SLUG__/info`)
- Gestion d'erreurs conforme (`MelodiBusinessError` + `app.error_tracker`)
- Traductions `langs/fr/messages.json` et `langs/en/messages.json`
- Tests unitaires prêts dans `tests/test___MODULE_SLUG__.py`

## Quand choisir un niveau supérieur ?
- Besoin de tables SQL et CRUD → passez au niveau 2 (`02_crud_api_db`).
- Besoin d'une interface d'administration SPA → passez au niveau 3 (`03_admin_spa`).
