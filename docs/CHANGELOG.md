# Changelog — English Mastery

All notable changes to this project will be documented in this file.

## [1.1.0] — 2026-12-31
### Fixed
- **Listening Studio Real Audio Playback:** Added `/listening/tasks/<id>/audio-script/` on both Django backend and offline engine so every CEFR listening task plays its own real speech script (US/UK accent + 0.75x/1x/1.25x speed) while keeping the visual transcript strictly gated until after first attempt submission.
- **Speaking Studio Offline Recording & Playback:** Routed audio uploads through `apiRequest` + IndexedDB (`offlineAudioStore.ts`) so Android APK & Web Offline recordings persist on-device with explicit consent, replay smoothly, and delete cleanly.
- **Offline Consent Revocation:** Fixed `granted: false` consent revocation handling in `offlineEngine.ts`.

### Added
- **Dual-Mode Web + Android Sync:** Runtime switcher in Settings (and one-click Offline entry on Login) between **Standalone Offline Mode** and **Backend Server API Mode** (with custom API URL), plus **Backup Export & Import/Restore JSON** (`merge` or `replace`) to transfer progress between Web and Android.
- **Skill Studios & Study Tools Upgrade:** Added Dark Mode (`Light / Dark / System`), global **Quick Dictionary Lookup** (`Ctrl+K` / header search + click-any-word lookup in Reading Studio), **Daily Study Goal & 7-Day Activity Tracker** (streak-free), **Pronunciation Minimal-Pair Ear-Training Quiz + Imitate & Compare**, and CEFR band filters + bilingual VI/EN UI across Listening, Speaking, Reading, Pronunciation, Communication, Dashboard, and Settings.
- **Mobile Native UX, PWA & Branded Assets:** Added Mobile Bottom Navigation Bar, safe-area insets, Android hardware Back button & StatusBar integration (`@capacitor/app`, `@capacitor/status-bar`), Web PWA (`manifest.webmanifest`, `sw.js`, install prompt), custom branded English Mastery icons & Android splash screens (`versionCode 2`, `v1.1.0`), and full Linux build scripts (`scripts/dev_web.sh`, `scripts/build_web.sh`, `scripts/build_android_apk.sh`).

## [1.0.0-baseline] — 2026-12-29
### Added
- **Phase 0:** Modular monolith layout (`backend/`, `frontend/`, `docs/`, `scripts/`), ADR-0001, `.env.example`, `docker-compose.yml`, local PostgreSQL 17 cluster helper.
- **Phase 1:** Custom UUID `User`, `LearnerProfile`, `UserPreference`, `ConsentRecord`, `RoleAssignment`, Session+CSRF authentication, privacy data export & account deletion, responsive bilingual (VI/EN) React+Tailwind AppShell.
- **Phase 2:** 7 CEFR bands × 8 domains schema, prerequisite cycle detection, immutable `LessonVersion`, validated `LessonBlock`, `Resource`/`MediaAsset`/`Transcript` rights metadata, review/approve/publish/unpublish workflow, truthful coverage & quality audit reports, `seed_curriculum` command (61 topics, 131 objectives, 0 empty cells).
- **Phase 3:** Bilingual Lesson Player, save/resume & notes, 18-type Exercise schema, server-side deterministic grader, zero answer-key leakage before submission, immutable attempts & full retake history, `seed_exercises` command.
- **Phase 4:** Multi-sense Vocabulary Knowledge Base (`LexicalEntry`, `LexicalSense`, `LexicalExample`, `PronunciationVariant`, `Collocation`, `LexicalRelation`, `WordFamily`, `LearnerLexicalState`, `LexicalReviewEvent`), search/filters, 5-mode Flashcard Trainer, `seed_vocabulary` command.
- **Phase 5:** Prerequisite-aware `LearningPath`, separate completion vs versioned mastery (`M = 0.15R + 0.25U + 0.35A + 0.25T`), deterministic spaced-repetition `ReviewItem`/`ReviewEvent` scheduler without missed-day penalties.
- **Phase 6:** Listening studio with post-attempt gated transcript, Reading workspace with vocabulary annotations, Writing workspace with debounced autosave, immutable submission snapshot, 6-criterion rubric, and versioned revisions.
- **Phase 7:** Speaking studio with explicit audio-storage consent gate, MediaRecorder capture, safe recording deletion, mic-denied text fallback (clearly excluded from speaking evidence), Pronunciation minimal-pair IPA lab, Communication & Pragmatics scenarios.
- **Phase 8:** Multi-skill Diagnostic Placement & Assessment engine (`seed_assessments`) reporting per-skill recommendations with confidence, evidence counts, and non-certification disclaimers.
- **Phase 9:** Evidence-backed Dashboard & Progress analytics across all 8 domains with truthful curriculum coverage.
- **Phase 10:** Optional AI Tutor module disabled by default, graceful 503 unavailable state, prompt-injection & answer-key extraction safeguards, rate limiting.
- **Phase 11:** Verified PostgreSQL `pg_dump`/`pg_restore` script (`scripts/backup_restore.ps1`), OpenAPI schema generation & validation, backend & frontend test suites, and operations guide.
- **Full Curriculum & Vocabulary Expansion (Pre-A1 → C2):** Published all 61/61 base lessons across 100% of the 7×8 matrix, 35 multi-level Skill Studio tasks, 8 Assessment Blueprints, and the full open-licensed A1–C2 Vocabulary Knowledge Base (**8,739 lexical entries / 9,868 senses / 16,546 US & UK IPAs / 9,581 examples**) linked directly into Lesson Player and band-filtered Flashcard Trainer with US/UK speech preview.
- **Full Pre-A1 → C2 Dedicated Grammar Syllabus Expansion:** Authored, DoD-validated, reviewed, approved, and published **80 additional dedicated Grammar lessons** (`publish_full_grammar`, also wired into `publish_full_curriculum`), expanding Grammar to **92 published lessons** across all 7 CEFR bands (`Pre-A1: 6`, `A1: 15`, `A2: 16`, `B1: 17`, `B2: 15`, `C1: 13`, `C2: 10`) for **141 total published lessons**, **291 objectives**, **176 exercises**, and **245 server-graded questions** with full acyclic prerequisite graph linking and raised API pagination cap (`max_page_size = 250`).
