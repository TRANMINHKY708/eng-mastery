import { useEffect, useMemo, useRef, useState } from "react";
import { Mic, Play, Square, Trash2 } from "lucide-react";
import { useOptionalAuth } from "@/app/AuthContext";
import { apiRequest, ApiError, getApiBaseUrl, isOfflineMode } from "@/shared/api/client";
import { getAudioBlob } from "@/shared/lib/offlineAudioStore";
import type { ConsentRecordDto } from "@/shared/types/api";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Textarea } from "@/shared/ui/Input";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface SpeakingTask {
  id: string;
  band_code?: string | null;
  title: string;
  instructions: string;
  payload: {
    level?: string;
    audience?: string;
    purpose?: string;
    recommended_seconds?: number;
    guiding_points?: string[];
    pronunciation_disclaimer?: string;
  };
  rubric?: {
    code: string;
    version: number;
    criteria: { code: string; name: string; description: string; max_score: number }[];
  };
}

interface SpeakingSubmissionDto {
  id: string;
  exercise_title: string;
  recording_id: string | null;
  is_text_fallback: boolean;
  text_fallback: string;
  created_at: string;
}

const BANDS = ["Pre-A1", "A1", "A2", "B1", "B2", "C1", "C2"];

function getTaskBand(task: SpeakingTask): string {
  return task.band_code || task.payload?.level || "A1";
}

function formatSeconds(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

export function SpeakingPage() {
  const auth = useOptionalAuth();
  const isVi = auth?.uiLanguage === "vi";

  const [tasks, setTasks] = useState<SpeakingTask[]>([]);
  const [bandFilter, setBandFilter] = useState<string>("");
  const [selectedTaskId, setSelectedTaskId] = useState<string>("");
  const [submissions, setSubmissions] = useState<SpeakingSubmissionDto[]>([]);
  const [hasConsent, setHasConsent] = useState(false);
  const [recording, setRecording] = useState(false);
  const [elapsedSec, setElapsedSec] = useState(0);
  const [audioBlob, setAudioBlob] = useState<Blob | null>(null);
  const [audioUrl, setAudioUrl] = useState<string | null>(null);
  const [playbackUrls, setPlaybackUrls] = useState<Record<string, string>>({});
  const [micError, setMicError] = useState<string | null>(null);
  const [textFallback, setTextFallback] = useState("");
  const [fluencyScore, setFluencyScore] = useState(4);
  const [clarityScore, setClarityScore] = useState(4);
  const [notice, setNotice] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const chunksRef = useRef<BlobPart[]>([]);
  const timerRef = useRef<number | null>(null);

  const load = async () => {
    setLoading(true);
    setError(null);
    try {
      const [tRes, cRes, sRes] = await Promise.all([
        apiRequest<{ results: SpeakingTask[] }>("/speaking/tasks/"),
        apiRequest<{ results: ConsentRecordDto[] }>("/privacy/consents/"),
        apiRequest<{ results: SpeakingSubmissionDto[] }>("/speaking/submissions/"),
      ]);
      setTasks(tRes.results);
      setHasConsent(cRes.results.some((c) => c.consent_type === "audio_recording" && c.is_active));
      setSubmissions(sRes.results);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load speaking tasks.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void load();
    return () => {
      if (timerRef.current) window.clearInterval(timerRef.current);
    };
  }, []);

  const filteredTasks = useMemo(() => {
    if (!bandFilter) return tasks;
    return tasks.filter((t) => getTaskBand(t) === bandFilter);
  }, [tasks, bandFilter]);

  const availableBands = useMemo(() => {
    const present = new Set(tasks.map(getTaskBand));
    return BANDS.filter((b) => present.has(b));
  }, [tasks]);

  const grantConsent = async () => {
    await apiRequest("/privacy/consents/", {
      method: "POST",
      json: { consent_type: "audio_recording", version: "1.0", granted: true },
    });
    setHasConsent(true);
    setNotice(
      isVi
        ? "Đã cấp quyền lưu trữ ghi âm. Bạn có thể xóa bất kỳ bản ghi nào bất cứ lúc nào."
        : "Audio storage consent granted. You may delete any recording anytime."
    );
  };

  const startRecording = async () => {
    setMicError(null);
    if (
      typeof navigator === "undefined" ||
      !navigator.mediaDevices?.getUserMedia ||
      typeof MediaRecorder === "undefined"
    ) {
      setMicError(
        isVi
          ? "Trình duyệt hoặc thiết bị này chưa hỗ trợ ghi âm micro. Bạn có thể dùng phần nhập văn bản thay thế bên dưới (không tính là bằng chứng Nói)."
          : "Microphone recording is unavailable in this browser. You can use the text fallback below (not counted as speaking evidence)."
      );
      return;
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const recorder = new MediaRecorder(stream);
      chunksRef.current = [];
      recorder.ondataavailable = (ev) => {
        if (ev.data.size > 0) chunksRef.current.push(ev.data);
      };
      recorder.onstop = () => {
        const blob = new Blob(chunksRef.current, { type: recorder.mimeType || "audio/webm" });
        setAudioBlob(blob);
        setAudioUrl((prev) => {
          if (prev) URL.revokeObjectURL(prev);
          return URL.createObjectURL(blob);
        });
        stream.getTracks().forEach((t) => t.stop());
      };
      mediaRecorderRef.current = recorder;
      recorder.start();
      setElapsedSec(0);
      setRecording(true);
      timerRef.current = window.setInterval(() => {
        setElapsedSec((s) => s + 1);
      }, 1000);
    } catch {
      setMicError(
        isVi
          ? "Quyền micro bị từ chối hoặc chưa tìm thấy micro. Bạn có thể dùng phần nhập văn bản bên dưới để tiếp tục luyện tập."
          : "Microphone permission denied or no microphone detected. Use the text fallback below to keep practicing."
      );
    }
  };

  const stopRecording = () => {
    mediaRecorderRef.current?.stop();
    setRecording(false);
    if (timerRef.current) {
      window.clearInterval(timerRef.current);
      timerRef.current = null;
    }
  };

  const submitRecording = async (taskId: string) => {
    if (!audioBlob) return;
    setError(null);
    setNotice(null);
    try {
      const form = new FormData();
      form.append("file", audioBlob, "speaking-response.webm");
      const uploaded = await apiRequest<{ recording_id: string }>("/speaking/recordings/upload/", {
        method: "POST",
        body: form,
      });
      await apiRequest("/speaking/submissions/", {
        method: "POST",
        json: {
          exercise: taskId,
          recording_id: uploaded.recording_id,
          self_assessment: {
            fluency_coherence: fluencyScore,
            pronunciation_intelligibility: clarityScore,
          },
        },
      });
      if (audioUrl) URL.revokeObjectURL(audioUrl);
      setAudioBlob(null);
      setAudioUrl(null);
      setElapsedSec(0);
      setNotice(
        isVi
          ? "Đã lưu bản ghi âm luyện nói thành công!"
          : "Speaking recording submitted with consent."
      );
      await load();
    } catch (err) {
      setError(
        err instanceof ApiError
          ? err.message
          : err instanceof Error
            ? err.message
            : "Submission failed."
      );
    }
  };

  const loadPlaybackForRecording = async (recId: string) => {
    if (playbackUrls[recId]) return;
    if (isOfflineMode()) {
      const blob = await getAudioBlob(recId);
      if (blob) {
        const url = URL.createObjectURL(blob);
        setPlaybackUrls((prev) => ({ ...prev, [recId]: url }));
      } else {
        setError(
          isVi
            ? "Không tìm thấy tệp ghi âm cục bộ trên thiết bị này."
            : "Local audio file was not found on this device."
        );
      }
    } else {
      setPlaybackUrls((prev) => ({
        ...prev,
        [recId]: `${getApiBaseUrl()}/media/${recId}/`,
      }));
    }
  };

  const submitTextFallback = async (taskId: string) => {
    if (!textFallback.trim()) return;
    await apiRequest("/speaking/submissions/", {
      method: "POST",
      json: { exercise: taskId, is_text_fallback: true, text_fallback: textFallback.trim() },
    });
    setTextFallback("");
    setNotice(
      isVi
        ? "Đã lưu bản nháp văn bản (được gắn nhãn rõ KHÔNG phải bằng chứng kỹ năng Nói)."
        : "Text fallback saved (clearly labeled as NOT speaking/pronunciation evidence)."
    );
    await load();
  };

  const deleteRecording = async (recId: string) => {
    await apiRequest(`/speaking/recordings/${recId}/`, { method: "DELETE" });
    if (playbackUrls[recId]?.startsWith("blob:")) {
      URL.revokeObjectURL(playbackUrls[recId]);
    }
    setPlaybackUrls((prev) => {
      const next = { ...prev };
      delete next[recId];
      return next;
    });
    setNotice(
      isVi ? "Đã xóa vĩnh viễn bản ghi âm khỏi bộ nhớ." : "Recording permanently deleted from storage."
    );
    await load();
  };

  if (loading) return <LoadingState label={isVi ? "Đang tải phòng luyện nói..." : "Loading speaking studio..."} />;
  if (error && tasks.length === 0) return <ErrorState message={error} onRetry={() => void load()} />;
  if (tasks.length === 0) {
    return <EmptyState title={isVi ? "Chưa có bài luyện nói nào" : "No published speaking tasks yet"} />;
  }

  const task = filteredTasks.find((t) => t.id === selectedTaskId) || filteredTasks[0] || tasks[0];

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 flex items-center gap-2">
            <Mic className="h-6 w-6 text-teal-700" aria-hidden="true" />
            <span>{isVi ? "Phòng luyện Nói (Speaking Studio)" : "Speaking Studio"}</span>
          </h1>
          <p className="text-sm text-slate-600 mt-1">
            {isVi
              ? "Ghi âm, nghe lại, tự chấm theo tiêu chí phát âm & trôi chảy, và xóa bản ghi bất cứ lúc nào."
              : "Record, replay, evaluate against the speaking rubric, and delete your recordings anytime."}
          </p>
        </div>
        {filteredTasks.length > 1 && (
          <select
            aria-label="Select speaking prompt"
            className="h-10 rounded-lg border border-slate-300 bg-white px-3 text-sm text-slate-900 max-w-sm"
            value={task.id}
            onChange={(e) => setSelectedTaskId(e.target.value)}
          >
            {filteredTasks.map((t) => (
              <option key={t.id} value={t.id}>
                [{getTaskBand(t)}] {t.title}
              </option>
            ))}
          </select>
        )}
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

      <Alert tone="info">
        {task.payload.pronunciation_disclaimer ||
          (isVi
            ? "Phát âm không bao giờ bị chấm điểm ảo chỉ từ văn bản. Hãy tự nghe lại giọng mình và đối chiếu với tiêu chí."
            : "Pronunciation is never scored from text transcripts alone. Listen to your own replay against the rubric.")}
      </Alert>

      {notice && <Alert tone="success">{notice}</Alert>}
      {error && <Alert tone="error">{error}</Alert>}
      {micError && <Alert tone="warning">{micError}</Alert>}

      <Card>
        <CardHeader>
          <div className="flex flex-wrap gap-2 mb-1">
            <Badge tone="indigo">{getTaskBand(task)}</Badge>
            <Badge tone="teal">
              {isVi ? "Gợi ý:" : "Recommended:"} {task.payload.recommended_seconds || 60}s
            </Badge>
            <Badge tone={hasConsent ? "emerald" : "amber"}>
              {hasConsent
                ? isVi
                  ? "Đã cấp quyền lưu âm thanh"
                  : "Audio storage consent granted"
                : isVi
                  ? "Cần cấp quyền để lưu ghi âm"
                  : "Consent required to save audio"}
            </Badge>
          </div>
          <CardTitle>{task.title}</CardTitle>
          <CardDescription>{task.instructions}</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          {task.payload.guiding_points && (
            <ul className="list-disc pl-5 text-sm text-slate-700 space-y-1">
              {task.payload.guiding_points.map((p, i) => (
                <li key={i}>{p}</li>
              ))}
            </ul>
          )}

          {!hasConsent && (
            <div className="rounded-lg border border-amber-200 bg-amber-50 p-3 flex flex-wrap items-center justify-between gap-2">
              <p className="text-xs text-amber-900">
                {isVi
                  ? "Bản ghi âm KHÔNG được lưu trữ nếu chưa có sự đồng ý rõ ràng của bạn. Cấp quyền để lưu và nghe lại bài nói."
                  : "Recordings are NOT persisted without your explicit consent. Grant consent to upload and save submissions."}
              </p>
              <Button size="sm" onClick={() => void grantConsent()}>
                {isVi ? "Cấp quyền lưu ghi âm" : "Grant Audio Storage Consent"}
              </Button>
            </div>
          )}

          <div className="flex flex-wrap items-center gap-2">
            {!recording ? (
              <Button onClick={() => void startRecording()}>
                <Mic className="h-4 w-4" aria-hidden="true" />
                <span>{isVi ? "Bắt đầu ghi âm" : "Start Microphone Recording"}</span>
              </Button>
            ) : (
              <Button variant="danger" onClick={stopRecording}>
                <Square className="h-4 w-4" aria-hidden="true" />
                <span>
                  {isVi ? "Dừng ghi âm" : "Stop Recording"} ({formatSeconds(elapsedSec)})
                </span>
              </Button>
            )}
          </div>

          {audioUrl && (
            <div className="rounded-xl border border-teal-200 bg-teal-50/50 p-4 space-y-3">
              <audio controls src={audioUrl} className="w-full max-w-md h-10" />
              <div className="grid sm:grid-cols-2 gap-3 text-xs">
                <label className="space-y-1 block">
                  <span className="font-medium text-slate-700">
                    {isVi ? `Tự chấm Độ trôi chảy: ${fluencyScore}/5` : `Fluency self-rating: ${fluencyScore}/5`}
                  </span>
                  <input
                    type="range"
                    min={1}
                    max={5}
                    value={fluencyScore}
                    onChange={(e) => setFluencyScore(Number(e.target.value))}
                    className="w-full accent-teal-600"
                  />
                </label>
                <label className="space-y-1 block">
                  <span className="font-medium text-slate-700">
                    {isVi ? `Tự chấm Độ rõ ràng: ${clarityScore}/5` : `Intelligibility self-rating: ${clarityScore}/5`}
                  </span>
                  <input
                    type="range"
                    min={1}
                    max={5}
                    value={clarityScore}
                    onChange={(e) => setClarityScore(Number(e.target.value))}
                    className="w-full accent-teal-600"
                  />
                </label>
              </div>
              <div className="flex flex-wrap gap-2">
                <Button variant="primary" disabled={!hasConsent} onClick={() => void submitRecording(task.id)}>
                  {isVi ? "Lưu bản ghi âm" : "Submit Recording"}
                </Button>
                <Button
                  variant="outline"
                  onClick={() => {
                    if (audioUrl) URL.revokeObjectURL(audioUrl);
                    setAudioBlob(null);
                    setAudioUrl(null);
                  }}
                >
                  {isVi ? "Hủy bản nháp" : "Discard Preview"}
                </Button>
              </div>
            </div>
          )}

          <div className="pt-4 border-t border-slate-200 space-y-2">
            <p className="text-xs font-semibold text-slate-600 uppercase">
              {isVi
                ? "Không có micro? Ghi nháp văn bản (Không tính làm bằng chứng Nói)"
                : "No Microphone? Text Fallback (Not Counted as Speaking Evidence)"}
            </p>
            <Textarea
              aria-label="Text fallback response"
              placeholder={isVi ? "Viết ý bạn muốn nói thành tiếng..." : "Draft what you would say aloud..."}
              value={textFallback}
              onChange={(e) => setTextFallback(e.target.value)}
            />
            <Button size="sm" variant="outline" onClick={() => void submitTextFallback(task.id)}>
              {isVi ? "Lưu bản nháp văn bản" : "Save Text Fallback"}
            </Button>
          </div>
        </CardContent>
      </Card>

      {submissions.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>
              {isVi ? `Lịch sử bài luyện nói (${submissions.length})` : `Your Speaking Submissions (${submissions.length})`}
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {submissions.map((s) => (
              <div
                key={s.id}
                className="flex flex-col gap-2 rounded-lg border border-slate-200 p-3 text-sm"
              >
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <p className="font-medium text-slate-900">{s.exercise_title}</p>
                    <div className="flex flex-wrap items-center gap-2 mt-1">
                      <Badge tone={s.is_text_fallback ? "neutral" : "emerald"}>
                        {s.is_text_fallback
                          ? isVi
                            ? "Nháp văn bản (không tính bằng chứng Nói)"
                            : "Text fallback (not speaking evidence)"
                          : isVi
                            ? "Đã ghi âm"
                            : "Audio recorded"}
                      </Badge>
                      <span className="text-xs text-slate-500">
                        {new Date(s.created_at).toLocaleString()}
                      </span>
                    </div>
                  </div>
                  <div className="flex items-center gap-2">
                    {s.recording_id && !playbackUrls[s.recording_id] && (
                      <Button
                        size="sm"
                        variant="outline"
                        onClick={() => void loadPlaybackForRecording(s.recording_id!)}
                      >
                        <Play className="h-3.5 w-3.5" aria-hidden="true" />
                        <span>{isVi ? "Nghe lại" : "Replay"}</span>
                      </Button>
                    )}
                    {s.recording_id && (
                      <Button
                        size="sm"
                        variant="danger"
                        onClick={() => void deleteRecording(s.recording_id!)}
                      >
                        <Trash2 className="h-3.5 w-3.5" aria-hidden="true" />
                        <span>{isVi ? "Xóa ghi âm" : "Delete Recording"}</span>
                      </Button>
                    )}
                  </div>
                </div>
                {s.recording_id && playbackUrls[s.recording_id] && (
                  <audio controls src={playbackUrls[s.recording_id]} className="w-full max-w-md h-9" />
                )}
                {s.is_text_fallback && s.text_fallback && (
                  <p className="text-xs text-slate-600 bg-slate-50 rounded p-2 whitespace-pre-wrap">
                    {s.text_fallback}
                  </p>
                )}
              </div>
            ))}
          </CardContent>
        </Card>
      )}
    </div>
  );
}
