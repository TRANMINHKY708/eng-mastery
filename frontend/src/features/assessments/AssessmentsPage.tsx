import { useEffect, useState } from "react";
import { apiRequest } from "@/shared/api/client";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Alert, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface Blueprint {
  id: string;
  code: string;
  title: string;
  description: string;
  assessment_type: string;
  version: number;
  items_count: number;
  disclaimer: string;
}

interface SessionItem {
  item_id: string;
  sequence: number;
  skill: string;
  target_band: string | null;
  question_type: string;
  prompt: string;
  payload: { options?: { id: string; label: string }[] };
  points: number;
}

interface SessionDto {
  id: string;
  title: string;
  items: SessionItem[];
}

interface AssessmentResult {
  score: number;
  max_score: number;
  skill_profile: {
    skill: string;
    score_pct: number;
    recommended_band: string;
    confidence: string;
    evidence_count: number;
  }[];
  limitations: string;
}

export function AssessmentsPage() {
  const [available, setAvailable] = useState<Blueprint[]>([]);
  const [session, setSession] = useState<SessionDto | null>(null);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [result, setResult] = useState<AssessmentResult | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    void apiRequest<{ results: Blueprint[] }>("/assessments/available/")
      .then((d) => setAvailable(d.results))
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load assessments."))
      .finally(() => setLoading(false));
  }, []);

  const startSession = async (blueprintId: string) => {
    setResult(null);
    setAnswers({});
    const s = await apiRequest<SessionDto>("/assessments/sessions/", {
      method: "POST",
      json: { blueprint: blueprintId },
    });
    setSession(s);
  };

  const submitSession = async () => {
    if (!session) return;
    const responses = session.items.map((it) => ({
      item_id: it.item_id,
      response: { selected: answers[it.item_id] || "" },
    }));
    const res = await apiRequest<AssessmentResult>(`/assessments/sessions/${session.id}/submit/`, {
      method: "POST",
      json: { responses },
    });
    setResult(res);
    setSession(null);
  };

  if (loading) return <LoadingState label="Loading assessments..." />;
  if (error) return <ErrorState message={error} />;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Diagnostic & Skill Assessments</h1>
        <p className="text-sm text-slate-600 mt-1">
          Optional skill-specific placement and progress snapshots. Zero-start from Pre-A1 is always available without testing.
        </p>
      </div>

      <Alert tone="info">
        All placement and assessment results are internal learning estimates with explicit confidence and evidence counts — NOT official CEFR certification.
      </Alert>

      {result && (
        <Card className="border-teal-300 bg-teal-50/40">
          <CardHeader>
            <CardTitle>
              Assessment Result — {result.score} / {result.max_score}
            </CardTitle>
            <CardDescription>{result.limitations}</CardDescription>
          </CardHeader>
          <CardContent className="grid sm:grid-cols-3 gap-3">
            {result.skill_profile.map((sp) => (
              <div key={sp.skill} className="rounded-lg border border-slate-200 bg-white p-3">
                <div className="flex items-center justify-between">
                  <span className="font-semibold text-sm">{sp.skill}</span>
                  <Badge tone="indigo">Recommended: {sp.recommended_band}</Badge>
                </div>
                <p className="text-xs text-slate-600 mt-2">
                  Score: <strong>{sp.score_pct}%</strong> · Evidence: {sp.evidence_count} items ({sp.confidence} confidence)
                </p>
              </div>
            ))}
          </CardContent>
        </Card>
      )}

      {session ? (
        <Card>
          <CardHeader>
            <CardTitle>{session.title}</CardTitle>
            <CardDescription>Answer all items across sampled skills to get a per-skill starting recommendation.</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            {session.items.map((it) => (
              <div key={it.item_id} className="rounded-lg border border-slate-200 p-4 space-y-2 bg-slate-50/50">
                <div className="flex items-center gap-2">
                  <Badge tone="teal">{it.skill}</Badge>
                  {it.target_band && <Badge tone="neutral">{it.target_band}</Badge>}
                </div>
                <p className="font-medium text-sm text-slate-900">
                  {it.sequence}. {it.prompt}
                </p>
                <div className="space-y-1.5">
                  {(it.payload.options || []).map((opt) => (
                    <label key={opt.id} className="flex items-center gap-2 bg-white border border-slate-200 rounded px-3 py-2 text-sm cursor-pointer">
                      <input
                        type="radio"
                        name={it.item_id}
                        checked={answers[it.item_id] === opt.id}
                        onChange={() => setAnswers((prev) => ({ ...prev, [it.item_id]: opt.id }))}
                      />
                      <span>{opt.label}</span>
                    </label>
                  ))}
                </div>
              </div>
            ))}
            <Button onClick={() => void submitSession()}>Submit Assessment</Button>
          </CardContent>
        </Card>
      ) : (
        <div className="grid sm:grid-cols-2 gap-4">
          {available.map((bp) => (
            <Card key={bp.id}>
              <CardHeader>
                <div className="flex gap-2 mb-1">
                  <Badge tone="teal">{bp.assessment_type}</Badge>
                  <Badge tone="neutral">
                    v{bp.version} · {bp.items_count} items
                  </Badge>
                </div>
                <CardTitle>{bp.title}</CardTitle>
                <CardDescription>{bp.description}</CardDescription>
              </CardHeader>
              <CardContent>
                <Button onClick={() => void startSession(bp.id)}>Start Assessment</Button>
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
