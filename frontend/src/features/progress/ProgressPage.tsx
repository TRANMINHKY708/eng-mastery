import { useEffect, useState } from "react";
import { apiRequest } from "@/shared/api/client";
import { Badge } from "@/shared/ui/Badge";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface ProgressOverview {
  completion: {
    completed_lessons: number;
    in_progress_lessons: number;
    published_lessons_available: number;
  };
  mastery: {
    mastered_objectives: number;
    tracked_objectives: number;
    model_version: string;
    formula: string;
  };
  retention: { due_reviews: number };
  disclaimer: string;
}

interface SkillRow {
  skill: string;
  name: string;
  evidence_count: number;
  average_score: number | null;
  estimated_band: string | null;
  confidence: string;
}

interface TopicMasteryRow {
  objective_id: string;
  objective_code: string;
  statement: string;
  topic_code: string;
  domain_code: string;
  r_score: number;
  u_score: number;
  a_score: number;
  t_score: number;
  mastery_score: number;
  status: string;
  evidence_count: number;
  distinct_sessions: number;
}

export function ProgressPage() {
  const [overview, setOverview] = useState<ProgressOverview | null>(null);
  const [skills, setSkills] = useState<SkillRow[]>([]);
  const [topics, setTopics] = useState<TopicMasteryRow[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    void Promise.all([
      apiRequest<ProgressOverview>("/learning/progress/"),
      apiRequest<{ results: SkillRow[] }>("/learning/progress/skills/"),
      apiRequest<{ results: TopicMasteryRow[] }>("/learning/progress/topics/"),
    ])
      .then(([ov, sk, tp]) => {
        setOverview(ov);
        setSkills(sk.results);
        setTopics(tp.results);
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load progress."))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <LoadingState label="Loading progress evidence..." />;
  if (error || !overview) return <ErrorState message={error || "Progress unavailable."} />;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Progress & Mastery Evidence</h1>
        <p className="text-sm text-slate-600 mt-1">{overview.disclaimer}</p>
      </div>

      <Alert tone="info" title={`Versioned Mastery Model (v${overview.mastery.model_version})`}>
        {overview.mastery.formula}
      </Alert>

      <Card>
        <CardHeader>
          <CardTitle>Per-Skill Evidence Across 8 Domains</CardTitle>
          <CardDescription>Each skill is tracked independently with explicit confidence and evidence count.</CardDescription>
        </CardHeader>
        <CardContent className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-50 border-b border-slate-200 text-xs uppercase text-slate-500">
              <tr>
                <th className="px-3 py-2">Domain</th>
                <th className="px-3 py-2">Estimated Band</th>
                <th className="px-3 py-2">Average Score</th>
                <th className="px-3 py-2">Evidence Count</th>
                <th className="px-3 py-2">Confidence</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {skills.map((s) => (
                <tr key={s.skill}>
                  <td className="px-3 py-2 font-medium text-slate-900">
                    {s.skill} — {s.name}
                  </td>
                  <td className="px-3 py-2">
                    <Badge tone="indigo">{s.estimated_band || "Unassessed"}</Badge>
                  </td>
                  <td className="px-3 py-2">{s.average_score !== null ? `${s.average_score}%` : "—"}</td>
                  <td className="px-3 py-2">{s.evidence_count}</td>
                  <td className="px-3 py-2 text-slate-600">{s.confidence}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Objective Mastery Breakdown (R / U / A / T)</CardTitle>
          <CardDescription>
            Completing a lesson does NOT automatically mark an objective mastered.
          </CardDescription>
        </CardHeader>
        <CardContent>
          {topics.length === 0 ? (
            <EmptyState
              title="No objective mastery evidence yet"
              description="Submit practice exercises and complete spaced reviews to build R/U/A/T evidence."
            />
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead className="bg-slate-50 border-b border-slate-200 uppercase text-slate-500">
                  <tr>
                    <th className="px-3 py-2">Objective</th>
                    <th className="px-3 py-2">R</th>
                    <th className="px-3 py-2">U</th>
                    <th className="px-3 py-2">A</th>
                    <th className="px-3 py-2">T</th>
                    <th className="px-3 py-2">M Score</th>
                    <th className="px-3 py-2">Sessions</th>
                    <th className="px-3 py-2">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {topics.map((t) => (
                    <tr key={t.objective_id}>
                      <td className="px-3 py-2">
                        <p className="font-mono font-semibold text-slate-800">{t.objective_code}</p>
                        <p className="text-slate-600">{t.statement}</p>
                      </td>
                      <td className="px-3 py-2">{t.r_score}</td>
                      <td className="px-3 py-2">{t.u_score}</td>
                      <td className="px-3 py-2">{t.a_score}</td>
                      <td className="px-3 py-2">{t.t_score}</td>
                      <td className="px-3 py-2 font-bold">{t.mastery_score}</td>
                      <td className="px-3 py-2">{t.distinct_sessions}</td>
                      <td className="px-3 py-2">
                        <Badge tone={t.status === "mastered" ? "emerald" : "amber"}>{t.status}</Badge>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
