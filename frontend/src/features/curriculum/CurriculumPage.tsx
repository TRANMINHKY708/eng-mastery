import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "@/app/AuthContext";
import { apiRequest } from "@/shared/api/client";
import type { PaginatedResponse } from "@/shared/types/api";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Input, Select } from "@/shared/ui/Input";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface Band {
  id: string;
  code: string;
  name: string;
  sequence: number;
  descriptor_summary: string;
}

interface Domain {
  id: string;
  code: string;
  name: string;
  description: string;
}

interface TopicSummary {
  id: string;
  code: string;
  title: string;
  description: string;
  primary_domain_code: string;
  primary_domain_name: string;
  primary_band_code: string | null;
  status: string;
  objectives_count: number;
  published_lessons_count: number;
}

interface LessonItem {
  id: string;
  code: string;
  title: string;
  topic_code: string;
  domain_code: string;
  band_code: string | null;
  estimated_minutes: number;
  status: string;
}

export function CurriculumPage() {
  const { uiLanguage } = useAuth();
  const isVi = uiLanguage === "vi";

  const [bands, setBands] = useState<Band[]>([]);
  const [domains, setDomains] = useState<Domain[]>([]);
  const [topics, setTopics] = useState<TopicSummary[]>([]);
  const [publishedLessons, setPublishedLessons] = useState<LessonItem[]>([]);
  const [selectedBand, setSelectedBand] = useState("");
  const [selectedDomain, setSelectedDomain] = useState("");
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const loadData = async () => {
    setLoading(true);
    setError(null);
    try {
      const qs = new URLSearchParams();
      if (selectedBand) qs.set("band", selectedBand);
      if (selectedDomain) qs.set("domain", selectedDomain);
      if (search.trim()) qs.set("search", search.trim());

      const [bRes, dRes, tRes, lRes] = await Promise.all([
        apiRequest<{ results: Band[] }>("/curriculum/bands/"),
        apiRequest<{ results: Domain[] }>("/curriculum/domains/"),
        apiRequest<PaginatedResponse<TopicSummary>>(`/curriculum/topics/?page_size=200&${qs.toString()}`),
        apiRequest<PaginatedResponse<LessonItem>>(`/curriculum/lessons/?page_size=200&${qs.toString()}`),
      ]);
      setBands(bRes.results);
      setDomains(dRes.results);
      setTopics(tRes.results);
      setPublishedLessons(lRes.results);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load curriculum.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void loadData();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selectedBand, selectedDomain]);

  const statusTone = (status: string) => {
    if (status === "PUBLISHED" || status === "VERIFIED") return "emerald";
    if (status === "DRAFT" || status === "REVIEWED") return "amber";
    return "neutral";
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">
            {isVi ? "Chương trình học chuẩn hóa (Pre-A1 → C2)" : "Curriculum Explorer (Pre-A1 → C2)"}
          </h1>
          <p className="text-sm text-slate-600 mt-1">
            {isVi
              ? "Toàn bộ 7 cấp độ CEFR × 8 miền kỹ năng (bao gồm 92 bài Ngữ pháp chuyên sâu). Mọi bài học hiển thị đều đã được kiểm định và xuất bản."
              : "Structured across 7 CEFR bands and 8 domains. Only PUBLISHED/VERIFIED lessons are open for study."}
          </p>
        </div>
      </div>

      {/* Quick CEFR Band Pills */}
      <div className="flex flex-wrap gap-2">
        <Button
          size="sm"
          variant={selectedBand === "" ? "primary" : "outline"}
          onClick={() => setSelectedBand("")}
        >
          {isVi ? "Tất cả cấp độ" : "All Bands"}
        </Button>
        {bands.map((b) => (
          <Button
            key={b.id}
            size="sm"
            variant={selectedBand === b.code ? "primary" : "outline"}
            onClick={() => setSelectedBand(b.code)}
          >
            {b.code}
          </Button>
        ))}
      </div>

      <Card>
        <CardContent className="pt-5 grid sm:grid-cols-4 gap-3">
          <Select
            aria-label="Filter by CEFR Band"
            value={selectedBand}
            onChange={(e) => setSelectedBand(e.target.value)}
          >
            <option value="">{isVi ? "Tất cả 7 cấp độ CEFR" : "All 7 CEFR Bands"}</option>
            {bands.map((b) => (
              <option key={b.id} value={b.code}>
                {b.code} — {b.name}
              </option>
            ))}
          </Select>
          <Select
            aria-label="Filter by Domain"
            value={selectedDomain}
            onChange={(e) => setSelectedDomain(e.target.value)}
          >
            <option value="">{isVi ? "Tất cả 8 miền kỹ năng" : "All 8 Domains"}</option>
            {domains.map((d) => (
              <option key={d.id} value={d.code}>
                {d.code} — {d.name}
              </option>
            ))}
          </Select>
          <Input
            aria-label="Search curriculum topics"
            placeholder={isVi ? "Tìm theo mã bài hoặc tên chủ điểm..." : "Search topic code or title..."}
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") void loadData();
            }}
          />
          <Button type="button" onClick={() => void loadData()}>
            {isVi ? "Lọc bài học" : "Apply Filter"}
          </Button>
        </CardContent>
      </Card>

      {error && <ErrorState message={error} onRetry={() => void loadData()} />}
      {loading ? (
        <LoadingState />
      ) : (
        <>
          <section className="space-y-3">
            <h2 className="text-lg font-semibold text-slate-900">
              {isVi
                ? `Bài học đã xuất bản sẵn sàng học (${publishedLessons.length})`
                : `Published Lessons Ready to Study (${publishedLessons.length})`}
            </h2>
            {publishedLessons.length === 0 ? (
              <Alert tone="info">
                {isVi
                  ? "Không có bài học nào khớp bộ lọc này. Hãy xóa bộ lọc để xem toàn bộ chương trình."
                  : "No published lessons match this filter yet."}
              </Alert>
            ) : (
              <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
                {publishedLessons.map((lesson) => (
                  <Card key={lesson.id} className="flex flex-col justify-between">
                    <CardHeader>
                      <div className="flex items-center gap-1.5 mb-1.5">
                        {lesson.band_code && <Badge tone="indigo">{lesson.band_code}</Badge>}
                        <Badge tone="teal">{lesson.domain_code}</Badge>
                        <Badge tone="emerald">{lesson.status}</Badge>
                        <span className="text-xs text-slate-500 ml-auto">
                          ~{lesson.estimated_minutes} {isVi ? "phút" : "min"}
                        </span>
                      </div>
                      <CardTitle className="text-base">{lesson.title}</CardTitle>
                      <CardDescription>{lesson.code}</CardDescription>
                    </CardHeader>
                    <CardContent>
                      <Link to={`/lessons/${lesson.id}`}>
                        <Button size="sm" className="w-full">
                          {isVi ? "Mở bài học" : "Open Lesson"}
                        </Button>
                      </Link>
                    </CardContent>
                  </Card>
                ))}
              </div>
            )}
          </section>

          <section className="space-y-3">
            <h2 className="text-lg font-semibold text-slate-900">
              {isVi
                ? `Danh mục chủ điểm giáo trình (${topics.length})`
                : `Curriculum Topic Catalog (${topics.length})`}
            </h2>
            {topics.length === 0 ? (
              <EmptyState
                title={isVi ? "Không tìm thấy chủ điểm phù hợp" : "No topics matched your filter"}
                description={isVi ? "Thử xóa bộ lọc cấp độ hoặc miền kỹ năng." : "Try clearing the band or domain filter."}
              />
            ) : (
              <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white">
                <table className="w-full text-left text-sm">
                  <thead className="bg-slate-50 border-b border-slate-200 text-xs uppercase text-slate-500">
                    <tr>
                      <th className="px-4 py-3">{isVi ? "Mã" : "Code"}</th>
                      <th className="px-4 py-3">{isVi ? "Cấp độ" : "Band"}</th>
                      <th className="px-4 py-3">{isVi ? "Miền" : "Domain"}</th>
                      <th className="px-4 py-3">{isVi ? "Chủ điểm" : "Topic"}</th>
                      <th className="px-4 py-3">{isVi ? "Mục tiêu" : "Objectives"}</th>
                      <th className="px-4 py-3">{isVi ? "Trạng thái" : "Status"}</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100">
                    {topics.map((t) => (
                      <tr key={t.id} className="hover:bg-slate-50/70">
                        <td className="px-4 py-3 font-mono text-xs text-slate-600">{t.code}</td>
                        <td className="px-4 py-3">
                          <Badge tone="indigo">{t.primary_band_code || "—"}</Badge>
                        </td>
                        <td className="px-4 py-3">
                          <Badge tone="teal">{t.primary_domain_code}</Badge>
                        </td>
                        <td className="px-4 py-3">
                          <p className="font-medium text-slate-900">{t.title}</p>
                          <p className="text-xs text-slate-500 line-clamp-1">{t.description}</p>
                        </td>
                        <td className="px-4 py-3 text-slate-600">{t.objectives_count}</td>
                        <td className="px-4 py-3">
                          <Badge tone={statusTone(t.status)}>{t.status}</Badge>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>
        </>
      )}
    </div>
  );
}
