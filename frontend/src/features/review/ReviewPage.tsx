import { useEffect, useState } from "react";
import { apiRequest } from "@/shared/api/client";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface ReviewItemDto {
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

interface QueueResponse {
  due_count: number;
  overdue_count: number;
  new_count: number;
  due: ReviewItemDto[];
  upcoming: ReviewItemDto[];
}

export function ReviewPage() {
  const [queue, setQueue] = useState<QueueResponse | null>(null);
  const [revealed, setRevealed] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await apiRequest<QueueResponse>("/review/queue/");
      setQueue(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load review queue.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void load();
  }, []);

  const submitAnswer = async (item: ReviewItemDto, response: "again" | "hard" | "good" | "easy") => {
    const res = await apiRequest<{ item: ReviewItemDto }>(`/review/items/${item.id}/answer/`, {
      method: "POST",
      json: { response, duration_seconds: 10 },
    });
    setMessage(
      `Scheduled '${item.label}' -> next interval: ${res.item.interval_days} day(s) (ease ${res.item.ease_factor}).`
    );
    setRevealed(false);
    await load();
  };

  if (loading) return <LoadingState label="Loading review queue..." />;
  if (error || !queue) return <ErrorState message={error || "Queue unavailable."} onRetry={() => void load()} />;

  const current = queue.due[0];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Spaced Review Queue</h1>
        <p className="text-sm text-slate-600 mt-1">
          Due: <strong>{queue.due_count}</strong> · Overdue: <strong>{queue.overdue_count}</strong> · New:{" "}
          <strong>{queue.new_count}</strong>. Missed days never penalize your score.
        </p>
      </div>

      {message && <Alert tone="success">{message}</Alert>}

      {!current ? (
        <EmptyState
          title="No items due right now"
          description="Complete a lesson or study vocabulary cards to populate your spaced-repetition queue."
        />
      ) : (
        <Card className="max-w-xl">
          <CardHeader>
            <div className="flex items-center gap-2 mb-1">
              <Badge tone="teal">{current.item_type}</Badge>
              <Badge tone={current.status === "relearning" ? "rose" : "neutral"}>{current.status}</Badge>
              <span className="text-xs text-slate-500 ml-auto">
                Interval: {current.interval_days}d · Lapses: {current.lapse_count}
              </span>
            </div>
            <CardTitle>{current.label}</CardTitle>
            <CardDescription>
              Try to actively recall the rule, usage, or meaning before revealing.
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            {!revealed ? (
              <Button className="w-full" onClick={() => setRevealed(true)}>
                Reveal Prompt Details
              </Button>
            ) : (
              <>
                <div className="rounded-lg bg-slate-50 border border-slate-200 p-4 text-sm space-y-1">
                  {Object.entries(current.prompt_data).map(([k, v]) => (
                    <p key={k}>
                      <span className="font-medium text-slate-700">{k}:</span> {String(v)}
                    </p>
                  ))}
                </div>
                <div className="grid grid-cols-4 gap-2">
                  <Button variant="danger" size="sm" onClick={() => void submitAnswer(current, "again")}>
                    Again
                  </Button>
                  <Button variant="outline" size="sm" onClick={() => void submitAnswer(current, "hard")}>
                    Hard
                  </Button>
                  <Button variant="secondary" size="sm" onClick={() => void submitAnswer(current, "good")}>
                    Good
                  </Button>
                  <Button variant="primary" size="sm" onClick={() => void submitAnswer(current, "easy")}>
                    Easy
                  </Button>
                </div>
              </>
            )}
          </CardContent>
        </Card>
      )}
    </div>
  );
}
