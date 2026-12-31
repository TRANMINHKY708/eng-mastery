import { useEffect, useState } from "react";
import { apiRequest, ApiError } from "@/shared/api/client";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Input, Select, Textarea } from "@/shared/ui/Input";
import { Alert, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface CoverageCell {
  band: string;
  domain: string;
  topics_count: number;
  objectives_count: number;
  lessons_total: number;
  published_lessons: number;
}

interface CoverageReport {
  generated_at: string;
  truthfulness_notice: string;
  totals: {
    topics: number;
    objectives: number;
    lessons_total: number;
    lessons_published: number;
    lessons_verified: number;
    lessons_draft_or_in_progress: number;
    empty_cells: number;
  };
  matrix: { band: string; band_name: string; cells: CoverageCell[] }[];
}

interface AdminLesson {
  id: string;
  code: string;
  title: string;
  topic: string;
  topic_code: string;
  status: string;
  published_version: string | null;
  published_version_number: number | null;
}

interface AdminTopic {
  id: string;
  code: string;
  title: string;
  objectives: { id: string; code: string; statement: string }[];
}

export function AdminStudioPage() {
  const [coverage, setCoverage] = useState<CoverageReport | null>(null);
  const [lessons, setLessons] = useState<AdminLesson[]>([]);
  const [topics, setTopics] = useState<AdminTopic[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [feedback, setFeedback] = useState<string | null>(null);

  // Quick draft lesson creator
  const [newCode, setNewCode] = useState("");
  const [newTopicId, setNewTopicId] = useState("");
  const [newTitle, setNewTitle] = useState("");
  const [newSummary, setNewSummary] = useState("");

  const loadAll = async () => {
    setLoading(true);
    setError(null);
    try {
      const [cov, les, top] = await Promise.all([
        apiRequest<CoverageReport>("/admin/coverage/"),
        apiRequest<{ results: AdminLesson[] }>("/admin/curriculum/lessons/?page_size=200"),
        apiRequest<{ results: AdminTopic[] }>("/admin/curriculum/topics/?page_size=200"),
      ]);
      setCoverage(cov);
      setLessons(les.results);
      setTopics(top.results);
      if (!newTopicId && top.results.length > 0) {
        setNewTopicId(top.results[0].id);
      }
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to load Admin Studio.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void loadAll();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const handleCreateDraft = async (e: React.FormEvent) => {
    e.preventDefault();
    setFeedback(null);
    setError(null);
    try {
      const lesson = await apiRequest<AdminLesson>("/admin/curriculum/lessons/", {
        method: "POST",
        json: { code: newCode.trim(), topic: newTopicId, estimated_minutes: 15 },
      });
      const topicObj = topics.find((t) => t.id === newTopicId);
      await apiRequest(`/admin/lessons/${lesson.id}/versions/`, {
        method: "POST",
        json: {
          title: newTitle.trim(),
          summary: newSummary.trim(),
          objective_ids: (topicObj?.objectives || []).map((o) => o.id),
        },
      });
      setNewCode("");
      setNewTitle("");
      setNewSummary("");
      setFeedback(`Created draft lesson ${lesson.code} (v1). Drafts stay hidden from learners until reviewed, approved, and published.`);
      await loadAll();
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to create draft lesson.");
    }
  };

  if (loading) return <LoadingState label="Loading Content Studio..." />;
  if (error && !coverage) return <ErrorState message={error} onRetry={() => void loadAll()} />;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Admin Content Studio</h1>
        <p className="text-sm text-slate-600 mt-1">
          Author drafts, enforce Lesson Definition of Done, review & publish immutable versions, and audit truthful 7×8 coverage.
        </p>
      </div>

      {feedback && <Alert tone="success">{feedback}</Alert>}
      {error && <Alert tone="error">{error}</Alert>}

      {coverage && (
        <>
          <Alert tone="info">{coverage.truthfulness_notice}</Alert>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            <Card>
              <CardHeader className="pb-1">
                <CardDescription>Catalogued Topics</CardDescription>
                <CardTitle className="text-2xl">{coverage.totals.topics}</CardTitle>
              </CardHeader>
            </Card>
            <Card>
              <CardHeader className="pb-1">
                <CardDescription>Learning Objectives</CardDescription>
                <CardTitle className="text-2xl">{coverage.totals.objectives}</CardTitle>
              </CardHeader>
            </Card>
            <Card>
              <CardHeader className="pb-1">
                <CardDescription>Published Lessons</CardDescription>
                <CardTitle className="text-2xl text-emerald-700">
                  {coverage.totals.lessons_published + coverage.totals.lessons_verified}
                </CardTitle>
              </CardHeader>
            </Card>
            <Card>
              <CardHeader className="pb-1">
                <CardDescription>Empty Domain Cells</CardDescription>
                <CardTitle className="text-2xl">{coverage.totals.empty_cells}</CardTitle>
              </CardHeader>
            </Card>
          </div>

          <Card>
            <CardHeader>
              <CardTitle>7 CEFR Bands × 8 Domains Coverage Matrix</CardTitle>
              <CardDescription>
                Each cell shows Published Lessons / Catalog Topics (e.g., 1/2 means 1 published lesson across 2 catalogued topics).
              </CardDescription>
            </CardHeader>
            <CardContent className="overflow-x-auto">
              <table className="w-full text-xs text-center border-collapse">
                <thead>
                  <tr className="border-b border-slate-200 bg-slate-50">
                    <th className="p-2 text-left font-semibold text-slate-700">Band</th>
                    {coverage.matrix[0]?.cells.map((c) => (
                      <th key={c.domain} className="p-2 font-semibold text-slate-700">
                        {c.domain}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {coverage.matrix.map((row) => (
                    <tr key={row.band}>
                      <td className="p-2 text-left font-semibold text-slate-900">{row.band}</td>
                      {row.cells.map((cell) => (
                        <td key={cell.domain} className="p-2">
                          <Badge
                            tone={
                              cell.published_lessons > 0
                                ? "emerald"
                                : cell.topics_count > 0
                                  ? "neutral"
                                  : "rose"
                            }
                          >
                            {cell.published_lessons}/{cell.topics_count}
                          </Badge>
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </CardContent>
          </Card>
        </>
      )}

      <Card>
        <CardHeader>
          <CardTitle>Create New Draft Lesson</CardTitle>
          <CardDescription>
            Creates a new lesson with v1 in DRAFT status (invisible to learners until published).
          </CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleCreateDraft} className="grid sm:grid-cols-2 gap-4">
            <div>
              <label htmlFor="dl-code" className="block text-xs font-medium text-slate-700 mb-1">
                Stable Lesson Code
              </label>
              <Input
                id="dl-code"
                placeholder="e.g. A1-VOC-001-L02"
                required
                value={newCode}
                onChange={(e) => setNewCode(e.target.value)}
              />
            </div>
            <div>
              <label htmlFor="dl-topic" className="block text-xs font-medium text-slate-700 mb-1">
                Parent Topic
              </label>
              <Select
                id="dl-topic"
                value={newTopicId}
                onChange={(e) => setNewTopicId(e.target.value)}
              >
                {topics.map((t) => (
                  <option key={t.id} value={t.id}>
                    {t.code} — {t.title}
                  </option>
                ))}
              </Select>
            </div>
            <div className="sm:col-span-2">
              <label htmlFor="dl-title" className="block text-xs font-medium text-slate-700 mb-1">
                Lesson Title
              </label>
              <Input
                id="dl-title"
                required
                value={newTitle}
                onChange={(e) => setNewTitle(e.target.value)}
              />
            </div>
            <div className="sm:col-span-2">
              <label htmlFor="dl-summary" className="block text-xs font-medium text-slate-700 mb-1">
                Summary
              </label>
              <Textarea
                id="dl-summary"
                value={newSummary}
                onChange={(e) => setNewSummary(e.target.value)}
              />
            </div>
            <div>
              <Button type="submit">Create Draft Lesson (v1)</Button>
            </div>
          </form>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Lessons Inventory ({lessons.length})</CardTitle>
        </CardHeader>
        <CardContent className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-50 border-b border-slate-200 text-xs uppercase text-slate-500">
              <tr>
                <th className="px-3 py-2">Code</th>
                <th className="px-3 py-2">Title</th>
                <th className="px-3 py-2">Topic</th>
                <th className="px-3 py-2">Status</th>
                <th className="px-3 py-2">Active Version</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {lessons.map((l) => (
                <tr key={l.id}>
                  <td className="px-3 py-2 font-mono text-xs">{l.code}</td>
                  <td className="px-3 py-2 font-medium text-slate-900">{l.title}</td>
                  <td className="px-3 py-2 font-mono text-xs text-slate-600">{l.topic_code}</td>
                  <td className="px-3 py-2">
                    <Badge tone={l.status === "PUBLISHED" ? "emerald" : "amber"}>{l.status}</Badge>
                  </td>
                  <td className="px-3 py-2 text-slate-600">
                    {l.published_version_number ? `v${l.published_version_number}` : "Unpublished"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </CardContent>
      </Card>
    </div>
  );
}
