# Operations, Backup & Restore Guide — English Mastery

## 1. Local-First Runtime Setup
1. Copy `.env.example` to `.env` and set a strong `DJANGO_SECRET_KEY`.
2. Start PostgreSQL:
   - **Option A (Project-local PostgreSQL 17 on port 5433):**
     ```powershell
     powershell -ExecutionPolicy Bypass -File scripts\local_pg.ps1 -Action init
     ```
   - **Option B (System PostgreSQL 17 on port 5432):** Create database `english_mastery` and update `DATABASE_URL` in `.env`.
3. Backend setup & seed:
   ```powershell
   cd backend
   .\.venv\Scripts\python.exe manage.py migrate
   .\.venv\Scripts\python.exe manage.py seed_curriculum
   .\.venv\Scripts\python.exe manage.py seed_exercises
   .\.venv\Scripts\python.exe manage.py seed_vocabulary
   .\.venv\Scripts\python.exe manage.py seed_assessments
   .\.venv\Scripts\python.exe manage.py createsuperuser
   .\.venv\Scripts\python.exe manage.py runserver 8000
   ```
4. Frontend dev server:
   ```powershell
   cd frontend
   pnpm dev
   ```
   Open http://localhost:5173

## 2. Backup & Restore
Database backups use PostgreSQL custom format (`pg_dump -Fc`):
```powershell
# Create backup
powershell -ExecutionPolicy Bypass -File scripts\backup_restore.ps1 -Action backup

# Verify end-to-end backup + restore into a clean database
powershell -ExecutionPolicy Bypass -File scripts\backup_restore.ps1 -Action verify
```
Media files live under `MEDIA_ROOT` (`./media/` by default, outside source code). Archive `media/` alongside database dumps, and encrypt archives containing learner data before storing off-machine.

## 3. Production Security Checklist
- Set `DJANGO_DEBUG=false` and a unique 50+ char `DJANGO_SECRET_KEY`.
- Serve strictly over HTTPS and set `SESSION_COOKIE_SECURE=true`, `CSRF_COOKIE_SECURE=true`.
- Restrict `DJANGO_ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`, and `CSRF_TRUSTED_ORIGINS`.
- Keep `AI_API_KEY` strictly server-side in environment variables; never expose secrets in Vite (`VITE_*`) variables.
- Monitor `/api/v1/health/` for database connectivity and review `/api/v1/admin/audit-events/` for privileged actions.
