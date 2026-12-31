export interface ApiErrorEnvelope {
  error: {
    code: string;
    message: string;
    fields: Record<string, string[]>;
    request_id: string;
  };
}

export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

export type RoleCode = "LEARNER" | "CONTENT_EDITOR" | "ADMIN";

export interface UserDto {
  id: string;
  username: string;
  email: string | null;
  is_active: boolean;
  is_superuser: boolean;
  date_joined: string;
  roles: RoleCode[];
}

export interface LearnerProfileDto {
  id: string;
  display_name: string;
  native_language: string;
  target_variant: "international" | "en-US" | "en-GB";
  timezone: string;
  daily_goal_minutes: number;
  onboarding_status: "pending" | "zero_start" | "placement_completed" | "completed";
  learning_goal: string;
  created_at: string;
  updated_at: string;
}

export interface UserPreferenceDto {
  id: string;
  ui_language: "vi" | "en";
  explanation_language: "bilingual" | "vi" | "en";
  audio_settings: Record<string, unknown>;
  accessibility_settings: Record<string, unknown>;
  updated_at: string;
}

export interface AuthSessionDto {
  user: UserDto;
  profile: LearnerProfileDto;
  preferences: UserPreferenceDto;
}

export interface ConsentRecordDto {
  id: string;
  consent_type: "audio_recording" | "data_processing" | "ai_tutor";
  version: string;
  granted_at: string;
  revoked_at: string | null;
  is_active: boolean;
  metadata: Record<string, unknown>;
}
