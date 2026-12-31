import React, { createContext, useCallback, useContext, useEffect, useState } from "react";
import { apiRequest, ensureCsrfCookie } from "@/shared/api/client";
import type {
  AuthSessionDto,
  LearnerProfileDto,
  RoleCode,
  UserDto,
  UserPreferenceDto,
} from "@/shared/types/api";
import type { UILanguage } from "@/shared/lib/i18n";

interface AuthContextValue {
  session: AuthSessionDto | null;
  user: UserDto | null;
  profile: LearnerProfileDto | null;
  preferences: UserPreferenceDto | null;
  uiLanguage: UILanguage;
  loading: boolean;
  hasRole: (...roles: RoleCode[]) => boolean;
  refreshSession: () => Promise<void>;
  login: (username: string, password: string) => Promise<AuthSessionDto>;
  register: (payload: {
    username: string;
    password: string;
    email?: string;
    display_name?: string;
  }) => Promise<AuthSessionDto>;
  logout: () => Promise<void>;
  updateProfile: (patch: Partial<LearnerProfileDto>) => Promise<LearnerProfileDto>;
  updatePreferences: (patch: Partial<UserPreferenceDto>) => Promise<UserPreferenceDto>;
}

const AuthContext = createContext<AuthContextValue | null>(null);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [session, setSession] = useState<AuthSessionDto | null>(null);
  const [loading, setLoading] = useState(true);

  const refreshSession = useCallback(async () => {
    try {
      await ensureCsrfCookie();
      const data = await apiRequest<AuthSessionDto>("/auth/me/");
      setSession(data);
    } catch {
      setSession(null);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void refreshSession();
  }, [refreshSession]);

  const login = useCallback(async (username: string, password: string) => {
    const data = await apiRequest<AuthSessionDto>("/auth/login/", {
      method: "POST",
      json: { username, password },
    });
    setSession(data);
    return data;
  }, []);

  const register = useCallback(
    async (payload: { username: string; password: string; email?: string; display_name?: string }) => {
      const data = await apiRequest<AuthSessionDto>("/auth/register/", {
        method: "POST",
        json: payload,
      });
      setSession(data);
      return data;
    },
    []
  );

  const logout = useCallback(async () => {
    await apiRequest("/auth/logout/", { method: "POST" });
    setSession(null);
  }, []);

  const updateProfile = useCallback(async (patch: Partial<LearnerProfileDto>) => {
    const updated = await apiRequest<LearnerProfileDto>("/profile/", {
      method: "PATCH",
      json: patch,
    });
    setSession((prev) => (prev ? { ...prev, profile: updated } : prev));
    return updated;
  }, []);

  const updatePreferences = useCallback(async (patch: Partial<UserPreferenceDto>) => {
    const updated = await apiRequest<UserPreferenceDto>("/preferences/", {
      method: "PATCH",
      json: patch,
    });
    setSession((prev) => (prev ? { ...prev, preferences: updated } : prev));
    return updated;
  }, []);

  const hasRole = useCallback(
    (...roles: RoleCode[]) => {
      if (!session?.user) return false;
      if (session.user.is_superuser) return true;
      return roles.some((r) => session.user.roles.includes(r));
    },
    [session]
  );

  const uiLanguage: UILanguage = session?.preferences?.ui_language ?? "vi";

  return (
    <AuthContext.Provider
      value={{
        session,
        user: session?.user ?? null,
        profile: session?.profile ?? null,
        preferences: session?.preferences ?? null,
        uiLanguage,
        loading,
        hasRole,
        refreshSession,
        login,
        register,
        logout,
        updateProfile,
        updatePreferences,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useOptionalAuth() {
  return useContext(AuthContext);
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}
