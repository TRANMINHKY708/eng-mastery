import React, { useEffect, useRef, useState } from "react";
import { Cloud, Download, HardDrive, Moon, Sun, Upload, Monitor } from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import {
  apiRequest,
  ApiError,
  getConnectionConfig,
  isOfflineMode,
  setConnectionConfig,
  type RuntimeMode,
} from "@/shared/api/client";
import { applyTheme, getSavedTheme, type ThemeMode } from "@/shared/lib/theme";
import type { ConsentRecordDto, LearnerProfileDto, UserPreferenceDto } from "@/shared/types/api";
import { Button } from "@/shared/ui/Button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/shared/ui/Card";
import { Input, Select } from "@/shared/ui/Input";
import { Alert } from "@/shared/ui/StateView";
import { Badge } from "@/shared/ui/Badge";

export function SettingsPage() {
  const { user, profile, preferences, uiLanguage, updateProfile, updatePreferences, refreshSession, logout } =
    useAuth();
  const isVi = uiLanguage === "vi";

  const [displayName, setDisplayName] = useState(profile?.display_name ?? "");
  const [dailyGoal, setDailyGoal] = useState(profile?.daily_goal_minutes ?? 20);
  const [targetVariant, setTargetVariant] = useState<LearnerProfileDto["target_variant"]>(
    profile?.target_variant ?? "international"
  );
  const [uiLang, setUiLang] = useState<UserPreferenceDto["ui_language"]>(
    preferences?.ui_language ?? "vi"
  );
  const [expLang, setExpLang] = useState<UserPreferenceDto["explanation_language"]>(
    preferences?.explanation_language ?? "bilingual"
  );
  const [themeMode, setThemeMode] = useState<ThemeMode>(() => getSavedTheme());

  // Connection mode (Offline Standalone vs Backend Server)
  const initialConn = getConnectionConfig();
  const [runtimeMode, setRuntimeMode] = useState<RuntimeMode>(initialConn.mode);
  const [apiBaseUrl, setApiBaseUrl] = useState<string>(initialConn.apiBaseUrl);

  // Import/Restore JSON
  const [importStrategy, setImportStrategy] = useState<"merge" | "replace">("merge");
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  const [consents, setConsents] = useState<ConsentRecordDto[]>([]);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const [deletePassword, setDeletePassword] = useState("");
  const [deleteConfirm, setDeleteConfirm] = useState("");

  useEffect(() => {
    void apiRequest<{ results: ConsentRecordDto[] }>("/privacy/consents/")
      .then((d) => setConsents(d.results))
      .catch(() => {});
  }, []);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    setStatusMsg(null);
    setErrorMsg(null);
    try {
      await updateProfile({
        display_name: displayName,
        daily_goal_minutes: dailyGoal,
        target_variant: targetVariant,
      });
      await updatePreferences({
        ui_language: uiLang,
        explanation_language: expLang,
      });
      setStatusMsg(isVi ? "Đã lưu cài đặt cá nhân." : "Settings saved.");
    } catch (err) {
      setErrorMsg(err instanceof ApiError ? err.message : "Failed to save settings.");
    }
  };

  const handleThemeChange = (next: ThemeMode) => {
    setThemeMode(next);
    applyTheme(next);
    setStatusMsg(
      isVi
        ? `Đã chuyển giao diện sang chế độ ${next === "dark" ? "Tối" : next === "light" ? "Sáng" : "Hệ thống"}.`
        : `Switched appearance to ${next} mode.`
    );
  };

  const handleSaveConnection = async (e: React.FormEvent) => {
    e.preventDefault();
    setStatusMsg(null);
    setErrorMsg(null);
    setConnectionConfig({ mode: runtimeMode, apiBaseUrl });
    await refreshSession();
    const offlineNow = isOfflineMode();
    setStatusMsg(
      offlineNow
        ? isVi
          ? "Đã chuyển sang chế độ Offline độc lập (100% lưu trên thiết bị)."
          : "Switched to Standalone Offline mode (100% on-device)."
        : isVi
          ? `Đã kết nối Backend Server tại ${apiBaseUrl}.`
          : `Connected to Backend Server at ${apiBaseUrl}.`
    );
  };

  const toggleConsent = async (consentType: ConsentRecordDto["consent_type"], granted: boolean) => {
    setErrorMsg(null);
    try {
      await apiRequest("/privacy/consents/", {
        method: "POST",
        json: { consent_type: consentType, version: "1.0", granted },
      });
      const refreshed = await apiRequest<{ results: ConsentRecordDto[] }>("/privacy/consents/");
      setConsents(refreshed.results);
      setStatusMsg(
        isVi
          ? `Đã cập nhật quyền ${consentType === "audio_recording" ? "lưu ghi âm" : "AI Tutor"}.`
          : `Updated consent for ${consentType}.`
      );
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Failed to update consent.");
    }
  };

  const handleExport = async () => {
    setErrorMsg(null);
    try {
      const data = await apiRequest<Record<string, unknown>>("/privacy/export/");
      const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `english-mastery-backup-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
      URL.revokeObjectURL(url);
      setStatusMsg(
        isVi
          ? "Đã xuất tệp sao lưu JSON. Bạn có thể dùng tệp này để khôi phục giữa Web và Android."
          : "Exported JSON backup. You can import this file on Web or Android."
      );
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Failed to export data.");
    }
  };

  const handleImportFile = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setErrorMsg(null);
    setStatusMsg(null);
    try {
      const text = await file.text();
      const parsed = JSON.parse(text) as Record<string, unknown>;
      const dataPayload = parsed.data && typeof parsed.data === "object" ? parsed.data : parsed;
      if (!isOfflineMode()) {
        setErrorMsg(
          isVi
            ? "Tính năng khôi phục JSON trực tiếp hiện áp dụng cho chế độ Offline (Web Offline / Android APK)."
            : "Direct JSON import applies to Standalone Offline mode (Web Offline / Android APK)."
        );
        return;
      }
      const res = await apiRequest<{
        imported: boolean;
        strategy: string;
        summary: {
          completed_lessons: number;
          vocabulary_tracked: number;
          review_items: number;
          attempts: number;
        };
      }>("/privacy/import/", {
        method: "POST",
        json: { data: dataPayload, strategy: importStrategy },
      });
      await refreshSession();
      setStatusMsg(
        isVi
          ? `Khôi phục thành công (${res.strategy === "merge" ? "Gộp" : "Thay thế"}): ${res.summary.completed_lessons} bài học, ${res.summary.vocabulary_tracked} từ vựng, ${res.summary.review_items} mục ôn tập, ${res.summary.attempts} lượt bài tập.`
          : `Restored backup (${res.strategy}): ${res.summary.completed_lessons} lessons, ${res.summary.vocabulary_tracked} vocab items, ${res.summary.review_items} reviews, ${res.summary.attempts} attempts.`
      );
    } catch {
      setErrorMsg(
        isVi
          ? "Tệp JSON không hợp lệ hoặc không phải bản sao lưu English Mastery."
          : "Invalid JSON file or unsupported backup format."
      );
    } finally {
      if (fileInputRef.current) fileInputRef.current.value = "";
    }
  };

  const handleDeleteAccount = async (e: React.FormEvent) => {
    e.preventDefault();
    setErrorMsg(null);
    try {
      await apiRequest("/privacy/delete-account/", {
        method: "POST",
        json: { password: deletePassword, confirm_username: deleteConfirm },
      });
      await logout();
    } catch (err) {
      setErrorMsg(err instanceof ApiError ? err.message : "Account deletion failed.");
    }
  };

  const hasActiveConsent = (type: ConsentRecordDto["consent_type"]) =>
    consents.some((c) => c.consent_type === type && c.is_active);

  const offlineActive = isOfflineMode();

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">
          {isVi ? "Cài đặt, Đồng bộ & Quyền riêng tư" : "Settings, Sync & Privacy"}
        </h1>
        <p className="text-sm text-slate-600 mt-1">
          {isVi
            ? "Quản lý mục tiêu học, giao diện Sáng/Tối, chế độ Offline/Server và sao lưu tiến độ giữa Web & Android."
            : "Manage your learning goal, appearance, Offline/Server mode, and JSON backup between Web & Android."}
        </p>
      </div>

      {statusMsg && <Alert tone="success">{statusMsg}</Alert>}
      {errorMsg && <Alert tone="error">{errorMsg}</Alert>}

      {/* Appearance / Dark Mode */}
      <Card>
        <CardHeader>
          <CardTitle>{isVi ? "Giao diện (Sáng / Tối)" : "Appearance (Light / Dark)"}</CardTitle>
          <CardDescription>
            {isVi
              ? "Chọn chế độ hiển thị dịu mắt khi học buổi tối trên Web và Android."
              : "Choose a comfortable display theme for studying on Web and Android."}
          </CardDescription>
        </CardHeader>
        <CardContent className="flex flex-wrap gap-2">
          <Button
            type="button"
            variant={themeMode === "light" ? "primary" : "outline"}
            size="sm"
            onClick={() => handleThemeChange("light")}
          >
            <Sun className="h-4 w-4" aria-hidden="true" />
            <span>{isVi ? "Sáng" : "Light"}</span>
          </Button>
          <Button
            type="button"
            variant={themeMode === "dark" ? "primary" : "outline"}
            size="sm"
            onClick={() => handleThemeChange("dark")}
          >
            <Moon className="h-4 w-4" aria-hidden="true" />
            <span>{isVi ? "Tối (Dark Mode)" : "Dark"}</span>
          </Button>
          <Button
            type="button"
            variant={themeMode === "system" ? "primary" : "outline"}
            size="sm"
            onClick={() => handleThemeChange("system")}
          >
            <Monitor className="h-4 w-4" aria-hidden="true" />
            <span>{isVi ? "Theo hệ thống" : "System"}</span>
          </Button>
        </CardContent>
      </Card>

      {/* Profile & Language */}
      <form onSubmit={handleSave} className="space-y-4">
        <Card>
          <CardHeader>
            <CardTitle>{isVi ? "Hồ sơ & Ngôn ngữ học" : "Profile & Language"}</CardTitle>
            <CardDescription>
              {isVi
                ? "Mục tiêu hằng ngày mang tính hỗ trợ — không bao giờ phạt mất chuỗi khi bạn bận."
                : "Daily goal has no streak penalties if you miss a day."}
            </CardDescription>
          </CardHeader>
          <CardContent className="grid sm:grid-cols-2 gap-4">
            <div>
              <label htmlFor="s-name" className="block text-sm font-medium text-slate-700 mb-1">
                {isVi ? "Tên hiển thị" : "Display name"}
              </label>
              <Input id="s-name" value={displayName} onChange={(e) => setDisplayName(e.target.value)} />
            </div>
            <div>
              <label htmlFor="s-goal" className="block text-sm font-medium text-slate-700 mb-1">
                {isVi ? "Mục tiêu hằng ngày (phút)" : "Daily goal (minutes)"}
              </label>
              <Input
                id="s-goal"
                type="number"
                min={5}
                max={240}
                value={dailyGoal}
                onChange={(e) => setDailyGoal(Number(e.target.value))}
              />
            </div>
            <div>
              <label htmlFor="s-variant" className="block text-sm font-medium text-slate-700 mb-1">
                {isVi ? "Giọng tiếng Anh ưu tiên" : "English variant"}
              </label>
              <Select
                id="s-variant"
                value={targetVariant}
                onChange={(e) =>
                  setTargetVariant(e.target.value as LearnerProfileDto["target_variant"])
                }
              >
                <option value="international">International English</option>
                <option value="en-US">American English (en-US)</option>
                <option value="en-GB">British English (en-GB)</option>
              </Select>
            </div>
            <div>
              <label htmlFor="s-uilang" className="block text-sm font-medium text-slate-700 mb-1">
                {isVi ? "Ngôn ngữ giao diện" : "Interface language"}
              </label>
              <Select
                id="s-uilang"
                value={uiLang}
                onChange={(e) => setUiLang(e.target.value as UserPreferenceDto["ui_language"])}
              >
                <option value="vi">Tiếng Việt</option>
                <option value="en">English</option>
              </Select>
            </div>
            <div>
              <label htmlFor="s-explang" className="block text-sm font-medium text-slate-700 mb-1">
                {isVi ? "Ngôn ngữ giải thích bài học" : "Explanation language"}
              </label>
              <Select
                id="s-explang"
                value={expLang}
                onChange={(e) =>
                  setExpLang(e.target.value as UserPreferenceDto["explanation_language"])
                }
              >
                <option value="bilingual">{isVi ? "Song ngữ (VI + EN)" : "Bilingual (VI + EN)"}</option>
                <option value="vi">{isVi ? "Ưu tiên Tiếng Việt" : "Vietnamese first"}</option>
                <option value="en">{isVi ? "Ưu tiên Tiếng Anh" : "English first"}</option>
              </Select>
            </div>
          </CardContent>
        </Card>
        <Button type="submit">{isVi ? "Lưu thay đổi" : "Save changes"}</Button>
      </form>

      {/* Dual-Mode Connection (Web Server vs Standalone Offline) */}
      <Card>
        <CardHeader>
          <div className="flex flex-wrap items-center justify-between gap-2">
            <CardTitle className="flex items-center gap-2">
              {offlineActive ? (
                <HardDrive className="h-5 w-5 text-teal-700" aria-hidden="true" />
              ) : (
                <Cloud className="h-5 w-5 text-indigo-700" aria-hidden="true" />
              )}
              <span>{isVi ? "Chế độ kết nối (Offline / Backend Server)" : "Connection Mode (Offline / Backend Server)"}</span>
            </CardTitle>
            <Badge tone={offlineActive ? "teal" : "indigo"}>
              {offlineActive
                ? isVi
                  ? "Đang chạy: Offline độc lập"
                  : "Active: Standalone Offline"
                : isVi
                  ? "Đang chạy: Backend Server"
                  : "Active: Backend Server"}
            </Badge>
          </div>
          <CardDescription>
            {isVi
              ? "Android APK mặc định chạy 100% Offline không cần mạng. Bạn cũng có thể chuyển sang kết nối Backend Django riêng nếu muốn đồng bộ tài khoản."
              : "Android APK defaults to 100% Offline mode. You can optionally connect to your own Django Backend Server."}
          </CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSaveConnection} className="grid sm:grid-cols-3 gap-3 items-end">
            <div>
              <label htmlFor="conn-mode" className="block text-xs font-medium text-slate-700 mb-1">
                {isVi ? "Chế độ hoạt động" : "Runtime mode"}
              </label>
              <Select
                id="conn-mode"
                value={runtimeMode}
                onChange={(e) => setRuntimeMode(e.target.value as RuntimeMode)}
              >
                <option value="auto">{isVi ? "Mặc định theo bản build (Auto)" : "Build default (Auto)"}</option>
                <option value="offline">{isVi ? "100% Offline trên thiết bị" : "100% On-device Offline"}</option>
                <option value="online">{isVi ? "Kết nối Backend Server API" : "Connect Backend Server API"}</option>
              </Select>
            </div>
            <div>
              <label htmlFor="conn-url" className="block text-xs font-medium text-slate-700 mb-1">
                {isVi ? "Địa chỉ API Server (chế độ Online)" : "Server API URL (Online mode)"}
              </label>
              <Input
                id="conn-url"
                value={apiBaseUrl}
                placeholder="/api/v1 hoặc https://your-server/api/v1"
                onChange={(e) => setApiBaseUrl(e.target.value)}
              />
            </div>
            <Button type="submit" variant="outline">
              {isVi ? "Áp dụng chế độ" : "Apply Connection Mode"}
            </Button>
          </form>
        </CardContent>
      </Card>

      {/* Consents + Backup & Restore JSON */}
      <Card>
        <CardHeader>
          <CardTitle>
            {isVi ? "Quyền riêng tư & Sao lưu / Khôi phục (Web ↔ Android)" : "Privacy Consents & Backup / Restore (Web ↔ Android)"}
          </CardTitle>
          <CardDescription>
            {isVi
              ? "Bản ghi âm chỉ được lưu khi bạn cấp quyền. Dùng Xuất / Nhập JSON để chuyển tiến độ học giữa trình duyệt Web và app Android."
              : "Recordings are only stored when you grant consent. Export/Import JSON to move progress between Web and Android."}
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          {(["audio_recording", "ai_tutor"] as const).map((type) => {
            const active = hasActiveConsent(type);
            return (
              <div
                key={type}
                className="flex flex-wrap items-center justify-between gap-3 rounded-lg border border-slate-200 p-3"
              >
                <div>
                  <p className="text-sm font-medium text-slate-900">
                    {type === "audio_recording"
                      ? isVi
                        ? "Lưu trữ bản ghi âm luyện nói"
                        : "Persistent audio recording storage"
                      : isVi
                        ? "Xử lý ngữ cảnh AI Tutor (tùy chọn)"
                        : "Optional AI Tutor context processing"}
                  </p>
                  <Badge tone={active ? "emerald" : "neutral"} className="mt-1">
                    {active ? (isVi ? "Đã cấp quyền" : "Granted") : isVi ? "Chưa cấp quyền" : "Not granted"}
                  </Badge>
                </div>
                <Button
                  type="button"
                  variant={active ? "outline" : "primary"}
                  size="sm"
                  onClick={() => toggleConsent(type, !active)}
                >
                  {active
                    ? isVi
                      ? "Thu hồi quyền"
                      : "Revoke consent"
                    : isVi
                      ? "Cấp quyền"
                      : "Grant consent"}
                </Button>
              </div>
            );
          })}

          <div className="pt-3 border-t border-slate-200 space-y-3">
            <div className="flex flex-wrap items-center gap-3">
              <Button type="button" variant="outline" onClick={handleExport}>
                <Download className="h-4 w-4" aria-hidden="true" />
                <span>{isVi ? "Xuất sao lưu tiến độ (JSON)" : "Export my personal data (JSON)"}</span>
              </Button>

              {offlineActive && (
                <>
                  <Select
                    aria-label="Import strategy"
                    className="w-auto"
                    value={importStrategy}
                    onChange={(e) => setImportStrategy(e.target.value as "merge" | "replace")}
                  >
                    <option value="merge">{isVi ? "Gộp vào dữ liệu hiện tại" : "Merge with current data"}</option>
                    <option value="replace">{isVi ? "Thay thế toàn bộ" : "Replace all local data"}</option>
                  </Select>
                  <input
                    ref={fileInputRef}
                    type="file"
                    accept="application/json,.json"
                    className="hidden"
                    onChange={(e) => void handleImportFile(e)}
                  />
                  <Button
                    type="button"
                    variant="secondary"
                    onClick={() => fileInputRef.current?.click()}
                  >
                    <Upload className="h-4 w-4" aria-hidden="true" />
                    <span>{isVi ? "Khôi phục từ JSON" : "Restore Backup (JSON)"}</span>
                  </Button>
                </>
              )}
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Delete Account / Reset Local Data */}
      <Card className="border-rose-200">
        <CardHeader>
          <CardTitle className="text-rose-700">
            {offlineActive
              ? isVi
                ? "Xóa toàn bộ dữ liệu học trên thiết bị"
                : "Reset Local Learner Data"
              : isVi
                ? "Xóa tài khoản vĩnh viễn"
                : "Delete Account"}
          </CardTitle>
          <CardDescription>
            {offlineActive
              ? isVi
                ? "Xóa toàn bộ tiến độ bài học, từ vựng, ôn tập và bản ghi âm lưu cục bộ. Hãy xuất JSON trước nếu muốn sao lưu."
                : "Permanently resets local progress, vocabulary state, reviews, and offline recordings. Export JSON first if needed."
              : isVi
                ? "Xóa vĩnh viễn tài khoản, lịch sử học tập và toàn bộ bản ghi âm đã tải lên."
                : "Permanently removes your account, learning history, and uploaded recordings."}
          </CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleDeleteAccount} className="grid sm:grid-cols-3 gap-3 items-end">
            <div>
              <label htmlFor="del-user" className="block text-xs font-medium text-slate-700 mb-1">
                {isVi ? `Nhập tên tài khoản (${user?.username})` : `Type username (${user?.username})`}
              </label>
              <Input
                id="del-user"
                value={deleteConfirm}
                onChange={(e) => setDeleteConfirm(e.target.value)}
                required
              />
            </div>
            <div>
              <label htmlFor="del-pass" className="block text-xs font-medium text-slate-700 mb-1">
                {offlineActive
                  ? isVi
                    ? "Nhập 'RESET' để xác nhận"
                    : "Type 'RESET' to confirm"
                  : isVi
                    ? "Mật khẩu hiện tại"
                    : "Current password"}
              </label>
              <Input
                id="del-pass"
                type={offlineActive ? "text" : "password"}
                value={deletePassword}
                onChange={(e) => setDeletePassword(e.target.value)}
                required
              />
            </div>
            <Button type="submit" variant="danger">
              {offlineActive ? (isVi ? "Đặt lại dữ liệu" : "Reset local data") : isVi ? "Xóa tài khoản" : "Delete account"}
            </Button>
          </form>
        </CardContent>
      </Card>
    </div>
  );
}
