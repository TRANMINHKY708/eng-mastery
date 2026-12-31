# ADR-0001: Local-First Architecture, Modular Monolith, and PostgreSQL Setup

- **Date:** 2026-12-29
- **Status:** Accepted (aligned with `00_FINAL_MASTER_SPECIFICATION.md` FINAL 1.0)

## Context
The host workstation provides:
- Python 3.11.0
- Node.js v24.13.0, pnpm 10.28.1
- PostgreSQL 17.0 (`E:\EDP\bin\psql.exe`, `initdb.exe`, `pg_ctl.exe`, `pg_dump.exe`, `pg_restore.exe`)
- System service `postgresql-x64-17` running on `127.0.0.1:5432` (password-protected)
- Docker is not installed.

## Decisions
1. **Stack locked per spec:** React + TypeScript + Vite + Tailwind CSS on frontend; Python 3.11 + Django + Django REST Framework on backend; PostgreSQL 17 as database; Modular Monolith structure directly at workspace root (`backend/`, `frontend/`, `docs/`, `scripts/`).
2. **Custom User Model before first migration:** `accounts.User` with UUID PK is defined and configured via `AUTH_USER_MODEL = "accounts.User"` before generating any migration.
3. **Local-first PostgreSQL developer experience:** Application connects via `DATABASE_URL` from `.env`. In addition to supporting any existing PostgreSQL 17 instance (port 5432), we provide `scripts/local_pg.ps1` using the installed PostgreSQL 17 binaries to run an isolated project-local PostgreSQL cluster in `.local_pg/` (port 5433, gitignored) so migrations, automated tests, and backup/restore verification work reliably with real PostgreSQL without requiring host admin credentials.
4. **No premature infrastructure:** No Redis, Celery, or Elasticsearch; database-backed Django models and management commands handle scheduling and reporting.

## Consequences
- Every test suite and migration runs against real PostgreSQL 17.
- Users can switch to their existing port-5432 PostgreSQL service anytime by updating `DATABASE_URL` in `.env`.
- Zero real secrets are ever stored in source control.
