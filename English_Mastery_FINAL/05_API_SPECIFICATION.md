# API SPECIFICATION — `/api/v1/`

## 1. Conventions
JSON; UUID identifiers; UTC ISO-8601; pagination `{count,next,previous,results}`; consistent error envelope in master spec. DRF serializers validate all input. Permissions enforced server-side. Generate OpenAPI schema and keep examples current.

## 2. Authentication and profile
- `POST /auth/register/`
- `POST /auth/login/`
- `POST /auth/logout/`
- `GET /auth/me/`
- `GET/PATCH /profile/`
- `GET/PATCH /preferences/`
- `GET /privacy/consents/`
- `POST /privacy/consents/`
- `GET /privacy/export/`
- `POST /privacy/delete-account/`

Session auth + CSRF. Never accept user ownership from body for learner-owned records.

## 3. Curriculum
- `GET /curriculum/bands/`
- `GET /curriculum/domains/`
- `GET /curriculum/competencies/`
- `GET /curriculum/topics/?band=&domain=&search=&status=`
- `GET /curriculum/topics/{id}/`
- `GET /curriculum/modules/?band=`
- `GET /curriculum/modules/{id}/`
- `GET /curriculum/lessons/?module=&topic=&status=published`
- `GET /curriculum/lessons/{id}/`
- `GET /curriculum/lessons/{id}/versions/{version}/`
Learner endpoints return published versions only. Admin endpoints expose drafts under permission.

## 4. Learning
- `POST /learning/paths/`
- `GET /learning/paths/current/`
- `PATCH /learning/paths/{id}/`
- `GET /learning/next-action/`
- `GET /learning/progress/`
- `GET /learning/progress/skills/`
- `GET /learning/progress/topics/`
- `POST /learning/lessons/{id}/start/`
- `PATCH /learning/lessons/{id}/progress/`
- `POST /learning/lessons/{id}/complete/`
- `GET /learning/lessons/{id}/resume/`

## 5. Exercises and attempts
- `GET /exercises/{id}/` (learner-safe payload, no answer key)
- `POST /exercises/{id}/attempts/`
- `PATCH /attempts/{id}/`
- `POST /attempts/{id}/submit/`
- `GET /attempts/{id}/result/`
- `GET /attempts/{id}/history/`
Submission endpoint must be idempotent or reject duplicate submission safely. Retake creates a new attempt.

## 6. Vocabulary and review
- `GET /vocabulary/entries/?q=&level=&topic=&pos=`
- `GET /vocabulary/entries/{id}/`
- `GET /vocabulary/review/`
- `POST /vocabulary/review/{sense_id}/answer/`
- `GET /review/queue/`
- `POST /review/items/{id}/answer/`
- `GET /review/history/`

## 7. Skills
Listening:
- `GET /listening/tasks/{id}/`
- `POST /listening/tasks/{id}/attempts/`
- `GET /listening/tasks/{id}/transcript/` (gated by activity state/config)

Speaking:
- `GET /speaking/tasks/{id}/`
- `POST /speaking/recordings/upload/`
- `POST /speaking/submissions/`
- `DELETE /speaking/recordings/{id}/`

Reading:
- `GET /reading/tasks/{id}/`
- `POST /reading/tasks/{id}/attempts/`

Writing:
- `GET /writing/tasks/{id}/`
- `POST /writing/drafts/`
- `PATCH /writing/drafts/{id}/`
- `POST /writing/drafts/{id}/submit/`
- `POST /writing/submissions/{id}/revisions/`
- `GET /writing/submissions/{id}/feedback/`

Pronunciation:
- `GET /pronunciation/tasks/{id}/`
- `POST /pronunciation/recordings/`
- `POST /pronunciation/recordings/{id}/self-assessment/`

Communication:
- `GET /communication/scenarios/`
- `GET /communication/scenarios/{id}/`
- `POST /communication/scenarios/{id}/responses/`

## 8. Assessment
- `GET /assessments/available/`
- `POST /assessments/sessions/`
- `GET /assessments/sessions/{id}/`
- `POST /assessments/sessions/{id}/responses/`
- `POST /assessments/sessions/{id}/submit/`
- `GET /assessments/sessions/{id}/result/`
- `GET /assessments/placement/recommendation/`

## 9. Admin/content
- CRUD `/admin/curriculum/bands/`, `/domains/`, `/competencies/`, `/topics/`, `/modules/`, `/lessons/`.
- `POST /admin/lessons/{id}/versions/`
- CRUD `/admin/lesson-versions/{id}/blocks/`
- CRUD `/admin/exercises/`, `/admin/questions/`, `/admin/rubrics/`
- CRUD `/admin/vocabulary/entries/`, `/senses/`, `/collocations/`
- CRUD `/admin/resources/`, `/admin/media/`
- `POST /admin/lesson-versions/{id}/validate/`
- `POST /admin/lesson-versions/{id}/submit-review/`
- `POST /admin/lesson-versions/{id}/approve/`
- `POST /admin/lesson-versions/{id}/publish/`
- `POST /admin/lesson-versions/{id}/unpublish/`
- `GET /admin/coverage/`
- `GET /admin/quality-report/`
- `GET /admin/audit-events/`

## 10. AI Tutor (optional)
- `GET /ai/status/`
- `POST /ai/tutor/messages/`
- `GET /ai/tutor/conversations/{id}/`
- `DELETE /ai/tutor/conversations/{id}/`
Return explicit unavailable state when not configured. Rate-limit and enforce context boundaries.

## 11. API examples
### Safe lesson response
```json
{
  "id": "uuid",
  "code": "A1-GRA-001-L01",
  "title": "Using be in simple sentences",
  "version": 2,
  "objectives": [{"id":"uuid","statement":"Form affirmative be sentences."}],
  "blocks": [{"type":"example","content":{"text":"I am ready.","translation_vi":"Tôi đã sẵn sàng."}}],
  "exercises": [{"id":"uuid","type":"single_choice","prompt":"Choose the correct form."}]
}
```
No answer key included.

### Attempt submission response
```json
{
  "attempt_id":"uuid",
  "status":"scored",
  "score":4,
  "max_score":5,
  "feedback":[{"question_id":"uuid","is_correct":false,"explanation":"Use 'is' with he/she/it."}],
  "next_action":{"type":"review","target_id":"uuid"}
}
```

### Error
```json
{"error":{"code":"VALIDATION_ERROR","message":"The request is invalid.","fields":{"answer":["Select one option."]},"request_id":"uuid"}}
```
