# MELODI Module Templates (`v1`)

Dépôt officiel des **squelettes préconfigurés** pour créer rapidement un module autonome **MELODI ERP** via la CLI (`scripts/create_module.py`).

Tous les templates respectent les standards non-négociables de MELODI ERP :
- Architecture modulaire découplée (`<editeur>_<nom>`, zéro import inter-modules, `VirtualFK` + `before_delete`, `integration_with_module`).
- Backend 100 % asynchrone (`Quart`, `SQLAlchemy async`, `get_read_session()` compatible Read Replica & PgBouncer).
- Frontend **TypeScript (`.ts`) + SCSS (`.scss`) Mobile-First**, MelodiJS (Options API, `[[ ]]`), Design System `.ds-*` + grille Bootstrap, zéro FOUC.
- Internationalisation immédiate (`langs/fr/` et `langs/en/`), permissions RBAC obligatoires, cache backend/frontend, et Bug Tracking universel (`MelodiError`, `app.error_tracker`, `window.melodi.errorTracker`).

---

## Catalogue des Templates (`v1/`)

| Niveau | ID Template | Nom | Idéal pour |
| :---: | :--- | :--- | :--- |
| **1** | [`01_minimal_api`](v1/01_minimal_api/README.md) | **Minimal API & RBAC** | Micro-module API, connecteur léger, utilitaire sans base de données ni UI |
| **2** | [`02_crud_api_db`](v1/02_crud_api_db/README.md) | **CRUD API & Base de Données** | Module de base / référentiel de données réutilisable (SQL, cache, VirtualFK) |
| **3** | [`03_admin_spa`](v1/03_admin_spa/README.md) | **Admin SPA (MelodiJS + TS/SCSS)** | Module ERP standard complet avec interface d'administration SPA Mobile-First |
| **4** | [`04_business_integrated`](v1/04_business_integrated/README.md) | **Métier Orchestrateur & Inter-Modules** | Module métier vertical intégrant d'autres modules (`integration_with_module`, `app.storage`, hooks) |
| **5** | [`05_enterprise_full`](v1/05_enterprise_full/README.md) | **Fullstack Enterprise** | Application complète : Admin SPA + Portail Public i18n + Tâches Async + Cache + Stockage + Hooks + Seeder |

---

## Placeholders remplacés par la CLI

La CLI remplace automatiquement ces marqueurs dans les **noms de fichiers/dossiers** et dans le **contenu** :

| Placeholder | Exemple (`acme_inventory`) |
| :--- | :--- |
| `__MODULE_SLUG__` | `acme_inventory` |
| `__MODULE_PASCAL__` | `AcmeInventory` |
| `__MODULE_UPPER__` | `ACME_INVENTORY` |
| `__MODULE_TITLE__` | `Acme Inventory` |
| `__MODULE_AUTHOR__` | `ACME` |
| `__MODULE_DESCRIPTION__` | `Description du module` |
| `__MODULE_ENTITY__` | `item` |
| `__MODULE_ENTITY_PASCAL__` | `Item` |
