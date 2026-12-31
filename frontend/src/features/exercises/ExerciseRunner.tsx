import { useState } from "react";
import { apiRequest, ApiError } from "@/shared/api/client";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Input } from "@/shared/ui/Input";
import { Alert } from "@/shared/ui/StateView";

export interface QuestionDto {
  id: string;
  sequence: number;
  question_type: string;
  prompt: string;
  payload: Record<string, unknown>;
  points: number;
}

export interface ExerciseDetailDto {
  id: string;
  code: string;
  exercise_type: string;
  title: string;
  instructions: string;
  questions: QuestionDto[];
}

interface QuestionFeedback {
  question_id: string;
  is_correct: boolean | null;
  awarded_points: number | null;
  max_points: number;
  correct_answer?: unknown;
  explanation?: string;
}

interface SubmitResult {
  attempt_id: string;
  attempt_number: number;
  status: string;
  score: number | null;
  max_score: number;
  feedback: QuestionFeedback[];
}

export function ExerciseRunner({ exercise }: { exercise: ExerciseDetailDto }) {
  const [attemptId, setAttemptId] = useState<string | null>(null);
  const [answers, setAnswers] = useState<Record<string, Record<string, unknown>>>({});
  const [result, setResult] = useState<SubmitResult | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const startAttempt = async () => {
    setBusy(true);
    setError(null);
    setResult(null);
    setAnswers({});
    try {
      const att = await apiRequest<{ id: string }>(`/exercises/${exercise.id}/attempts/`, {
        method: "POST",
      });
      setAttemptId(att.id);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not start exercise attempt.");
    } finally {
      setBusy(false);
    }
  };

  const setAnswer = (questionId: string, response: Record<string, unknown>) => {
    setAnswers((prev) => ({ ...prev, [questionId]: response }));
  };

  const handleSubmit = async () => {
    if (!attemptId) return;
    setBusy(true);
    setError(null);
    try {
      const payload = exercise.questions.map((q) => ({
        question_id: q.id,
        response: answers[q.id] || {},
      }));
      const res = await apiRequest<SubmitResult>(`/attempts/${attemptId}/submit/`, {
        method: "POST",
        json: { answers: payload },
      });
      setResult(res);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to submit answers.");
    } finally {
      setBusy(false);
    }
  };

  const feedbackByQuestion = new Map((result?.feedback || []).map((f) => [f.question_id, f]));

  return (
    <Card>
      <CardHeader>
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <Badge tone="teal" className="mb-1">
              {exercise.exercise_type}
            </Badge>
            <CardTitle>{exercise.title}</CardTitle>
            <CardDescription>{exercise.instructions}</CardDescription>
          </div>
          {!attemptId && (
            <Button onClick={() => void startAttempt()} disabled={busy}>
              Start Practice
            </Button>
          )}
          {result && (
            <Button variant="outline" onClick={() => void startAttempt()} disabled={busy}>
              Retake (New Attempt)
            </Button>
          )}
        </div>
      </CardHeader>
      <CardContent className="space-y-5">
        {error && <Alert tone="error">{error}</Alert>}

        {result && (
          <Alert tone={result.score === result.max_score ? "success" : "info"} title={`Attempt #${result.attempt_number} — Score: ${result.score ?? "—"} / ${result.max_score}`}>
            Answer keys and explanations are shown below. Previous attempts remain preserved in your history.
          </Alert>
        )}

        {attemptId &&
          exercise.questions.map((q) => {
            const fb = feedbackByQuestion.get(q.id);
            const current = answers[q.id] || {};
            const options = (q.payload.options as { id: string; label: string }[] | undefined) || [];
            const orderItems = (q.payload.items as string[] | undefined) || [];
            const leftItems = (q.payload.left as string[] | undefined) || [];
            const rightItems = (q.payload.right as string[] | undefined) || [];

            return (
              <div key={q.id} className="rounded-lg border border-slate-200 p-4 space-y-3 bg-slate-50/40">
                <div className="flex items-start justify-between gap-3">
                  <p className="font-medium text-sm text-slate-900">
                    Q{q.sequence}. {q.prompt}
                  </p>
                  <Badge tone="neutral">{q.points} pt</Badge>
                </div>

                {/* Single choice / Listening / Reading */}
                {["single_choice", "listening_comprehension", "reading_comprehension"].includes(q.question_type) && (
                  <div className="space-y-2" role="radiogroup" aria-label={q.prompt}>
                    {options.map((opt) => (
                      <label
                        key={opt.id}
                        className="flex items-center gap-2.5 rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm cursor-pointer hover:bg-slate-50"
                      >
                        <input
                          type="radio"
                          name={q.id}
                          disabled={Boolean(result)}
                          checked={current.selected === opt.id}
                          onChange={() => setAnswer(q.id, { selected: opt.id })}
                        />
                        <span>{opt.label}</span>
                      </label>
                    ))}
                  </div>
                )}

                {/* Multi select */}
                {q.question_type === "multi_select" && (
                  <div className="space-y-2">
                    {options.map((opt) => {
                      const selectedList = (current.selected as string[] | undefined) || [];
                      const checked = selectedList.includes(opt.id);
                      return (
                        <label
                          key={opt.id}
                          className="flex items-center gap-2.5 rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm cursor-pointer"
                        >
                          <input
                            type="checkbox"
                            disabled={Boolean(result)}
                            checked={checked}
                            onChange={() => {
                              const next = checked
                                ? selectedList.filter((i) => i !== opt.id)
                                : [...selectedList, opt.id];
                              setAnswer(q.id, { selected: next });
                            }}
                          />
                          <span>{opt.label}</span>
                        </label>
                      );
                    })}
                  </div>
                )}

                {/* True / False */}
                {q.question_type === "true_false" && (
                  <div className="flex gap-3">
                    {[
                      { label: "True", val: true },
                      { label: "False", val: false },
                    ].map((opt) => (
                      <Button
                        key={opt.label}
                        type="button"
                        size="sm"
                        variant={current.value === opt.val ? "primary" : "outline"}
                        disabled={Boolean(result)}
                        onClick={() => setAnswer(q.id, { value: opt.val })}
                      >
                        {opt.label}
                      </Button>
                    ))}
                  </div>
                )}

                {/* Text-based objective */}
                {["fill_blank", "short_answer", "error_correction", "dictation"].includes(q.question_type) && (
                  <Input
                    aria-label={q.prompt}
                    disabled={Boolean(result)}
                    placeholder={(q.payload.placeholder as string) || "Type your answer..."}
                    value={(current.text as string) || ""}
                    onChange={(e) => setAnswer(q.id, { text: e.target.value })}
                  />
                )}

                {/* Ordering */}
                {q.question_type === "ordering" && (
                  <div className="space-y-2">
                    <p className="text-xs text-slate-500">
                      Click words in order. Current order: {((current.order as string[]) || []).join(" ")}
                    </p>
                    <div className="flex flex-wrap gap-2">
                      {orderItems.map((item) => {
                        const list = (current.order as string[]) || [];
                        const chosen = list.includes(item);
                        return (
                          <Button
                            key={item}
                            type="button"
                            size="sm"
                            variant={chosen ? "primary" : "outline"}
                            disabled={Boolean(result)}
                            onClick={() => {
                              const next = chosen ? list.filter((x) => x !== item) : [...list, item];
                              setAnswer(q.id, { order: next });
                            }}
                          >
                            {item}
                          </Button>
                        );
                      })}
                    </div>
                  </div>
                )}

                {/* Matching */}
                {q.question_type === "matching" && (
                  <div className="grid sm:grid-cols-2 gap-2">
                    {leftItems.map((left) => {
                      const pairs = (current.pairs as Record<string, string>) || {};
                      return (
                        <div key={left} className="flex items-center gap-2 bg-white border border-slate-200 rounded-lg p-2">
                          <span className="font-medium text-sm min-w-14">{left}</span>
                          <span className="text-slate-400">→</span>
                          <select
                            aria-label={`Match for ${left}`}
                            className="flex-1 text-sm border border-slate-300 rounded px-2 py-1"
                            disabled={Boolean(result)}
                            value={pairs[left] || ""}
                            onChange={(e) =>
                              setAnswer(q.id, { pairs: { ...pairs, [left]: e.target.value } })
                            }
                          >
                            <option value="">Select...</option>
                            {rightItems.map((r) => (
                              <option key={r} value={r}>
                                {r}
                              </option>
                            ))}
                          </select>
                        </div>
                      );
                    })}
                  </div>
                )}

                {fb && (
                  <Alert tone={fb.is_correct ? "success" : "warning"}>
                    <p className="font-medium">
                      {fb.is_correct ? "Correct" : "Review needed"} ({fb.awarded_points}/{fb.max_points})
                    </p>
                    {fb.correct_answer !== undefined && (
                      <p className="text-xs mt-1">
                        Expected: <code>{JSON.stringify(fb.correct_answer)}</code>
                      </p>
                    )}
                    {fb.explanation && <p className="mt-1">{fb.explanation}</p>}
                  </Alert>
                )}
              </div>
            );
          })}

        {attemptId && !result && (
          <Button onClick={() => void handleSubmit()} disabled={busy}>
            {busy ? "Grading..." : "Submit Answers"}
          </Button>
        )}
      </CardContent>
    </Card>
  );
}
