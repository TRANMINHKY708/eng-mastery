# IMPLEMENTATION ROADMAP — END-TO-END

## Operating instruction
The owner is providing the complete target design in one handoff. Do not interpret the phase structure as a request to stop after documentation. Inspect the repository, preserve existing work, then execute the roadmap sequentially until all acceptance criteria pass. Work in bounded phases and report evidence after each phase. Continue automatically when no blocker exists.

## Phase 0 — Baseline and project setup
- Inspect repository and current environment.
- Map existing code to target architecture.
- Create docs and ADR log.
- Configure env, local setup, database connection.
- Define custom user model before first migration.
- No destructive rewrite.
Acceptance: clean setup and documented repo map.

## Phase 1 — Foundation, auth and app shell
- Django/DRF, React/Vite, PostgreSQL.
- Session auth + CSRF.
- Profile/preferences/roles.
- Shared API client, routing, responsive shell.
- Basic tests.
Acceptance: register/login/logout, authenticated app, role guards, clean migrations.

## Phase 2 — Curriculum and content studio
- Bands/domains/competencies/topics/mappings/prerequisites/modules/lessons.
- Topic decomposition and coverage matrix import.
- Lesson version/block schema.
- Admin CRUD, preview, review/publish, audit.
Acceptance: draft invisible, published visible, version immutable, prerequisite cycles blocked.

## Phase 3 — Lesson player and exercise engine
- Bilingual block renderer.
- All objective question types and schemas.
- Attempts, answer responses, grading and explanations.
- Save/resume and completion.
Acceptance: full learner lesson journey and no answer leakage.

## Phase 4 — Vocabulary knowledge base
- Entries/senses/IPA/audio/examples/collocations/relations.
- Search and filters.
- Flashcard modes and learner lexical state.
Acceptance: multi-sense word and review evidence persist.

## Phase 5 — Learning path, mastery and review
- Path generation and prerequisites.
- Completion/mastery separation.
- Mastery model and versioning.
- Review scheduler and queue.
- Dashboard progress APIs.
Acceptance: deterministic scheduler, explainable mastery and per-skill progress.

## Phase 6 — Listening, reading and writing
- Listening audio/transcript/tasks.
- Reading passage/tasks/evidence.
- Writing drafts/autosave/submission/revisions/rubrics.
Acceptance: each workflow works end-to-end and persists evidence.

## Phase 7 — Speaking, pronunciation and communication
- Recorder, consent, upload and delete.
- Pronunciation activities and self-review.
- Communication scenarios and pragmatic rubrics.
Acceptance: permission-denied fallback, consent and deletion work; no false pronunciation scoring.

## Phase 8 — Diagnostic and assessment
- Assessment blueprints, sessions, responses, scoring.
- Skill-specific placement and level estimate.
- Results and remediation.
Acceptance: assessment version/evidence stored; estimates labelled correctly.

## Phase 9 — Dashboard and analytics
- Continue learning, next action, review due, skill map, trends, coverage.
- Efficient query/read models.
Acceptance: metrics trace to evidence; no misleading fluency percentage.

## Phase 10 — Optional AI Tutor
- Provider adapter, configuration, rate limits, safety and context.
- AI status and unavailable fallback.
Acceptance: disabled/no key state works; AI cannot publish or expose answer keys.

## Phase 11 — Hardening and release
- Security, permissions, privacy, accessibility, responsive.
- Performance, indexes, pagination, media handling.
- Backup/restore and clean install.
- Full E2E suite, docs and changelog.
Acceptance: all final master criteria pass.

## Required phase report
- Phase and exact scope.
- Files/modules changed.
- Migrations and data impact.
- Commands actually run and results.
- Automated test count/pass/fail.
- Manual/visual QA evidence.
- Remaining defects and risk.
- Next phase started or blocker requiring owner input.

## Definition of done for project
All phases completed, all required content workflows operational, all acceptance checkboxes in master specification pass, and content coverage status honestly reported. If curriculum content is not fully authored, state exact missing coverage and do not call the curriculum fully complete.
