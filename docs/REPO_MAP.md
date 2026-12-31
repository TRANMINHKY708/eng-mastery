# Repository Map — English Mastery

## Preserved Specification Package
- `English_Mastery_FINAL/` — Original FINAL 1.0 specification documents (preserved untouched as Single Source of Truth).

## Application Layout
- `backend/` — Django + DRF modular monolith
  - `config/` — Django settings, URLs, WSGI/ASGI
  - `apps/common/` — Shared UUID base models, error handler, pagination, audit logging, role permission helpers
  - `apps/accounts/` — Custom `User`, `LearnerProfile`, `UserPreference`, `ConsentRecord`, `RoleAssignment`, privacy export/delete
  - `apps/curriculum/` — `CEFRBand`, `Domain`, `Competency`, `Topic`, mappings, `Prerequisite`, `Module`, `Lesson`, `LessonVersion`, `LessonBlock`, `LessonObjective`
  - `apps/content/` — `ContentReview`, `PublicationEvent`, lesson validation & publishing workflow, coverage/quality reports
  - `apps/media/` — `Resource`, `MediaAsset`, `Transcript`, storage adapter, upload validation
  - `apps/exercises/` — `Exercise`, `Question`, `Rubric`, `RubricCriterion`, schema validators, deterministic server-side grader
  - `apps/learning/` — `LearningPath`, `PathItem`, `LessonProgress`, `SectionProgress`, `ExerciseAttempt`, `AnswerResponse`, `WritingSubmission`, `WritingRevision`, `SpeakingSubmission`, `LearnerNote`, `Bookmark`
  - `apps/vocabulary/` — `LexicalEntry`, `LexicalSense`, `LexicalExample`, `PronunciationVariant`, `Collocation`, `LexicalRelation`, `WordFamily`, `LearnerLexicalState`, `LexicalReviewEvent`
  - `apps/review/` — `ReviewItem`, `ReviewEvent`, deterministic spaced-repetition scheduler
  - `apps/assessment/` — `AssessmentBlueprint`, `AssessmentBlueprintItem`, `AssessmentSession`, `AssessmentResponse`, `SkillEvidence`, `MasterySnapshot`, `LevelEstimate`
  - `apps/analytics/` — Dashboard read models, per-skill evidence summaries, weak areas, coverage summaries
  - `apps/ai_tutor/` — Optional provider abstraction, config, rate limit, prompt injection guard, request logging
  - `tests/` — Cross-app integration & API tests
- `frontend/` — React + TypeScript + Vite + Tailwind CSS + shadcn-style UI primitives
  - `src/app/` — Router, Auth/I18n/Query providers, responsive AppShell
  - `src/features/` — Domain feature modules (`auth`, `onboarding`, `dashboard`, `learning-path`, `curriculum`, `lesson-player`, `exercises`, `vocabulary`, `listening`, `speaking`, `reading`, `writing`, `pronunciation`, `communication`, `review`, `assessments`, `progress`, `settings`, `admin-content`)
  - `src/shared/` — Typed API client with CSRF handling, UI primitives, i18n helper (VI/EN), hooks, types
- `docs/` — Architecture Decision Records (`ADR/`), `REPO_MAP.md`, `IMPLEMENTATION_STATUS.md`, `CHANGELOG.md`, operations guides
- `scripts/` — Local PostgreSQL cluster helper, backup/restore scripts
- `media/` — Local media runtime directory (gitignored)

## Specification Cross-Reference Note
- `00_FINAL_MASTER_SPECIFICATION.md` Section 13 refers to `06_API_SPECIFICATION.md`; the actual API specification file in `English_Mastery_FINAL/` is `05_API_SPECIFICATION.md`.
