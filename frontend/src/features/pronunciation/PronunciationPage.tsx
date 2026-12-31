import { useEffect, useMemo, useRef, useState } from "react";
import { CheckCircle2, Mic, Play, RefreshCw, Square, Volume2, XCircle } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { apiRequest } from "@/shared/api/client";
import {
  resolvePreferredAccent,
  speakEnglish,
  stopSpeaking,
  type EnglishAccent,
} from "@/shared/lib/tts";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface MinimalPair {
  word_a: string;
  ipa_a: string;
  word_b: string;
  ipa_b: string;
}

interface PronunciationTask {
  id: string;
  band_code?: string | null;
  title: string;
  instructions: string;
  payload: {
    level?: string;
    target_contrast?: string;
    minimal_pairs?: MinimalPair[];
    sentence_drill?: string;
    intelligibility_note?: string;
  };
}

interface QuizQuestion {
  pair: MinimalPair;
  target: "a" | "b";
  answered: "a" | "b" | null;
}

const BANDS = ["Pre-A1", "A1", "A2", "B1", "B2", "C1", "C2"];

function getTaskBand(task: PronunciationTask): string {
  return task.band_code || task.payload?.level || "A1";
}

export function PronunciationPage() {
  const { uiLanguage, profile } = useAuth();
  const isVi = uiLanguage === "vi";

  const [tasks, setTasks] = useState<PronunciationTask[]>([]);
  const [bandFilter, setBandFilter] = useState<string>("");
  const [selectedTaskId, setSelectedTaskId] = useState<string>("");
  const [accent, setAccent] = useState<EnglishAccent>(() =>
    resolvePreferredAccent(profile?.target_variant, "en-US")
  );
  const [slowMode, setSlowMode] = useState(false);

  // Interactive Minimal-Pair Quiz state
  const [quiz, setQuiz] = useState<QuizQuestion | null>(null);
  const [quizScore, setQuizScore] = useState({ correct: 0, total: 0 });

  // Quick Imitate & Compare local session recorder (never uploaded)
  const [imitateRec, setImitateRec] = useState(false);
  const [imitateUrl, setImitateUrl] = useState<string | null>(null);
  const [imitateErr, setImitateErr] = useState<string | null>(null);
  const recorderRef = useRef<MediaRecorder | null>(null);
  const chunksRef = useRef<BlobPart[]>([]);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    void apiRequest<{ results: PronunciationTask[] }>("/pronunciation/tasks/")
      .then((d) => {
        setTasks(d.results);
        if (d.results.length > 0) setSelectedTaskId(d.results[0].id);
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load pronunciation tasks."))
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

  const speakWord = (text: string) => {
    void speakEnglish(text, accent, slowMode ? 0.7 : 0.88);
  };

  const startNextQuiz = (pairs: MinimalPair[]) => {
    if (pairs.length === 0) return;
    const pair = pairs[Math.floor(Math.random() * pairs.length)];
    const target: "a" | "b" = Math.random() < 0.5 ? "a" : "b";
    setQuiz({ pair, target, answered: null });
    void speakEnglish(target === "a" ? pair.word_a : pair.word_b, accent, slowMode ? 0.72 : 0.88);
  };

  const answerQuiz = (choice: "a" | "b") => {
    if (!quiz || quiz.answered !== null) return;
    const isCorrect = choice === quiz.target;
    setQuiz({ ...quiz, answered: choice });
    setQuizScore((s) => ({ correct: s.correct + (isCorrect ? 1 : 0), total: s.total + 1 }));
  };

  const toggleImitateRecord = async () => {
    setImitateErr(null);
    if (imitateRec) {
      recorderRef.current?.stop();
      setImitateRec(false);
      return;
    }
    if (
      typeof navigator === "undefined" ||
      !navigator.mediaDevices?.getUserMedia ||
      typeof MediaRecorder === "undefined"
    ) {
      setImitateErr(
        isVi
          ? "Thiết bị/trình duyệt chưa hỗ trợ ghi âm so sánh nhanh."
          : "Quick microphone imitation recording is unavailable on this browser."
      );
      return;
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const rec = new MediaRecorder(stream);
      chunksRef.current = [];
      rec.ondataavailable = (ev) => {
        if (ev.data.size > 0) chunksRef.current.push(ev.data);
      };
      rec.onstop = () => {
        const blob = new Blob(chunksRef.current, { type: rec.mimeType || "audio/webm" });
        setImitateUrl((prev) => {
          if (prev) URL.revokeObjectURL(prev);
          return URL.createObjectURL(blob);
        });
        stream.getTracks().forEach((t) => t.stop());
      };
      recorderRef.current = rec;
      rec.start();
      setImitateRec(true);
    } catch {
      setImitateErr(
        isVi
          ? "Không truy cập được micro để ghi âm so sánh."
          : "Microphone permission was denied."
      );
    }
  };

  if (loading) return <LoadingState label={isVi ? "Đang tải phòng luyện phát âm..." : "Loading pronunciation lab..."} />;
  if (error) return <ErrorState message={error} />;
  if (tasks.length === 0) {
    return <EmptyState title={isVi ? "Chưa có bài luyện phát âm nào" : "No published pronunciation tasks yet"} />;
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 flex items-center gap-2">
            <Volume2 className="h-6 w-6 text-teal-700" aria-hidden="true" />
            <span>{isVi ? "Phòng luyện Phát âm (Pronunciation Lab)" : "Pronunciation Lab"}</span>
          </h1>
          <p className="text-sm text-slate-600 mt-1">
            {isVi
              ? "Nghe mẫu US/UK → Phân biệt cặp âm tối thiểu (Minimal-Pair Quiz) → Nhại lại & tự so sánh. Ưu tiên độ rõ ràng quốc tế."
              : "Listen US/UK → Discriminate minimal pairs → Imitate & compare. Prioritizes international intelligibility."}
          </p>
        </div>

        {/* Voice accent & speed toolbar */}
        <div className="flex flex-wrap items-center gap-2">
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
          <Button
            size="sm"
            variant={slowMode ? "primary" : "outline"}
            onClick={() => setSlowMode((v) => !v)}
          >
            {slowMode ? (isVi ? "Chậm (0.7x)" : "Slow (0.7x)") : isVi ? "Tốc độ thường" : "Normal speed"}
          </Button>
        </div>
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
      <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-2.5">
        {filteredTasks.map((t) => {
          const active = activeTask?.id === t.id;
          return (
            <button
              key={t.id}
              type="button"
              onClick={() => {
                setSelectedTaskId(t.id);
                setQuiz(null);
              }}
              className={`text-left rounded-xl border p-3 transition-all ${
                active
                  ? "border-teal-600 bg-teal-50/70 ring-1 ring-teal-500"
                  : "border-slate-200 bg-white hover:bg-slate-50"
              }`}
            >
              <div className="flex items-center justify-between gap-2 mb-1">
                <Badge tone="indigo">{getTaskBand(t)}</Badge>
                {t.payload.target_contrast && (
                  <span className="text-[11px] font-mono text-teal-700 truncate">
                    {t.payload.target_contrast}
                  </span>
                )}
              </div>
              <p className="text-sm font-semibold text-slate-900 line-clamp-2">{t.title}</p>
            </button>
          );
        })}
      </div>

      {activeTask && (
        <Card>
          <CardHeader>
            <div className="flex flex-wrap gap-2 mb-1">
              <Badge tone="indigo">{getTaskBand(activeTask)}</Badge>
              {activeTask.payload.target_contrast && (
                <Badge tone="teal">
                  {isVi ? "Cặp âm mục tiêu:" : "Target Contrast:"} {activeTask.payload.target_contrast}
                </Badge>
              )}
            </div>
            <CardTitle>{activeTask.title}</CardTitle>
            <CardDescription>{activeTask.instructions}</CardDescription>
          </CardHeader>
          <CardContent className="space-y-5">
            {/* Minimal pairs grid */}
            <div className="grid sm:grid-cols-3 gap-3">
              {(activeTask.payload.minimal_pairs || []).map((pair, idx) => (
                <div key={idx} className="rounded-xl border border-slate-200 p-3.5 bg-slate-50 space-y-2.5">
                  <div className="flex items-center justify-between gap-2">
                    <div>
                      <p className="font-semibold text-slate-900">{pair.word_a}</p>
                      <p className="text-xs font-mono text-teal-700">{pair.ipa_a}</p>
                    </div>
                    <Button size="sm" variant="outline" onClick={() => speakWord(pair.word_a)}>
                      <Volume2 className="h-3.5 w-3.5" aria-hidden="true" />
                      <span>{isVi ? "Nghe" : "Listen"}</span>
                    </Button>
                  </div>
                  <div className="flex items-center justify-between gap-2 border-t border-slate-200 pt-2.5">
                    <div>
                      <p className="font-semibold text-slate-900">{pair.word_b}</p>
                      <p className="text-xs font-mono text-indigo-700">{pair.ipa_b}</p>
                    </div>
                    <Button size="sm" variant="outline" onClick={() => speakWord(pair.word_b)}>
                      <Volume2 className="h-3.5 w-3.5" aria-hidden="true" />
                      <span>{isVi ? "Nghe" : "Listen"}</span>
                    </Button>
                  </div>
                </div>
              ))}
            </div>

            {/* Interactive Minimal-Pair Discrimination Quiz */}
            {(activeTask.payload.minimal_pairs || []).length > 0 && (
              <div className="rounded-xl border border-indigo-200 bg-indigo-50/30 p-4 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <p className="text-sm font-semibold text-indigo-800">
                      {isVi
                        ? "Luyện tai: Nghe & Chọn từ đúng (Minimal-Pair Quiz)"
                        : "Ear Training: Minimal-Pair Discrimination Quiz"}
                    </p>
                    <p className="text-xs text-slate-600">
                      {isVi
                        ? "Bấm phát âm, lắng nghe kỹ sự khác biệt nguyên âm/phụ âm và chọn từ bạn vừa nghe."
                        : "Play the hidden word, listen closely to the sound contrast, and pick the word you heard."}
                    </p>
                  </div>
                  <div className="flex items-center gap-2">
                    {quizScore.total > 0 && (
                      <Badge tone="emerald">
                        {isVi ? "Điểm:" : "Score:"} {quizScore.correct}/{quizScore.total}
                      </Badge>
                    )}
                    <Button
                      size="sm"
                      onClick={() => startNextQuiz(activeTask.payload.minimal_pairs || [])}
                    >
                      <RefreshCw className="h-3.5 w-3.5" aria-hidden="true" />
                      <span>
                        {quiz ? (isVi ? "Câu tiếp theo" : "Next Word") : isVi ? "Bắt đầu nghe thử" : "Start Quiz"}
                      </span>
                    </Button>
                  </div>
                </div>

                {quiz && (
                  <div className="rounded-lg border border-slate-200 bg-white p-4 space-y-3">
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-xs font-medium text-slate-600">
                        {isVi ? "Bạn vừa nghe thấy từ nào?" : "Which word did you hear?"}
                      </span>
                      <Button
                        size="sm"
                        variant="secondary"
                        onClick={() =>
                          speakWord(quiz.target === "a" ? quiz.pair.word_a : quiz.pair.word_b)
                        }
                      >
                        <Play className="h-3.5 w-3.5" aria-hidden="true" />
                        <span>{isVi ? "Nghe lại" : "Replay"}</span>
                      </Button>
                    </div>

                    <div className="grid grid-cols-2 gap-3">
                      {(["a", "b"] as const).map((side) => {
                        const word = side === "a" ? quiz.pair.word_a : quiz.pair.word_b;
                        const ipa = side === "a" ? quiz.pair.ipa_a : quiz.pair.ipa_b;
                        const isPicked = quiz.answered === side;
                        const isRight = quiz.target === side;
                        let style = "border-slate-200 bg-slate-50 hover:bg-slate-100";
                        if (quiz.answered !== null) {
                          if (isRight) style = "border-emerald-500 bg-emerald-50 ring-1 ring-emerald-500";
                          else if (isPicked) style = "border-rose-500 bg-rose-50 ring-1 ring-rose-500";
                        }
                        return (
                          <button
                            key={side}
                            type="button"
                            disabled={quiz.answered !== null}
                            onClick={() => answerQuiz(side)}
                            className={`rounded-xl border p-3 text-left transition-all ${style}`}
                          >
                            <p className="font-semibold text-base text-slate-900">{word}</p>
                            <p className="text-xs font-mono text-teal-700 mt-0.5">{ipa}</p>
                          </button>
                        );
                      })}
                    </div>

                    {quiz.answered !== null && (
                      <div className="flex items-center gap-2 text-xs font-medium">
                        {quiz.answered === quiz.target ? (
                          <>
                            <CheckCircle2 className="h-4 w-4 text-emerald-600" />
                            <span className="text-emerald-700">
                              {isVi ? "Chính xác! Tai bạn đã phân biệt đúng cặp âm này." : "Correct! Great ear for this contrast."}
                            </span>
                          </>
                        ) : (
                          <>
                            <XCircle className="h-4 w-4 text-rose-600" />
                            <span className="text-rose-700">
                              {isVi
                                ? `Đáp án đúng là "${quiz.target === "a" ? quiz.pair.word_a : quiz.pair.word_b}" (${quiz.target === "a" ? quiz.pair.ipa_a : quiz.pair.ipa_b}). Hãy bấm nghe lại cả hai từ để so sánh!`
                                : `Correct answer: "${quiz.target === "a" ? quiz.pair.word_a : quiz.pair.word_b}" (${quiz.target === "a" ? quiz.pair.ipa_a : quiz.pair.ipa_b}). Replay both to compare.`}
                            </span>
                          </>
                        )}
                      </div>
                    )}
                  </div>
                )}
              </div>
            )}

            {/* Sentence Drill + Quick Imitate & Compare */}
            {activeTask.payload.sentence_drill && (
              <div className="rounded-xl border border-teal-200 bg-teal-50/50 p-4 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <p className="text-xs font-semibold uppercase text-teal-800">
                      {isVi ? "Câu luyện ngữ điệu & nối âm (Sentence Drill)" : "Sentence Drill"}
                    </p>
                    <p className="text-sm font-medium text-slate-900 mt-1">
                      {activeTask.payload.sentence_drill}
                    </p>
                  </div>
                  <div className="flex flex-wrap gap-2">
                    <Button size="sm" onClick={() => speakWord(activeTask.payload.sentence_drill!)}>
                      <Play className="h-3.5 w-3.5" aria-hidden="true" />
                      <span>{isVi ? "Nghe câu mẫu" : "Play Sentence"}</span>
                    </Button>
                    <Button
                      size="sm"
                      variant={imitateRec ? "danger" : "outline"}
                      onClick={() => void toggleImitateRecord()}
                    >
                      {imitateRec ? (
                        <>
                          <Square className="h-3.5 w-3.5" aria-hidden="true" />
                          <span>{isVi ? "Dừng nhại" : "Stop"}</span>
                        </>
                      ) : (
                        <>
                          <Mic className="h-3.5 w-3.5" aria-hidden="true" />
                          <span>{isVi ? "Thu âm nhại theo" : "Imitate & Compare"}</span>
                        </>
                      )}
                    </Button>
                  </div>
                </div>
                {imitateErr && <Alert tone="warning">{imitateErr}</Alert>}
                {imitateUrl && (
                  <div className="flex flex-wrap items-center gap-2 pt-1">
                    <span className="text-xs text-slate-600">
                      {isVi ? "Giọng của bạn (lưu tạm để so sánh):" : "Your imitation (temporary replay):"}
                    </span>
                    <audio controls src={imitateUrl} className="h-9 max-w-xs" />
                  </div>
                )}
              </div>
            )}

            {activeTask.payload.intelligibility_note && (
              <Alert tone="info">{activeTask.payload.intelligibility_note}</Alert>
            )}
          </CardContent>
        </Card>
      )}
    </div>
  );
}
