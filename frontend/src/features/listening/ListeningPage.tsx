import { useEffect, useMemo, useState } from "react";
import { Headphones, Play, Square, FileText, Volume2 } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { apiRequest, ApiError } from "@/shared/api/client";
import { resolvePreferredAccent, speakEnglish, stopSpeaking, type EnglishAccent } from "@/shared/lib/tts";
import { ExerciseRunner, type ExerciseDetailDto } from "@/features/exercises/ExerciseRunner";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface ListeningTask extends ExerciseDetailDto {
  band_code?: string | null;
  payload: {
    level?: string;
    accent?: string;
    duration_seconds?: number;
    speaker?: string;
    transcript_hidden?: boolean;
    audio_fallback_note?: string;
  };
}

interface AudioScriptResponse {
  task_id: string;
  audio_script: string;
  speaker?: string;
  accent?: string;
  duration_seconds?: number;
}

const BANDS = ["Pre-A1", "A1", "A2", "B1", "B2", "C1", "C2"];

function getTaskBand(task: ListeningTask): string {
  return task.band_code || task.payload?.level || "A1";
}

export function ListeningPage() {
  const { uiLanguage, profile } = useAuth();
  const isVi = uiLanguage === "vi";

  const [tasks, setTasks] = useState<ListeningTask[]>([]);
  const [bandFilter, setBandFilter] = useState<string>("");
  const [selectedTaskId, setSelectedTaskId] = useState<string>("");
  const [transcript, setTranscript] = useState<Record<string, string>>({});
  const [audioScripts, setAudioScripts] = useState<Record<string, string>>({});
  const [transcriptError, setTranscriptError] = useState<string | null>(null);
  const [speed, setSpeed] = useState<number>(1.0);
  const [accent, setAccent] = useState<EnglishAccent>(() =>
    resolvePreferredAccent(profile?.target_variant, "en-US")
  );
  const [playingTaskId, setPlayingTaskId] = useState<string | null>(null);
  const [playCount, setPlayCount] = useState<Record<string, number>>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    void apiRequest<{ results: ListeningTask[] }>("/listening/tasks/")
      .then((d) => {
        setTasks(d.results);
        if (d.results.length > 0) setSelectedTaskId(d.results[0].id);
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load listening tasks."))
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

  const playTaskAudio = async (task: ListeningTask) => {
    setTranscriptError(null);
    if (playingTaskId === task.id) {
      await stopSpeaking();
      setPlayingTaskId(null);
      return;
    }

    try {
      let script = audioScripts[task.id] || transcript[task.id];
      if (!script) {
        const res = await apiRequest<AudioScriptResponse>(`/listening/tasks/${task.id}/audio-script/`);
        script = res.audio_script;
        if (script) {
          setAudioScripts((prev) => ({ ...prev, [task.id]: script }));
        }
      }
      if (!script) {
        setTranscriptError(
          isVi
            ? "Bài nghe này chưa có kịch bản âm thanh để phát."
            : "No audio script is available for this listening task yet."
        );
        return;
      }

      setPlayingTaskId(task.id);
      setPlayCount((prev) => ({ ...prev, [task.id]: (prev[task.id] || 0) + 1 }));
      await speakEnglish(script, accent, speed, () => {
        setPlayingTaskId((cur) => (cur === task.id ? null : cur));
      });
    } catch (err) {
      setPlayingTaskId(null);
      setTranscriptError(
        err instanceof ApiError
          ? err.message
          : isVi
            ? "Không thể tải âm thanh cho bài nghe này."
            : "Could not load audio for this listening task."
      );
    }
  };

  const revealTranscript = async (taskId: string) => {
    setTranscriptError(null);
    try {
      const res = await apiRequest<{ transcript: string }>(`/listening/tasks/${taskId}/transcript/`);
      setTranscript((prev) => ({ ...prev, [taskId]: res.transcript }));
    } catch (err) {
      setTranscriptError(
        err instanceof ApiError
          ? err.message
          : isVi
            ? "Hãy hoàn thành và nộp lần làm bài Nghe đầu tiên trước khi mở bản transcript."
            : "Complete and submit your first listening attempt before unlocking the transcript."
      );
    }
  };

  if (loading) return <LoadingState label={isVi ? "Đang tải bài luyện nghe..." : "Loading listening tasks..."} />;
  if (error) return <ErrorState message={error} />;
  if (tasks.length === 0) {
    return (
      <EmptyState
        title={isVi ? "Chưa có bài luyện nghe nào" : "No published listening tasks yet"}
      />
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 flex items-center gap-2">
          <Headphones className="h-6 w-6 text-teal-700" aria-hidden="true" />
          <span>{isVi ? "Phòng luyện Nghe (Listening Studio)" : "Listening Studio"}</span>
        </h1>
        <p className="text-sm text-slate-600 mt-1">
          {isVi
            ? "Lần nghe đầu tiên sẽ ẩn transcript để rèn kỹ năng nghe hiểu thật. Nộp bài làm để mở khóa bản transcript đầy đủ."
            : "First listen hides the transcript to build authentic comprehension. Submit an attempt to unlock the full transcript."}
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
        {availableBands.map((b) => {
          const count = tasks.filter((t) => getTaskBand(t) === b).length;
          return (
            <Button
              key={b}
              size="sm"
              variant={bandFilter === b ? "primary" : "outline"}
              onClick={() => setBandFilter(b)}
            >
              {b} ({count})
            </Button>
          );
        })}
      </div>

      {/* Task selector strip */}
      <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
        {filteredTasks.map((t) => {
          const active = activeTask?.id === t.id;
          return (
            <button
              key={t.id}
              type="button"
              onClick={() => {
                void stopSpeaking();
                setPlayingTaskId(null);
                setSelectedTaskId(t.id);
                setTranscriptError(null);
              }}
              className={`text-left rounded-xl border p-3 transition-all ${
                active
                  ? "border-teal-600 bg-teal-50/70 ring-1 ring-teal-500"
                  : "border-slate-200 bg-white hover:bg-slate-50"
              }`}
            >
              <div className="flex items-center justify-between gap-2 mb-1">
                <Badge tone="indigo">{getTaskBand(t)}</Badge>
                <span className="text-[11px] text-slate-500">
                  {t.payload.duration_seconds || 30}s
                </span>
              </div>
              <p className="text-sm font-semibold text-slate-900 line-clamp-2">{t.title}</p>
            </button>
          );
        })}
      </div>

      {transcriptError && <Alert tone="warning">{transcriptError}</Alert>}

      {activeTask && (
        <div key={activeTask.id} className="space-y-4">
          <Card>
            <CardHeader>
              <div className="flex flex-wrap items-center gap-2 mb-1">
                <Badge tone="indigo">{getTaskBand(activeTask)}</Badge>
                <Badge tone="teal">{activeTask.payload.accent || "International English"}</Badge>
                <Badge tone="neutral">{activeTask.payload.duration_seconds || 30}s</Badge>
                {activeTask.payload.speaker && (
                  <Badge tone="neutral">{activeTask.payload.speaker}</Badge>
                )}
                {(playCount[activeTask.id] || 0) > 0 && (
                  <Badge tone="emerald">
                    {isVi ? `Đã nghe ${playCount[activeTask.id]} lần` : `Played ${playCount[activeTask.id]}x`}
                  </Badge>
                )}
              </div>
              <CardTitle>{activeTask.title}</CardTitle>
              <CardDescription>{activeTask.instructions}</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              {/* Audio player control panel */}
              <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 space-y-3">
                <div className="flex flex-wrap items-center gap-2">
                  <Button
                    size="sm"
                    variant={playingTaskId === activeTask.id ? "danger" : "primary"}
                    onClick={() => void playTaskAudio(activeTask)}
                  >
                    {playingTaskId === activeTask.id ? (
                      <>
                        <Square className="h-4 w-4" aria-hidden="true" />
                        <span>{isVi ? "Dừng phát" : "Stop Audio"}</span>
                      </>
                    ) : (
                      <>
                        <Play className="h-4 w-4" aria-hidden="true" />
                        <span>{isVi ? "Phát bài nghe" : "Play Audio"}</span>
                      </>
                    )}
                  </Button>

                  <Button
                    size="sm"
                    variant="outline"
                    onClick={() => void revealTranscript(activeTask.id)}
                  >
                    <FileText className="h-4 w-4" aria-hidden="true" />
                    <span>
                      {isVi ? "Mở Transcript (Sau khi nộp bài)" : "Reveal Transcript (After Attempt)"}
                    </span>
                  </Button>
                </div>

                <div className="flex flex-wrap items-center gap-4 text-xs">
                  <div className="flex items-center gap-1.5">
                    <span className="font-medium text-slate-600">
                      {isVi ? "Tốc độ:" : "Speed:"}
                    </span>
                    {[0.75, 1.0, 1.25].map((r) => (
                      <Button
                        key={r}
                        size="sm"
                        variant={speed === r ? "primary" : "outline"}
                        onClick={() => setSpeed(r)}
                      >
                        {r}x
                      </Button>
                    ))}
                  </div>

                  <div className="flex items-center gap-1.5">
                    <Volume2 className="h-3.5 w-3.5 text-slate-500" aria-hidden="true" />
                    <span className="font-medium text-slate-600">
                      {isVi ? "Giọng đọc:" : "Voice:"}
                    </span>
                    <Button
                      size="sm"
                      variant={accent === "en-US" ? "primary" : "outline"}
                      onClick={() => setAccent("en-US")}
                    >
                      US
                    </Button>
                    <Button
                      size="sm"
                      variant={accent === "en-GB" ? "primary" : "outline"}
                      onClick={() => setAccent("en-GB")}
                    >
                      UK
                    </Button>
                  </div>
                </div>
              </div>

              {activeTask.payload.audio_fallback_note && (
                <p className="text-xs text-slate-500">{activeTask.payload.audio_fallback_note}</p>
              )}

              {transcript[activeTask.id] && (
                <div className="rounded-lg border border-teal-200 bg-teal-50/60 p-4 text-sm text-slate-800 space-y-1.5">
                  <p className="text-xs font-semibold uppercase text-teal-800">
                    {isVi ? "Bản ghi âm đã mở khóa (Transcript)" : "Unlocked Transcript"}
                  </p>
                  <p className="leading-relaxed whitespace-pre-line">{transcript[activeTask.id]}</p>
                </div>
              )}
            </CardContent>
          </Card>

          <ExerciseRunner exercise={activeTask} />
        </div>
      )}
    </div>
  );
}
