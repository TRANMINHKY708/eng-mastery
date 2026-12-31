# OPERATIONS, LOCAL SETUP & DEPLOYMENT

## 1. Local-first setup
- Python virtual environment for backend.
- PostgreSQL local service by default.
- Docker Compose optional for PostgreSQL and/or full stack.
- Frontend Vite dev server.
- Backend Django runserver.
- `.env.example` documents all required variables without real secrets.
- Provide seed command for demo curriculum and separate content import command.

## 2. Environment variables
Examples: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`, `DATABASE_URL`, `CORS_ALLOWED_ORIGINS`, `MEDIA_ROOT`, `MAX_UPLOAD_SIZE`, `AI_PROVIDER`, `AI_API_KEY`, `AI_MODEL`. Never commit real values.

## 3. Database lifecycle
- Custom User model defined before first migration.
- Migrations committed.
- Fresh install and upgrade path tested.
- Never edit applied migration history destructively.
- Seed data idempotent; distinguish reference seed from learner content.

## 4. Backup/restore
- Provide documented PostgreSQL dump and restore commands.
- Include media backup separately.
- Test restore into a clean database.
- Encrypt backup if it contains learner data.
- Retention policy configurable and documented.

## 5. Deployment
Local use first. Production deployment must use HTTPS, secure cookies, environment secrets, restricted hosts/CORS, static/media strategy, database backup, error monitoring and least privilege. Do not introduce paid services as mandatory dependencies.

## 6. Observability
Structured logs with request ID, no secrets or unnecessary learner content. Health endpoints for backend/database. Admin health/coverage report. Capture errors without exposing stack traces to learners.
