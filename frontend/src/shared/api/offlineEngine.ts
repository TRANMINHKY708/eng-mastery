import { ApiError } from "@/shared/api/client";
import { clearAllAudioBlobs, deleteAudioBlob, saveAudioBlob } from "@/shared/lib/offlineAudioStore";
import type { AuthSessionDto, ConsentRecordDto, LearnerProfileDto, UserPreferenceDto } from "@/shared/types/api";

/* ============================================================================
 * 100% Offline Standalone Learning Engine for Android APK (Capacitor)
 * Loads bundled /offline-data/curriculum.json & /offline-data/vocabulary.json
 * and persists all learner state locally in localStorage (exportable JSON).
 * ============================================================================ */

const STORAGE_KEY = "em_offline_v1_state";
const BAND_ORDER = ["Pre-A1", "A1", "A2", "B1", "B2", "C1", "C2"];

interface RawBand {
  id: string;
  code: string;
  name: string;
  sequence: number;
  descriptor_summary: string;
}
interface RawDomain {
  id: string;
  code: string;
  name: string;
  description: string;
  sequence: number;
}
interface RawTopic {
  id: string;
  code: string;
  title: string;
  description: string;
  primary_domain_code: string;
  primary_domain_name: string;
  primary_band_code: string | null;
  status: string;
  objectives: { id: string; code: string; statement: string }[];
  objectives_count: number;
  published_lessons_count: number;
  prerequisites: string[];
}
interface RawLesson {
  id: string;
  code: string;
  title: string;
  topic: string;
  topic_code: string;
  topic_title: string;
  domain_code: string;
  band_code: string | null;
  estimated_minutes: number;
  sequence: number;
  status: string;
  published_version_number: number;
  version: {
    id: string;
    version_number: number;
    title: string;
    summary: string;
    language_policy: string;
    objectives: { id: string; code: string; statement: string }[];
    blocks: { id: string; block_type: string; sequence: number; content: Record<string, unknown> }[];
  };
  exercises: { id: string; code: string; title: string }[];
}
interface RawQuestion {
  id: string;
  sequence: number;
  question_type: string;
  prompt: string;
  payload: Record<string, unknown>;
  answer_key: Record<string, unknown>;
  points: number;
  explanation: string;
  objective_code: string | null;
  cognitive_dimension: string;
}
interface RawExercise {
  id: string;
  code: string;
  exercise_type: string;
  title: string;
  instructions: string;
  payload: Record<string, unknown>;
  scoring_config: Record<string, unknown>;
  topic_code: string | null;
  domain_code: string | null;
  band_code: string | null;
  rubric: {
    id: string;
    code: string;
    name: string;
    skill: string;
    criteria: { id: string; name: string; description: string; max_score: number; weight: number }[];
  } | null;
  questions: RawQuestion[];
}
interface RawAssessment {
  id: string;
  code: string;
  title: string;
  description: string;
  assessment_type: string;
  level_code: string | null;
  config: Record<string, unknown>;
  items: {
    id: string;
    sequence: number;
    weight: number;
    skill: string;
    target_band_code: string | null;
    exercise_id: string | null;
    question_id: string | null;
  }[];
}
interface CurriculumBundle {
  version: string;
  bands: RawBand[];
  domains: RawDomain[];
  topics: RawTopic[];
  lessons: RawLesson[];
  exercises: RawExercise[];
  assessments: RawAssessment[];
}
interface CompactSense {
  id: string;
  n: number;
  p: string;
  lv: string | null;
  tc: string | null;
  vi: string;
  en: string;
  reg: string;
  nt: string;
  ex: [string, string][];
  col: [string, string, string][];
  rel: [string, string, string][];
}
interface CompactVocabEntry {
  id: string;
  l: string;
  f: string;
  us: string;
  gb: string;
  src: string;
  lic: string;
  wf: [string, string][];
  s: CompactSense[];
}

interface StoredAttempt {
  id: string;
  exercise_id: string;
  attempt_number: number;
  status: "in_progress" | "scored" | "submitted";
  score: number | null;
  max_score: number;
  submitted_at: string | null;
  feedback: unknown[];
}

interface StoredReviewItem {
  id: string;
  item_type: string;
  label: string;
  prompt_data: Record<string, string>;
  due_at: string;
  interval_days: number;
  ease_factor: number;
  lapse_count: number;
  status: string;
}

interface StoredVocabState {
  interval_days: number;
  ease_factor: number;
  due_at: string;
  state: string;
  reviews: number;
}

interface StoredWritingDraft {
  id: string;
  exercise: string;
  original_text: string;
  word_count: number;
  review_status: string;
  rubric_scores: Record<string, number>;
  revisions: { id: string; revision_number: number; text: string; word_count: number }[];
  updated_at: string;
}

interface StoredSpeakingSubmission {
  id: string;
  exercise_id: string;
  exercise_title: string;
  recording_id: string | null;
  is_text_fallback: boolean;
  text_fallback: string;
  created_at: string;
}

interface StoredAssessmentSession {
  id: string;
  blueprint_id: string;
  title: string;
  score?: number;
  max_score?: number;
  submitted_at?: string | null;
}

interface StoredState {
  profile: LearnerProfileDto;
  preferences: UserPreferenceDto;
  starting_band_code: string;
  consents: ConsentRecordDto[];
  lesson_progress: Record<
    string,
    { status: "in_progress" | "completed"; completed_block_ids: string[]; updated_at: string }
  >;
  notes: { id: string; target_type: string; target_id: string; body: string; updated_at: string }[];
  attempts: Record<string, StoredAttempt>;
  review_items: Record<string, StoredReviewItem>;
  vocab_states: Record<string, StoredVocabState>;
  writing_drafts: Record<string, StoredWritingDraft>;
  speaking_submissions: StoredSpeakingSubmission[];
  assessment_sessions: Record<string, StoredAssessmentSession>;
  objective_scores: Record<
    string,
    { r: number; u: number; a: number; t: number; evidence_count: number; sessions: number }
  >;
  skill_evidence: Record<string, { scores: number[]; last_band: string | null }>;
}

let curriculumCache: CurriculumBundle | null = null;
let vocabCache: CompactVocabEntry[] | null = null;

function offlineDataUrl(file: string): string {
  const base = import.meta.env.BASE_URL || "/";
  const normalized = base.endsWith("/") ? base : `${base}/`;
  return `${normalized}offline-data/${file}`;
}

async function loadCurriculum(): Promise<CurriculumBundle> {
  if (curriculumCache) return curriculumCache;
  const res = await fetch(offlineDataUrl("curriculum.json"));
  if (!res.ok) throw new ApiError(500);
  curriculumCache = (await res.json()) as CurriculumBundle;
  return curriculumCache;
}

async function loadVocabulary(): Promise<CompactVocabEntry[]> {
  if (vocabCache) return vocabCache;
  const res = await fetch(offlineDataUrl("vocabulary.json"));
  if (!res.ok) throw new ApiError(500);
  const data = (await res.json()) as { entries: CompactVocabEntry[] };
  vocabCache = data.entries;
  return vocabCache;
}

function uid(prefix = "id"): string {
  return `${prefix}-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 8)}`;
}

function defaultState(): StoredState {
  const now = new Date().toISOString();
  return {
    profile: {
      id: "local-profile",
      display_name: "Người học English Mastery",
      native_language: "vi",
      target_variant: "international",
      timezone: Intl.DateTimeFormat().resolvedOptions().timeZone || "Asia/Ho_Chi_Minh",
      daily_goal_minutes: 20,
      onboarding_status: "zero_start",
      learning_goal: "Làm chủ tiếng Anh từ Pre-A1 đến C2",
      created_at: now,
      updated_at: now,
    },
    preferences: {
      id: "local-pref",
      ui_language: "vi",
      explanation_language: "bilingual",
      audio_settings: { speed: 0.92 },
      accessibility_settings: {},
      updated_at: now,
    },
    starting_band_code: "Pre-A1",
    consents: [
      {
        id: "consent-audio",
        consent_type: "audio_recording",
        version: "1.0",
        is_active: false,
        granted_at: now,
        revoked_at: now,
        metadata: {},
      },
    ],
    lesson_progress: {},
    notes: [],
    attempts: {},
    review_items: {},
    vocab_states: {},
    writing_drafts: {},
    speaking_submissions: [],
    assessment_sessions: {},
    objective_scores: {},
    skill_evidence: {},
  };
}

function readState(): StoredState {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) {
      const init = defaultState();
      localStorage.setItem(STORAGE_KEY, JSON.stringify(init));
      return init;
    }
    return { ...defaultState(), ...(JSON.parse(raw) as Partial<StoredState>) };
  } catch {
    return defaultState();
  }
}

function writeState(state: StoredState): void {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch {
    // Ignore quota errors gracefully
  }
}

function buildSession(state: StoredState): AuthSessionDto {
  return {
    user: {
      id: "local-learner",
      username: "offline_learner",
      email: null,
      is_active: true,
      is_superuser: false,
      date_joined: state.profile.created_at,
      roles: ["LEARNER"],
    },
    profile: state.profile,
    preferences: state.preferences,
  };
}

function normalizeText(s: unknown): string {
  return String(s ?? "")
    .trim()
    .toLowerCase()
    .replace(/[.,!?;:"'()]/g, "")
    .replace(/\s+/g, " ");
}

function gradeOfflineQuestion(
  q: RawQuestion,
  resp: Record<string, unknown>
): { is_correct: boolean; awarded_points: number; correct_answer: unknown } {
  const key = q.answer_key || {};
  const qt = q.question_type;

  if (qt === "single_choice" || qt === "true_false") {
    const expected = key.correct_option ?? key.correct ?? key.answer ?? "";
    const given = resp.selected ?? resp.answer ?? resp.value ?? "";
    const ok = normalizeText(given) === normalizeText(expected);
    return { is_correct: ok, awarded_points: ok ? q.points : 0, correct_answer: expected };
  }
  if (qt === "multi_select") {
    const expected = Array.isArray(key.correct_options) ? key.correct_options.map(normalizeText).sort() : [];
    const given = Array.isArray(resp.selected) ? resp.selected.map(normalizeText).sort() : [];
    const ok = expected.length === given.length && expected.every((v, i) => v === given[i]);
    return { is_correct: ok, awarded_points: ok ? q.points : 0, correct_answer: key.correct_options ?? [] };
  }
  // fill_blank, short_answer, error_correction, dictation, ordering
  const accepted: string[] = [];
  if (Array.isArray(key.accepted_answers)) {
    accepted.push(...key.accepted_answers.map(String));
  } else if (Array.isArray(key.correct_order)) {
    accepted.push(key.correct_order.join(" "));
  } else if (key.answer !== undefined) {
    accepted.push(String(key.answer));
  } else if (key.correct !== undefined) {
    accepted.push(String(key.correct));
  }
  const givenRaw = Array.isArray(resp.order)
    ? resp.order.join(" ")
    : resp.text ?? resp.answer ?? resp.selected ?? "";
  const ok = accepted.some((a) => normalizeText(a) === normalizeText(givenRaw));
  return { is_correct: ok, awarded_points: ok ? q.points : 0, correct_answer: accepted[0] ?? "" };
}

function nextSm2(
  interval: number,
  ease: number,
  lapses: number,
  response: string
): { interval_days: number; ease_factor: number; lapse_count: number; status: string; due_at: string } {
  const r = response.toLowerCase();
  let newInterval = interval || 1;
  let newEase = ease || 2.5;
  let newLapses = lapses || 0;
  let status = "reviewing";

  if (r === "again") {
    newInterval = 1;
    newEase = Math.max(1.3, newEase - 0.2);
    newLapses += 1;
    status = "relearning";
  } else if (r === "hard") {
    newInterval = Math.max(1, Math.round(newInterval * 1.2));
    newEase = Math.max(1.3, newEase - 0.15);
  } else if (r === "easy") {
    newInterval = Math.max(4, Math.round(newInterval * newEase * 1.3));
    newEase = Math.min(3.0, newEase + 0.15);
    status = "mastered";
  } else {
    newInterval = interval <= 1 ? 3 : Math.round(newInterval * newEase);
  }

  const due = new Date(Date.now() + newInterval * 86400_000).toISOString();
  return {
    interval_days: newInterval,
    ease_factor: Number(newEase.toFixed(2)),
    lapse_count: newLapses,
    status,
    due_at: due,
  };
}

function computeMastery(s: { r: number; u: number; a: number; t: number }): number {
  return Number((0.15 * s.r + 0.25 * s.u + 0.35 * s.a + 0.25 * s.t).toFixed(1));
}

function sanitizeExerciseForLearner(ex: RawExercise) {
  return {
    id: ex.id,
    code: ex.code,
    band_code: ex.band_code,
    domain_code: ex.domain_code,
    exercise_type: ex.exercise_type,
    title: ex.title,
    instructions: ex.instructions,
    payload: ex.payload,
    rubric: ex.rubric,
    questions: ex.questions.map((q) => ({
      id: q.id,
      sequence: q.sequence,
      question_type: q.question_type,
      prompt: q.prompt,
      payload: q.payload,
      points: q.points,
    })),
  };
}

export async function handleOfflineRequest<T>(
  rawPath: string,
  options: RequestInit & { json?: unknown } = {}
): Promise<T> {
  const method = (options.method || "GET").toUpperCase();
  const body = (options.json ?? {}) as Record<string, unknown>;
  const cleanUrl = rawPath.startsWith("http")
    ? new URL(rawPath)
    : new URL(`http://offline.local${rawPath.startsWith("/") ? rawPath : `/${rawPath}`}`);
  const pathname = cleanUrl.pathname.replace(/^\/api\/v1/, "").replace(/\/+$/, "") || "/";
  const params = cleanUrl.searchParams;

  const state = readState();

  // ---- Auth / Profile / Preferences / Privacy ----
  if (pathname === "/auth/csrf") return { csrfToken: "offline-mode" } as T;
  if (pathname === "/auth/me" || pathname === "/auth/login" || pathname === "/auth/register") {
    return buildSession(state) as T;
  }
  if (pathname === "/auth/logout") return { ok: true } as T;
  if (pathname === "/profile" && method === "PATCH") {
    state.profile = { ...state.profile, ...(body as Partial<LearnerProfileDto>), updated_at: new Date().toISOString() };
    writeState(state);
    return state.profile as T;
  }
  if (pathname === "/preferences" && method === "PATCH") {
    state.preferences = {
      ...state.preferences,
      ...(body as Partial<UserPreferenceDto>),
      updated_at: new Date().toISOString(),
    };
    writeState(state);
    return state.preferences as T;
  }
  if (pathname === "/privacy/consents") {
    if (method === "POST") {
      const rawType = String(body.consent_type || "audio_recording");
      const ctype: ConsentRecordDto["consent_type"] =
        rawType === "data_processing" || rawType === "ai_tutor" ? rawType : "audio_recording";
      const active =
        body.granted !== undefined ? Boolean(body.granted) : body.action !== "revoke";
      const now = new Date().toISOString();
      const idx = state.consents.findIndex((c) => c.consent_type === ctype);
      const rec: ConsentRecordDto = {
        id: idx >= 0 ? state.consents[idx].id : uid("consent"),
        consent_type: ctype,
        version: "1.0",
        is_active: active,
        granted_at: now,
        revoked_at: active ? null : now,
        metadata: {},
      };
      if (idx >= 0) state.consents[idx] = rec;
      else state.consents.push(rec);
      writeState(state);
      return rec as T;
    }
    return { results: state.consents } as T;
  }
  if (pathname === "/privacy/export") {
    return {
      schema_version: 1,
      exported_at: new Date().toISOString(),
      mode: "offline_standalone",
      data: state,
    } as T;
  }
  if (pathname === "/privacy/import" && method === "POST") {
    const incoming = (body.data && typeof body.data === "object" ? body.data : body) as Partial<StoredState>;
    const mergeMode = body.strategy === "merge";
    const base = mergeMode ? state : defaultState();
    const next: StoredState = {
      ...base,
      profile: { ...base.profile, ...(incoming.profile || {}), updated_at: new Date().toISOString() },
      preferences: { ...base.preferences, ...(incoming.preferences || {}), updated_at: new Date().toISOString() },
      starting_band_code:
        typeof incoming.starting_band_code === "string" && BAND_ORDER.includes(incoming.starting_band_code)
          ? incoming.starting_band_code
          : base.starting_band_code,
      consents: Array.isArray(incoming.consents) ? incoming.consents : base.consents,
      lesson_progress: {
        ...base.lesson_progress,
        ...(incoming.lesson_progress || {}),
      },
      notes: mergeMode
        ? [...(incoming.notes || []), ...base.notes].filter(
            (n, idx, arr) => arr.findIndex((x) => x.id === n.id) === idx
          )
        : Array.isArray(incoming.notes)
          ? incoming.notes
          : base.notes,
      attempts: { ...base.attempts, ...(incoming.attempts || {}) },
      review_items: { ...base.review_items, ...(incoming.review_items || {}) },
      vocab_states: { ...base.vocab_states, ...(incoming.vocab_states || {}) },
      writing_drafts: { ...base.writing_drafts, ...(incoming.writing_drafts || {}) },
      speaking_submissions: mergeMode
        ? [...(incoming.speaking_submissions || []), ...base.speaking_submissions].filter(
            (s, idx, arr) => arr.findIndex((x) => x.id === s.id) === idx
          )
        : Array.isArray(incoming.speaking_submissions)
          ? incoming.speaking_submissions
          : base.speaking_submissions,
      assessment_sessions: { ...base.assessment_sessions, ...(incoming.assessment_sessions || {}) },
      objective_scores: { ...base.objective_scores, ...(incoming.objective_scores || {}) },
      skill_evidence: { ...base.skill_evidence, ...(incoming.skill_evidence || {}) },
    };
    writeState(next);
    return {
      imported: true,
      strategy: mergeMode ? "merge" : "replace",
      summary: {
        completed_lessons: Object.values(next.lesson_progress).filter((p) => p.status === "completed").length,
        vocabulary_tracked: Object.keys(next.vocab_states).length,
        review_items: Object.keys(next.review_items).length,
        attempts: Object.keys(next.attempts).length,
      },
    } as T;
  }
  if (pathname === "/privacy/delete-account" && method === "POST") {
    localStorage.removeItem(STORAGE_KEY);
    await clearAllAudioBlobs();
    return { deleted: true } as T;
  }
  if (pathname === "/ai/status") {
    return {
      enabled: false,
      configured: false,
      message: "Chế độ Offline trên điện thoại — Toàn bộ 141 bài học, 8,739 từ vựng, chấm điểm và ôn giãn cách hoạt động 100% không cần mạng.",
    } as T;
  }

  const cur = await loadCurriculum();

  // ---- Curriculum ----
  if (pathname === "/curriculum/bands") return { results: cur.bands } as T;
  if (pathname === "/curriculum/domains") return { results: cur.domains } as T;
  if (pathname === "/curriculum/topics") {
    const band = (params.get("band") || "").toLowerCase();
    const domain = (params.get("domain") || "").toLowerCase();
    const search = (params.get("search") || "").toLowerCase();
    const filtered = cur.topics.filter((t) => {
      if (band && (t.primary_band_code || "").toLowerCase() !== band) return false;
      if (domain && t.primary_domain_code.toLowerCase() !== domain) return false;
      if (search && !`${t.code} ${t.title} ${t.description}`.toLowerCase().includes(search)) return false;
      return true;
    });
    return { count: filtered.length, next: null, previous: null, results: filtered } as T;
  }
  if (pathname === "/curriculum/lessons") {
    const band = (params.get("band") || "").toLowerCase();
    const domain = (params.get("domain") || "").toLowerCase();
    const search = (params.get("search") || "").toLowerCase();
    const filtered = cur.lessons.filter((l) => {
      if (band && (l.band_code || "").toLowerCase() !== band) return false;
      if (domain && l.domain_code.toLowerCase() !== domain) return false;
      if (search && !`${l.code} ${l.title} ${l.topic_title}`.toLowerCase().includes(search)) return false;
      return true;
    });
    return { count: filtered.length, next: null, previous: null, results: filtered } as T;
  }
  const lessonDetailMatch = pathname.match(/^\/curriculum\/lessons\/([^/]+)$/);
  if (lessonDetailMatch) {
    const lid = lessonDetailMatch[1];
    const idx = cur.lessons.findIndex((l) => l.id === lid);
    if (idx < 0) throw new ApiError(404);
    const lesson = cur.lessons[idx];
    const nxt = idx + 1 < cur.lessons.length ? cur.lessons[idx + 1] : null;
    const vocab = await loadVocabulary();
    const related: unknown[] = [];
    for (const e of vocab) {
      for (const s of e.s) {
        if (s.tc === lesson.topic_code) {
          related.push({
            sense_id: s.id,
            entry_id: e.id,
            lemma: e.l,
            part_of_speech: s.p,
            level: s.lv,
            ipa_us: e.us,
            ipa_gb: e.gb,
            gloss_vi: s.vi,
            definition_en: s.en,
            collocation: s.col[0]?.[0] || "",
          });
        }
        if (related.length >= 10) break;
      }
      if (related.length >= 10) break;
    }
    if (related.length < 4 && lesson.band_code) {
      for (const e of vocab) {
        const s = e.s.find((x) => x.lv === lesson.band_code);
        if (s && !related.some((r) => (r as { sense_id: string }).sense_id === s.id)) {
          related.push({
            sense_id: s.id,
            entry_id: e.id,
            lemma: e.l,
            part_of_speech: s.p,
            level: s.lv,
            ipa_us: e.us,
            ipa_gb: e.gb,
            gloss_vi: s.vi,
            definition_en: s.en,
            collocation: s.col[0]?.[0] || "",
          });
        }
        if (related.length >= 6) break;
      }
    }
    return {
      ...lesson,
      related_vocabulary: related,
      next_lesson: nxt
        ? { id: nxt.id, code: nxt.code, title: nxt.title, band_code: nxt.band_code, domain_code: nxt.domain_code }
        : null,
    } as T;
  }

  // ---- Lesson Progress & Notes ----
  const lessonStartMatch = pathname.match(/^\/learning\/lessons\/([^/]+)\/start$/);
  if (lessonStartMatch && method === "POST") {
    const lid = lessonStartMatch[1];
    if (!state.lesson_progress[lid]) {
      state.lesson_progress[lid] = {
        status: "in_progress",
        completed_block_ids: [],
        updated_at: new Date().toISOString(),
      };
      writeState(state);
    }
    return { lesson: lid, status: state.lesson_progress[lid].status } as T;
  }
  const lessonResumeMatch = pathname.match(/^\/learning\/lessons\/([^/]+)\/resume$/);
  if (lessonResumeMatch) {
    const lid = lessonResumeMatch[1];
    const p = state.lesson_progress[lid] || null;
    return {
      progress: p ? { status: p.status } : null,
      completed_block_ids: p?.completed_block_ids || [],
    } as T;
  }
  const lessonProgMatch = pathname.match(/^\/learning\/lessons\/([^/]+)\/progress$/);
  if (lessonProgMatch && method === "PATCH") {
    const lid = lessonProgMatch[1];
    const curProg = state.lesson_progress[lid] || {
      status: "in_progress" as const,
      completed_block_ids: [],
      updated_at: new Date().toISOString(),
    };
    const bid = String(body.completed_block_id || "");
    if (bid && !curProg.completed_block_ids.includes(bid)) {
      curProg.completed_block_ids.push(bid);
    }
    curProg.updated_at = new Date().toISOString();
    state.lesson_progress[lid] = curProg;
    writeState(state);
    return { status: curProg.status, completed_block_ids: curProg.completed_block_ids } as T;
  }
  const lessonCompleteMatch = pathname.match(/^\/learning\/lessons\/([^/]+)\/complete$/);
  if (lessonCompleteMatch && method === "POST") {
    const lid = lessonCompleteMatch[1];
    const lesson = cur.lessons.find((l) => l.id === lid);
    const prev = state.lesson_progress[lid] || {
      status: "in_progress" as const,
      completed_block_ids: [],
      updated_at: new Date().toISOString(),
    };
    prev.status = "completed";
    prev.updated_at = new Date().toISOString();
    state.lesson_progress[lid] = prev;
    // Queue lesson objectives into Spaced Review
    if (lesson) {
      const now = new Date().toISOString();
      for (const obj of lesson.version.objectives) {
        if (!state.review_items[obj.id]) {
          state.review_items[obj.id] = {
            id: obj.id,
            item_type: "objective",
            label: `${obj.code}: ${obj.statement.slice(0, 120)}`,
            prompt_data: {
              objective_code: obj.code,
              statement: obj.statement,
              lesson_title: lesson.title,
              lesson_id: lesson.id,
            },
            due_at: now,
            interval_days: 1,
            ease_factor: 2.5,
            lapse_count: 0,
            status: "new",
          };
        }
      }
    }
    writeState(state);
    return { status: "completed", note: "Đã hoàn thành bài học và thêm mục tiêu vào lịch ôn giãn cách." } as T;
  }

  if (pathname === "/learning/notes") {
    if (method === "POST") {
      const note = {
        id: uid("note"),
        target_type: String(body.target_type || "lesson"),
        target_id: String(body.target_id || ""),
        body: String(body.body || ""),
        updated_at: new Date().toISOString(),
      };
      state.notes.unshift(note);
      writeState(state);
      return note as T;
    }
    const tid = params.get("target_id");
    const list = tid ? state.notes.filter((n) => n.target_id === tid) : state.notes;
    return { results: list } as T;
  }

  // ---- Learning Path & Next Action ----
  const buildPathDto = () => {
    const startIdx = Math.max(0, BAND_ORDER.indexOf(state.starting_band_code));
    const allowedBands = new Set(BAND_ORDER.slice(startIdx));
    const completedTopicCodes = new Set(
      cur.lessons.filter((l) => state.lesson_progress[l.id]?.status === "completed").map((l) => l.topic_code)
    );
    const topicMap = new Map(cur.topics.map((t) => [t.code, t]));
    let recommendedSet = false;
    const items = cur.lessons
      .filter((l) => !l.band_code || allowedBands.has(l.band_code))
      .map((lesson, idx) => {
        const prog = state.lesson_progress[lesson.id];
        const prereqs = topicMap.get(lesson.topic_code)?.prerequisites || [];
        const unmet = prereqs.filter((pc) => !completedTopicCodes.has(pc));
        let itemState = "available";
        let reason = "Sẵn sàng học";
        if (prog?.status === "completed") {
          itemState = "completed";
          reason = "Đã hoàn thành";
        } else if (prog?.status === "in_progress") {
          itemState = "in_progress";
          reason = "Tiếp tục bài đang học dở";
        } else if (unmet.length > 0) {
          itemState = "locked";
          reason = `Cần học trước: ${unmet.join(", ")}`;
        } else if (!recommendedSet) {
          itemState = "recommended";
          reason = "Bước học đề xuất tiếp theo trên lộ trình";
          recommendedSet = true;
        }
        return {
          id: `pi-${lesson.id}`,
          lesson: lesson.id,
          lesson_code: lesson.code,
          lesson_title: lesson.title,
          band_code: lesson.band_code,
          domain_code: lesson.domain_code,
          estimated_minutes: lesson.estimated_minutes,
          sequence: idx + 1,
          state: itemState,
          unlock_reason: reason,
        };
      });
    return {
      id: "offline-path-1",
      path_type: "zero_start",
      starting_band_code: state.starting_band_code,
      items,
    };
  };

  if (pathname === "/learning/paths/current") return buildPathDto() as T;
  if (pathname.startsWith("/learning/paths/") && method === "PATCH") {
    if (typeof body.starting_band_code === "string" && BAND_ORDER.includes(body.starting_band_code)) {
      state.starting_band_code = body.starting_band_code;
      writeState(state);
    }
    return buildPathDto() as T;
  }

  if (pathname === "/learning/next-action") {
    const nowMs = Date.now();
    const dueCount = Object.values(state.review_items).filter((i) => Date.parse(i.due_at) <= nowMs).length;
    const pathDto = buildPathDto();
    const nextItem =
      pathDto.items.find((i) => i.state === "in_progress") ||
      pathDto.items.find((i) => i.state === "recommended") ||
      pathDto.items.find((i) => i.state === "available");
    if (dueCount >= 5) {
      return {
        action_type: "review",
        title: `Ôn tập ${dueCount} mục đã đến hạn`,
        target_url: "/review",
        reason: "Ôn tập giãn cách giúp khóa chặt kiến thức vào trí nhớ dài hạn.",
        due_reviews_count: dueCount,
      } as T;
    }
    return {
      action_type: "start_lesson",
      title: nextItem ? `Học tiếp: ${nextItem.lesson_title}` : "Khám phá chương trình học",
      target_url: nextItem?.lesson ? `/lessons/${nextItem.lesson}` : "/curriculum",
      reason: nextItem ? `[${nextItem.band_code} · ${nextItem.domain_code}] ${nextItem.unlock_reason}` : "Mọi bài học đã sẵn sàng.",
      due_reviews_count: dueCount,
    } as T;
  }

  // ---- Exercises & Deterministic Grading ----
  const exDetailMatch = pathname.match(/^\/exercises\/([^/]+)$/);
  if (exDetailMatch) {
    const ex = cur.exercises.find((e) => e.id === exDetailMatch[1]);
    if (!ex) throw new ApiError(404);
    return sanitizeExerciseForLearner(ex) as T;
  }
  const exAttemptMatch = pathname.match(/^\/exercises\/([^/]+)\/attempts$/);
  if (exAttemptMatch && method === "POST") {
    const ex = cur.exercises.find((e) => e.id === exAttemptMatch[1]);
    if (!ex) throw new ApiError(404);
    const prevCount = Object.values(state.attempts).filter((a) => a.exercise_id === ex.id).length;
    const att: StoredAttempt = {
      id: uid("att"),
      exercise_id: ex.id,
      attempt_number: prevCount + 1,
      status: "in_progress",
      score: null,
      max_score: ex.questions.reduce((s, q) => s + q.points, 0),
      submitted_at: null,
      feedback: [],
    };
    state.attempts[att.id] = att;
    writeState(state);
    return { id: att.id, attempt_number: att.attempt_number, status: att.status } as T;
  }
  const attSubmitMatch = pathname.match(/^\/attempts\/([^/]+)\/submit$/);
  if (attSubmitMatch && method === "POST") {
    const att = state.attempts[attSubmitMatch[1]];
    if (!att) throw new ApiError(404);
    const ex = cur.exercises.find((e) => e.id === att.exercise_id);
    if (!ex) throw new ApiError(404);
    if (att.status !== "in_progress") {
      return {
        attempt_id: att.id,
        attempt_number: att.attempt_number,
        status: att.status,
        score: att.score,
        max_score: att.max_score,
        feedback: att.feedback,
      } as T;
    }
    const answersList = Array.isArray(body.answers)
      ? (body.answers as { question_id: string; response: Record<string, unknown> }[])
      : [];
    const ansByQ = new Map(answersList.map((a) => [a.question_id, a.response || {}]));
    let total = 0;
    let maxTotal = 0;
    const feedback = ex.questions.map((q) => {
      maxTotal += q.points;
      const g = gradeOfflineQuestion(q, ansByQ.get(q.id) || {});
      total += g.awarded_points;
      if (q.objective_code) {
        const prevObj = state.objective_scores[q.objective_code] || {
          r: 0,
          u: 0,
          a: 0,
          t: 0,
          evidence_count: 0,
          sessions: 0,
        };
        const pct = g.is_correct ? 100 : 20;
        const dim = (q.cognitive_dimension || "A").toUpperCase();
        if (dim === "R") prevObj.r = Math.round((prevObj.r * prevObj.evidence_count + pct) / (prevObj.evidence_count + 1));
        else if (dim === "U") prevObj.u = Math.round((prevObj.u * prevObj.evidence_count + pct) / (prevObj.evidence_count + 1));
        else if (dim === "T") prevObj.t = Math.round((prevObj.t * prevObj.evidence_count + pct) / (prevObj.evidence_count + 1));
        else prevObj.a = Math.round((prevObj.a * prevObj.evidence_count + pct) / (prevObj.evidence_count + 1));
        prevObj.evidence_count += 1;
        prevObj.sessions += 1;
        state.objective_scores[q.objective_code] = prevObj;
      }
      return {
        question_id: q.id,
        is_correct: g.is_correct,
        awarded_points: g.awarded_points,
        max_points: q.points,
        correct_answer: g.correct_answer,
        explanation: q.explanation,
      };
    });
    att.score = Number(total.toFixed(2));
    att.max_score = Number(maxTotal.toFixed(2));
    att.status = "scored";
    att.submitted_at = new Date().toISOString();
    att.feedback = feedback;
    if (ex.domain_code && maxTotal > 0) {
      const sk = state.skill_evidence[ex.domain_code] || { scores: [], last_band: ex.band_code };
      sk.scores.push(Math.round((total / maxTotal) * 100));
      if (ex.band_code) sk.last_band = ex.band_code;
      state.skill_evidence[ex.domain_code] = sk;
    }
    writeState(state);
    return {
      attempt_id: att.id,
      attempt_number: att.attempt_number,
      status: att.status,
      score: att.score,
      max_score: att.max_score,
      feedback,
    } as T;
  }

  // ---- Vocabulary & Flashcard Trainer (8,739 entries offline!) ----
  if (pathname === "/vocabulary/entries") {
    const vocab = await loadVocabulary();
    const q = (params.get("q") || "").trim().toLowerCase();
    const level = (params.get("level") || "").trim().toLowerCase();
    const pos = (params.get("pos") || "").trim().toLowerCase();
    const page = Math.max(1, Number(params.get("page") || 1));
    const pageSize = Math.min(100, Math.max(1, Number(params.get("page_size") || 30)));

    const matched = vocab.filter((e) => {
      if (level && !e.s.some((s) => (s.lv || "").toLowerCase() === level)) return false;
      if (pos && !e.s.some((s) => s.p.toLowerCase() === pos)) return false;
      if (q) {
        const hit =
          e.l.toLowerCase().includes(q) ||
          e.s.some(
            (s) =>
              s.vi.toLowerCase().includes(q) ||
              s.en.toLowerCase().includes(q) ||
              s.col.some((c) => c[0].toLowerCase().includes(q))
          );
        if (!hit) return false;
      }
      return true;
    });
    const start = (page - 1) * pageSize;
    const slice = matched.slice(start, start + pageSize).map((e) => {
      const pSense = (level ? e.s.find((s) => (s.lv || "").toLowerCase() === level) : null) || e.s[0] || null;
      return {
        id: e.id,
        lemma: e.l,
        frequency_band: e.f,
        pronunciations: [
          ...(e.us ? [{ id: `${e.id}-us`, accent: "en-US", ipa: e.us }] : []),
          ...(e.gb ? [{ id: `${e.id}-gb`, accent: "en-GB", ipa: e.gb }] : []),
        ],
        senses_count: e.s.length,
        primary_sense: pSense
          ? {
              id: pSense.id,
              part_of_speech: pSense.p,
              gloss_vi: pSense.vi,
              definition_en: pSense.en,
              level_code: pSense.lv,
            }
          : null,
      };
    });
    return {
      count: matched.length,
      next: start + pageSize < matched.length ? `?page=${page + 1}` : null,
      previous: page > 1 ? `?page=${page - 1}` : null,
      results: slice,
    } as T;
  }
  const vocabDetailMatch = pathname.match(/^\/vocabulary\/entries\/([^/]+)$/);
  if (vocabDetailMatch) {
    const vocab = await loadVocabulary();
    const e = vocab.find((x) => x.id === vocabDetailMatch[1]);
    if (!e) throw new ApiError(404);
    return {
      id: e.id,
      lemma: e.l,
      frequency_band: e.f,
      source: e.src,
      license_type: e.lic,
      pronunciations: [
        ...(e.us ? [{ id: `${e.id}-us`, accent: "en-US", ipa: e.us }] : []),
        ...(e.gb ? [{ id: `${e.id}-gb`, accent: "en-GB", ipa: e.gb }] : []),
      ],
      senses_count: e.s.length,
      primary_sense: e.s[0]
        ? {
            id: e.s[0].id,
            part_of_speech: e.s[0].p,
            gloss_vi: e.s[0].vi,
            definition_en: e.s[0].en,
            level_code: e.s[0].lv,
          }
        : null,
      word_family: e.wf.map(([lemma, relation_type], i) => ({ id: `${e.id}-wf-${i}`, lemma, relation_type })),
      senses: e.s.map((s) => ({
        id: s.id,
        sense_number: s.n,
        part_of_speech: s.p,
        definition_en: s.en,
        gloss_vi: s.vi,
        level_code: s.lv,
        topic_code: s.tc,
        register: s.reg,
        usage_note: s.nt,
        examples: s.ex.map(([sentence, translation_vi], i) => ({ id: `${s.id}-ex-${i}`, sentence, translation_vi })),
        collocations: s.col.map(([phrase, pattern, meaning], i) => ({ id: `${s.id}-col-${i}`, phrase, pattern, meaning })),
        outgoing_relations: s.rel.map(([relation_type, target_lemma, target_gloss_vi], i) => ({
          id: `${s.id}-rel-${i}`,
          relation_type,
          target_lemma,
          target_gloss_vi,
        })),
      })),
    } as T;
  }
  if (pathname === "/vocabulary/review") {
    const vocab = await loadVocabulary();
    const level = (params.get("level") || "").trim().toLowerCase();
    const bandCounts: Record<string, number> = {};
    for (const b of BAND_ORDER) bandCounts[b] = 0;
    for (const e of vocab) {
      const seenBands = new Set<string>();
      for (const s of e.s) {
        if (s.lv && !seenBands.has(s.lv)) {
          bandCounts[s.lv] = (bandCounts[s.lv] || 0) + 1;
          seenBands.add(s.lv);
        }
      }
    }
    const nowMs = Date.now();
    const cards: unknown[] = [];
    for (const e of vocab) {
      for (const s of e.s) {
        if (level && (s.lv || "").toLowerCase() !== level) continue;
        const st = state.vocab_states[s.id];
        const isDue = !st || Date.parse(st.due_at) <= nowMs;
        if (isDue) {
          cards.push({
            sense_id: s.id,
            lemma: e.l,
            part_of_speech: s.p,
            ipa: e.us || e.gb || "",
            level: s.lv,
            gloss_vi: s.vi,
            definition_en: s.en,
            example: s.ex[0]?.[0] || "",
            example_vi: s.ex[0]?.[1] || "",
            collocation: s.col[0]?.[0] || "",
            state: st?.state || "new",
          });
        }
        if (cards.length >= 25) break;
      }
      if (cards.length >= 25) break;
    }
    return { cards, curated_inventory_count: vocab.length, band_counts: bandCounts } as T;
  }
  const vocabAnswerMatch = pathname.match(/^\/vocabulary\/review\/([^/]+)\/answer$/);
  if (vocabAnswerMatch && method === "POST") {
    const sid = vocabAnswerMatch[1];
    const prev = state.vocab_states[sid] || {
      interval_days: 1,
      ease_factor: 2.5,
      due_at: new Date().toISOString(),
      state: "new",
      reviews: 0,
    };
    const res = nextSm2(prev.interval_days, prev.ease_factor, 0, String(body.response || "good"));
    state.vocab_states[sid] = {
      interval_days: res.interval_days,
      ease_factor: res.ease_factor,
      due_at: res.due_at,
      state: res.status,
      reviews: prev.reviews + 1,
    };
    writeState(state);
    return { interval_days: res.interval_days, state: res.status } as T;
  }

  // ---- Spaced Review Queue ----
  if (pathname === "/review/queue") {
    const nowMs = Date.now();
    const all = Object.values(state.review_items);
    const due = all.filter((i) => Date.parse(i.due_at) <= nowMs);
    const upcoming = all.filter((i) => Date.parse(i.due_at) > nowMs);
    const overdue = due.filter((i) => nowMs - Date.parse(i.due_at) > 86400_000);
    return {
      due_count: due.length,
      overdue_count: overdue.length,
      new_count: due.filter((i) => i.status === "new").length,
      due,
      upcoming,
    } as T;
  }
  const revAnsMatch = pathname.match(/^\/review\/items\/([^/]+)\/answer$/);
  if (revAnsMatch && method === "POST") {
    const item = state.review_items[revAnsMatch[1]];
    if (!item) throw new ApiError(404);
    const res = nextSm2(item.interval_days, item.ease_factor, item.lapse_count, String(body.response || "good"));
    item.interval_days = res.interval_days;
    item.ease_factor = res.ease_factor;
    item.lapse_count = res.lapse_count;
    item.due_at = res.due_at;
    item.status = res.status;
    writeState(state);
    return { item } as T;
  }

  // ---- Skill Studios (Listening, Reading, Writing, Speaking, Pronunciation, Communication) ----
  if (pathname === "/listening/tasks") {
    const tasks = cur.exercises
      .filter((e) => e.exercise_type === "listening_comprehension")
      .map((e) => {
        const sanitized = sanitizeExerciseForLearner(e);
        const safePayload = { ...(e.payload || {}) };
        delete safePayload.transcript;
        return { ...sanitized, payload: { ...safePayload, transcript_hidden: true } };
      });
    return { results: tasks } as T;
  }
  const lisAudioMatch = pathname.match(/^\/listening\/tasks\/([^/]+)\/audio-script$/);
  if (lisAudioMatch) {
    const ex = cur.exercises.find((e) => e.id === lisAudioMatch[1]);
    if (!ex) throw new ApiError(404);
    return {
      task_id: ex.id,
      audio_script: String(ex.payload?.transcript || ""),
      speaker: String(ex.payload?.speaker || ""),
      accent: String(ex.payload?.accent || "International English"),
      duration_seconds: Number(ex.payload?.duration_seconds || 30),
    } as T;
  }
  const lisTransMatch = pathname.match(/^\/listening\/tasks\/([^/]+)\/transcript$/);
  if (lisTransMatch) {
    const ex = cur.exercises.find((e) => e.id === lisTransMatch[1]);
    if (!ex) throw new ApiError(404);
    const attempted = Object.values(state.attempts).some(
      (a) => a.exercise_id === ex.id && a.status !== "in_progress"
    );
    if (!attempted) {
      throw new ApiError(403, {
        error: {
          code: "TRANSCRIPT_LOCKED",
          message: "Hãy hoàn thành và nộp lần làm bài Nghe đầu tiên trước khi mở bản transcript.",
          fields: {},
          request_id: uid("req"),
        },
      });
    }
    return { transcript: String(ex.payload?.transcript || "Transcript unavailable.") } as T;
  }
  if (pathname === "/reading/tasks") {
    return {
      results: cur.exercises
        .filter((e) => e.exercise_type === "reading_comprehension")
        .map(sanitizeExerciseForLearner),
    } as T;
  }
  if (pathname === "/pronunciation/tasks") {
    return {
      results: cur.exercises
        .filter((e) => e.exercise_type === "pronunciation_recording")
        .map(sanitizeExerciseForLearner),
    } as T;
  }
  if (pathname === "/communication/scenarios") {
    return {
      results: cur.exercises.filter((e) => e.exercise_type === "role_play").map(sanitizeExerciseForLearner),
    } as T;
  }
  const commRespMatch = pathname.match(/^\/communication\/scenarios\/([^/]+)\/responses$/);
  if (commRespMatch && method === "POST") {
    const ex = cur.exercises.find((e) => e.id === commRespMatch[1]);
    const alts = (ex?.payload?.alternative_expressions as { register: string; phrase: string }[]) || [
      { register: "Polite / Neutral", phrase: "Could we possibly review this together when you have a moment?" },
      { register: "Formal", phrase: "I would appreciate the opportunity to discuss this at your earliest convenience." },
    ];
    return {
      register: String(ex?.payload?.register || "neutral"),
      alternative_expressions: alts,
      note: "Đã lưu phản hồi giao tiếp! Hãy so sánh sắc thái lịch sự với các cách diễn đạt tham khảo bên trên.",
    } as T;
  }

  // Writing Studio
  if (pathname === "/writing/tasks") {
    return {
      results: cur.exercises.filter((e) => e.exercise_type === "writing_response").map(sanitizeExerciseForLearner),
    } as T;
  }
  if (pathname === "/writing/drafts") {
    if (method === "POST") {
      const text = String(body.original_text || "");
      const draft: StoredWritingDraft = {
        id: uid("w"),
        exercise: String(body.exercise || ""),
        original_text: text,
        word_count: text.trim() ? text.trim().split(/\s+/).length : 0,
        review_status: "draft",
        rubric_scores: {},
        revisions: [],
        updated_at: new Date().toISOString(),
      };
      state.writing_drafts[draft.id] = draft;
      writeState(state);
      return draft as T;
    }
    return { results: Object.values(state.writing_drafts) } as T;
  }
  const wDraftMatch = pathname.match(/^\/writing\/drafts\/([^/]+)$/);
  if (wDraftMatch) {
    const draft = state.writing_drafts[wDraftMatch[1]];
    if (!draft) throw new ApiError(404);
    if (method === "PATCH") {
      const text = String(body.original_text ?? draft.original_text);
      draft.original_text = text;
      draft.word_count = text.trim() ? text.trim().split(/\s+/).length : 0;
      draft.updated_at = new Date().toISOString();
      writeState(state);
    }
    return draft as T;
  }
  const wSubmitMatch = pathname.match(/^\/writing\/drafts\/([^/]+)\/submit$/);
  if (wSubmitMatch && method === "POST") {
    const draft = state.writing_drafts[wSubmitMatch[1]];
    if (!draft) throw new ApiError(404);
    draft.review_status = "submitted";
    if (body.rubric_scores && typeof body.rubric_scores === "object") {
      draft.rubric_scores = body.rubric_scores as Record<string, number>;
    }
    writeState(state);
    return draft as T;
  }
  const wRevMatch = pathname.match(/^\/writing\/submissions\/([^/]+)\/revisions$/);
  if (wRevMatch && method === "POST") {
    const draft = state.writing_drafts[wRevMatch[1]];
    if (!draft) throw new ApiError(404);
    const text = String(body.text || "");
    const rev = {
      id: uid("rev"),
      revision_number: draft.revisions.length + 1,
      text,
      word_count: text.trim() ? text.trim().split(/\s+/).length : 0,
    };
    draft.revisions.push(rev);
    writeState(state);
    return rev as T;
  }

  // Speaking Studio
  if (pathname === "/speaking/tasks") {
    return {
      results: cur.exercises.filter((e) => e.exercise_type === "speaking_response").map(sanitizeExerciseForLearner),
    } as T;
  }
  if (pathname === "/speaking/recordings/upload" && method === "POST") {
    const activeConsent = state.consents.find(
      (c) => c.consent_type === "audio_recording" && c.is_active
    );
    if (!activeConsent) {
      throw new ApiError(403, {
        error: {
          code: "CONSENT_REQUIRED",
          message: "Cần cấp quyền lưu bản ghi âm trước khi lưu file âm thanh trên thiết bị.",
          fields: {},
          request_id: uid("req"),
        },
      });
    }
    const form = options.body instanceof FormData ? options.body : null;
    const uploaded = form ? form.get("file") : null;
    const recId = uid("rec");
    let sizeBytes = 0;
    let mimeType = "audio/webm";
    if (uploaded instanceof Blob) {
      sizeBytes = uploaded.size;
      mimeType = uploaded.type || "audio/webm";
      await saveAudioBlob(recId, uploaded);
    }
    return {
      recording_id: recId,
      consent_id: activeConsent.id,
      mime_type: mimeType,
      size_bytes: sizeBytes,
      playback_url: `offline-audio://${recId}`,
    } as T;
  }
  if (pathname === "/speaking/submissions") {
    if (method === "POST") {
      const exId = String(body.exercise || "");
      const ex = cur.exercises.find((e) => e.id === exId);
      const isFallback = Boolean(body.is_text_fallback);
      const recId = isFallback
        ? null
        : typeof body.recording_id === "string" && body.recording_id
          ? body.recording_id
          : uid("rec");
      const sub: StoredSpeakingSubmission = {
        id: uid("sp"),
        exercise_id: exId,
        exercise_title: ex?.title || "Speaking Practice",
        recording_id: recId,
        is_text_fallback: isFallback,
        text_fallback: String(body.text_fallback || ""),
        created_at: new Date().toISOString(),
      };
      state.speaking_submissions.unshift(sub);
      if (!isFallback) {
        const sk = state.skill_evidence["SPK"] || { scores: [], last_band: ex?.band_code || "A1" };
        sk.scores.push(80);
        sk.last_band = ex?.band_code || sk.last_band;
        state.skill_evidence["SPK"] = sk;
      }
      writeState(state);
      return sub as T;
    }
    return { results: state.speaking_submissions } as T;
  }
  const spDelMatch = pathname.match(/^\/speaking\/recordings\/([^/]+)$/);
  if (spDelMatch && method === "DELETE") {
    await deleteAudioBlob(spDelMatch[1]);
    state.speaking_submissions = state.speaking_submissions.filter((s) => s.recording_id !== spDelMatch[1]);
    writeState(state);
    return undefined as T;
  }

  // ---- Assessments ----
  if (pathname === "/assessments/available") {
    return {
      results: cur.assessments.map((bp) => ({
        id: bp.id,
        code: bp.code,
        title: bp.title,
        description: bp.description,
        assessment_type: bp.assessment_type,
        version: 1,
        items_count: bp.items.length,
        disclaimer: "Đánh giá học tập nội bộ — không phải chứng chỉ CEFR chính thức.",
      })),
    } as T;
  }
  if (pathname === "/assessments/sessions" && method === "POST") {
    const bp = cur.assessments.find((a) => a.id === String(body.blueprint || ""));
    if (!bp) throw new ApiError(404);
    const qMap = new Map<string, RawQuestion>();
    for (const ex of cur.exercises) {
      for (const q of ex.questions) qMap.set(q.id, q);
    }
    const sid = uid("asess");
    state.assessment_sessions[sid] = { id: sid, blueprint_id: bp.id, title: bp.title };
    writeState(state);
    return {
      id: sid,
      title: bp.title,
      items: bp.items
        .map((it) => {
          const q = it.question_id ? qMap.get(it.question_id) : null;
          if (!q) return null;
          return {
            item_id: it.id,
            sequence: it.sequence,
            skill: it.skill,
            target_band: it.target_band_code,
            question_type: q.question_type,
            prompt: q.prompt,
            payload: q.payload,
            points: q.points,
          };
        })
        .filter(Boolean),
    } as T;
  }
  const asSubmitMatch = pathname.match(/^\/assessments\/sessions\/([^/]+)\/submit$/);
  if (asSubmitMatch && method === "POST") {
    const sess = state.assessment_sessions[asSubmitMatch[1]];
    if (!sess) throw new ApiError(404);
    const bp = cur.assessments.find((a) => a.id === sess.blueprint_id);
    if (!bp) throw new ApiError(404);
    const qMap = new Map<string, RawQuestion>();
    for (const ex of cur.exercises) {
      for (const q of ex.questions) qMap.set(q.id, q);
    }
    const respList = Array.isArray(body.responses)
      ? (body.responses as { item_id: string; response: Record<string, unknown> }[])
      : [];
    const respByItem = new Map(respList.map((r) => [r.item_id, r.response || {}]));
    let score = 0;
    let maxScore = 0;
    const bySkill: Record<string, { earned: number; max: number; count: number; band: string }> = {};
    for (const it of bp.items) {
      const q = it.question_id ? qMap.get(it.question_id) : null;
      if (!q) continue;
      maxScore += q.points;
      const g = gradeOfflineQuestion(q, respByItem.get(it.id) || {});
      score += g.awarded_points;
      const sBucket = bySkill[it.skill] || { earned: 0, max: 0, count: 0, band: it.target_band_code || "A1" };
      sBucket.earned += g.awarded_points;
      sBucket.max += q.points;
      sBucket.count += 1;
      bySkill[it.skill] = sBucket;
    }
    sess.score = Number(score.toFixed(2));
    sess.max_score = Number(maxScore.toFixed(2));
    sess.submitted_at = new Date().toISOString();
    const skill_profile = Object.entries(bySkill).map(([skill, v]) => {
      const pct = v.max > 0 ? Math.round((v.earned / v.max) * 100) : 0;
      const recBand = pct >= 80 ? v.band : "Pre-A1";
      const sk = state.skill_evidence[skill] || { scores: [], last_band: recBand };
      sk.scores.push(pct);
      sk.last_band = recBand;
      state.skill_evidence[skill] = sk;
      return {
        skill,
        score_pct: pct,
        recommended_band: recBand,
        confidence: v.count >= 3 ? "medium" : "low",
        evidence_count: v.count,
      };
    });
    writeState(state);
    return {
      score: sess.score,
      max_score: sess.max_score,
      skill_profile,
      limitations: "Kết quả nội bộ trên thiết bị nhằm gợi ý điểm học phù hợp, không phải chứng chỉ CEFR chính thức.",
    } as T;
  }

  // ---- Dashboard & Progress Analytics ----
  const buildSkillSnapshot = () =>
    cur.domains.map((d) => {
      const ev = state.skill_evidence[d.code];
      const count = ev?.scores.length || 0;
      const avg = count > 0 ? Math.round(ev.scores.reduce((a, b) => a + b, 0) / count) : null;
      return {
        skill: d.code,
        name: d.name,
        evidence_count: count,
        average_score: avg,
        estimated_band: ev?.last_band || null,
        confidence: count >= 5 ? "high" : count >= 2 ? "medium" : "low",
      };
    });

  if (pathname === "/analytics/dashboard") {
    const completedLessons = Object.values(state.lesson_progress).filter((p) => p.status === "completed").length;
    const masteredObjs = Object.values(state.objective_scores).filter((s) => computeMastery(s) >= 80).length;
    const nowMs = Date.now();
    const dueItems = Object.values(state.review_items).filter((i) => Date.parse(i.due_at) <= nowMs);
    const overdueItems = dueItems.filter((i) => nowMs - Date.parse(i.due_at) > 86400_000);
    const lastProgEntry = Object.entries(state.lesson_progress).sort((a, b) =>
      b[1].updated_at.localeCompare(a[1].updated_at)
    )[0];
    const contLesson = lastProgEntry ? cur.lessons.find((l) => l.id === lastProgEntry[0]) : null;
    const recentAssessments = Object.values(state.assessment_sessions)
      .filter((s) => s.submitted_at)
      .slice(-5)
      .map((s) => ({
        id: s.id,
        title: s.title,
        score: s.score ?? 0,
        max_score: s.max_score ?? 0,
        submitted_at: s.submitted_at ?? null,
      }));
    return {
      continue_learning: contLesson
        ? { lesson_id: contLesson.id, title: contLesson.title, updated_at: lastProgEntry[1].updated_at }
        : null,
      activity_summary: {
        completed_lessons: completedLessons,
        published_lessons_available: cur.lessons.length,
        attempts_submitted: Object.values(state.attempts).filter((a) => a.status !== "in_progress").length,
        vocabulary_tracked: Object.keys(state.vocab_states).length,
        mastered_objectives: masteredObjs,
      },
      review_summary: { due_count: dueItems.length, overdue_count: overdueItems.length },
      skill_snapshot: buildSkillSnapshot(),
      weak_areas: Object.entries(state.objective_scores)
        .filter(([, s]) => computeMastery(s) < 65)
        .slice(0, 6)
        .map(([code, s]) => ({
          objective_code: code,
          topic_title: cur.topics.find((t) => t.objectives.some((o) => o.code === code))?.title || code,
          score: computeMastery(s),
          status: "needs_review",
        })),
      recent_assessments: recentAssessments,
      content_availability: {
        topics: cur.topics.length,
        objectives: cur.topics.reduce((acc, t) => acc + t.objectives_count, 0),
        lessons_published: cur.lessons.length,
        lessons_verified: 0,
      },
      disclaimer: "Tiến độ lưu cục bộ 100% trên điện thoại (Offline APK). Không phải chứng chỉ CEFR chính thức.",
    } as T;
  }

  if (pathname === "/learning/progress") {
    const completedLessons = Object.values(state.lesson_progress).filter((p) => p.status === "completed").length;
    const inProgLessons = Object.values(state.lesson_progress).filter((p) => p.status === "in_progress").length;
    const tracked = Object.values(state.objective_scores);
    const nowMs = Date.now();
    return {
      completion: {
        completed_lessons: completedLessons,
        in_progress_lessons: inProgLessons,
        published_lessons_available: cur.lessons.length,
      },
      mastery: {
        mastered_objectives: tracked.filter((s) => computeMastery(s) >= 80).length,
        tracked_objectives: tracked.length,
        model_version: "1.0-offline",
        formula: "M = 0.15R + 0.25U + 0.35A + 0.25T",
      },
      retention: {
        due_reviews: Object.values(state.review_items).filter((i) => Date.parse(i.due_at) <= nowMs).length,
      },
      disclaimer: "Dữ liệu học tập và năng lực được tính toán xác định trực tiếp trên thiết bị.",
    } as T;
  }
  if (pathname === "/learning/progress/skills") return { results: buildSkillSnapshot() } as T;
  if (pathname === "/learning/progress/topics") {
    const rows = Object.entries(state.objective_scores).map(([code, s]) => {
      const topic = cur.topics.find((t) => t.objectives.some((o) => o.code === code));
      const obj = topic?.objectives.find((o) => o.code === code);
      const m = computeMastery(s);
      return {
        objective_id: obj?.id || code,
        objective_code: code,
        statement: obj?.statement || code,
        topic_code: topic?.code || "",
        domain_code: topic?.primary_domain_code || "GRA",
        r_score: s.r,
        u_score: s.u,
        a_score: s.a,
        t_score: s.t,
        mastery_score: m,
        status: m >= 80 ? "mastered" : m >= 55 ? "developing" : "needs_review",
        evidence_count: s.evidence_count,
        distinct_sessions: s.sessions,
      };
    });
    return { results: rows } as T;
  }

  throw new ApiError(404);
}
