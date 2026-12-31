# ENGLISH MASTERY — FINAL MASTER SPECIFICATION
**Phiên bản:** FINAL 1.0  
**Ngày chốt:** 29-12-2026  
**Trạng thái:** Baseline nguồn sự thật duy nhất để triển khai  
**Sản phẩm:** Ứng dụng web học tiếng Anh cá nhân, kiến trúc mở rộng nhiều người dùng  
**Phạm vi học:** Pre-A1 → A1 → A2 → B1 → B2 → C1 → C2  
**Ngôn ngữ:** Giải thích Việt–Anh, luyện tập tiếng Anh tăng dần theo cấp độ

---

## 0. MỆNH LỆNH CHO AI CODING AGENT

Tài liệu này là **nguồn sự thật duy nhất (Single Source of Truth)** cho sản phẩm English Mastery. Đọc toàn bộ tài liệu trước khi sửa hoặc tạo code. Không tự ý thay đổi quyết định đã khóa.

### 0.1 Mục tiêu cuối cùng
Xây dựng một ứng dụng học tiếng Anh thực sự có thể sử dụng lâu dài từ người chưa biết gì đến trình độ C2. Đây không phải landing page, dashboard demo, bộ flashcard đơn giản hay prototype chỉ có giao diện. Sản phẩm hoàn chỉnh phải có:
- Curriculum có cấu trúc, bao phủ 7 band CEFR và 8 domain.
- Bài học thực tế có giải thích, ví dụ, bài tập, đáp án và phản hồi.
- Learning path, prerequisite, diagnostic, assessment và progression.
- Vocabulary knowledge base, spaced repetition và review queue.
- Luyện đủ Listening, Speaking, Reading, Writing và Pronunciation.
- Theo dõi tiến độ theo kỹ năng, chủ đề và bằng chứng học tập.
- Content management có versioning, review, publish và coverage report.
- Cài đặt, backup/restore, bảo mật, kiểm thử, tài liệu vận hành.
- AI Tutor là tiện ích tùy chọn; mọi chức năng học cốt lõi phải chạy không cần AI.

### 0.2 Quy tắc không được vi phạm
1. Giữ nguyên stack được chốt tại Mục 2. Không đổi framework, database hay kiến trúc nếu chưa có phê duyệt rõ ràng.
2. Không xóa hoặc viết lại code đang hoạt động ngoài phạm vi cần thiết. Ưu tiên thay đổi bổ sung, nhỏ và có kiểm thử.
3. Không giảm phạm vi, bỏ domain, bỏ level hoặc thay chức năng thật bằng mock UI.
4. Không coi topic catalog là bài học hoàn chỉnh. Không hiển thị placeholder/draft như nội dung đã xuất bản.
5. Không bịa nguồn, audio, bản quyền, đáp án hoặc nội dung học thuật.
6. Không đưa secret, API key, database password vào frontend, Git hoặc log.
7. Không để AI là dependency bắt buộc của học tập, chấm điểm khách quan hoặc mở khóa level.
8. Không tiết lộ answer key trước khi learner nộp câu trả lời.
9. Không tuyên bố app cấp chứng chỉ CEFR chính thức. Điểm trong app là ước lượng năng lực nội bộ.
10. Không chấm phát âm chỉ từ transcript. Transcript không phản ánh đầy đủ âm vị, trọng âm, ngữ điệu.
11. Không xóa lịch sử attempt khi learner làm lại; attempt đã nộp phải bất biến.
12. Không dùng chung một dạng bài tập cho mọi kỹ năng.
13. Mọi chức năng phải có loading, empty, error, success và permission state thích hợp.
14. Không đánh dấu task/phase hoàn thành nếu chưa có test và bằng chứng thực thi.
15. Không hỏi lại chủ dự án về quyết định đã được khóa trong tài liệu. Nếu phát sinh vấn đề ngoài phạm vi và ảnh hưởng lớn đến bảo mật, dữ liệu, chi phí, scoring hoặc curriculum, ghi ADR và nêu lựa chọn/ảnh hưởng trước khi thay đổi.

### 0.3 Cách triển khai
Được phép giao cho agent toàn bộ tài liệu trong một lần để nắm bức tranh đầu-cuối. Tuy nhiên, **không được code tất cả trong một lượt không kiểm soát**. Agent phải triển khai tuần tự theo các phase trong `09_IMPLEMENTATION_ROADMAP_AND_ACCEPTANCE.md`, mỗi phase là một vertical slice chạy được, có test, migration, cập nhật tiến độ. Không dừng ở Phase 0 hoặc chỉ tạo tài liệu: sau khi đọc và kiểm tra repo, bắt đầu triển khai Phase 1 theo roadmap; chỉ dừng khi gặp blocker thực sự hoặc cần quyết định có ảnh hưởng lớn chưa được quy định.

### 0.4 Tiêu chuẩn hoàn thành
Một feature chỉ hoàn thành khi UI, API, persistence, authorization, validation, error handling, accessibility, tests và documentation đều hoàn tất. “Trang hiển thị được” không phải tiêu chí hoàn thành.

---

## 1. TẦM NHÌN VÀ PHẠM VI SẢN PHẨM

English Mastery là hệ thống học tiếng Anh có lộ trình dài hạn. Người học có thể bắt đầu từ Pre-A1, không giả định biết bảng chữ cái, âm, từ vựng hay cấu trúc câu. Mục tiêu trọng tâm dài hạn là B1–C2, nhưng Pre-A1–A2 là phần nền tảng bắt buộc.

### 1.1 Bảy band
- **Pre-A1:** làm quen chữ, âm, từ/cụm cơ bản, hướng dẫn lớp học và câu tối giản.
- **A1:** giao tiếp cơ bản về bản thân, nhu cầu, môi trường gần.
- **A2:** xử lý trao đổi thường nhật, mô tả sự việc, kế hoạch và trải nghiệm đơn giản.
- **B1:** sử dụng tiếng Anh độc lập trong chủ đề quen thuộc, giải thích ý kiến, xử lý tình huống thường gặp.
- **B2:** hiểu và tạo lập nội dung phức tạp hơn, lập luận, thảo luận, làm việc/học tập.
- **C1:** sử dụng linh hoạt, chính xác trong bối cảnh học thuật, nghề nghiệp và xã hội.
- **C2:** xử lý sắc thái, hàm ý, phong cách, lập luận và ngôn ngữ tinh tế.

CEFR mô tả năng lực giao tiếp, không phải một danh sách ngữ pháp cố định. Mapping topic sang level là quyết định sư phạm của sản phẩm, cần đối chiếu descriptor CEFR phù hợp và ghi rationale; không được tuyên bố một cấu trúc ngữ pháp cụ thể là yêu cầu chính thức của CEFR nếu không có căn cứ.

### 1.2 Tám domain bắt buộc
1. Grammar
2. Vocabulary
3. Pronunciation
4. Listening
5. Speaking
6. Reading
7. Writing
8. Communication & Pragmatics

Mỗi level phải có mục tiêu cho từng domain liên quan. Bốn kỹ năng tiếp nhận/sản sinh không được thay thế bằng bài trắc nghiệm ngữ pháp.

### 1.3 Phạm vi chức năng
- Tài khoản, hồ sơ và thiết lập học tập.
- Onboarding, zero-start và placement test tùy chọn.
- Curriculum explorer và learning path.
- Lesson player và exercise engine.
- Vocabulary dictionary/knowledge base và flashcard trainer.
- Listening player và transcript.
- Speaking recorder và rubric.
- Reading workspace.
- Writing editor, autosave, submission và revision.
- Pronunciation practice.
- Communication scenario practice.
- Review scheduler.
- Diagnostic, module assessment và level assessment.
- Dashboard, analytics tiến độ và mastery.
- Admin/content studio, versioning, review, publishing.
- Resource/audio management, rights tracking.
- Data export, backup/restore.
- AI Tutor tùy chọn.

---

## 2. CÔNG NGHỆ VÀ KIẾN TRÚC ĐÃ KHÓA

### 2.1 Stack
| Layer | Công nghệ |
|---|---|
| Frontend | React + TypeScript + Vite |
| UI | Tailwind CSS + shadcn/ui |
| Backend | Python 3.11+ + Django + Django REST Framework |
| Database | PostgreSQL |
| ORM | Django ORM |
| API | REST, OpenAPI schema |
| Backend tests | pytest + pytest-django |
| Frontend tests | Vitest + React Testing Library |
| E2E | Playwright |
| Package management | pnpm frontend; pip/venv backend |
| Architecture | Modular Monolith |
| Deployment | Local-first; Docker Compose optional |

Không thêm Redis, Celery, Elasticsearch, message broker hoặc microservices nếu chưa có nhu cầu đo được. Ưu tiên Django database-backed jobs/management commands cho tác vụ ban đầu.

### 2.2 Authentication và security decisions
- Dùng Django session authentication, HttpOnly secure cookie khi production, CSRF protection cho unsafe methods.
- Local development có cấu hình rõ ràng; production phải HTTPS.
- Không lưu access token trong localStorage.
- Django password hashing mặc định hoặc hasher mạnh được Django hỗ trợ.
- Email không bắt buộc cho bản local-first; password reset qua email chỉ bật khi SMTP được cấu hình.
- Tài khoản cá nhân vẫn dùng mô hình user chuẩn, sẵn sàng mở rộng nhiều user.
- Role: `LEARNER`, `CONTENT_EDITOR`, `ADMIN`. Chủ app có thể là superuser; không tạo role VIEWER/OPERATOR thừa.
- Quyền phải kiểm tra ở backend, không chỉ ẩn nút trên frontend.

### 2.3 Storage và audio
- PostgreSQL lưu metadata, không lưu binary audio lớn.
- Local filesystem media storage mặc định, đường dẫn nằm ngoài source code và được cấu hình qua environment.
- Thiết kế storage adapter để có thể chuyển sang S3-compatible sau này mà không đổi domain model.
- Audio bài học là resource có license/source/creator/usage rights.
- Audio ghi âm của learner mặc định không được giữ lâu dài: chỉ lưu khi learner chủ động submit và đồng ý; learner có thể xóa bản ghi của mình. Nếu chỉ preview thì xóa sau phiên.
- Không ghi audio hoặc nội dung nhạy cảm vào log.
- Có giới hạn dung lượng, MIME type, thời lượng và kiểm tra upload.

### 2.4 Ngôn ngữ và accent
- UI hỗ trợ tiếng Việt và tiếng Anh.
- Nội dung Pre-A1–A2: giải thích tiếng Việt rõ ràng, ví dụ tiếng Anh, nghĩa tiếng Việt.
- B1–B2: song ngữ cân bằng hơn; hướng dẫn/đề bài tiếng Anh tăng dần.
- C1–C2: ưu tiên English-first; tiếng Việt chỉ hỗ trợ khi cần làm rõ khái niệm khó.
- Dạy dạng tiếng Anh chuẩn quốc tế có ghi rõ biến thể Anh-Mỹ/Anh-Anh khi khác biệt. Không ép người học theo một accent.
- Mặc định goal 20 phút/ngày, người học chỉnh được; không dùng streak để gây áp lực hoặc phạt.

---

## 3. KIẾN TRÚC ỨNG DỤNG

### 3.1 Backend modular monolith
Tách Django apps theo bounded contexts:
- `accounts`: users, profile, preferences, consent.
- `curriculum`: CEFR bands, domains, competencies, topics, mappings, prerequisites, modules.
- `content`: lesson, lesson versions, blocks, resources, publication.
- `exercises`: exercise definitions, questions, options, rubrics, grading.
- `learning`: enrollment/path, lesson progress, section progress, attempts, responses.
- `vocabulary`: lexical entries, senses, pronunciation, collocations, relations, learner vocabulary state.
- `review`: review items, schedule, review events, scheduler.
- `assessment`: diagnostic, assessment blueprint, sessions, results, skill profiles.
- `media`: resource metadata, audio assets, upload lifecycle.
- `analytics`: dashboard read models and progress summaries.
- `ai_tutor`: provider config, prompt templates, requests, usage and safety logs; optional.
- `common`: base models, permissions, pagination, error format, audit helpers.

Không tạo một app Django khổng lồ. Không chia microservice.

### 3.2 Frontend feature structure
- `app`: routing, providers, app shell.
- `features/auth`
- `features/onboarding`
- `features/dashboard`
- `features/learning-path`
- `features/curriculum`
- `features/lesson-player`
- `features/exercises`
- `features/vocabulary`
- `features/listening`
- `features/speaking`
- `features/reading`
- `features/writing`
- `features/pronunciation`
- `features/communication`
- `features/review`
- `features/assessments`
- `features/progress`
- `features/settings`
- `features/admin-content`
- `shared/api`, `shared/ui`, `shared/hooks`, `shared/lib`, `shared/types`.

### 3.3 Source tree mục tiêu
```text
english-mastery/
  frontend/
    src/
      app/
      features/
      shared/
      styles/
    public/
    tests/
    package.json
  backend/
    config/
    apps/
      accounts/
      curriculum/
      content/
      exercises/
      learning/
      vocabulary/
      review/
      assessment/
      media/
      analytics/
      ai_tutor/
      common/
    tests/
    manage.py
    pyproject.toml
  docs/
  scripts/
  media/                 # gitignored, local runtime storage
  .env.example
  README.md
```
Nếu repo đã có cấu trúc hợp lý thì giữ cấu trúc hiện tại và ánh xạ module; không ép refactor chỉ để giống cây thư mục này.

---

## 4. THIẾT KẾ TRẢI NGHIỆM VÀ ĐIỀU HƯỚNG

### 4.1 Điều hướng learner
- Dashboard
- Learning Path
- Study: Grammar, Vocabulary, Pronunciation, Listening, Speaking, Reading, Writing, Communication
- Review
- Assessments
- Progress
- Settings

### 4.2 Điều hướng admin
- Content Overview
- Curriculum Catalog
- Lesson Studio
- Exercise Studio
- Vocabulary Studio
- Media/Resource Library
- Review & Publish
- Coverage & Quality Report
- User/Access Management (chỉ khi multi-user được bật)

### 4.3 Màn hình bắt buộc
1. Login/Register.
2. Onboarding: mục tiêu, zero-start/placement, thời gian học, ngôn ngữ.
3. Dashboard: continue learning, review due, next recommended action, skill snapshot.
4. Learning path: level → module → lesson, trạng thái và prerequisite.
5. Curriculum explorer: filter level/domain/status.
6. Lesson player: mục tiêu, content blocks, examples, audio, exercises, notes, completion.
7. Exercise runner: nhiều question types, submit, explanation, retry.
8. Vocabulary search/detail/trainer.
9. Listening player: playback, speed, transcript reveal, questions.
10. Speaking task: prompt, rubric, record/replay/submit, consent.
11. Reading task: passage, annotation, questions, evidence.
12. Writing workspace: prompt, audience, word guidance, autosave, submit, revisions.
13. Pronunciation practice: sound/word/sentence, listen-record-compare, self-assessment.
14. Communication role-play/scenario.
15. Review queue: due/overdue/new, session result.
16. Assessment flow: instructions, sections, timer where appropriate, submit, result.
17. Progress: per-skill, level, topic mastery, evidence, weak areas.
18. Settings: goal, language, accent preference, audio/privacy, data export/delete.
19. Admin lesson editor, exercise editor, resource manager, preview, review, publish.
20. Admin coverage report.

### 4.4 UX standards
- Responsive mobile-first; usable desktop/tablet.
- Clear typography, restrained color system, consistent spacing and component states.
- Accessible semantic HTML, keyboard operation, focus visibility, labels and contrast.
- No excessive gamification; no guilt-based streaks.
- Every page supports loading/empty/error states.
- Lesson content readable, no giant walls of text; progress indication clear.
- Audio controls have keyboard support and playback error fallback.
- Unsaved writing draft must be protected and save state visible.

---

## 5. CURRICULUM MASTER DESIGN

### 5.1 Catalog structure
The curriculum is not a flat list of lessons. It follows:
`CEFR Band → Domain → Competency → Topic → Module → Lesson → Section/Block → Exercise/Assessment`.

Each catalog topic requires:
- Stable ID/code.
- Title and description.
- Primary domain and optional cross-domain mappings.
- CEFR level mapping plus rationale.
- Observable learning objectives.
- Prerequisites.
- Common misconceptions/errors.
- Lesson plan and assessment evidence.
- Content status and version.
- Sources, author, reviewer, rights metadata.

### 5.2 Topic decomposition
A broad topic must be decomposed into teachable units. Example `B1-GRA-001 Present Perfect Simple vs Continuous` may contain:
- Form and auxiliary selection.
- Core meaning and time reference.
- State vs activity verbs.
- Duration and result focus.
- For/since/how long.
- Common learner errors.
- Contrast in authentic contexts.
- Production task and assessment.

Không được coi một dòng topic lớn là một lesson duy nhất nếu nó chứa nhiều mục tiêu độc lập.

### 5.3 Curriculum inventory
Use the 7-level × 8-domain catalog defined in `02_CURRICULUM_MASTER_CATALOG.md`. It is the minimum inventory, not a claim that every possible lexical item or language use is finite. Agent must:
- Preserve all existing topic IDs.
- Expand each broad topic into granular subtopics and objectives.
- Identify duplicates and merge only with an explicit mapping preserving old IDs.
- Identify gaps by level/domain.
- Create coverage matrix and prerequisite graph.
- Cross-map integrated skills.
- Record rationale for level placement.
- Avoid false precision: vocabulary scope is defined by headwords, senses, chunks, frequency bands, contexts and lexical objectives, not a finite “all English words” list.

### 5.4 Learning sequence
Recommended progression:
1. Pre-A1 foundation.
2. A1.
3. A2.
4. B1 Core.
5. B2.
6. C1.
7. C2.

Learner may take optional placement test, but zero-start is always available. Placement recommendations are per skill; do not force one aggregate level if skills are uneven. Learner can review earlier material.

### 5.5 Spiral learning
A concept may recur at higher levels only when the later treatment increases complexity, context, precision, register, speed/authenticity, independence or pragmatic nuance. Repetition with a new label is not progression.

### 5.6 Lesson Definition of Done
A lesson can be published only if it includes:
1. Stable lesson ID and version.
2. CEFR/domain mapping and rationale.
3. 2–6 measurable learning objectives.
4. Prerequisites.
5. Clear explanation suitable for level and language policy.
6. At least 3 explained examples; more for complex concepts.
7. Common errors and corrections.
8. Guided practice.
9. Independent practice.
10. At least one valid assessment task.
11. Answer key and explanation for objectively graded items.
12. Skill application/transfer task where relevant.
13. Audio/transcript/media with rights and source where used.
14. References and editorial notes.
15. Reviewer approval and QA status.

### 5.7 Content statuses
`PLANNED → OUTLINED → DRAFT → REVIEWED → APPROVED → PUBLISHED → VERIFIED`.
- PLANNED/OUTLINED/DRAFT/REVIEWED/APPROVED không xuất hiện trong learner path.
- PUBLISHED hiển thị cho learner.
- VERIFIED là published content đã qua QA trải nghiệm và kiểm tra.
- New revision creates a new version; do not overwrite historical published version used in attempts.
- Unpublish must not erase learner history.

### 5.8 Content completeness truth
App may be technically feature-complete while some curriculum content remains in draft. The app must display content coverage honestly. Do not state that the learner can study all the way to C2 until all required lessons and assessments are actually authored, reviewed, published and verified. The system must support ongoing content authoring without requiring schema changes.

---

## 6. LEARNING ENGINE

### 6.1 Lesson progress vs mastery
Keep separate:
- `completion`: learner visited/completed required lesson activities.
- `mastery`: evidence-based estimate of ability to use the knowledge.
- `retention`: performance over spaced review intervals.
- `assessment_level_estimate`: current level evidence per skill.

A learner can complete a lesson without mastering it. Mastery must not be set solely by clicking “Complete”.

### 6.2 Mastery model
Use a configurable, versioned heuristic, not a scientific or official CEFR score:
`M = 0.15R + 0.25U + 0.35A + 0.25T`
Where:
- R = Recognition/recall evidence.
- U = Understanding evidence.
- A = Application/production evidence.
- T = Retention evidence across spaced reviews.
Each component 0–100. Mastered if `M ≥ 85` and every dimension `≥ 70`, with evidence from at least two distinct sessions and no single attempt dominating the result. For skills where a dimension is not applicable, define a versioned domain-specific weighting rather than silently substituting zero. Store model version and raw evidence. Recalibrate with pilot data.

### 6.3 Review scheduling
Implement an explainable spaced-repetition scheduler:
- New item begins with initial interval.
- Correct/easy responses increase interval.
- Incorrect/hard responses reduce interval and schedule remediation.
- Track due date, interval, ease/difficulty, lapse count and review history.
- Support vocabulary and knowledge concepts; lesson-level review can be derived from weak objectives.
- Scheduler must be deterministic and unit-tested.
- Do not penalize learner for missed days; queue overdue items.

### 6.4 Progress dashboard
Show:
- Overall learning activity (not misleading “fluency %”).
- Current recommended path and next action.
- Level and module completion.
- Skill evidence: Listening, Speaking, Reading, Writing, Grammar, Vocabulary, Pronunciation, Communication.
- Topics strong/needs review.
- Recent assessment results and historical trend.
- Review due and overdue.
- Content availability by level.
No unsupported CEFR certification claim.

---

## 7. EXERCISE AND ASSESSMENT ENGINE

### 7.1 Supported exercise types
Objective:
- Single choice.
- Multiple select.
- True/false.
- Fill in blank.
- Matching.
- Ordering/reordering.
- Categorization.
- Error correction.
- Short answer with accepted variants.
- Dictation.
- Listening detail/main idea/inference.
- Reading comprehension/evidence selection.

Production:
- Writing response.
- Speaking response/audio.
- Pronunciation recording/self-rating.
- Role-play/scenario response.
- Summary/paraphrase.
- Integrated multi-skill task.

Each exercise type needs its own schema, renderer, validator, grading strategy and tests. Use discriminated `type` fields and typed payload validation. Do not create a universal untyped JSON blob with no schema.

### 7.2 Grading
- Objective questions graded server-side.
- Accepted variants, case sensitivity, punctuation and normalization are configurable per item.
- Partial credit only where explicitly defined.
- Feedback includes correct answer and explanation after submission.
- Do not leak answer keys in GET lesson payload.
- Writing/speaking use rubric-based evaluation; automated AI feedback is advisory and labelled.
- Human review option supported for advanced production tasks.
- Store rubric version with every scored attempt.

### 7.3 Assessment types
- Diagnostic placement: estimates skill-specific starting points.
- Lesson assessment: checks objectives.
- Module assessment: checks cluster of topics.
- Level assessment: samples all relevant skills and competencies.
- Practice assessment: low-stakes, repeatable.
- Progress assessment: comparable snapshots over time.

Assessment must have blueprint, sections, item selection, time rules, scoring rules, version and result evidence. Avoid overfitting level estimate to one test. Report uncertainty and evidence count.

### 7.4 Writing rubric
At minimum:
- Task fulfilment.
- Organisation/cohesion.
- Grammar control.
- Lexical range/precision.
- Register/audience.
- Mechanics (spelling/punctuation).
Use level-appropriate descriptors. Preserve original submission and save revisions separately.

### 7.5 Speaking rubric
At minimum:
- Task fulfilment/interaction.
- Fluency and coherence.
- Grammar.
- Vocabulary.
- Pronunciation/intelligibility.
- Interaction strategies.
Do not score pronunciation from transcript alone. If no acoustic assessment model is configured, use self-assessment and/or human review; label limitations.

---

## 8. VOCABULARY KNOWLEDGE BASE

A lexical entry is not just a word + Vietnamese translation. Model:
- Headword/lemma.
- Part of speech.
- Multiple senses.
- CEFR level and frequency/source metadata.
- IPA and audio variants.
- Vietnamese gloss and English definition.
- Example sentences with context.
- Collocations and lexical chunks.
- Synonyms/antonyms/related forms.
- Word family and morphology.
- Register, domain, connotation and usage notes.
- Common learner errors.
- Source and license/provenance.

Learner state:
- New / Learning / Review / Known / Suspended.
- Recognition, recall, spelling and contextual-use evidence separately.
- Review schedule and historical responses.
- Search by word, meaning, topic, level, POS and tag.
- Flashcard modes: recognition, active recall, spelling, cloze/context, collocation selection.
- Do not claim to contain every English word; coverage report reports actual curated inventory.

---

## 9. SKILL WORKFLOWS

### 9.1 Listening
- Audio player: play/pause/seek/replay/speed.
- First listen may hide transcript.
- Tasks include gist, detail, sequence, inference, speaker attitude, note-taking and synthesis.
- Transcript can be revealed after attempt; optional timestamps.
- Store audio metadata, transcript, speaker/accent, level, duration, source and rights.
- Missing audio must degrade gracefully; no crash.

### 9.2 Speaking
- Prompt, audience, purpose, time guidance and rubric.
- Browser microphone permission explanation.
- Record, stop, replay, discard, submit.
- Explicit consent before persistent storage.
- Text fallback is allowed but clearly not speaking evidence.
- Optional transcript, not treated as pronunciation score.
- Feedback can be self-review, human review or optional AI advisory.

### 9.3 Reading
- Passage with appropriate layout and vocabulary annotations.
- Skimming/scanning, explicit detail, inference, reference, tone, argument, bias and synthesis.
- Questions may reference passage evidence.
- Timed/untimed modes where pedagogically relevant.
- Do not reveal answers until submission.

### 9.4 Writing
- Prompt specifies purpose, audience, genre, constraints and rubric.
- Editor supports autosave, word count and draft recovery.
- Submit creates immutable snapshot.
- Revision creates new version linked to original.
- Feedback separated by rubric criteria.
- Optional AI suggestions must not overwrite learner text.

### 9.5 Pronunciation
- Sound inventory, minimal pairs, word stress, sentence stress, weak forms, connected speech, rhythm and intonation.
- Listen → discriminate → imitate → record → compare → reflect.
- Provide IPA and audio where available.
- Support multiple accepted accents; prioritize intelligibility, not accent erasure.
- No false automated phonetic scoring without an actual acoustic model.

### 9.6 Communication & Pragmatics
- Context-rich scenarios: greetings, requests, clarification, disagreement, complaints, meetings, negotiation, diplomacy, humour, implication and register.
- Each task identifies relationship, power/distance, purpose and context.
- Evaluate appropriateness and effectiveness, not only grammatical correctness.
- Provide alternative expressions and explain differences in tone/register.

---

## 10. AI TUTOR — OPTIONAL MODULE

- Disabled unless provider and key are configured server-side.
- Core learning, grading of objective questions, review and progress must work without AI.
- Tutor uses current lesson context and approved knowledge where possible.
- Clearly label generated output.
- Never auto-publish or silently modify curriculum.
- Do not treat AI feedback as definitive CEFR evaluation.
- Rate limit, timeout, token/cost limits and provider abstraction.
- Log model ID, prompt version, timestamp, latency and status; avoid storing unnecessary learner text.
- Protect against prompt injection in learner text and retrieved content.
- AI output must not expose secrets or internal answer keys.
- Provide graceful “AI unavailable” state.
- Support provider-independent interface; no hard dependency on one vendor.

---

## 11. DATA, PRIVACY AND SECURITY

- UUID primary keys for domain records.
- UTC timestamps.
- Foreign keys with deliberate `PROTECT`, `CASCADE` or `SET_NULL` behavior.
- Database constraints for unique codes, valid ranges and ownership.
- User data queries always scoped to authenticated user.
- Role checks on backend.
- CSRF, secure cookies, CORS allowlist, rate limits on auth and AI endpoints.
- Validate all request payloads and file uploads.
- Store secrets in environment variables; provide `.env.example` with placeholders only.
- Audit content publication and privileged actions.
- Data export for learner records.
- Account deletion workflow with clear consequences and safe media cleanup.
- Audio consent and deletion.
- Backups encrypted where practical; backup and restore tested.
- No sensitive data in logs; structured logging and correlation IDs.
- Dependency scanning and secure configuration documented.

---

## 12. CONTENT SOURCES AND RIGHTS

Reference sources may include CEFR Companion Volume, Cambridge/Oxford learner resources, British Council LearnEnglish, Purdue OWL and reputable phonetics resources. These are research references, not permission to copy their lessons, definitions, exercises, audio or examples wholesale.

Every externally sourced resource must record:
- title, creator/publisher, URL, accessed date;
- license/permission and permitted use;
- attribution requirement;
- content version and reviewer.
Prefer original explanations, original example sentences and licensed/public-domain media. If rights are unknown, do not publish the asset. Use synthetic/original recordings only when speaker consent and usage rights are documented.

---

## 13. API CONTRACT PRINCIPLES

- REST under `/api/v1/`.
- JSON request/response.
- Pagination for collection endpoints.
- Consistent error schema.
- Server-side validation and authorization.
- OpenAPI schema generated and maintained.
- No answer keys in pre-submission learner endpoints.
- User-scoped endpoints never accept arbitrary user ID from learner.
- Idempotency for sensitive submit operations where needed.
- Versioned content IDs used in attempts.

Error shape:
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request is invalid.",
    "fields": {"field_name": ["Reason."]},
    "request_id": "uuid"
  }
}
```

Endpoint inventory is in `06_API_SPECIFICATION.md`.

---

## 14. IMPLEMENTATION AND RELEASE STRATEGY

Implement the whole product in phases, but treat all phases as one committed end-to-end plan:
1. Repo baseline, architecture and setup.
2. Auth, profile, app shell.
3. Curriculum model and admin content workflow.
4. Lesson renderer and exercise engine.
5. Vocabulary knowledge base.
6. Learning path, progress, mastery and review.
7. Listening, reading and writing workflows.
8. Speaking, pronunciation and communication workflows.
9. Diagnostic and assessments.
10. Dashboard and analytics.
11. AI Tutor optional integration.
12. Hardening, accessibility, performance, backup/restore and release.

Each phase must include tests, migration validation, UI QA and a progress report. The agent must continue to the next phase after passing acceptance, not wait for the user to manually approve every routine implementation step. Ask for approval only for genuine high-impact unresolved decisions or external credentials that cannot be supplied by code.

---

## 15. FINAL PRODUCT ACCEPTANCE

The product is complete only when:
- [ ] All 7 CEFR bands and all 8 domains have structured curriculum records.
- [ ] Every required topic is decomposed into objectives, prerequisites and lesson units.
- [ ] Published content meets Lesson Definition of Done.
- [ ] Content coverage report truthfully distinguishes catalogued/drafted/reviewed/published/verified.
- [ ] Zero-start path works.
- [ ] Placement is optional and skill-specific.
- [ ] Learner can study lessons, practice, submit, review and resume.
- [ ] Exercise types have specific grading/validation.
- [ ] Vocabulary supports senses, collocations, IPA/audio and review.
- [ ] Listening, speaking, reading, writing, pronunciation and pragmatics workflows work.
- [ ] Assessment evidence and rubric versions are stored.
- [ ] Mastery and completion are distinct.
- [ ] Review scheduler works and is tested.
- [ ] User data isolation and role permissions pass tests.
- [ ] Content versioning and immutable attempts work.
- [ ] AI disabled state does not break the app.
- [ ] Accessibility and responsive checks pass.
- [ ] Clean install, migrations, backup and restore are documented and tested.
- [ ] No critical tests fail; no known data-loss or security issue.
- [ ] No placeholder or unofficial CEFR estimate is misrepresented.

**Không được tự tuyên bố hoàn thành nếu bất kỳ mục bắt buộc nào chưa đạt.**
