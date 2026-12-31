import { useEffect, useMemo, useState } from "react";
import { BookOpen, Eye, EyeOff, FileText, Play, Square } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { apiRequest } from "@/shared/api/client";
import { resolvePreferredAccent, speakEnglish, stopSpeaking } from "@/shared/lib/tts";
import { ExerciseRunner, type ExerciseDetailDto } from "@/features/exercises/ExerciseRunner";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { QuickDictionaryModal } from "@/shared/ui/QuickDictionaryModal";
import { EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface ReadingTask extends ExerciseDetailDto {
  band_code?: string | null;
  payload: {
    genre?: string;
    level?: string;
    passage?: string;
    annotations?: { term: string; gloss_vi: string }[];
  };
}

const BANDS = ["Pre-A1", "A1", "A2", "B1", "B2", "C1", "C2"];

function getTaskBand(task: ReadingTask): string {
  return task.band_code || task.payload?.level || "A1";
}

export function ReadingPage() {
  const { uiLanguage, profile } = useAuth();
  const isVi = uiLanguage === "vi";

  const [tasks, setTasks] = useState<ReadingTask[]>([]);
  const [bandFilter, setBandFilter] = useState<string>("");
  const [selectedTaskId, setSelectedTaskId] = useState<string>("");
  const [showGlosses, setShowGlosses] = useState(true);
  const [readingAloud, setReadingAloud] = useState(false);
  const [lookupWord, setLookupWord] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    void apiRequest<{ results: ReadingTask[] }>("/reading/tasks/")
      .then((d) => {
        // Show tasks with connected passages first, while keeping all reading exercises accessible
        const sorted = [...d.results].sort((a, b) => {
          const ha = a.payload?.passage ? 0 : 1;
          const hb = b.payload?.passage ? 0 : 1;
          return ha - hb;
        });
        setTasks(sorted);
        if (sorted.length > 0) setSelectedTaskId(sorted[0].id);
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load reading tasks."))
      .finally(() => setLoading(false));

    return () => {
      void stopSpeaking();
    };
  }, []);

  const filteredTasks = useMemo(() => {
    if (!bandFilter) return tasks;
    return tasks.filter((t) => getTaskBand(t) === bandFilter);
  }, [tasks, bandFilter]);

  const activeTask = useMemo(() => {
    return filteredTasks.find((t) => t.id === selectedTaskId) || filteredTasks[0] || null;
  }, [filteredTasks, selectedTaskId]);

  const availableBands = useMemo(() => {
    const present = new Set(tasks.map(getTaskBand));
    return BANDS.filter((b) => present.has(b));
  }, [tasks]);

  const toggleReadAloud = async (passage: string) => {
    if (readingAloud) {
      await stopSpeaking();
      setReadingAloud(false);
      return;
    }
    setReadingAloud(true);
    const accent = resolvePreferredAccent(profile?.target_variant, "en-US");
    await speakEnglish(passage, accent, 0.92, () => setReadingAloud(false));
  };

  if (loading) return <LoadingState label={isVi ? "Đang tải bài đọc hiểu..." : "Loading reading passages..."} />;
  if (error) return <ErrorState message={error} />;
  if (tasks.length === 0) {
    return <EmptyState title={isVi ? "Chưa có bài đọc hiểu nào" : "No published reading tasks yet"} />;
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 flex items-center gap-2">
          <FileText className="h-6 w-6 text-teal-700" aria-hidden="true" />
          <span>{isVi ? "Phòng luyện Đọc hiểu (Reading Workspace)" : "Reading Workspace"}</span>
        </h1>
        <p className="text-sm text-slate-600 mt-1">
          {isVi
            ? "Đọc bài khóa theo cấp độ, chạm trực tiếp vào bất kỳ từ nào để tra từ điển nhanh (IPA + phát âm) và làm bài kiểm tra đọc hiểu."
            : "Read connected passages by CEFR level, click any word for instant dictionary lookup, and verify explicit & inferred evidence."}
        </p>
      </div>

      {/* Band filter pills */}
      <div className="flex flex-wrap gap-2">
        <Button
          size="sm"
          variant={bandFilter === "" ? "primary" : "outline"}
          onClick={() => setBandFilter("")}
        >
          {isVi ? `Tất cả (${tasks.length})` : `All (${tasks.length})`}
        </Button>
        {availableBands.map((b) => (
          <Button
            key={b}
            size="sm"
            variant={bandFilter === b ? "primary" : "outline"}
            onClick={() => setBandFilter(b)}
          >
            {b}
          </Button>
        ))}
      </div>

      {/* Task selector cards */}
      <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
        {filteredTasks.map((t) => {
          const active = activeTask?.id === t.id;
          return (
            <button
              key={t.id}
              type="button"
              onClick={() => {
                void stopSpeaking();
                setReadingAloud(false);
                setSelectedTaskId(t.id);
              }}
              className={`text-left rounded-xl border p-3 transition-all ${
                active
                  ? "border-teal-600 bg-teal-50/70 ring-1 ring-teal-500"
                  : "border-slate-200 bg-white hover:bg-slate-50"
              }`}
            >
              <div className="flex items-center justify-between gap-2 mb-1">
                <Badge tone="indigo">{getTaskBand(t)}</Badge>
                {t.payload?.genre && (
                  <span className="text-[11px] text-slate-500 truncate">{t.payload.genre}</span>
                )}
              </div>
              <p className="text-sm font-semibold text-slate-900 line-clamp-2">{t.title}</p>
            </button>
          );
        })}
      </div>

      {activeTask && (
        <div key={activeTask.id} className="space-y-4">
          <Card>
            <CardHeader>
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <div className="flex flex-wrap gap-2 mb-1">
                    <Badge tone="indigo">{getTaskBand(activeTask)}</Badge>
                    {activeTask.payload?.genre && <Badge tone="neutral">{activeTask.payload.genre}</Badge>}
                  </div>
                  <CardTitle>{activeTask.title}</CardTitle>
                  <CardDescription>{activeTask.instructions}</CardDescription>
                </div>

                {activeTask.payload?.passage && (
                  <div className="flex flex-wrap gap-2">
                    <Button
                      size="sm"
                      variant={readingAloud ? "danger" : "outline"}
                      onClick={() => void toggleReadAloud(activeTask.payload.passage!)}
                    >
                      {readingAloud ? (
                        <>
                          <Square className="h-3.5 w-3.5" aria-hidden="true" />
                          <span>{isVi ? "Dừng đọc" : "Stop"}</span>
                        </>
                      ) : (
                        <>
                          <Play className="h-3.5 w-3.5" aria-hidden="true" />
                          <span>{isVi ? "Đọc thành tiếng" : "Read Aloud"}</span>
                        </>
                      )}
                    </Button>
                    {activeTask.payload.annotations && activeTask.payload.annotations.length > 0 && (
                      <Button
                        size="sm"
                        variant="outline"
                        onClick={() => setShowGlosses((v) => !v)}
                      >
                        {showGlosses ? (
                          <>
                            <EyeOff className="h-3.5 w-3.5" aria-hidden="true" />
                            <span>{isVi ? "Ẩn chú thích" : "Hide Glosses"}</span>
                          </>
                        ) : (
                          <>
                            <Eye className="h-3.5 w-3.5" aria-hidden="true" />
                            <span>{isVi ? "Hiện chú thích" : "Show Glosses"}</span>
                          </>
                        )}
                      </Button>
                    )}
                  </div>
                )}
              </div>
            </CardHeader>

            {activeTask.payload?.passage && (
              <CardContent className="space-y-4">
                <p className="text-xs text-teal-700 flex items-center gap-1.5">
                  <BookOpen className="h-3.5 w-3.5" aria-hidden="true" />
                  <span>
                    {isVi
                      ? "Mẹo: Chạm vào bất kỳ từ tiếng Anh nào trong đoạn văn để tra từ điển nhanh."
                      : "Tip: Click any English word in the passage to look it up instantly."}
                  </span>
                </p>

                <article className="rounded-xl border border-slate-200 bg-slate-50 p-5 text-base leading-relaxed text-slate-900">
                  {activeTask.payload.passage.split(/(\s+)/).map((token, idx) => {
                    const cleanWord = token.replace(/^[^A-Za-z]+|[^A-Za-z'-]+$/g, "");
                    if (!cleanWord || cleanWord.length < 2) {
                      return <span key={idx}>{token}</span>;
                    }
                    return (
                      <button
                        key={idx}
                        type="button"
                        onClick={() => setLookupWord(cleanWord)}
                        className="inline rounded px-0.5 hover:bg-teal-100/80 hover:text-teal-900 transition-colors cursor-pointer"
                      >
                        {token}
                      </button>
                    );
                  })}
                </article>

                {showGlosses &&
                  activeTask.payload.annotations &&
                  activeTask.payload.annotations.length > 0 && (
                    <div>
                      <p className="text-xs font-semibold uppercase text-slate-500 mb-2">
                        {isVi ? "Chú thích từ vựng trọng tâm" : "Vocabulary Annotations"}
                      </p>
                      <div className="flex flex-wrap gap-2">
                        {activeTask.payload.annotations.map((a, idx) => (
                          <button
                            key={idx}
                            type="button"
                            onClick={() => setLookupWord(a.term)}
                            className="cursor-pointer"
                          >
                            <Badge tone="teal">
                              {a.term}: {a.gloss_vi}
                            </Badge>
                          </button>
                        ))}
                      </div>
                    </div>
                  )}
              </CardContent>
            )}
          </Card>

          <ExerciseRunner exercise={activeTask} />
        </div>
      )}

      <QuickDictionaryModal
        open={lookupWord !== null}
        initialQuery={lookupWord ?? ""}
        onClose={() => setLookupWord(null)}
      />
    </div>
  );
}
