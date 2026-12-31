import { describe, it, expect, vi, beforeEach } from "vitest";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { ExerciseRunner } from "@/features/exercises/ExerciseRunner";
import { SpeakingPage } from "@/features/speaking/SpeakingPage";

describe("Core Learning Workflows UI", () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it("ExerciseRunner hides explanations before submit and renders feedback after submit", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async (input: RequestInfo | URL) => {
        const url = typeof input === "string" ? input : input.toString();
        if (url.includes("/auth/csrf/")) {
          return new Response(JSON.stringify({ csrfToken: "t1" }), { status: 200, headers: { "Content-Type": "application/json" } });
        }
        if (url.includes("/attempts/") && url.includes("/submit/")) {
          return new Response(
            JSON.stringify({
              attempt_id: "att-1",
              attempt_number: 1,
              status: "scored",
              score: 1,
              max_score: 1,
              feedback: [
                {
                  question_id: "q1",
                  is_correct: true,
                  awarded_points: 1,
                  max_points: 1,
                  correct_answer: "b",
                  explanation: "Use dummy subject It for weather.",
                },
              ],
            }),
            { status: 200, headers: { "Content-Type": "application/json" } }
          );
        }
        if (url.includes("/attempts/")) {
          return new Response(JSON.stringify({ id: "att-1" }), { status: 201, headers: { "Content-Type": "application/json" } });
        }
        return new Response("{}", { status: 200, headers: { "Content-Type": "application/json" } });
      })
    );

    const user = userEvent.setup();
    render(
      <ExerciseRunner
        exercise={{
          id: "ex1",
          code: "PREA1-EX1",
          exercise_type: "single_choice",
          title: "Pronoun Check",
          instructions: "Choose one option.",
          questions: [
            {
              id: "q1",
              sequence: 1,
              question_type: "single_choice",
              prompt: "___ is raining today.",
              payload: {
                options: [
                  { id: "a", label: "He" },
                  { id: "b", label: "It" },
                ],
              },
              points: 1,
            },
          ],
        }}
      />
    );

    await user.click(screen.getByRole("button", { name: /Start Practice/i }));
    await waitFor(() => expect(screen.getByText(/___ is raining today/i)).toBeInTheDocument());
    expect(screen.queryByText(/Use dummy subject It/i)).not.toBeInTheDocument();

    await user.click(screen.getByLabelText("It"));
    await user.click(screen.getByRole("button", { name: /Submit Answers/i }));

    await waitFor(() => {
      expect(screen.getByText(/Use dummy subject It for weather/i)).toBeInTheDocument();
    });
  });

  it("SpeakingPage degrades gracefully when microphone API is unavailable", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async (input: RequestInfo | URL) => {
        const url = typeof input === "string" ? input : input.toString();
        if (url.includes("/speaking/tasks/")) {
          return new Response(
            JSON.stringify({
              results: [
                {
                  id: "sp1",
                  title: "Explain Your Study Routine",
                  instructions: "Speak for 60s.",
                  payload: { recommended_seconds: 60, guiding_points: ["When do you study?"] },
                },
              ],
            }),
            { status: 200, headers: { "Content-Type": "application/json" } }
          );
        }
        return new Response(JSON.stringify({ results: [] }), {
          status: 200,
          headers: { "Content-Type": "application/json" },
        });
      })
    );

    const user = userEvent.setup();
    render(<SpeakingPage />);
    await waitFor(() => expect(screen.getByText(/Explain Your Study Routine/i)).toBeInTheDocument());

    await user.click(screen.getByRole("button", { name: /Start Microphone Recording/i }));
    await waitFor(() => {
      expect(screen.getByText(/Microphone recording is unavailable/i)).toBeInTheDocument();
    });
  });
});
