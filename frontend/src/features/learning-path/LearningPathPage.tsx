import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, CheckCircle2, Lock } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { apiRequest } from "@/shared/api/client";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Select } from "@/shared/ui/Input";
import { ErrorState, LoadingState } from "@/shared/ui/StateView";

interface PathItemDto {
  id: string;
  lesson: string | null;
  lesson_code: string | null;
  lesson_title: string | null;
  band_code: string | null;
  domain_code: string | null;
  estimated_minutes: number | null;
  sequence: number;
  state: string;
  unlock_reason: string;
}

interface LearningPathDto {
  id: string;
  path_type: string;
  starting_band_code: string;
  items: PathItemDto[];
}

const BAND_ORDER = ["Pre-A1", "A1", "A2", "B1", "B2", "C1", "C2"];

export function LearningPathPage() {
  const { uiLanguage } = useAuth();
  const isVi = uiLanguage === "vi";

  const [path, setPath] = useState<LearningPathDto | null>(null);
  const [activeBand, setActiveBand] = useState<string>("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await apiRequest<LearningPathDto>("/learning/paths/current/");
      setPath(data);
      const nextStep =
        data.items.find((i) => i.state === "in_progress") ||
        data.items.find((i) => i.state === "recommended") ||
        data.items[0];
      setActiveBand(nextStep?.band_code || data.starting_band_code || "Pre-A1");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load learning path.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void load();
  }, []);

  const changeStartingBand = async (bandCode: string) => {
    if (!path) return;
    const updated = await apiRequest<LearningPathDto>(`/learning/paths/${path.id}/`, {
      method: "PATCH",
      json: { starting_band_code: bandCode },
    });
    setPath(updated);
    setActiveBand(bandCode);
  };

  const availableBands = useMemo(() => {
    if (!path) return [];
    const seen = new Set(path.items.map((i) => i.band_code).filter(Boolean) as string[]);
    return BAND_ORDER.filter((b) => seen.has(b));
  }, [path]);

  const visibleItems = useMemo(() => {
    if (!path) return [];
    if (!activeBand || activeBand === "ALL") return path.items;
    return path.items.filter((i) => i.band_code === activeBand);
  }, [path, activeBand]);

  const recommendedItem = useMemo(() => {
    if (!path) return null;
    return (
      path.items.find((i) => i.state === "in_progress") ||
      path.items.find((i) => i.state === "recommended") ||
      path.items.find((i) => i.state === "available") ||
      null
    );
  }, [path]);

  const stateTone = (s: string) => {
    if (s === "completed") return "emerald";
    if (s === "recommended" || s === "in_progress") return "teal";
    if (s === "locked") return "rose";
    return "neutral";
  };

  const stateLabel = (s: string) => {
    if (!isVi) return s;
    if (s === "completed") return "Đã xong";
    if (s === "recommended") return "Đề xuất học ngay";
    if (s === "in_progress") return "Đang học dở";
    if (s === "locked") return "Chưa mở khóa";
    return "Sẵn sàng";
  };

  if (loading) return <LoadingState label={isVi ? "Đang tải lộ trình học..." : "Loading learning path..."} />;
  if (error || !path) return <ErrorState message={error || "Learning path unavailable."} onRetry={() => void load()} />;

  const completedInView = visibleItems.filter((i) => i.state === "completed").length;
  const pctInView = visibleItems.length > 0 ? Math.round((completedInView / visibleItems.length) * 100) : 0;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">
            {isVi ? "Lộ trình học theo từng bước (Pre-A1 → C2)" : "Learning Path (Pre-A1 → C2)"}
          </h1>
          <p className="text-sm text-slate-600 mt-1">
            {isVi
              ? "Bài học được sắp theo đúng thứ tự từ nền tảng (Ngữ pháp → Từ vựng → Phát âm → 4 kỹ năng → Giao tiếp). Chỉ cần bấm học bài được đề xuất!"
              : "Sequenced progression with explicit prerequisite rules. You can always review earlier bands."}
          </p>
        </div>
        <div className="flex items-center gap-2">
          <label htmlFor="start-band" className="text-xs font-medium text-slate-600">
            {isVi ? "Điểm bắt đầu:" : "Starting Band:"}
          </label>
          <Select
            id="start-band"
            className="w-36"
            value={path.starting_band_code}
            onChange={(e) => void changeStartingBand(e.target.value)}
          >
            {BAND_ORDER.map((b) => (
              <option key={b} value={b}>
                {b}
              </option>
            ))}
          </Select>
        </div>
      </div>

      {/* #1 Highlighted Next Step Banner */}
      {recommendedItem && recommendedItem.lesson && (
        <Card className="border-teal-300 bg-teal-50/50">
          <CardContent className="pt-5 flex flex-wrap items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <Badge tone="teal">
                  {isVi ? "Bước học tiếp theo của bạn" : "Your Next Recommended Step"}
                </Badge>
                {recommendedItem.band_code && <Badge tone="indigo">{recommendedItem.band_code}</Badge>}
                {recommendedItem.domain_code && <Badge tone="neutral">{recommendedItem.domain_code}</Badge>}
              </div>
              <p className="text-lg font-bold text-slate-900">{recommendedItem.lesson_title}</p>
              <p className="text-xs text-slate-600">
                {recommendedItem.lesson_code} · ~{recommendedItem.estimated_minutes ?? 15}{" "}
                {isVi ? "phút" : "min"}
              </p>
            </div>
            <Link to={`/lessons/${recommendedItem.lesson}`}>
              <Button size="lg">
                {isVi ? "Học ngay" : "Study Now"} <ArrowRight className="h-4 w-4 ml-1" />
              </Button>
            </Link>
          </CardContent>
        </Card>
      )}

      {/* Band Tabs so beginners never get overwhelmed by 141 lessons at once */}
      <div className="flex flex-wrap items-center gap-2">
        {availableBands.map((b) => {
          const bandItems = path.items.filter((i) => i.band_code === b);
          const done = bandItems.filter((i) => i.state === "completed").length;
          return (
            <Button
              key={b}
              size="sm"
              variant={activeBand === b ? "primary" : "outline"}
              onClick={() => setActiveBand(b)}
            >
              {b} ({done}/{bandItems.length})
            </Button>
          );
        })}
        <Button
          size="sm"
          variant={activeBand === "ALL" ? "primary" : "outline"}
          onClick={() => setActiveBand("ALL")}
        >
          {isVi ? `Tất cả (${path.items.length})` : `All (${path.items.length})`}
        </Button>
      </div>

      {/* Progress Bar for Selected Band */}
      <div className="space-y-1">
        <div className="flex justify-between text-xs text-slate-600">
          <span>
            {activeBand === "ALL"
              ? isVi
                ? "Tổng tiến độ toàn lộ trình"
                : "Overall Path Progress"
              : `${isVi ? "Tiến độ cấp độ" : "Band Progress"} ${activeBand}`}
          </span>
          <span className="font-medium">
            {completedInView} / {visibleItems.length} {isVi ? "bài" : "lessons"} ({pctInView}%)
          </span>
        </div>
        <div className="h-2 rounded-full bg-slate-200 overflow-hidden">
          <div className="h-full bg-emerald-600 transition-all duration-300" style={{ width: `${pctInView}%` }} />
        </div>
      </div>

      <div className="space-y-3">
        {visibleItems.map((item) => (
          <Card
            key={item.id}
            className={
              item.state === "recommended" || item.state === "in_progress"
                ? "border-teal-400 ring-1 ring-teal-200"
                : item.state === "locked"
                  ? "opacity-75 bg-slate-50/60"
                  : ""
            }
          >
            <CardHeader className="flex flex-row items-start justify-between gap-4 pb-3">
              <div>
                <div className="flex flex-wrap items-center gap-2 mb-1">
                  <span className="text-xs font-semibold text-slate-400">#{item.sequence}</span>
                  <Badge tone="indigo">{item.band_code || "Core"}</Badge>
                  {item.domain_code && <Badge tone="teal">{item.domain_code}</Badge>}
                  <Badge tone={stateTone(item.state)}>{stateLabel(item.state)}</Badge>
                  {item.estimated_minutes && (
                    <span className="text-xs text-slate-500">~{item.estimated_minutes} {isVi ? "phút" : "min"}</span>
                  )}
                </div>
                <CardTitle className="text-base">{item.lesson_title}</CardTitle>
                <CardDescription>
                  {item.lesson_code} · {item.unlock_reason}
                </CardDescription>
              </div>
              {item.lesson && item.state !== "locked" ? (
                <Link to={`/lessons/${item.lesson}`}>
                  <Button size="sm" variant={item.state === "recommended" || item.state === "in_progress" ? "primary" : "outline"}>
                    {item.state === "completed" ? (
                      <>
                        <CheckCircle2 className="h-4 w-4 mr-1" /> {isVi ? "Ôn lại" : "Review"}
                      </>
                    ) : isVi ? (
                      "Vào học"
                    ) : (
                      "Study"
                    )}
                  </Button>
                </Link>
              ) : (
                <span className="inline-flex items-center gap-1 text-xs text-slate-400 pt-1">
                  <Lock className="h-3.5 w-3.5" /> {isVi ? "Cần học bài trước" : "Locked"}
                </span>
              )}
            </CardHeader>
          </Card>
        ))}
      </div>
    </div>
  );
}
