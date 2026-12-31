# PRODUCT REQUIREMENTS & UX — ENGLISH MASTERY

## 1. Roles
- `LEARNER`: học, làm bài, xem tiến độ, quản lý dữ liệu cá nhân.
- `CONTENT_EDITOR`: tạo và sửa draft, quản lý resource, gửi review.
- `ADMIN`: toàn quyền quản trị, approve/publish, quản lý user và cấu hình.
Một người có thể có nhiều quyền; quyền được kiểm tra ở backend.

## 2. Core user journeys
1. Zero start: register → onboarding → Pre-A1 → lesson → practice → feedback → progress → review.
2. Placement: onboarding → diagnostic → per-skill profile → learner confirms recommended starting point.
3. Daily study: dashboard → continue/review → activity → feedback → next action.
4. Listening: first listen → gist task → replay → detail task → transcript → explanation.
5. Speaking: prompt/rubric → consent → record → replay → submit → feedback/review.
6. Writing: prompt → autosaved draft → submit snapshot → rubric feedback → revision.
7. Admin publish: create topic/lesson → edit blocks → add exercises/resources → preview → validate → review → approve → publish.
8. Recovery: interrupted lesson/draft → resume at saved location without losing work.

## 3. Functional requirements
### Account
- Register/login/logout, profile, preferences, user data isolation.
- Session auth + CSRF.
- Password reset optional when SMTP configured.

### Onboarding
- Zero-start always available.
- Placement optional and per-skill.
- Default daily goal 20 minutes, editable.
- Accent exposure balanced; learner can select preference.
- Explain that level estimate is not certification.

### Curriculum
- Browse levels/domains/competencies/topics/modules/lessons.
- Filter by level/domain/status.
- Show objective, estimated time, prerequisite and availability.
- Draft content invisible to learners.
- Show locked/available/recommended/review states distinctly.

### Learning
- Render lesson blocks: heading, paragraph, example, table, callout, image, audio, video/link, exercise, vocabulary note.
- Autosave progress and resume.
- Bookmark/note support.
- Completion and mastery separate.
- Attempt history retained.

### Exercise
- Objective and production question types.
- Hint and explanation.
- Submit, retry, partial credit when defined.
- No answer leakage.
- Keyboard accessible.

### Review
- Review queue due/overdue/new.
- Session summary and next due.
- Relearning path for repeated errors.

### Assessment
- Diagnostic, lesson, module, level and progress assessments.
- Per-skill evidence.
- Store blueprint/rubric version.
- Results explain strengths and gaps.

### Admin
- Topic/competency/module/lesson CRUD.
- Rich lesson block editor.
- Exercise authoring with validation.
- Vocabulary editor.
- Resource/media management with rights metadata.
- Preview learner view.
- Review/approve/publish/unpublish.
- Version history and coverage report.

## 4. Screen specification
- Dashboard: continue card, review queue, next action, skill snapshot, content availability.
- Learning Path: vertical level progression, module cards, prerequisites and completion.
- Curriculum: searchable table/tree, filters, topic detail drawer.
- Lesson Player: objective panel, lesson content, side navigation, exercise, notes and progress.
- Exercise Runner: question, input, submit, feedback, explanation.
- Vocabulary: search, word detail, senses, IPA, examples, collocations, flashcards.
- Listening: audio controls, questions, transcript reveal, evidence.
- Speaking: task card, timer, record controls, replay, consent and rubric.
- Reading: passage, annotations, questions, evidence.
- Writing: prompt, editor, word count, autosave, submit, feedback and revision history.
- Pronunciation: sound/word/sentence lesson, audio comparison, recording.
- Communication: scenario, role/context, response, alternative expressions and pragmatic feedback.
- Review: due queue, card/task mode, results.
- Assessment: instructions, sections, progress, timer if configured, submit and result.
- Progress: skill charts, topic map, evidence and trends.
- Settings: goals, language, accent, privacy, data export/delete.
- Admin Studio: curriculum, lesson editor, exercise editor, resources, review/publish, coverage report.

## 5. Accessibility and responsive
WCAG 2.2 AA target where practical. Semantic controls, labels, keyboard navigation, focus indicator, contrast, reduced motion, captions/transcripts. Responsive at 360px mobile width, tablet and desktop. Audio/video must have keyboard-operable controls.
