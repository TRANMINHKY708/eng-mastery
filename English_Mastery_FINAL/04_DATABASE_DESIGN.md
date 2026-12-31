# DATABASE DESIGN — ENGLISH MASTERY

## 1. Conventions
PostgreSQL, Django ORM, UUID PK, UTC `created_at`/`updated_at`, explicit indexes, constraints, deliberate deletion policy. Use JSONB only for validated type-specific payloads/configuration, not as a substitute for relational modelling.

## 2. Core entities
### Accounts
- `User`: UUID, email/username unique, password hash, is_active, date_joined.
- `LearnerProfile`: user OneToOne, display_name, native_language, target_variant, timezone, daily_goal_minutes, onboarding_status.
- `UserPreference`: user, UI_language, explanation_language, audio_settings, accessibility_settings.
- `ConsentRecord`: user, consent_type, version, granted_at, revoked_at, metadata.
- `RoleAssignment`: user, role enum, created_at. Enforce admin permissions.

### Curriculum
- `CEFRBand`: code unique, name, sequence, descriptor_summary.
- `Domain`: code unique, name, description.
- `Competency`: code unique, domain FK, level FK nullable, title, description.
- `Topic`: stable code unique, primary_domain FK, title, description, status.
- `TopicLevelMapping`: topic FK, band FK, rationale, is_primary; unique(topic, band).
- `TopicDomainMapping`: topic FK, domain FK; unique(topic, domain).
- `LearningObjective`: code unique, topic FK, statement, observable_evidence, sequence.
- `Prerequisite`: source_topic FK, target_topic FK, rationale; unique pair; prevent self-reference and cycles in service.
- `Module`: code unique, band FK, title, description, sequence.
- `ModuleTopic`: module FK, topic FK, sequence; unique(module, topic).
- `Lesson`: stable code unique, topic FK, module FK nullable, estimated_minutes, status.
- `LessonVersion`: lesson FK, version_number, title, summary, language_policy, status, author FK, reviewer FK nullable, published_at; unique(lesson, version_number).
- `LessonBlock`: lesson_version FK, block_type, sequence, content JSONB validated by block schema, optional resource FK.
- `LessonObjective`: lesson_version FK, objective FK; unique pair.

### Content and media
- `Resource`: UUID, resource_type, title, creator, source_url, license_type, rights_note, attribution, language, level, metadata, status.
- `MediaAsset`: resource FK, storage_key, mime_type, size_bytes, duration_seconds, checksum, status.
- `Transcript`: resource FK, language, text, timestamped_segments JSONB, version.
- `ContentReview`: lesson_version FK, reviewer FK, decision, comments, checklist JSONB, reviewed_at.
- `PublicationEvent`: lesson_version FK, actor FK, action, timestamp, metadata.

### Exercises
- `Exercise`: stable code, lesson_version FK, exercise_type, title, instructions, sequence, payload_schema_version, payload JSONB, scoring_config JSONB, status.
- `Question`: exercise FK, sequence, question_type, prompt, payload JSONB, answer_key JSONB server-only, points, explanation.
- `Rubric`: code, skill, level, version, status.
- `RubricCriterion`: rubric FK, code, description, weight, descriptors JSONB.
- `AssessmentBlueprint`: code, assessment_type, level FK nullable, version, config JSONB, status.
- `AssessmentBlueprintItem`: blueprint FK, exercise/question FK, sequence, weight, skill, objective FK nullable.

### Learner activity
- `LearningPath`: user FK, path_type, starting_band FK, status, created_at.
- `PathItem`: path FK, module FK/lesson FK, sequence, state, unlock_reason.
- `LessonProgress`: user FK, lesson FK, lesson_version FK, status, started_at, completed_at, last_position JSONB; unique(user, lesson, lesson_version).
- `SectionProgress`: user FK, lesson_version FK, block FK, state, completed_at.
- `ExerciseAttempt`: user FK, exercise FK, lesson_version FK, attempt_number, status, started_at, submitted_at, score, max_score, grader_version, rubric FK nullable, feedback JSONB; preserve every attempt.
- `AnswerResponse`: attempt FK, question FK, response JSONB, awarded_points, is_correct nullable, feedback JSONB.
- `WritingSubmission`: user FK, exercise FK, original_text, submitted_at, rubric FK, review_status; immutable.
- `WritingRevision`: submission FK, revision_number, text, created_at, feedback JSONB.
- `SpeakingSubmission`: user FK, exercise FK, media_asset FK, consent_record FK, transcript nullable, review_status, rubric FK.
- `LearnerNote`: user FK, target_type/target_id, body, created_at.
- `Bookmark`: user FK, target_type/target_id, created_at.

### Vocabulary
- `LexicalEntry`: lemma, normalized_lemma, language, frequency_band, source, status.
- `LexicalSense`: entry FK, sense_number, part_of_speech, definition_en, gloss_vi, level FK, register, usage_note.
- `LexicalExample`: sense FK, sentence, translation_vi, source, status.
- `PronunciationVariant`: sense/entry FK, accent, IPA, audio_resource FK nullable.
- `Collocation`: head sense FK, phrase, pattern, meaning, level.
- `LexicalRelation`: source_sense FK, target_sense FK, relation_type.
- `WordFamily`: root entry FK, member entry FK, relation_type.
- `LearnerLexicalState`: user FK, sense FK, state, mastery fields, next_review_at; unique(user, sense).
- `LexicalReviewEvent`: state FK, response, difficulty, interval_before/after, reviewed_at.

### Review and assessment
- `ReviewItem`: user FK, item_type, item_id, due_at, interval_days, ease_factor, lapse_count, scheduler_version, status.
- `ReviewEvent`: review_item FK, response, duration_seconds, reviewed_at, outcome.
- `AssessmentSession`: user FK, blueprint FK, status, started_at, submitted_at, score, result_summary JSONB.
- `AssessmentResponse`: session FK, item FK, response JSONB, score, feedback JSONB.
- `SkillEvidence`: user FK, skill/domain, level FK, objective FK nullable, source_type, source_id, score, rubric_version, evidence_at.
- `MasterySnapshot`: user FK, objective FK, model_version, R/U/A/T, score, status, evidence_count, calculated_at.
- `LevelEstimate`: user FK, band FK, skill, estimate, confidence, evidence_count, model_version, calculated_at.

### AI and audit
- `AIProviderConfig`: provider, enabled, secret_reference (never raw secret), model, limits.
- `AITutorRequest`: user FK, provider/model, prompt_version, context_refs, status, latency_ms, token_usage, created_at; learner text minimized.
- `AuditEvent`: actor FK nullable, action, object_type, object_id, metadata, created_at.

## 3. Constraints and indexes
- Unique stable codes and version pairs.
- Unique user-object progress rows where applicable.
- Check score ranges, positive duration/size, valid sequence and weights.
- Index foreign keys used in joins; `(user, due_at)` for review; `(user, created_at)` for attempts; `(band, domain, status)` for curriculum queries; normalized lexical lemma and search fields.
- Use PostgreSQL full-text search/trigram only after validating query needs.
- Prevent prerequisite cycles in transactional service; test cycle detection.
- `PROTECT` published lesson versions and referenced content; `CASCADE` transient child rows only when parent deletion is safe; prefer soft archive for curriculum and content.
- Never cascade-delete submitted attempts or publication history.

## 4. Data model rules
- Content versions immutable after publish.
- Attempt references exact lesson/exercise/rubric version.
- Answer keys never serialized to learner API before submission.
- Learner data always user-scoped.
- JSONB payloads validated by explicit schema version.
- Use generic target references only for notes/bookmarks if necessary; core learning relations should use explicit FKs.
