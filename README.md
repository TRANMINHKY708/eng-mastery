# English Mastery

Personal, multi-user-ready English learning web application spanning **Pre-A1 → A1 → A2 → B1 → B2 → C1 → C2** across all 8 domains (**Grammar, Vocabulary, Pronunciation, Listening, Speaking, Reading, Writing, Communication & Pragmatics**).

## Architecture & Stack
- **Backend:** Python 3.11+, Django 5, Django REST Framework, PostgreSQL 17 (Modular Monolith)
- **Frontend:** React 19, TypeScript, Vite, Tailwind CSS, shadcn-style accessible UI components
- **Auth:** Django Session Authentication + HttpOnly cookies + CSRF protection (no localStorage tokens)
- **AI Tutor:** Optional module, disabled by default; all core learning, objective grading, mastery, and review run without AI.

## Quick Start (Local-First)

### 1. Environment
Copy `.env.example` to `.env` and adjust `DJANGO_SECRET_KEY` and `DATABASE_URL` if needed.

### 2. PostgreSQL
Either point `DATABASE_URL` to your system PostgreSQL 17 instance, or start the isolated project-local PostgreSQL cluster on port `5433`:
```powershell
powershell -ExecutionPolicy Bypass -File scripts\local_pg.ps1 -Action init
```

### 3. Backend
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py publish_full_curriculum
python manage.py import_cefr_open_vocab --download
python manage.py runserver 8000
```

### 4. Frontend (Web & PWA)
**Linux / macOS:**
```bash
# Run Web connected to local Django backend
./scripts/dev_web.sh

# Or run Web 100% Standalone Offline (no backend/Postgres needed!)
./scripts/dev_web.sh --offline

# Lint, typecheck, test, and build production Web/PWA bundle
./scripts/build_web.sh
```

**Windows:**
```powershell
cd frontend
pnpm install
pnpm dev
```
Open http://localhost:5173

### 5. Export Android App (APK)
**Linux:**
```bash
./scripts/build_android_apk.sh
# Output: builds/EnglishMastery-v1.1.0-offline.apk
```
**Windows:**
```powershell
powershell -ExecutionPolicy Bypass -File scripts\build_android_apk.ps1
```

## Testing
- Backend: `cd backend && .\.venv\Scripts\pytest`
- Frontend: `cd frontend && pnpm lint && pnpm typecheck && pnpm test && pnpm build`
- E2E: `cd frontend && pnpm playwright test`

## Specification & Documentation
- Specification baseline: `English_Mastery_FINAL/00_FINAL_MASTER_SPECIFICATION.md`
- Repository map: `docs/REPO_MAP.md`
- Implementation status: `docs/IMPLEMENTATION_STATUS.md`
- Changelog: `docs/CHANGELOG.md`
