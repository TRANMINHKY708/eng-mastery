import { beforeEach, describe, expect, it, vi } from "vitest";
import { getConnectionConfig, isOfflineMode, setConnectionConfig } from "@/shared/api/client";
import { handleOfflineRequest } from "@/shared/api/offlineEngine";
import { getAudioBlob } from "@/shared/lib/offlineAudioStore";
import { addStudySeconds, getTodayStudySeconds } from "@/shared/lib/studyTimer";

const MOCK_CURRICULUM = {
  version: "1.1.0",
  bands: [{ id: "b1", code: "A1", name: "Beginner", sequence: 1, descriptor_summary: "A1" }],
  domains: [{ id: "d1", code: "LIS", name: "Listening", description: "Listening", sequence: 1 }],
  topics: [],
  lessons: [],
  exercises: [
    {
      id: "ex-lis-1",
      code: "LIS-A1-1",
      exercise_type: "listening_comprehension",
      title: "Train Platform Announcement",
      instructions: "Listen carefully.",
      payload: {
        level: "A1",
        accent: "en-GB",
        speaker: "Station Announcer",
        duration_seconds: 25,
        transcript: "The 10:15 train to Oxford now departs from Platform 4.",
      },
      scoring_config: {},
      topic_code: "LIS-A1",
      domain_code: "LIS",
      band_code: "A1",
      rubric: null,
      questions: [],
    },
    {
      id: "ex-spk-1",
      code: "SPK-A1-1",
      exercise_type: "speaking_response",
      title: "Self Introduction",
      instructions: "Introduce yourself.",
      payload: { level: "A1", recommended_seconds: 30 },
      scoring_config: {},
      topic_code: "SPK-A1",
      domain_code: "SPK",
      band_code: "A1",
      rubric: null,
      questions: [],
    },
  ],
  assessments: [],
};

describe("Dual-Mode, Listening Audio, Speaking Offline Storage & Backup/Restore", () => {
  beforeEach(() => {
    localStorage.clear();
    vi.restoreAllMocks();
    vi.stubGlobal(
      "fetch",
      vi.fn(async (input: RequestInfo | URL) => {
        const url = String(input);
        if (url.includes("curriculum.json")) {
          return new Response(JSON.stringify(MOCK_CURRICULUM), { status: 200 });
        }
        return new Response(JSON.stringify({ entries: [] }), { status: 200 });
      })
    );
  });

  it("supports runtime switching between offline and online API modes", () => {
    setConnectionConfig({ mode: "offline" });
    expect(isOfflineMode()).toBe(true);

    setConnectionConfig({ mode: "online", apiBaseUrl: "https://api.example.com/api/v1/" });
    expect(isOfflineMode()).toBe(false);
    expect(getConnectionConfig().apiBaseUrl).toBe("https://api.example.com/api/v1");
  });

  it("serves real task audio script while keeping visual transcript locked before submission", async () => {
    const tasksRes = await handleOfflineRequest<{
      results: { id: string; band_code: string; payload: { transcript?: string; transcript_hidden?: boolean } }[];
    }>("/listening/tasks/");
    expect(tasksRes.results).toHaveLength(1);
    expect(tasksRes.results[0].band_code).toBe("A1");
    expect(tasksRes.results[0].payload.transcript).toBeUndefined();
    expect(tasksRes.results[0].payload.transcript_hidden).toBe(true);

    const audioRes = await handleOfflineRequest<{ audio_script: string }>(
      "/listening/tasks/ex-lis-1/audio-script/"
    );
    expect(audioRes.audio_script).toContain("Platform 4");

    await expect(
      handleOfflineRequest("/listening/tasks/ex-lis-1/transcript/")
    ).rejects.toThrow();
  });

  it("enforces consent for offline speaking uploads, persists blob, and deletes cleanly", async () => {
    const audio = new Blob(["fake-webm-bytes"], { type: "audio/webm" });
    const form = new FormData();
    form.append("file", audio, "test.webm");

    // Without consent -> 403
    await expect(
      handleOfflineRequest("/speaking/recordings/upload/", { method: "POST", body: form })
    ).rejects.toThrow();

    // Grant consent
    await handleOfflineRequest("/privacy/consents/", {
      method: "POST",
      json: { consent_type: "audio_recording", granted: true },
    });

    const uploaded = await handleOfflineRequest<{ recording_id: string }>(
      "/speaking/recordings/upload/",
      { method: "POST", body: form }
    );
    expect(uploaded.recording_id).toMatch(/^rec-/);
    const saved = await getAudioBlob(uploaded.recording_id);
    expect(saved).not.toBeNull();

    await handleOfflineRequest("/speaking/submissions/", {
      method: "POST",
      json: { exercise: "ex-spk-1", recording_id: uploaded.recording_id },
    });

    await handleOfflineRequest(`/speaking/recordings/${uploaded.recording_id}/`, {
      method: "DELETE",
    });
    expect(await getAudioBlob(uploaded.recording_id)).toBeNull();

    // Revoke consent properly sets is_active = false
    const revoked = await handleOfflineRequest<{ is_active: boolean }>("/privacy/consents/", {
      method: "POST",
      json: { consent_type: "audio_recording", granted: false },
    });
    expect(revoked.is_active).toBe(false);
  });

  it("exports and restores learner progress via JSON backup", async () => {
    await handleOfflineRequest("/profile/", {
      method: "PATCH",
      json: { display_name: "Minh Anh", daily_goal_minutes: 35 },
    });
    const exported = await handleOfflineRequest<{ data: Record<string, unknown> }>("/privacy/export/");

    localStorage.clear();
    const res = await handleOfflineRequest<{ imported: boolean }>("/privacy/import/", {
      method: "POST",
      json: { data: exported.data, strategy: "replace" },
    });
    expect(res.imported).toBe(true);

    const me = await handleOfflineRequest<{ profile: { display_name: string; daily_goal_minutes: number } }>(
      "/auth/me/"
    );
    expect(me.profile.display_name).toBe("Minh Anh");
    expect(me.profile.daily_goal_minutes).toBe(35);
  });

  it("tracks today's study seconds accurately", () => {
    expect(getTodayStudySeconds()).toBe(0);
    addStudySeconds(45);
    addStudySeconds(75);
    expect(getTodayStudySeconds()).toBe(120);
  });
});
