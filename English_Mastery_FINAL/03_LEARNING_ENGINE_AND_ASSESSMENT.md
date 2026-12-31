# LEARNING ENGINE, ASSESSMENT & MASTERY

## 1. Learning unit hierarchy
Band → Domain → Competency → Topic → Module → Lesson → Section → Block → Exercise. Learning objectives attach to topic/lesson and are the atomic units used for mastery evidence.

## 2. Lesson lifecycle
Draft → Preview → Review → Approve → Publish → Verify. Published versions are immutable. Editing creates a new version. Attempts always reference the exact content version.

## 3. Exercise data contract
Each exercise has `type`, `instructions`, `payload_schema_version`, `payload`, `scoring_config`, `feedback_config`, `estimated_seconds`, `difficulty`, `objective_ids`. Validate payload based on type. Keep question answer keys server-side and omit them from learner GET responses.

Supported types: single_choice, multi_select, true_false, fill_blank, matching, ordering, categorization, error_correction, short_answer, dictation, listening_comprehension, reading_comprehension, writing_response, speaking_response, pronunciation_recording, role_play, summary, paraphrase.

## 4. Attempt lifecycle
Created → In progress → Submitted → Scored → Reviewed (if manual review required). Submitted attempts immutable. Retakes create new attempts. Store answer snapshot, content version, rubric version, score, feedback and timestamps.

## 5. Objective grading
Server-side deterministic grader. Normalize whitespace and Unicode; case/punctuation rules configurable. Accepted answer variants explicit. Partial credit explicit. Store grading algorithm version. Explain correct response after submission.

## 6. Productive skills
Writing/speaking feedback is rubric-based. AI feedback is advisory only. Manual review supported. Speaking transcript is not pronunciation evidence. If acoustic model absent, do not invent phoneme scores.

## 7. Rubric framework
Writing: task fulfilment, organisation/cohesion, grammar, lexical range/precision, register/audience, mechanics.
Speaking: task fulfilment/interaction, fluency/coherence, grammar, vocabulary, pronunciation/intelligibility, interaction strategy.
Each criterion has level-specific descriptors and score bands. Rubric versions immutable.

## 8. Mastery heuristic
`M = 0.15R + 0.25U + 0.35A + 0.25T`
R recognition/recall; U understanding; A application/production; T retention over spaced review. Mastered when M≥85, each dimension≥70, evidence spans at least two sessions and no single attempt dominates. Store raw evidence and algorithm version. Domain-specific override is versioned when a dimension is not applicable. It is an internal learning heuristic, not a CEFR score.

## 9. Review scheduler
Deterministic interval scheduler with correct/easy increasing interval and incorrect/hard decreasing interval. Store interval, due_at, difficulty/ease, lapse count, event history and scheduler version. Missed review days create overdue items, not penalties. Unit test boundary conditions, timezone and repeated lapse.

## 10. Placement and level estimates
Diagnostic assesses multiple skills; estimates skill profile, not one global label. Recommendations include confidence/evidence count. Learner confirms starting point. Level gates configurable by version and must require coverage across all relevant skills, prerequisites and retention evidence. No threshold is presented as official CEFR cut score.

## 11. Result presentation
Show raw score, criteria, correct/incorrect areas, next recommended action, confidence and limitations. Separate practice score, mastery estimate, completion and level estimate.
