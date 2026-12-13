# Niveau 3 — `03_admin_spa` (Admin SPA MelodiJS + TS/SCSS)

## À quoi sert ce template ?
Squelette standard pour un **module ERP complet avec back-office d'administration moderne**, idéal pour :
- gérer un domaine métier complet (liste, recherche debounced, création/édition, suppression) ;
- démarrer une **SPA MelodiJS** propre en **TypeScript strict (`.ts`)** et **SCSS Mobile-First (`.scss`)** sans partir de zéro.

## Fonctionnalités MELODI incluses
- **Tout le niveau 2** : SQL préfixé (`BaseModuleTables`), `get_read_session()`, CRUD, `@cache_response` / `@invalidate_cache`, `before_delete`, `MelodiBusinessError`, tests SQLite async.
- **SPA MelodiJS complète** :
  - Shell Jinja2 ultra-léger (`controllers/web.py` + `templates/spa/shell.html`) avec squelettes `.ds-skeleton-*` (zéro FOUC, zéro requête SQL dans le contrôleur web).
  - `static/spa/__MODULE_SLUG__/app.ts`, `store.ts` (`MelodiStore`), `types.ts`, `__MODULE_SLUG__.scss` (Mobile-First, variables `var(--ds-*)`).
  - Client API `window.melodi.api` + cache `stale-while-revalidate` (`invalidateTags` après mutation) + debounce 300ms sur la recherche.
  - Capture d'erreurs frontend via `window.melodi.errorTracker`.
- **Navigation Admin RBAC** : `register_navigation(...)` avec `required_permission` explicite sur l'entrée parente et les enfants.
- **i18n complet** FR/EN (`langs/fr/messages.json`, `langs/en/messages.json`).

## Après génération
Lancez `npm run build:check` pour compiler les fichiers `.ts` et `.scss` co-localisés.
