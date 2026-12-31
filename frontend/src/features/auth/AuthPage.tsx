import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { GraduationCap, HardDrive } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { ApiError, setConnectionConfig } from "@/shared/api/client";
import { getMessages } from "@/shared/lib/i18n";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Input } from "@/shared/ui/Input";
import { Alert } from "@/shared/ui/StateView";

export function AuthPage({ mode }: { mode: "login" | "register" }) {
  const { login, register, refreshSession } = useAuth();
  const navigate = useNavigate();
  const t = getMessages("vi");

  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [displayName, setDisplayName] = useState("");
  const [password, setPassword] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [fieldErrors, setFieldErrors] = useState<Record<string, string[]>>({});

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setFieldErrors({});
    setSubmitting(true);
    try {
      const data =
        mode === "login"
          ? await login(username, password)
          : await register({
              username,
              password,
              email: email.trim() || undefined,
              display_name: displayName.trim() || undefined,
            });
      if (data.profile.onboarding_status === "pending") {
        navigate("/onboarding");
      } else {
        navigate("/dashboard");
      }
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.message);
        setFieldErrors(err.fields);
      } else {
        setError(
          "Không kết nối được Backend Server. Bạn có thể khởi động server hoặc dùng chế độ Offline bên dưới."
        );
      }
    } finally {
      setSubmitting(false);
    }
  };

  const handleStartOffline = async () => {
    setSubmitting(true);
    setError(null);
    try {
      setConnectionConfig({ mode: "offline" });
      await refreshSession();
      navigate("/dashboard");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-50 px-4 py-12">
      <Card className="w-full max-w-md">
        <CardHeader className="text-center">
          <div className="mx-auto mb-3 flex h-12 w-12 items-center justify-center rounded-xl bg-teal-50 text-teal-700">
            <GraduationCap className="h-6 w-6" aria-hidden="true" />
          </div>
          <CardTitle className="text-xl">
            {mode === "login" ? t.auth.loginTitle : t.auth.registerTitle}
          </CardTitle>
          <CardDescription>{t.tagline}</CardDescription>
        </CardHeader>
        <CardContent>
          {error && (
            <Alert tone="error" className="mb-4">
              {error}
              {fieldErrors.non_field_errors && (
                <ul className="mt-1 list-disc pl-4">
                  {fieldErrors.non_field_errors.map((m, i) => (
                    <li key={i}>{m}</li>
                  ))}
                </ul>
              )}
            </Alert>
          )}
          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label htmlFor="username" className="block text-sm font-medium text-slate-700 mb-1">
                {t.auth.username}
              </label>
              <Input
                id="username"
                name="username"
                autoComplete="username"
                required
                value={username}
                onChange={(e) => setUsername(e.target.value)}
              />
              {fieldErrors.username && (
                <p className="mt-1 text-xs text-rose-600">{fieldErrors.username.join(" ")}</p>
              )}
            </div>

            {mode === "register" && (
              <>
                <div>
                  <label htmlFor="displayName" className="block text-sm font-medium text-slate-700 mb-1">
                    {t.auth.displayName}
                  </label>
                  <Input
                    id="displayName"
                    name="display_name"
                    value={displayName}
                    onChange={(e) => setDisplayName(e.target.value)}
                  />
                </div>
                <div>
                  <label htmlFor="email" className="block text-sm font-medium text-slate-700 mb-1">
                    {t.auth.emailOptional}
                  </label>
                  <Input
                    id="email"
                    name="email"
                    type="email"
                    autoComplete="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                  />
                  {fieldErrors.email && (
                    <p className="mt-1 text-xs text-rose-600">{fieldErrors.email.join(" ")}</p>
                  )}
                </div>
              </>
            )}

            <div>
              <label htmlFor="password" className="block text-sm font-medium text-slate-700 mb-1">
                {t.auth.password}
              </label>
              <Input
                id="password"
                name="password"
                type="password"
                autoComplete={mode === "login" ? "current-password" : "new-password"}
                required
                minLength={8}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
              />
              {fieldErrors.password && (
                <p className="mt-1 text-xs text-rose-600">{fieldErrors.password.join(" ")}</p>
              )}
            </div>

            <Button type="submit" className="w-full" disabled={submitting}>
              {submitting
                ? "..."
                : mode === "login"
                  ? t.auth.loginButton
                  : t.auth.registerButton}
            </Button>
          </form>

          <div className="mt-4 pt-4 border-t border-slate-200">
            <Button
              type="button"
              variant="outline"
              className="w-full"
              disabled={submitting}
              onClick={() => void handleStartOffline()}
            >
              <HardDrive className="h-4 w-4" aria-hidden="true" />
              <span>Học ngay chế độ Offline (141 bài học, không cần server)</span>
            </Button>
          </div>

          <p className="mt-4 text-center text-sm text-slate-600">
            {mode === "login" ? t.auth.noAccount : t.auth.hasAccount}{" "}
            <Link
              to={mode === "login" ? "/register" : "/login"}
              className="font-medium text-teal-700 hover:underline"
            >
              {mode === "login" ? t.auth.switchToRegister : t.auth.switchToLogin}
            </Link>
          </p>
        </CardContent>
      </Card>
    </div>
  );
}
