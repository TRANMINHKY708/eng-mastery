# Implementation Status — English Mastery

| Phase | Scope | Status | Evidence |
|---|---|---|---|
| Phase 0 | Baseline, repo map, docs, ADR, env, local PG setup | Done | Git repo, `docs/REPO_MAP.md`, `ADR-0001`, `.env.example`, `scripts/local_pg.ps1` |
| Phase 1 | Foundation, auth, profile, preferences, roles, app shell | Done | Session+CSRF auth, privacy consents/export/delete, 5/5 backend auth tests, frontend auth tests |
| Phase 2 | Curriculum catalog (7 bands x 8 domains) & Content Studio | Done | 7 bands, 8 domains, 141 topics, 291 objectives, cycle detection, immutable versions, coverage report |
| Phase 3 | Lesson player & Exercise engine | Done | Bilingual block renderer, all objective grading types, zero answer-key leakage, immutable attempts, save/resume |
| Phase 4 | Vocabulary knowledge base & Flashcard trainer | Done | Multi-sense entries, US/UK IPA, collocations, word families, 5 flashcard modes, spaced state |
| Phase 5 | Learning path, mastery model & Review scheduler | Done | Prerequisite-aware paths, versioned mastery `M=0.15R+0.25U+0.35A+0.25T`, deterministic scheduler |
| Phase 6 | Listening, Reading & Writing workflows | Done | Gated listening transcript, annotated reading, autosaved writing drafts, immutable snapshots & revisions |
| Phase 7 | Speaking, Pronunciation & Communication workflows | Done | Consent-gated recording + safe delete + mic fallback, IPA minimal pairs, pragmatic scenarios |
| Phase 8 | Diagnostic placement & Assessment engine | Done | `DIAGNOSTIC-PLACEMENT-V1` blueprint, per-skill placement estimates with confidence & limitations |
| Phase 9 | Dashboard & Progress analytics | Done | Evidence-backed dashboard, 8-domain snapshot, weak areas, truthful coverage, no fake fluency % |
| Phase 10 | Optional AI Tutor integration | Done | Disabled by default, graceful 503 fallback, prompt-injection guard, server-side config only |
| Phase 11 | Hardening, Backup/Restore, Quality Gates & Release | Done | OpenAPI schema check, ruff lint, 19/19 pytest, Vitest + build, verified PostgreSQL dump & clean restore |

## Content Coverage Truthfulness Notice
- **Curriculum Catalog & Published Lessons (100% 7×8 Matrix Covered + Full Grammar Syllabus):** All **7 CEFR bands (Pre-A1 → C2) × 8 domains (56/56 matrix cells, 141 topics, 291 measurable learning objectives)** now have original, Lesson-Definition-of-Done-validated, reviewed, approved, and **`PUBLISHED`** lessons (`python manage.py publish_full_curriculum`), including a dedicated **92-lesson Pre-A1 → C2 Grammar syllabus** (`Pre-A1: 6`, `A1: 15`, `A2: 16`, `B1: 17`, `B2: 15`, `C1: 13`, `C2: 10`).
- **Exercises, Skill Studios, Vocabulary & Assessments:** **176 published exercises** and **245 server-graded questions** across all 141 lessons + all 6 Skill Studios (Listening, Reading, Writing, Speaking, Pronunciation, Communication spanning Pre-A1 → C2), **8,739 lexical entries / 9,868 senses / 16,546 US & UK IPA pronunciations / 9,581 example sentences** spanning Pre-A1 → C2 (424 originally authored curriculum entries + full open-licensed CEFR-J v1.5 A1–B2, Octanove C1–C2 CC BY-SA 4.0, IPA-Dict MIT, and Skypedia EN–VI CC BY-SA 4.0 — full attribution in `docs/ATTRIBUTION_AND_LICENSES.md`), plus **8 assessment blueprints** (Diagnostic Placement + 7 multi-domain level assessments Pre-A1 → C2).
- **Ongoing Expansion:** Additional lessons, audio studio recordings, and domain-specific vocabulary entries can be authored, reviewed, and published continuously through the Admin Content Studio without schema changes.
