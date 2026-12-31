import React from "react";
import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { AuthProvider, useAuth } from "@/app/AuthContext";
import { AppShell } from "@/app/AppShell";
import { AuthPage } from "@/features/auth/AuthPage";
import { OnboardingPage } from "@/features/onboarding/OnboardingPage";
import { DashboardPage } from "@/features/dashboard/DashboardPage";
import { LearningPathPage } from "@/features/learning-path/LearningPathPage";
import { CurriculumPage } from "@/features/curriculum/CurriculumPage";
import { LessonPlayerPage } from "@/features/lesson-player/LessonPlayerPage";
import { VocabularyPage } from "@/features/vocabulary/VocabularyPage";
import { ListeningPage } from "@/features/listening/ListeningPage";
import { SpeakingPage } from "@/features/speaking/SpeakingPage";
import { ReadingPage } from "@/features/reading/ReadingPage";
import { WritingPage } from "@/features/writing/WritingPage";
import { PronunciationPage } from "@/features/pronunciation/PronunciationPage";
import { CommunicationPage } from "@/features/communication/CommunicationPage";
import { ReviewPage } from "@/features/review/ReviewPage";
import { AssessmentsPage } from "@/features/assessments/AssessmentsPage";
import { ProgressPage } from "@/features/progress/ProgressPage";
import { SettingsPage } from "@/features/settings/SettingsPage";
import { AdminStudioPage } from "@/features/admin-content/AdminStudioPage";
import { LoadingState, Alert } from "@/shared/ui/StateView";
import type { RoleCode } from "@/shared/types/api";

function RequireAuth({ children }: { children: React.ReactNode }) {
  const { user, loading } = useAuth();
  if (loading) return <LoadingState />;
  if (!user) return <Navigate to="/login" replace />;
  return <>{children}</>;
}

function RequireRole({
  roles,
  children,
}: {
  roles: RoleCode[];
  children: React.ReactNode;
}) {
  const { hasRole } = useAuth();
  if (!hasRole(...roles)) {
    return (
      <Alert tone="error" title="Access Denied">
        You do not have permission to access this area.
      </Alert>
    );
  }
  return <>{children}</>;
}

export function AppRoutes() {
  return (
    <Routes>
      <Route path="/login" element={<AuthPage mode="login" />} />
      <Route path="/register" element={<AuthPage mode="register" />} />
      <Route
        path="/onboarding"
        element={
          <RequireAuth>
            <OnboardingPage />
          </RequireAuth>
        }
      />
      <Route
        element={
          <RequireAuth>
            <AppShell />
          </RequireAuth>
        }
      >
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/learning-path" element={<LearningPathPage />} />
        <Route path="/curriculum" element={<CurriculumPage />} />
        <Route path="/lessons/:lessonId" element={<LessonPlayerPage />} />
        <Route path="/vocabulary" element={<VocabularyPage />} />
        <Route path="/listening" element={<ListeningPage />} />
        <Route path="/speaking" element={<SpeakingPage />} />
        <Route path="/reading" element={<ReadingPage />} />
        <Route path="/writing" element={<WritingPage />} />
        <Route path="/pronunciation" element={<PronunciationPage />} />
        <Route path="/communication" element={<CommunicationPage />} />
        <Route path="/review" element={<ReviewPage />} />
        <Route path="/assessments" element={<AssessmentsPage />} />
        <Route path="/progress" element={<ProgressPage />} />
        <Route path="/settings" element={<SettingsPage />} />
        <Route
          path="/admin"
          element={
            <RequireRole roles={["CONTENT_EDITOR", "ADMIN"]}>
              <AdminStudioPage />
            </RequireRole>
          }
        />
      </Route>
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
}

export function App() {
  const base = import.meta.env.BASE_URL.replace(/\/+$/, "") || undefined;
  return (
    <BrowserRouter basename={base}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </BrowserRouter>
  );
}
