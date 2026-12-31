import type { ApiErrorEnvelope } from "@/shared/types/api";

const DEFAULT_API_BASE = import.meta.env.VITE_API_BASE_URL || "/api/v1";
const BUILD_OFFLINE_MODE = import.meta.env.VITE_OFFLINE_MODE === "true";
const CONNECTION_STORAGE_KEY = "em_runtime_connection_v1";

export type RuntimeMode = "auto" | "offline" | "online";

export interface ConnectionConfig {
  mode: RuntimeMode;
  apiBaseUrl: string;
}

export function getConnectionConfig(): ConnectionConfig {
  try {
    if (typeof localStorage !== "undefined") {
      const raw = localStorage.getItem(CONNECTION_STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw) as Partial<ConnectionConfig>;
        return {
          mode:
            parsed.mode === "offline" || parsed.mode === "online" || parsed.mode === "auto"
              ? parsed.mode
              : "auto",
          apiBaseUrl: typeof parsed.apiBaseUrl === "string" && parsed.apiBaseUrl.trim()
            ? parsed.apiBaseUrl.trim().replace(/\/+$/, "")
            : DEFAULT_API_BASE,
        };
      }
    }
  } catch {
    // Ignore storage read errors
  }
  return { mode: "auto", apiBaseUrl: DEFAULT_API_BASE };
}

export function setConnectionConfig(patch: Partial<ConnectionConfig>): ConnectionConfig {
  const current = getConnectionConfig();
  const next: ConnectionConfig = {
    mode: patch.mode ?? current.mode,
    apiBaseUrl:
      patch.apiBaseUrl !== undefined
        ? patch.apiBaseUrl.trim().replace(/\/+$/, "") || DEFAULT_API_BASE
        : current.apiBaseUrl,
  };
  try {
    if (typeof localStorage !== "undefined") {
      localStorage.setItem(CONNECTION_STORAGE_KEY, JSON.stringify(next));
    }
  } catch {
    // Ignore storage write errors
  }
  return next;
}

export function isOfflineMode(): boolean {
  const cfg = getConnectionConfig();
  if (cfg.mode === "offline") return true;
  if (cfg.mode === "online") return false;
  return BUILD_OFFLINE_MODE;
}

export function getApiBaseUrl(): string {
  return getConnectionConfig().apiBaseUrl || DEFAULT_API_BASE;
}

export const IS_OFFLINE_MODE = BUILD_OFFLINE_MODE;

export class ApiError extends Error {
  status: number;
  code: string;
  fields: Record<string, string[]>;
  requestId: string;

  constructor(status: number, envelope?: ApiErrorEnvelope) {
    super(envelope?.error?.message || `Request failed with status ${status}`);
    this.name = "ApiError";
    this.status = status;
    this.code = envelope?.error?.code || "API_ERROR";
    this.fields = envelope?.error?.fields || {};
    this.requestId = envelope?.error?.request_id || "";
  }
}

function getCookie(name: string): string | null {
  if (typeof document === "undefined") return null;
  const parts = document.cookie.split(";").map((c) => c.trim());
  for (const part of parts) {
    if (part.startsWith(`${name}=`)) {
      return decodeURIComponent(part.slice(name.length + 1));
    }
  }
  return null;
}

let csrfPrimed = false;

export async function ensureCsrfCookie(): Promise<string> {
  if (isOfflineMode()) return "offline-mode";
  const existing = getCookie("csrftoken");
  if (existing && csrfPrimed) return existing;
  const res = await fetch(`${getApiBaseUrl()}/auth/csrf/`, {
    method: "GET",
    credentials: "include",
  });
  if (res.ok) {
    const data = (await res.json()) as { csrfToken?: string };
    csrfPrimed = true;
    return data.csrfToken || getCookie("csrftoken") || "";
  }
  return existing || "";
}

const UNSAFE_METHODS = new Set(["POST", "PUT", "PATCH", "DELETE"]);

export async function apiRequest<T>(
  path: string,
  options: RequestInit & { json?: unknown } = {}
): Promise<T> {
  if (isOfflineMode()) {
    const { handleOfflineRequest } = await import("@/shared/api/offlineEngine");
    return handleOfflineRequest<T>(path, options);
  }
  const method = (options.method || "GET").toUpperCase();
  const headers = new Headers(options.headers || {});

  if (options.json !== undefined) {
    headers.set("Content-Type", "application/json");
  }
  if (UNSAFE_METHODS.has(method)) {
    const token = getCookie("csrftoken") || (await ensureCsrfCookie());
    if (token) {
      headers.set("X-CSRFToken", token);
    }
  }

  const base = getApiBaseUrl();
  const url = path.startsWith("http") ? path : `${base}${path.startsWith("/") ? path : `/${path}`}`;
  const response = await fetch(url, {
    ...options,
    method,
    headers,
    credentials: "include",
    body: options.json !== undefined ? JSON.stringify(options.json) : options.body,
  });

  if (response.status === 204) {
    return undefined as T;
  }

  const contentType = response.headers.get("content-type") || "";
  const isJson = contentType.includes("application/json");
  const data = isJson ? await response.json() : await response.text();

  if (!response.ok) {
    throw new ApiError(response.status, isJson ? (data as ApiErrorEnvelope) : undefined);
  }
  return data as T;
}
