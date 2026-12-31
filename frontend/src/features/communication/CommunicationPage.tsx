import { useEffect, useMemo, useState } from "react";
import { MessageSquare, Volume2 } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { apiRequest } from "@/shared/api/client";
import { resolvePreferredAccent, speakEnglish } from "@/shared/lib/tts";
import { Badge } from "@/shared/ui/Badge";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Textarea } from "@/shared/ui/Input";
import { Alert, EmptyState, ErrorState, LoadingState } from "@/shared/ui/StateView";

interface Scenario {
  id: string;
  band_code?: string | null;
  title: string;
  instructions: string;
  payload: {
    level?: string;
    context?: string;
    relationship?: string;
    power_distance?: string;
    register?: string;
    goal?: string;
  };
}

interface ScenarioFeedback {
  register: string;
  alternative_expressions: { register: string; phrase: string }[];
  note: string;
}

const BANDS = ["Pre-A1", "A1", "A2", "B1", "B2", "C1", "C2"];

function getScenarioBand(sc: Scenario): string {
  return sc.band_code || sc.payload?.level || "A1";
}

export function CommunicationPage() {
  const { uiLanguage, profile } = useAuth();
  const isVi = uiLanguage === "vi";
  const accent = resolvePreferredAccent(profile?.target_variant, "en-US");

  const [scenarios, setScenarios] = useState<Scenario[]>([]);
  const [bandFilter, setBandFilter] = useState<string>("");
  const [selectedId, setSelectedId] = useState<string>("");
  const [responseText, setResponseText] = useState("");
  const [feedback, setFeedback] = useState<ScenarioFeedback | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    void apiRequest<{ results: Scenario[] }>("/communication/scenarios/")
      .then((d) => setScenarios(d.results))
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load scenarios."))
      .finally(() => setLoading(false));
  }, []);

  const filteredScenarios = useMemo(() => {
    if (!bandFilter) return scenarios;
    return scenarios.filter((s) => getScenarioBand(s) === bandFilter);
  }, [scenarios, bandFilter]);

  const availableBands = useMemo(() => {
    const present = new Set(scenarios.map(getScenarioBand));
    return BANDS.filter((b) => present.has(b));
  }, [scenarios]);

  const submit = async (scenarioId: string) => {
    if (!responseText.trim()) return;
    const res = await apiRequest<ScenarioFeedback>(
      `/communication/scenarios/${scenarioId}/responses/`,
      {
        method: "POST",
        json: {
          response_text: responseText.trim(),
          self_rating: { appropriateness: 4, register_tone: 4, effectiveness: 4 },
        },
      }
    );
    setFeedback(res);
  };

  if (loading) {
    return (
      <LoadingState
        label={isVi ? "Đang tải tình huống giao tiếp..." : "Loading communication scenarios..."}
      />
    );
  }
  if (error) return <ErrorState message={error} />;
  if (scenarios.length === 0) {
    return (
      <EmptyState
        title={isVi ? "Chưa có tình huống giao tiếp nào" : "No published communication scenarios yet"}
      />
    );
  }

  const sc = filteredScenarios.find((s) => s.id === selectedId) || filteredScenarios[0] || scenarios[0];

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 flex items-center gap-2">
            <MessageSquare className="h-6 w-6 text-teal-700" aria-hidden="true" />
            <span>
              {isVi ? "Giao tiếp & Ngữ dụng (Communication & Pragmatics)" : "Communication & Pragmatics"}
            </span>
          </h1>
          <p className="text-sm text-slate-600 mt-1">
            {isVi
              ? "Luyện sự tinh tế, sắc thái lịch sự (register) và cách diễn đạt khéo léo trong đời sống & công việc."
              : "Practice appropriateness, tone, register, and diplomacy in realistic social and workplace contexts."}
          </p>
        </div>
        {filteredScenarios.length > 1 && (
          <select
            aria-label="Select communication scenario"
            className="h-10 rounded-lg border border-slate-300 bg-white px-3 text-sm text-slate-900 max-w-sm"
            value={sc.id}
            onChange={(e) => {
              setSelectedId(e.target.value);
              setFeedback(null);
              setResponseText("");
            }}
          >
            {filteredScenarios.map((s) => (
              <option key={s.id} value={s.id}>
                [{getScenarioBand(s)}] {s.title}
              </option>
            ))}
          </select>
        )}
      </div>

      {/* Band filter pills */}
      <div className="flex flex-wrap gap-2">
        <Button
          size="sm"
          variant={bandFilter === "" ? "primary" : "outline"}
          onClick={() => setBandFilter("")}
        >
          {isVi ? `Tất cả (${scenarios.length})` : `All (${scenarios.length})`}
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

      <Card>
        <CardHeader>
          <div className="flex flex-wrap gap-2 mb-1">
            <Badge tone="indigo">{getScenarioBand(sc)}</Badge>
            {sc.payload.register && <Badge tone="teal">{sc.payload.register}</Badge>}
            {sc.payload.relationship && <Badge tone="neutral">{sc.payload.relationship}</Badge>}
          </div>
          <CardTitle>{sc.title}</CardTitle>
          <CardDescription>{sc.instructions}</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="rounded-lg border border-slate-200 bg-slate-50 p-4 text-sm space-y-1.5">
            <p>
              <strong>{isVi ? "Bối cảnh:" : "Situation:"}</strong> {sc.payload.context}
            </p>
            <p>
              <strong>{isVi ? "Mục tiêu giao tiếp:" : "Goal:"}</strong> {sc.payload.goal}
            </p>
          </div>

          <Textarea
            aria-label="Your pragmatic response"
            placeholder={
              isVi
                ? "Viết câu bạn sẽ nói bằng tiếng Anh trong tình huống này..."
                : "Write what you would say in this situation..."
            }
            value={responseText}
            onChange={(e) => setResponseText(e.target.value)}
          />
          <Button onClick={() => void submit(sc.id)}>
            {isVi
              ? "Gửi & So sánh các sắc thái lịch sự"
              : "Submit & Compare Register Alternatives"}
          </Button>

          {feedback && (
            <div className="space-y-3 pt-3">
              <Alert tone="info">{feedback.note}</Alert>
              <div className="space-y-2">
                {feedback.alternative_expressions.map((alt, idx) => (
                  <div
                    key={idx}
                    className="rounded-lg border border-slate-200 p-3 text-sm bg-white flex flex-wrap items-start justify-between gap-2"
                  >
                    <div className="space-y-1 flex-1 min-w-0">
                      <Badge tone={alt.register.includes("Avoid") ? "rose" : "emerald"}>
                        {alt.register}
                      </Badge>
                      <p className="text-slate-800">{alt.phrase}</p>
                    </div>
                    <Button
                      size="sm"
                      variant="outline"
                      onClick={() => void speakEnglish(alt.phrase, accent, 0.9)}
                    >
                      <Volume2 className="h-3.5 w-3.5" aria-hidden="true" />
                      <span>{isVi ? "Nghe mẫu" : "Listen"}</span>
                    </Button>
                  </div>
                ))}
              </div>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
