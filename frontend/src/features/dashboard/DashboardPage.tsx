import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Clock } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { apiRequest } from "@/shared/api/client";
import { getRecentStudyDays, getTodayStudySeconds } from "@/shared/lib/studyTimer";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Alert, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface DashboardData {
  continue_learning: { lesson_id: string; title: string; updated_at: string } | null;
  activity_summary: {
    completed_lessons: number;
    published_lessons_available: number;
    attempts_submitted: number;
    vocabulary_tracked: number;
    mastered_objectives: number;
  };
  review_summary: { due_count: number; overdue_count: number };
  skill_snapshot: {
    skill: string;
    name: string;
    evidence_count: number;
    average_score: number | null;
    estimated_band: string | null;
    confidence: string;
  }[];
  weak_areas: { objective_code: string; topic_title: string; score: number; status: string }[];
  recent_assessments: { id: string; title: string; score: number; max_score: number; submitted_at: string | null }[];
  content_availability: {
    topics: number;
    objectives: number;
    lessons_published: number;
    lessons_verified: number;
  };
  disclaimer: string;
}

interface NextAction {
  action_type: string;
  title: string;
  target_url: string;
  reason: string;
  due_reviews_count: number;
}

interface AIStatus {
  enabled: boolean;
  configured: boolean;
  message: string;
}

export function DashboardPage() {
  const { uiLanguage, profile } = useAuth();
  const isVi = uiLanguage === "vi";
  const [data, setData] = useState<DashboardData | null>(null);
  const [nextAction, setNextAction] = useState<NextAction | null>(null);
  const [aiStatus, setAiStatus] = useState<AIStatus | null>(null);
  const [todayMinutes, setTodayMinutes] = useState(() => Math.floor(getTodayStudySeconds() / 60));
  const [recentDays, setRecentDays] = useState(() => getRecentStudyDays(7));
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = async () => {
    setLoading(true);
    setError(null);
    try {
      const [d, na, ai] = await Promise.all([
        apiRequest<DashboardData>("/analytics/dashboard/"),
        apiRequest<NextAction>("/learning/next-action/"),
        apiRequest<AIStatus>("/ai/status/"),
      ]);
      setData(d);
      setNextAction(na);
      setAiStatus(ai);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load dashboard.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void load();
    const id = window.setInterval(() => {
      setTodayMinutes(Math.floor(getTodayStudySeconds() / 60));
      setRecentDays(getRecentStudyDays(7));
    }, 30_000);
    return () => window.clearInterval(id);
  }, []);

  if (loading) return <LoadingState label={isVi ? "Đang tải tổng quan..." : "Loading dashboard..."} />;
  if (error || !data) return <ErrorState message={error || "Dashboard unavailable."} onRetry={() => void load()} />;

  const goalMinutes = profile?.daily_goal_minutes || 20;
  const goalPct = Math.min(100, Math.round((todayMinutes / goalMinutes) * 100));

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Dashboard</h1>
        <p className="text-sm text-slate-600 mt-1">
          {isVi
            ? "Không gian học tiếng Anh mỗi ngày dựa trên tiến độ thực tế, lịch ôn giãn cách và bằng chứng bài tập."
            : "Your daily study workspace grounded in recorded practice, review, and assessment evidence."}
        </p>
      </div>

      {/* Today's Study Goal Tracker (Streak-free) */}
      <Card>
        <CardHeader className="pb-2">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <CardTitle className="text-base flex items-center gap-2">
              <Clock className="h-4 w-4 text-teal-700" aria-hidden="true" />
              <span>
                {isVi ? "Mục tiêu học hôm nay" : "Today's Study Goal"}: {todayMinutes} / {goalMinutes}{" "}
                {isVi ? "phút" : "min"}
              </span>
            </CardTitle>
            <Badge tone={goalPct >= 100 ? "emerald" : "teal"}>
              {goalPct >= 100
                ? isVi
                  ? "Đã đạt mục tiêu!"
                  : "Goal reached!"
                : `${goalPct}%`}
            </Badge>
          </div>
          <CardDescription>
            {isVi
              ? "Tự động ghi nhận thời gian bạn học trên ứng dụng · Không bao giờ phạt mất chuỗi nếu nghỉ."
              : "Automatically tracks active study minutes · Zero streak penalties on rest days."}
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-3">
          <div className="h-2.5 w-full rounded-full bg-slate-200 overflow-hidden">
            <div
              className="h-full bg-teal-600 transition-all duration-500 rounded-full"
              style={{ width: `${goalPct}%` }}
            />
          </div>
          <div className="grid grid-cols-7 gap-2 pt-1">
            {recentDays.map((day) => {
              const h = Math.min(100, Math.round((day.minutes / Math.max(goalMinutes, 1)) * 100));
              const label = day.date.slice(5);
              return (
                <div key={day.date} className="flex flex-col items-center gap-1 text-[10px] text-slate-500">
                  <div className="w-full h-10 rounded bg-slate-100 flex items-end overflow-hidden">
                    <div
                      className="w-full bg-teal-600/80 rounded-t transition-all"
                      style={{ height: `${Math.max(day.minutes > 0 ? 15 : 0, h)}%` }}
                      title={`${day.date}: ${day.minutes} min`}
                    />
                  </div>
                  <span>{label}</span>
                </div>
              );
            })}
          </div>
        </CardContent>
      </Card>

      {/* Clear 3-Step Daily Routine Guide for Beginners */}
      <Card className="border-indigo-100 bg-indigo-50/30">
        <CardHeader className="pb-2">
          <CardTitle className="text-base">
            {isVi ? "Quy trình học chuẩn mỗi ngày (20–30 phút giúp nhớ sâu)" : "Daily 3-Step Study Routine (20–30 min)"}
          </CardTitle>
        </CardHeader>
        <CardContent className="grid sm:grid-cols-3 gap-3 text-xs text-slate-700">
          <div className="rounded-lg bg-white border border-slate-200 p-3 space-y-1">
            <p className="font-semibold text-teal-800">
              {isVi ? "1. Học 1 bài trên Lộ trình" : "1. Complete 1 Path Lesson"}
            </p>
            <p>
              {isVi
                ? "Đọc quy tắc song ngữ, bấm nghe phát âm US/UK từng ví dụ và hoàn thành bài tập cuối bài."
                : "Read the rule, listen to US/UK examples, and complete the end-of-lesson practice check."}
            </p>
          </div>
          <div className="rounded-lg bg-white border border-slate-200 p-3 space-y-1">
            <p className="font-semibold text-indigo-800">
              {isVi ? "2. Ôn Flashcard & Review" : "2. Spaced Review & Flashcards"}
            </p>
            <p>
              {isVi
                ? "Lọc Từ vựng đúng cấp độ đang học (Pre-A1 → C2) để ôn 10–15 thẻ và xử lý hàng đợi ôn tập đến hạn."
                : "Review due items and practice 10–15 band-filtered flashcards in Recall/Cloze mode."}
            </p>
          </div>
          <div className="rounded-lg bg-white border border-slate-200 p-3 space-y-1">
            <p className="font-semibold text-emerald-800">
              {isVi ? "3. Thực hành 4 kỹ năng" : "3. Apply in Skill Studios"}
            </p>
            <p>
              {isVi
                ? "Kết hợp Nghe, Nói, Đọc, Viết, Phát âm và làm bài Đánh giá năng lực khi xong mỗi cấp độ."
                : "Practice Listening, Speaking, Reading, Writing, and take a Level Assessment per band."}
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Next Recommended Action + Review Queue */}
      <div className="grid md:grid-cols-2 gap-4">
        {nextAction && (
          <Card className="border-teal-200 bg-teal-50/40">
            <CardHeader>
              <Badge tone="teal" className="w-fit mb-1">
                {isVi ? "Gợi ý tiếp theo" : "Next Recommended Action"}
              </Badge>
              <CardTitle>{nextAction.title}</CardTitle>
              <CardDescription>{nextAction.reason}</CardDescription>
            </CardHeader>
            <CardContent>
              <Link to={nextAction.target_url}>
                <Button>{isVi ? "Học tiếp ngay" : "Continue Now"}</Button>
              </Link>
            </CardContent>
          </Card>
        )}

        <Card>
          <CardHeader>
            <Badge tone={data.review_summary.due_count > 0 ? "amber" : "emerald"} className="w-fit mb-1">
              {isVi ? "Hàng đợi ôn giãn cách" : "Spaced Review Queue"}
            </Badge>
            <CardTitle>
              {data.review_summary.due_count}{" "}
              {isVi ? "mục đến hạn ôn tập" : "items due for review"}
            </CardTitle>
            <CardDescription>
              {isVi
                ? `${data.review_summary.overdue_count} quá hạn · Bỏ lỡ ngày học không bao giờ bị phạt tiến độ.`
                : `${data.review_summary.overdue_count} overdue · Missed days never penalize your progress.`}
            </CardDescription>
          </CardHeader>
          <CardContent className="flex flex-wrap gap-3">
            <Link to="/review">
              <Button variant={data.review_summary.due_count > 0 ? "primary" : "outline"}>
                {isVi ? "Mở hàng đợi ôn tập" : "Open Review Queue"}
              </Button>
            </Link>
            <Link to="/vocabulary">
              <Button variant="outline">{isVi ? "Luyện từ vựng" : "Vocabulary Trainer"}</Button>
            </Link>
          </CardContent>
        </Card>
      </div>

      {/* Activity KPIs (NO misleading fluency %) */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="pb-1">
            <CardDescription>{isVi ? "Bài học đã xong" : "Completed Lessons"}</CardDescription>
            <CardTitle className="text-2xl">
              {data.activity_summary.completed_lessons} / {data.activity_summary.published_lessons_available}
            </CardTitle>
          </CardHeader>
        </Card>
        <Card>
          <CardHeader className="pb-1">
            <CardDescription>{isVi ? "Mục tiêu làm chủ" : "Mastered Objectives"}</CardDescription>
            <CardTitle className="text-2xl text-teal-700">{data.activity_summary.mastered_objectives}</CardTitle>
          </CardHeader>
        </Card>
        <Card>
          <CardHeader className="pb-1">
            <CardDescription>{isVi ? "Lượt bài tập đã nộp" : "Submitted Attempts"}</CardDescription>
            <CardTitle className="text-2xl">{data.activity_summary.attempts_submitted}</CardTitle>
          </CardHeader>
        </Card>
        <Card>
          <CardHeader className="pb-1">
            <CardDescription>{isVi ? "Từ vựng đang ôn" : "Vocabulary Tracked"}</CardDescription>
            <CardTitle className="text-2xl">{data.activity_summary.vocabulary_tracked}</CardTitle>
          </CardHeader>
        </Card>
      </div>

      {/* 8-Domain Skill Evidence Snapshot */}
      <Card>
        <CardHeader>
          <CardTitle>
            {isVi ? "Bức tranh năng lực 8 kỹ năng (Theo bằng chứng)" : "8-Domain Skill Evidence Snapshot"}
          </CardTitle>
          <CardDescription>{data.disclaimer}</CardDescription>
        </CardHeader>
        <CardContent className="grid sm:grid-cols-2 lg:grid-cols-4 gap-3">
          {data.skill_snapshot.map((sk) => (
            <div key={sk.skill} className="rounded-lg border border-slate-200 p-3 bg-slate-50/50">
              <div className="flex items-center justify-between">
                <span className="font-semibold text-sm text-slate-900">{sk.name}</span>
                <Badge tone="indigo">
                  {sk.estimated_band || (isVi ? "Chưa đánh giá" : "Unassessed")}
                </Badge>
              </div>
              <p className="text-xs text-slate-600 mt-2">
                {isVi ? "Bằng chứng:" : "Evidence:"} <strong>{sk.evidence_count}</strong> ·{" "}
                {isVi ? "TB:" : "Avg:"}{" "}
                <strong>{sk.average_score !== null ? `${sk.average_score}%` : "—"}</strong>
              </p>
              <p className="text-[11px] text-slate-500 mt-0.5">
                {isVi ? "Độ tin cậy:" : "Confidence:"} {sk.confidence}
              </p>
            </div>
          ))}
        </CardContent>
      </Card>

      {/* Truthful Content Coverage & Optional AI Status */}
      <div className="grid md:grid-cols-2 gap-4">
        <Card>
          <CardHeader>
            <CardTitle>{isVi ? "Độ phủ chương trình học" : "Curriculum Coverage Status"}</CardTitle>
            <CardDescription>
              {isVi
                ? "Phân tách rõ chủ đề danh mục và số bài học đã xuất bản sẵn sàng học."
                : "Catalogued topics are distinct from published lessons ready to study."}
            </CardDescription>
          </CardHeader>
          <CardContent className="text-sm text-slate-700 space-y-1">
            <p>
              {isVi ? "Chủ đề (Pre-A1 → C2, 8 kỹ năng):" : "Catalogued topics (Pre-A1 → C2, 8 domains):"}{" "}
              <strong>{data.content_availability.topics}</strong>
            </p>
            <p>
              {isVi ? "Mục tiêu học tập chuẩn hóa:" : "Learning objectives mapped:"}{" "}
              <strong>{data.content_availability.objectives}</strong>
            </p>
            <p>
              {isVi ? "Bài học đã xuất bản sẵn sàng:" : "Published lessons currently available:"}{" "}
              <strong className="text-emerald-700">
                {data.content_availability.lessons_published + data.content_availability.lessons_verified}
              </strong>
            </p>
          </CardContent>
        </Card>

        {aiStatus && (
          <Card>
            <CardHeader>
              <div className="flex items-center justify-between">
                <CardTitle>Optional AI Tutor</CardTitle>
                <Badge tone={aiStatus.configured ? "emerald" : "neutral"}>
                  {aiStatus.configured ? "Configured" : "Disabled"}
                </Badge>
              </div>
              <CardDescription>{aiStatus.message}</CardDescription>
            </CardHeader>
          </Card>
        )}
      </div>

      {data.weak_areas.length > 0 && (
        <Alert tone="warning" title={isVi ? "Mục tiêu cần củng cố thêm" : "Objectives Needing Review"}>
          <ul className="list-disc pl-5 text-sm">
            {data.weak_areas.map((w) => (
              <li key={w.objective_code}>
                {w.objective_code} ({w.topic_title}) — Mastery {w.score}/100 ({w.status})
              </li>
            ))}
          </ul>
        </Alert>
      )}
    </div>
  );
}
