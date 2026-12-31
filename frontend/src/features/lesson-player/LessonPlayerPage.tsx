import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowRight, Volume2 } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { apiRequest, ApiError } from "@/shared/api/client";
import { speakEnglish } from "@/shared/lib/tts";
import { ExerciseRunner, type ExerciseDetailDto } from "@/features/exercises/ExerciseRunner";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Textarea } from "@/shared/ui/Input";
import { RichText } from "@/shared/ui/RichText";
import { Alert, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface LessonBlockDto {
  id: string;
  block_type: string;
  sequence: number;
  content: Record<string, unknown>;
}

interface RelatedVocabDto {
  sense_id: string;
  entry_id: string;
  lemma: string;
  part_of_speech: string;
  level: string | null;
  ipa_us: string;
  ipa_gb: string;
  gloss_vi: string;
  definition_en: string;
  collocation: string;
}

interface NextLessonDto {
  id: string;
  code: string;
  title: string;
  band_code: string | null;
  domain_code: string;
}

interface LessonDetailDto {
  id: string;
  code: string;
  topic_code: string;
  domain_code: string;
  band_code: string | null;
  estimated_minutes: number;
  status: string;
  version: {
    id: string;
    version_number: number;
    title: string;
    summary: string;
    language_policy: string;
    objectives: { id: string; code: string; statement: string }[];
    blocks: LessonBlockDto[];
  };
  exercises: { id: string; code: string; title: string }[];
  related_vocabulary?: RelatedVocabDto[];
  next_lesson?: NextLessonDto | null;
}

function speakText(text: string, accent: "en-US" | "en-GB" = "en-US") {
  void speakEnglish(text, accent, 0.92);
}

export function LessonPlayerPage() {
  const { lessonId } = useParams<{ lessonId: string }>();
  const { uiLanguage } = useAuth();
  const isVi = uiLanguage === "vi";

  const [lesson, setLesson] = useState<LessonDetailDto | null>(null);
  const [loadedExercises, setLoadedExercises] = useState<ExerciseDetailDto[]>([]);
  const [completedBlocks, setCompletedBlocks] = useState<string[]>([]);
  const [lessonStatus, setLessonStatus] = useState<string>("in_progress");
  const [noteBody, setNoteBody] = useState("");
  const [notes, setNotes] = useState<{ id: string; body: string }[]>([]);
  const [statusBanner, setStatusBanner] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!lessonId) return;
    let active = true;
    setLoading(true);
    setError(null);
    setStatusBanner(null);
    (async () => {
      try {
        const detail = await apiRequest<LessonDetailDto>(`/curriculum/lessons/${lessonId}/`);
        await apiRequest(`/learning/lessons/${lessonId}/start/`, { method: "POST" });
        const resume = await apiRequest<{
          progress: { status: string } | null;
          completed_block_ids: string[];
        }>(`/learning/lessons/${lessonId}/resume/`);
        const noteRes = await apiRequest<{ results: { id: string; body: string }[] }>(
          `/learning/notes/?target_id=${lessonId}`
        );
        const exDetails = await Promise.all(
          detail.exercises.map((e) => apiRequest<ExerciseDetailDto>(`/exercises/${e.id}/`))
        );
        if (!active) return;
        setLesson(detail);
        setLoadedExercises(exDetails);
        setCompletedBlocks(resume.completed_block_ids || []);
        setLessonStatus(resume.progress?.status || "in_progress");
        setNotes(noteRes.results);
      } catch (err) {
        if (!active) return;
        setError(err instanceof ApiError ? err.message : "Failed to load lesson.");
      } finally {
        if (active) setLoading(false);
      }
    })();
    return () => {
      active = false;
    };
  }, [lessonId]);

  const markBlockRead = async (blockId: string, index: number) => {
    if (!lessonId) return;
    const res = await apiRequest<{ completed_block_ids: string[] }>(
      `/learning/lessons/${lessonId}/progress/`,
      {
        method: "PATCH",
        json: { completed_block_id: blockId, last_position: { block_index: index } },
      }
    );
    setCompletedBlocks(res.completed_block_ids || []);
  };

  const handleCompleteLesson = async () => {
    if (!lessonId) return;
    const res = await apiRequest<{ status: string; note?: string }>(
      `/learning/lessons/${lessonId}/complete/`,
      { method: "POST" }
    );
    setLessonStatus(res.status);
    setStatusBanner(
      isVi
        ? "Đã hoàn thành bài học và thêm mục tiêu vào lịch ôn tập giãn cách!"
        : res.note || "Lesson completed."
    );
  };

  const handleSaveNote = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!lessonId || !noteBody.trim()) return;
    const created = await apiRequest<{ id: string; body: string }>("/learning/notes/", {
      method: "POST",
      json: { target_type: "lesson", target_id: lessonId, body: noteBody.trim() },
    });
    setNotes((prev) => [created, ...prev]);
    setNoteBody("");
  };

  if (loading) return <LoadingState label={isVi ? "Đang tải bài học..." : "Loading lesson..."} />;
  if (error || !lesson) return <ErrorState message={error || "Lesson not found."} />;

  const readPercent =
    lesson.version.blocks.length > 0
      ? Math.round((completedBlocks.length / lesson.version.blocks.length) * 100)
      : 0;

  return (
    <div className="space-y-6 max-w-4xl">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <div className="flex flex-wrap items-center gap-2 mb-1.5">
            <Link to="/learning-path" className="text-xs text-teal-700 hover:underline font-medium">
              {isVi ? "← Lộ trình học" : "← Learning Path"}
            </Link>
            <span className="text-slate-300">·</span>
            <Link to="/curriculum" className="text-xs text-slate-600 hover:underline">
              {isVi ? "Chương trình" : "Curriculum"}
            </Link>
            {lesson.band_code && <Badge tone="indigo">{lesson.band_code}</Badge>}
            <Badge tone="teal">{lesson.domain_code}</Badge>
            <Badge tone="neutral">v{lesson.version.version_number}</Badge>
            <Badge tone={lessonStatus === "completed" ? "emerald" : "amber"}>
              {lessonStatus === "completed"
                ? isVi
                  ? "Đã hoàn thành"
                  : "Completed"
                : isVi
                  ? "Đang học"
                  : "In progress"}
            </Badge>
          </div>
          <h1 className="text-2xl font-bold text-slate-900">{lesson.version.title}</h1>
          <p className="text-sm text-slate-600 mt-1">{lesson.version.summary}</p>
        </div>
        <Button onClick={() => void handleCompleteLesson()} disabled={lessonStatus === "completed"}>
          {lessonStatus === "completed"
            ? isVi
              ? "Đã hoàn thành ✓"
              : "Lesson Completed"
            : isVi
              ? "Đánh dấu hoàn thành"
              : "Mark Lesson Complete"}
        </Button>
      </div>

      {/* Section reading progress bar */}
      <div className="space-y-1">
        <div className="flex items-center justify-between text-xs text-slate-600">
          <span>
            {isVi ? "Tiến độ đọc bài:" : "Reading progress:"} {completedBlocks.length}/{lesson.version.blocks.length}{" "}
            {isVi ? "mục" : "sections"} ({readPercent}%)
          </span>
          <span>
            {isVi ? "Thời lượng ước tính:" : "Estimated:"} ~{lesson.estimated_minutes}{" "}
            {isVi ? "phút" : "min"}
          </span>
        </div>
        <div className="h-2 w-full rounded-full bg-slate-200 overflow-hidden">
          <div
            className="h-full bg-teal-600 transition-all duration-300"
            style={{ width: `${readPercent}%` }}
          />
        </div>
      </div>

      {statusBanner && (
        <Alert tone="success">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <span>{statusBanner}</span>
            {lesson.next_lesson && (
              <Link to={`/lessons/${lesson.next_lesson.id}`}>
                <Button size="sm">
                  {isVi ? "Học bài tiếp theo" : "Next Lesson"} <ArrowRight className="h-4 w-4 ml-1" />
                </Button>
              </Link>
            )}
          </div>
        </Alert>
      )}

      {/* Learning Objectives */}
      <Card>
        <CardHeader>
          <CardTitle>{isVi ? "Mục tiêu bài học" : "Learning Objectives"}</CardTitle>
          <CardDescription>
            {isVi
              ? `Thời lượng ước tính: ${lesson.estimated_minutes} phút · Mức độ làm chủ được đo riêng qua bài tập và ôn tập giãn cách.`
              : `Estimated time: ${lesson.estimated_minutes} minutes · Mastery is tracked separately via practice & review evidence.`}
          </CardDescription>
        </CardHeader>
        <CardContent>
          <ul className="list-disc pl-5 space-y-1 text-sm text-slate-700">
            {lesson.version.objectives.map((o) => (
              <li key={o.id}>{o.statement}</li>
            ))}
          </ul>
        </CardContent>
      </Card>

      {/* Bilingual Content Blocks */}
      <div className="space-y-4">
        {lesson.version.blocks.map((block, idx) => {
          const isDone = completedBlocks.includes(block.id);
          const c = block.content;
          return (
            <Card key={block.id} className={isDone ? "border-emerald-200 bg-emerald-50/10" : ""}>
              <CardContent className="pt-5 space-y-2.5">
                {block.block_type === "heading" && (
                  <h2 className="text-lg font-semibold text-slate-900">{String(c.text || "")}</h2>
                )}
                {block.block_type === "paragraph" && (
                  <div className="space-y-2.5 text-sm text-slate-800 leading-relaxed">
                    {Boolean(c.text_vi) && (
                      <p>
                        <RichText text={String(c.text_vi)} />
                      </p>
                    )}
                    {Boolean(c.text_en) && (
                      <p className="text-slate-600 border-l-2 border-teal-200 pl-3">
                        <RichText text={String(c.text_en)} />
                      </p>
                    )}
                    {Boolean(c.text) && (
                      <p>
                        <RichText text={String(c.text)} />
                      </p>
                    )}
                  </div>
                )}
                {block.block_type === "table" && (
                  <div className="overflow-x-auto">
                    <table className="w-full text-sm border border-slate-200 rounded-lg overflow-hidden">
                      <thead className="bg-slate-50">
                        <tr>
                          {((c.headers as string[]) || []).map((h, i) => (
                            <th key={i} className="px-3 py-2 text-left border-b border-slate-200 font-semibold text-slate-800">
                              {h}
                            </th>
                          ))}
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-slate-100">
                        {((c.rows as string[][]) || []).map((row, ri) => (
                          <tr key={ri} className="hover:bg-slate-50/50">
                            {row.map((cell, ci) => (
                              <td key={ci} className="px-3 py-2 text-slate-700">
                                <RichText text={String(cell)} />
                              </td>
                            ))}
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
                {block.block_type === "example" && (
                  <div className="rounded-lg bg-teal-50/60 border border-teal-100 p-3.5 space-y-1.5">
                    <div className="flex items-start justify-between gap-3">
                      <p className="font-medium text-slate-900">
                        <RichText text={String(c.text || "")} />
                      </p>
                      <div className="flex items-center gap-1 shrink-0">
                        <button
                          type="button"
                          onClick={() => speakText(String(c.text || ""), "en-US")}
                          className="inline-flex items-center gap-1 rounded-md border border-teal-200 bg-white px-2 py-1 text-xs font-medium text-teal-800 hover:bg-teal-50 cursor-pointer"
                          title="Listen (US English)"
                        >
                          <Volume2 className="h-3.5 w-3.5" /> US
                        </button>
                        <button
                          type="button"
                          onClick={() => speakText(String(c.text || ""), "en-GB")}
                          className="inline-flex items-center gap-1 rounded-md border border-slate-200 bg-white px-2 py-1 text-xs font-medium text-slate-700 hover:bg-slate-50 cursor-pointer"
                          title="Listen (UK English)"
                        >
                          UK
                        </button>
                      </div>
                    </div>
                    {Boolean(c.translation_vi) && (
                      <p className="text-sm text-slate-600">
                        <RichText text={String(c.translation_vi)} />
                      </p>
                    )}
                    {Boolean(c.note) && (
                      <p className="text-xs text-teal-800">
                        💡 <RichText text={String(c.note)} />
                      </p>
                    )}
                  </div>
                )}
                {block.block_type === "common_errors" && (
                  <div className="space-y-2">
                    <p className="text-xs font-semibold uppercase tracking-wider text-rose-700">
                      {isVi ? "Lỗi sai thường gặp & Cách sửa" : "Common Errors & Corrections"}
                    </p>
                    {((c.items as { wrong: string; correct: string; explanation?: string }[]) || []).map(
                      (item, i) => (
                        <div key={i} className="rounded-lg border border-rose-100 bg-rose-50/40 p-3 text-sm space-y-1">
                          <p className="text-rose-700 line-through">✗ {item.wrong}</p>
                          <p className="text-emerald-800 font-medium">✓ {item.correct}</p>
                          {item.explanation && (
                            <p className="text-xs text-slate-600">
                              <RichText text={item.explanation} />
                            </p>
                          )}
                        </div>
                      )
                    )}
                  </div>
                )}
                {block.block_type === "transfer_task" && (
                  <div className="rounded-lg border border-indigo-200 bg-indigo-50/50 p-4 space-y-2">
                    <p className="text-xs font-semibold uppercase tracking-wider text-indigo-800">
                      {isVi ? "Nhiệm vụ vận dụng thực tế" : "Skill Transfer Task"}
                    </p>
                    <p className="text-sm text-slate-800">
                      <RichText text={String(c.prompt || "")} />
                    </p>
                  </div>
                )}

                <div className="pt-1 flex justify-end">
                  <Button
                    type="button"
                    size="sm"
                    variant={isDone ? "secondary" : "ghost"}
                    onClick={() => void markBlockRead(block.id, idx)}
                  >
                    {isDone
                      ? isVi
                        ? "Đã đọc ✓"
                        : "Checked ✓"
                      : isVi
                        ? "Đánh dấu đã hiểu"
                        : "Mark section read"}
                  </Button>
                </div>
              </CardContent>
            </Card>
          );
        })}
      </div>

      {/* Key Vocabulary Linked to This Lesson */}
      {lesson.related_vocabulary && lesson.related_vocabulary.length > 0 && (
        <Card>
          <CardHeader>
            <div className="flex items-center justify-between gap-2">
              <div>
                <CardTitle>
                  {isVi
                    ? `Từ vựng trọng tâm của bài (${lesson.related_vocabulary.length})`
                    : `Key Vocabulary for This Lesson (${lesson.related_vocabulary.length})`}
                </CardTitle>
                <CardDescription>
                  {isVi
                    ? `Từ vựng bám sát chủ đề ${lesson.topic_code} kèm phiên âm và phát âm mẫu.`
                    : `Curriculum-aligned vocabulary mapped to ${lesson.topic_code}.`}
                </CardDescription>
              </div>
              <Link to="/vocabulary">
                <Button size="sm" variant="outline">
                  {isVi ? "Mở Từ điển đầy đủ" : "Open Full Dictionary"}
                </Button>
              </Link>
            </div>
          </CardHeader>
          <CardContent className="grid sm:grid-cols-2 gap-3">
            {lesson.related_vocabulary.map((v) => (
              <div key={v.sense_id} className="rounded-lg border border-slate-200 bg-slate-50/70 p-3 text-sm space-y-1">
                <div className="flex items-center justify-between gap-2">
                  <span className="font-semibold text-slate-900">
                    {v.lemma}{" "}
                    <span className="text-xs font-normal text-slate-500">({v.part_of_speech})</span>
                  </span>
                  <div className="flex items-center gap-1.5">
                    {v.level && <Badge tone="indigo">{v.level}</Badge>}
                    <button
                      type="button"
                      className="text-xs text-teal-700 hover:underline cursor-pointer"
                      onClick={() => speakText(v.lemma, "en-US")}
                    >
                      🔊 {isVi ? "Nghe" : "Listen"}
                    </button>
                  </div>
                </div>
                {(v.ipa_us || v.ipa_gb) && (
                  <p className="text-xs font-mono text-teal-700">
                    {v.ipa_us ? `US ${v.ipa_us}` : ""} {v.ipa_gb ? `· UK ${v.ipa_gb}` : ""}
                  </p>
                )}
                <p className="text-slate-800 font-medium">{v.gloss_vi}</p>
                {v.collocation && (
                  <p className="text-xs text-emerald-800">Collocation: {v.collocation}</p>
                )}
              </div>
            ))}
          </CardContent>
        </Card>
      )}

      {/* Practice Exercises */}
      {loadedExercises.map((ex) => (
        <ExerciseRunner key={ex.id} exercise={ex} />
      ))}

      {/* Personal Notes */}
      <Card>
        <CardHeader>
          <CardTitle>{isVi ? "Ghi chú cá nhân của bạn" : "Personal Lesson Notes"}</CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          <form onSubmit={handleSaveNote} className="space-y-2">
            <Textarea
              aria-label="Write a personal note"
              placeholder={
                isVi
                  ? "Ghi lại quy tắc bạn hay quên hoặc câu ví dụ tự đặt cho bài này..."
                  : "Write your takeaway or question for this lesson..."
              }
              value={noteBody}
              onChange={(e) => setNoteBody(e.target.value)}
            />
            <Button type="submit" size="sm">
              {isVi ? "Lưu ghi chú" : "Save Note"}
            </Button>
          </form>
          {notes.length > 0 && (
            <ul className="space-y-2 pt-2">
              {notes.map((n) => (
                <li key={n.id} className="rounded-lg border border-slate-200 bg-slate-50 p-3 text-sm text-slate-800">
                  {n.body}
                </li>
              ))}
            </ul>
          )}
        </CardContent>
      </Card>

      {/* Seamless Next Lesson Footer */}
      <Card className="border-teal-200 bg-teal-50/30">
        <CardContent className="pt-5 flex flex-wrap items-center justify-between gap-4">
          <div className="space-y-1">
            <p className="text-xs font-semibold uppercase tracking-wider text-teal-800">
              {isVi ? "Bước tiếp theo" : "Up Next"}
            </p>
            {lesson.next_lesson ? (
              <p className="font-semibold text-slate-900">
                [{lesson.next_lesson.band_code} · {lesson.next_lesson.domain_code}] {lesson.next_lesson.title}
              </p>
            ) : (
              <p className="font-semibold text-slate-900">
                {isVi
                  ? "Bạn đã đi tới bài cuối cùng của lộ trình! Hãy làm bài kiểm tra tổng hợp hoặc ôn tập giãn cách."
                  : "You reached the final lesson! Review due items or take a level assessment."}
              </p>
            )}
          </div>
          <div className="flex flex-wrap gap-2">
            {lessonStatus !== "completed" && (
              <Button variant="outline" onClick={() => void handleCompleteLesson()}>
                {isVi ? "Hoàn thành bài này" : "Complete Lesson"}
              </Button>
            )}
            {lesson.next_lesson ? (
              <Link to={`/lessons/${lesson.next_lesson.id}`}>
                <Button>
                  {isVi ? "Bài tiếp theo" : "Next Lesson"} <ArrowRight className="h-4 w-4 ml-1" />
                </Button>
              </Link>
            ) : (
              <Link to="/assessments">
                <Button>{isVi ? "Mở Đánh giá năng lực" : "Open Assessments"}</Button>
              </Link>
            )}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
