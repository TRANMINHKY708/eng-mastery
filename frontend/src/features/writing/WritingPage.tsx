import { useEffect, useState } from "react";
import { apiRequest, ApiError } from "@/shared/api/client";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Textarea } from "@/shared/ui/Input";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface WritingTask {
  id: string;
  code: string;
  title: string;
  instructions: string;
  payload: {
    genre?: string;
    audience?: string;
    purpose?: string;
    min_words?: number;
    max_words?: number;
    checklist?: string[];
  };
  rubric?: {
    code: string;
    version: number;
    criteria: { code: string; name: string; description: string; max_score: number }[];
  };
}

interface WritingSubmission {
  id: string;
  exercise: string;
  original_text: string;
  word_count: number;
  review_status: string;
  rubric_scores: Record<string, number>;
  revisions: { id: string; revision_number: number; text: string; word_count: number }[];
}

export function WritingPage() {
  const [tasks, setTasks] = useState<WritingTask[]>([]);
  const [selectedTaskId, setSelectedTaskId] = useState<string>("");
  const [submissions, setSubmissions] = useState<WritingSubmission[]>([]);
  const [activeDraft, setActiveDraft] = useState<WritingSubmission | null>(null);
  const [text, setText] = useState("");
  const [saveState, setSaveState] = useState<"idle" | "saving" | "saved">("idle");
  const [rubricScores, setRubricScores] = useState<Record<string, number>>({});
  const [revisionText, setRevisionText] = useState("");
  const [notice, setNotice] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = async () => {
    setLoading(true);
    setError(null);
    try {
      const [tRes, sRes] = await Promise.all([
        apiRequest<{ results: WritingTask[] }>("/writing/tasks/"),
        apiRequest<{ results: WritingSubmission[] }>("/writing/drafts/"),
      ]);
      setTasks(tRes.results);
      if (tRes.results.length > 0 && !selectedTaskId) {
        setSelectedTaskId(tRes.results[0].id);
      }
      setSubmissions(sRes.results);
      if (sRes.results.length > 0 && !activeDraft) {
        setActiveDraft(sRes.results[0]);
        setText(sRes.results[0].original_text);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load writing workspace.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Debounced autosave while draft
  useEffect(() => {
    if (!activeDraft || activeDraft.review_status !== "draft" || text === activeDraft.original_text) return;
    setSaveState("saving");
    const timer = setTimeout(() => {
      void apiRequest<WritingSubmission>(`/writing/drafts/${activeDraft.id}/`, {
        method: "PATCH",
        json: { text },
      })
        .then((updated) => {
          setActiveDraft(updated);
          setSaveState("saved");
        })
        .catch(() => setSaveState("idle"));
    }, 600);
    return () => clearTimeout(timer);
  }, [text, activeDraft]);

  const startDraft = async (taskId: string) => {
    const created = await apiRequest<WritingSubmission>("/writing/drafts/", {
      method: "POST",
      json: { exercise: taskId, text: "" },
    });
    setActiveDraft(created);
    setText("");
    setSubmissions((prev) => [created, ...prev]);
  };

  const handleSubmit = async () => {
    if (!activeDraft) return;
    setNotice(null);
    setError(null);
    try {
      const submitted = await apiRequest<WritingSubmission>(`/writing/drafts/${activeDraft.id}/submit/`, {
        method: "POST",
        json: { text, rubric_scores: rubricScores },
      });
      setActiveDraft(submitted);
      setRevisionText(submitted.original_text);
      setNotice("Writing submitted as an immutable snapshot. Use the Revision box below to iterate.");
      await load();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to submit writing.");
    }
  };

  const handleAddRevision = async () => {
    if (!activeDraft || !revisionText.trim()) return;
    await apiRequest(`/writing/submissions/${activeDraft.id}/revisions/`, {
      method: "POST",
      json: { text: revisionText },
    });
    setNotice("New revision saved while preserving your original snapshot.");
    const refreshed = await apiRequest<WritingSubmission>(`/writing/drafts/${activeDraft.id}/`);
    setActiveDraft(refreshed);
  };

  if (loading) return <LoadingState label="Loading writing workspace..." />;
  if (error && tasks.length === 0) return <ErrorState message={error} onRetry={() => void load()} />;
  if (tasks.length === 0) return <EmptyState title="No published writing tasks yet" />;

  const task = tasks.find((t) => t.id === selectedTaskId) || tasks[0];
  const wordCount = text.trim() ? text.trim().split(/\s+/).length : 0;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Writing Workspace</h1>
          <p className="text-sm text-slate-600 mt-1">
            Autosaved drafts, immutable submission snapshots, 6-criterion rubric evaluation, and versioned revisions.
          </p>
        </div>
        {tasks.length > 1 && (
          <select
            aria-label="Select writing prompt"
            className="h-10 rounded-lg border border-slate-300 bg-white px-3 text-sm text-slate-900 max-w-sm"
            value={task.id}
            onChange={(e) => {
              setSelectedTaskId(e.target.value);
              const match = submissions.find((s) => s.exercise === e.target.value) || null;
              setActiveDraft(match);
              setText(match?.original_text || "");
            }}
          >
            {tasks.map((t) => (
              <option key={t.id} value={t.id}>
                {t.title}
              </option>
            ))}
          </select>
        )}
      </div>

      {notice && <Alert tone="success">{notice}</Alert>}
      {error && <Alert tone="error">{error}</Alert>}

      <Card>
        <CardHeader>
          <div className="flex flex-wrap gap-2 mb-1">
            {task.payload.genre && <Badge tone="teal">{task.payload.genre}</Badge>}
            {task.payload.audience && <Badge tone="neutral">Audience: {task.payload.audience}</Badge>}
            {task.payload.min_words && (
              <Badge tone="indigo">
                Target: {task.payload.min_words}–{task.payload.max_words} words
              </Badge>
            )}
          </div>
          <CardTitle>{task.title}</CardTitle>
          <CardDescription>{task.instructions}</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          {!activeDraft ? (
            <Button onClick={() => void startDraft(task.id)}>Start New Writing Draft</Button>
          ) : (
            <>
              <div className="flex items-center justify-between text-xs text-slate-600">
                <span>
                  Status: <Badge tone={activeDraft.review_status === "draft" ? "amber" : "emerald"}>{activeDraft.review_status}</Badge>
                </span>
                <span>
                  Words: <strong>{wordCount}</strong> ·{" "}
                  {activeDraft.review_status === "draft"
                    ? saveState === "saving"
                      ? "Autosaving..."
                      : saveState === "saved"
                        ? "Draft saved"
                        : "Ready"
                    : "Snapshot locked (immutable)"}
                </span>
              </div>

              <Textarea
                aria-label="Writing editor"
                className="min-h-48"
                disabled={activeDraft.review_status !== "draft"}
                placeholder="Write your response here... Drafts autosave automatically."
                value={text}
                onChange={(e) => setText(e.target.value)}
              />

              {activeDraft.review_status === "draft" && task.rubric && (
                <div className="rounded-lg border border-slate-200 p-4 space-y-3 bg-slate-50">
                  <p className="text-xs font-semibold uppercase text-slate-700">
                    Self-Check Rubric ({task.rubric.code} v{task.rubric.version})
                  </p>
                  <div className="grid sm:grid-cols-2 gap-3">
                    {task.rubric.criteria.map((c) => (
                      <div key={c.code} className="bg-white border border-slate-200 rounded p-2.5 text-xs">
                        <div className="flex items-center justify-between">
                          <span className="font-semibold text-slate-900">{c.name}</span>
                          <select
                            aria-label={`Score for ${c.name}`}
                            className="border border-slate-300 rounded px-1.5 py-0.5"
                            value={rubricScores[c.code] || 3}
                            onChange={(e) =>
                              setRubricScores((prev) => ({ ...prev, [c.code]: Number(e.target.value) }))
                            }
                          >
                            {[1, 2, 3, 4, 5].map((n) => (
                              <option key={n} value={n}>
                                {n} / {c.max_score}
                              </option>
                            ))}
                          </select>
                        </div>
                        <p className="text-slate-500 mt-1">{c.description}</p>
                      </div>
                    ))}
                  </div>
                  <div className="flex gap-3">
                    <Button onClick={() => void handleSubmit()}>Submit Immutable Snapshot</Button>
                  </div>
                </div>
              )}

              {activeDraft.review_status !== "draft" && (
                <div className="space-y-3 pt-2 border-t border-slate-200">
                  <h3 className="text-sm font-semibold text-slate-900">
                    Create Revision (Original Snapshot Preserved)
                  </h3>
                  <Textarea
                    aria-label="Revision editor"
                    className="min-h-32"
                    value={revisionText}
                    onChange={(e) => setRevisionText(e.target.value)}
                  />
                  <div className="flex gap-2">
                    <Button size="sm" onClick={() => void handleAddRevision()}>
                      Save Revision #{activeDraft.revisions.length + 1}
                    </Button>
                    <Button size="sm" variant="outline" onClick={() => void startDraft(task.id)}>
                      Start Fresh Draft
                    </Button>
                  </div>
                  {activeDraft.revisions.length > 0 && (
                    <div className="space-y-2 pt-2">
                      <p className="text-xs font-semibold uppercase text-slate-500">Revision History</p>
                      {activeDraft.revisions.map((r) => (
                        <div key={r.id} className="rounded border border-slate-200 p-3 text-sm bg-slate-50">
                          <Badge tone="teal" className="mb-1">
                            Revision #{r.revision_number} ({r.word_count} words)
                          </Badge>
                          <p className="text-slate-800 whitespace-pre-wrap">{r.text}</p>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              )}
            </>
          )}
        </CardContent>
      </Card>

      {submissions.length > 1 && (
        <Card>
          <CardHeader>
            <CardTitle>Your Previous Drafts & Submissions ({submissions.length})</CardTitle>
          </CardHeader>
          <CardContent className="space-y-2">
            {submissions.map((s) => (
              <button
                key={s.id}
                type="button"
                onClick={() => {
                  setActiveDraft(s);
                  setText(s.original_text);
                }}
                className="w-full text-left flex items-center justify-between rounded-lg border border-slate-200 px-3 py-2 text-sm hover:bg-slate-50 cursor-pointer"
              >
                <span className="truncate max-w-md">{s.original_text || "(Empty draft)"}</span>
                <Badge tone={s.review_status === "draft" ? "amber" : "emerald"}>{s.review_status}</Badge>
              </button>
            ))}
          </CardContent>
        </Card>
      )}
    </div>
  );
}
