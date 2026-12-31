import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "@/app/AuthContext";
import { getMessages } from "@/shared/lib/i18n";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Input, Select } from "@/shared/ui/Input";
import { Alert } from "@/shared/ui/StateView";
import type { LearnerProfileDto } from "@/shared/types/api";

export function OnboardingPage() {
  const { profile, uiLanguage, updateProfile } = useAuth();
  const t = getMessages(uiLanguage);
  const navigate = useNavigate();

  const [mode, setMode] = useState<"zero_start" | "placement">("zero_start");
  const [dailyGoal, setDailyGoal] = useState(profile?.daily_goal_minutes ?? 20);
  const [targetVariant, setTargetVariant] = useState<LearnerProfileDto["target_variant"]>(
    profile?.target_variant ?? "international"
  );
  const [learningGoal, setLearningGoal] = useState(profile?.learning_goal ?? "");
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleContinue = async (e: React.FormEvent) => {
    e.preventDefault();
    setSaving(true);
    setError(null);
    try {
      await updateProfile({
        daily_goal_minutes: dailyGoal,
        target_variant: targetVariant,
        learning_goal: learningGoal,
        onboarding_status: mode === "zero_start" ? "zero_start" : "completed",
      });
      if (mode === "placement") {
        navigate("/assessments");
      } else {
        navigate("/learning-path");
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not save onboarding settings.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto py-8 px-4 space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">{t.onboarding.title}</h1>
        <p className="mt-1 text-sm text-slate-600">{t.onboarding.subtitle}</p>
      </div>

      <Alert tone="info">{t.onboarding.disclaimer}</Alert>
      {error && <Alert tone="error">{error}</Alert>}

      <form onSubmit={handleContinue} className="space-y-5">
        <div className="grid sm:grid-cols-2 gap-4">
          <button
            type="button"
            onClick={() => setMode("zero_start")}
            className={`text-left rounded-xl border p-4 transition-colors cursor-pointer ${
              mode === "zero_start"
                ? "border-teal-600 bg-teal-50/60 ring-1 ring-teal-600"
                : "border-slate-200 bg-white hover:bg-slate-50"
            }`}
          >
            <p className="font-semibold text-slate-900">{t.onboarding.zeroStartTitle}</p>
            <p className="mt-1 text-xs text-slate-600">{t.onboarding.zeroStartDesc}</p>
          </button>

          <button
            type="button"
            onClick={() => setMode("placement")}
            className={`text-left rounded-xl border p-4 transition-colors cursor-pointer ${
              mode === "placement"
                ? "border-teal-600 bg-teal-50/60 ring-1 ring-teal-600"
                : "border-slate-200 bg-white hover:bg-slate-50"
            }`}
          >
            <p className="font-semibold text-slate-900">{t.onboarding.placementTitle}</p>
            <p className="mt-1 text-xs text-slate-600">{t.onboarding.placementDesc}</p>
          </button>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>Study Preferences</CardTitle>
            <CardDescription>You can adjust these anytime in Settings.</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div>
              <label htmlFor="dailyGoal" className="block text-sm font-medium text-slate-700 mb-1">
                {t.onboarding.dailyGoal}
              </label>
              <Input
                id="dailyGoal"
                type="number"
                min={5}
                max={240}
                value={dailyGoal}
                onChange={(e) => setDailyGoal(Number(e.target.value))}
              />
            </div>

            <div>
              <label htmlFor="variant" className="block text-sm font-medium text-slate-700 mb-1">
                {t.onboarding.targetVariant}
              </label>
              <Select
                id="variant"
                value={targetVariant}
                onChange={(e) =>
                  setTargetVariant(e.target.value as LearnerProfileDto["target_variant"])
                }
              >
                <option value="international">International English (balanced exposure)</option>
                <option value="en-US">American English (en-US)</option>
                <option value="en-GB">British English (en-GB)</option>
              </Select>
            </div>

            <div>
              <label htmlFor="learningGoal" className="block text-sm font-medium text-slate-700 mb-1">
                Personal goal (optional)
              </label>
              <Input
                id="learningGoal"
                placeholder="e.g. Read technical papers and speak confidently in work meetings"
                value={learningGoal}
                onChange={(e) => setLearningGoal(e.target.value)}
              />
            </div>
          </CardContent>
        </Card>

        <Button type="submit" size="lg" disabled={saving}>
          {saving ? "..." : t.onboarding.saveAndContinue}
        </Button>
      </form>
    </div>
  );
}
