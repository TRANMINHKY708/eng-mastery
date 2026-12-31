import { describe, it, expect, vi, beforeEach } from "vitest";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "@/app/AuthContext";
import { AppRoutes } from "@/app/App";

function mockFetch(routes: Record<string, { status: number; body: unknown }>) {
  vi.stubGlobal(
    "fetch",
    vi.fn(async (input: RequestInfo | URL) => {
      const url = typeof input === "string" ? input : input.toString();
      for (const [key, val] of Object.entries(routes)) {
        if (url.includes(key)) {
          return new Response(JSON.stringify(val.body), {
            status: val.status,
            headers: { "Content-Type": "application/json" },
          });
        }
      }
      return new Response(
        JSON.stringify({ error: { code: "NOT_FOUND", message: "Not found", fields: {}, request_id: "1" } }),
        { status: 404, headers: { "Content-Type": "application/json" } }
      );
    })
  );
}

describe("Phase 1 Auth & Shell", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("redirects unauthenticated user to login page", async () => {
    mockFetch({
      "/auth/csrf/": { status: 200, body: { csrfToken: "test-csrf" } },
      "/auth/me/": { status: 403, body: { error: { code: "NOT_AUTHENTICATED", message: "Auth required", fields: {}, request_id: "1" } } },
    });

    render(
      <MemoryRouter initialEntries={["/dashboard"]}>
        <AuthProvider>
          <AppRoutes />
        </AuthProvider>
      </MemoryRouter>
    );

    await waitFor(() => {
      expect(screen.getByRole("heading", { name: /Đăng nhập English Mastery/i })).toBeInTheDocument();
    });
  });

  it("signs in learner, renders dashboard with AI disabled state, and hides admin studio", async () => {
    const session = {
      user: {
        id: "u1",
        username: "minh",
        email: null,
        is_active: true,
        is_superuser: false,
        date_joined: "2026-12-29T00:00:00Z",
        roles: ["LEARNER"],
      },
      profile: {
        id: "p1",
        display_name: "Minh",
        native_language: "vi",
        target_variant: "international",
        timezone: "Asia/Ho_Chi_Minh",
        daily_goal_minutes: 20,
        onboarding_status: "zero_start",
        learning_goal: "",
        created_at: "2026-12-29T00:00:00Z",
        updated_at: "2026-12-29T00:00:00Z",
      },
      preferences: {
        id: "pr1",
        ui_language: "vi",
        explanation_language: "bilingual",
        audio_settings: {},
        accessibility_settings: {},
        updated_at: "2026-12-29T00:00:00Z",
      },
    };

    mockFetch({
      "/auth/csrf/": { status: 200, body: { csrfToken: "test-csrf" } },
      "/auth/me/": { status: 403, body: { error: { code: "NOT_AUTHENTICATED", message: "Auth required", fields: {}, request_id: "1" } } },
      "/auth/login/": { status: 200, body: session },
      "/analytics/dashboard/": {
        status: 200,
        body: {
          continue_learning: null,
          activity_summary: {
            completed_lessons: 0,
            published_lessons_available: 4,
            attempts_submitted: 0,
            vocabulary_tracked: 0,
            mastered_objectives: 0,
          },
          review_summary: { due_count: 0, overdue_count: 0 },
          skill_snapshot: [],
          weak_areas: [],
          recent_assessments: [],
          content_availability: { topics: 61, objectives: 131, lessons_published: 4, lessons_verified: 0 },
          disclaimer: "Internal indicators only.",
        },
      },
      "/learning/next-action/": {
        status: 200,
        body: {
          action_type: "start_lesson",
          title: "Start: Pre-A1 Lesson 1",
          target_url: "/lessons/1",
          reason: "Next available lesson.",
          due_reviews_count: 0,
        },
      },
      "/ai/status/": {
        status: 200,
        body: { enabled: false, configured: false, message: "AI Tutor is disabled." },
      },
    });

    const user = userEvent.setup();
    render(
      <MemoryRouter initialEntries={["/login"]}>
        <AuthProvider>
          <AppRoutes />
        </AuthProvider>
      </MemoryRouter>
    );

    await waitFor(() => expect(screen.getByLabelText(/Tên đăng nhập/i)).toBeInTheDocument());
    await user.type(screen.getByLabelText(/Tên đăng nhập/i), "minh");
    await user.type(screen.getByLabelText(/Mật khẩu/i), "StrongPassword123!");
    await user.click(screen.getByRole("button", { name: /Đăng nhập/i }));

    await waitFor(() => {
      expect(screen.getByRole("heading", { name: "Dashboard" })).toBeInTheDocument();
    });
    expect(screen.getByText(/Optional AI Tutor/i)).toBeInTheDocument();
    expect(screen.getByText("Disabled")).toBeInTheDocument();
    expect(screen.queryByText(/Content Studio/i)).not.toBeInTheDocument();
  });
});
