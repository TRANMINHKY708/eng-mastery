import { useEffect, useState } from "react";
import { Link, NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
import { Capacitor } from "@capacitor/core";
import { App as CapApp } from "@capacitor/app";
import {
  BookOpen,
  ClipboardCheck,
  Compass,
  Download,
  FileText,
  GraduationCap,
  Headphones,
  LayoutDashboard,
  Library,
  LogOut,
  Menu,
  MessageSquare,
  Mic,
  Moon,
  PenTool,
  RefreshCw,
  Search,
  Settings,
  ShieldCheck,
  Smartphone,
  Sun,
  TrendingUp,
  Volume2,
  X,
} from "lucide-react";
import { useAuth } from "@/app/AuthContext";
import { isOfflineMode } from "@/shared/api/client";
import { getMessages } from "@/shared/lib/i18n";
import { addStudySeconds } from "@/shared/lib/studyTimer";
import { applyTheme, getSavedTheme, resolveIsDark } from "@/shared/lib/theme";
import { Button } from "@/shared/ui/Button";
import { QuickDictionaryModal } from "@/shared/ui/QuickDictionaryModal";
import { cn } from "@/shared/lib/utils";

interface BeforeInstallPromptEvent extends Event {
  prompt: () => Promise<void>;
  userChoice: Promise<{ outcome: "accepted" | "dismissed" }>;
}

export function AppShell() {
  const { user, profile, uiLanguage, hasRole, logout, updatePreferences } = useAuth();
  const t = getMessages(uiLanguage);
  const isVi = uiLanguage === "vi";
  const navigate = useNavigate();
  const location = useLocation();

  const [mobileOpen, setMobileOpen] = useState(false);
  const [dictOpen, setDictOpen] = useState(false);
  const [isDark, setIsDark] = useState(() => resolveIsDark(getSavedTheme()));
  const [installPrompt, setInstallPrompt] = useState<BeforeInstallPromptEvent | null>(null);
  const androidApkUrl = import.meta.env.VITE_ANDROID_APK_URL as string | undefined;

  // Track active study seconds (quietly every 15s while tab is visible)
  useEffect(() => {
    const id = window.setInterval(() => {
      if (typeof document !== "undefined" && document.visibilityState === "visible") {
        addStudySeconds(15);
      }
    }, 15_000);
    return () => window.clearInterval(id);
  }, []);

  // Global Ctrl+K / Cmd+K shortcut for Quick Dictionary
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setDictOpen((v) => !v);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  // Web PWA install prompt listener
  useEffect(() => {
    if (Capacitor.isNativePlatform()) return;
    const handler = (e: Event) => {
      e.preventDefault();
      setInstallPrompt(e as BeforeInstallPromptEvent);
    };
    window.addEventListener("beforeinstallprompt", handler);
    return () => window.removeEventListener("beforeinstallprompt", handler);
  }, []);

  // Android native hardware Back button handling
  useEffect(() => {
    if (!Capacitor.isNativePlatform()) return;
    let active = true;
    const listenerPromise = CapApp.addListener("backButton", () => {
      if (!active) return;
      if (dictOpen) {
        setDictOpen(false);
        return;
      }
      if (mobileOpen) {
        setMobileOpen(false);
        return;
      }
      if (location.pathname !== "/dashboard") {
        navigate(-1);
      } else {
        void CapApp.exitApp();
      }
    });
    return () => {
      active = false;
      void listenerPromise.then((h) => h.remove());
    };
  }, [dictOpen, mobileOpen, location.pathname, navigate]);

  const mainNav = [
    { to: "/dashboard", label: t.nav.dashboard, icon: LayoutDashboard },
    { to: "/learning-path", label: t.nav.learningPath, icon: Compass },
    { to: "/curriculum", label: t.nav.curriculum, icon: Library },
    { to: "/review", label: t.nav.review, icon: RefreshCw },
    { to: "/assessments", label: t.nav.assessments, icon: ClipboardCheck },
    { to: "/progress", label: t.nav.progress, icon: TrendingUp },
  ];

  const skillNav = [
    { to: "/vocabulary", label: t.nav.vocabulary, icon: BookOpen },
    { to: "/listening", label: t.nav.listening, icon: Headphones },
    { to: "/speaking", label: t.nav.speaking, icon: Mic },
    { to: "/reading", label: t.nav.reading, icon: FileText },
    { to: "/writing", label: t.nav.writing, icon: PenTool },
    { to: "/pronunciation", label: t.nav.pronunciation, icon: Volume2 },
    { to: "/communication", label: t.nav.communication, icon: MessageSquare },
  ];

  const mobileBottomNav = [
    { to: "/dashboard", label: isVi ? "Tổng quan" : "Home", icon: LayoutDashboard },
    { to: "/learning-path", label: isVi ? "Lộ trình" : "Path", icon: Compass },
    { to: "/vocabulary", label: isVi ? "Từ vựng" : "Vocab", icon: BookOpen },
    { to: "/review", label: isVi ? "Ôn tập" : "Review", icon: RefreshCw },
  ];

  const handleLogout = async () => {
    await logout();
    navigate("/login");
  };

  const toggleLanguage = async () => {
    await updatePreferences({ ui_language: uiLanguage === "vi" ? "en" : "vi" });
  };

  const toggleTheme = () => {
    const next = isDark ? "light" : "dark";
    const resolved = applyTheme(next);
    setIsDark(resolved);
  };

  const triggerPwaInstall = async () => {
    if (!installPrompt) return;
    await installPrompt.prompt();
    const choice = await installPrompt.userChoice;
    if (choice.outcome === "accepted") {
      setInstallPrompt(null);
    }
  };

  const renderLinks = (onClick?: () => void) => (
    <div className="space-y-5">
      <div>
        <p className="px-3 text-[11px] font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
          {isVi ? "Cốt lõi" : "Core"}
        </p>
        <ul className="space-y-1">
          {mainNav.map((item) => {
            const Icon = item.icon;
            return (
              <li key={item.to}>
                <NavLink
                  to={item.to}
                  onClick={onClick}
                  className={({ isActive }) =>
                    cn(
                      "flex items-center gap-2.5 rounded-lg px-3 py-2 text-sm font-medium transition-colors",
                      isActive
                        ? "bg-teal-50 text-teal-800"
                        : "text-slate-700 hover:bg-slate-100"
                    )
                  }
                >
                  <Icon className="h-4 w-4 shrink-0" aria-hidden="true" />
                  <span>{item.label}</span>
                </NavLink>
              </li>
            );
          })}
        </ul>
      </div>

      <div>
        <p className="px-3 text-[11px] font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
          {t.nav.study}
        </p>
        <ul className="space-y-1">
          {skillNav.map((item) => {
            const Icon = item.icon;
            return (
              <li key={item.to}>
                <NavLink
                  to={item.to}
                  onClick={onClick}
                  className={({ isActive }) =>
                    cn(
                      "flex items-center gap-2.5 rounded-lg px-3 py-2 text-sm font-medium transition-colors",
                      isActive
                        ? "bg-teal-50 text-teal-800"
                        : "text-slate-700 hover:bg-slate-100"
                    )
                  }
                >
                  <Icon className="h-4 w-4 shrink-0" aria-hidden="true" />
                  <span>{item.label}</span>
                </NavLink>
              </li>
            );
          })}
        </ul>
      </div>

      <div>
        <p className="px-3 text-[11px] font-semibold uppercase tracking-wider text-slate-400 mb-1.5">
          {isVi ? "Hệ thống" : "System"}
        </p>
        <ul className="space-y-1">
          {hasRole("CONTENT_EDITOR", "ADMIN") && (
            <li>
              <NavLink
                to="/admin"
                onClick={onClick}
                className={({ isActive }) =>
                  cn(
                    "flex items-center gap-2.5 rounded-lg px-3 py-2 text-sm font-medium transition-colors",
                    isActive
                      ? "bg-indigo-50 text-indigo-800"
                      : "text-slate-700 hover:bg-slate-100"
                  )
                }
              >
                <ShieldCheck className="h-4 w-4 shrink-0" aria-hidden="true" />
                <span>{t.nav.adminStudio}</span>
              </NavLink>
            </li>
          )}
          <li>
            <NavLink
              to="/settings"
              onClick={onClick}
              className={({ isActive }) =>
                cn(
                  "flex items-center gap-2.5 rounded-lg px-3 py-2 text-sm font-medium transition-colors",
                  isActive
                    ? "bg-teal-50 text-teal-800"
                    : "text-slate-700 hover:bg-slate-100"
                )
              }
            >
              <Settings className="h-4 w-4 shrink-0" aria-hidden="true" />
              <span>{t.nav.settings}</span>
            </NavLink>
          </li>
          {!Capacitor.isNativePlatform() && androidApkUrl && (
            <li>
              <a
                href={androidApkUrl}
                target="_blank"
                rel="noopener noreferrer"
                onClick={onClick}
                className="flex items-center gap-2.5 rounded-lg px-3 py-2 text-sm font-medium text-teal-700 hover:bg-teal-50 transition-colors"
              >
                <Smartphone className="h-4 w-4 shrink-0" aria-hidden="true" />
                <span>{isVi ? "Tải App Android (.apk)" : "Download Android APK"}</span>
              </a>
            </li>
          )}
        </ul>
      </div>
    </div>
  );

  return (
    <div className="min-h-screen bg-slate-50 flex flex-col md:flex-row">
      <a
        href="#main-content"
        className="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:left-2 focus:z-50 focus:rounded-md focus:bg-teal-700 focus:px-3 focus:py-2 focus:text-white"
      >
        Skip to content
      </a>

      {/* Mobile header */}
      <header className="md:hidden sticky top-0 z-30 flex items-center justify-between border-b border-slate-200 bg-white px-3 min-h-14 safe-area-top">
        <Link to="/dashboard" className="flex items-center gap-2 font-semibold text-slate-900">
          <GraduationCap className="h-5 w-5 text-teal-700" aria-hidden="true" />
          <span className="truncate">{t.appName}</span>
        </Link>
        <div className="flex items-center gap-1">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => setDictOpen(true)}
            aria-label={isVi ? "Tra từ nhanh" : "Quick dictionary"}
          >
            <Search className="h-4 w-4" />
          </Button>
          <Button
            variant="ghost"
            size="sm"
            onClick={toggleTheme}
            aria-label={isDark ? "Switch to light mode" : "Switch to dark mode"}
          >
            {isDark ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
          </Button>
          <Button variant="outline" size="sm" onClick={toggleLanguage} aria-label="Switch language">
            {uiLanguage.toUpperCase()}
          </Button>
          <Button
            variant="ghost"
            size="sm"
            aria-label={mobileOpen ? "Close menu" : "Open menu"}
            onClick={() => setMobileOpen((v) => !v)}
          >
            {mobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </Button>
        </div>
      </header>

      {/* Mobile full menu drawer */}
      {mobileOpen && (
        <div className="md:hidden fixed inset-0 top-14 bottom-16 z-30 bg-white overflow-y-auto p-4 border-t border-slate-200">
          <nav aria-label="Mobile navigation">{renderLinks(() => setMobileOpen(false))}</nav>
          <div className="mt-6 pt-4 border-t border-slate-200 flex items-center justify-between gap-2">
            <div className="min-w-0">
              <p className="text-sm font-medium text-slate-900 truncate">
                {profile?.display_name || user?.username}
              </p>
              <p className="text-[11px] text-slate-500">
                {isOfflineMode() ? "Offline Mode" : "Server Mode"}
              </p>
            </div>
            {!isOfflineMode() && (
              <Button variant="outline" size="sm" onClick={handleLogout}>
                <LogOut className="h-4 w-4" />
                {t.nav.logout}
              </Button>
            )}
          </div>
        </div>
      )}

      {/* Desktop sidebar */}
      <aside className="hidden md:flex md:w-64 md:flex-col md:fixed md:inset-y-0 border-r border-slate-200 bg-white">
        <div className="flex items-center justify-between h-16 px-4 border-b border-slate-200">
          <Link to="/dashboard" className="flex items-center gap-2 font-semibold text-slate-900">
            <GraduationCap className="h-6 w-6 text-teal-700" aria-hidden="true" />
            <span>{t.appName}</span>
          </Link>
          <div className="flex items-center gap-1">
            <Button
              variant="ghost"
              size="sm"
              onClick={toggleTheme}
              title={isDark ? "Light mode" : "Dark mode"}
              aria-label={isDark ? "Switch to light mode" : "Switch to dark mode"}
            >
              {isDark ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
            </Button>
            <Button
              variant="outline"
              size="sm"
              onClick={toggleLanguage}
              title="Switch UI language (VI / EN)"
            >
              {uiLanguage.toUpperCase()}
            </Button>
          </div>
        </div>

        {/* Quick Dictionary trigger in sidebar */}
        <div className="px-3 pt-3">
          <button
            type="button"
            onClick={() => setDictOpen(true)}
            className="w-full flex items-center justify-between gap-2 rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 text-xs text-slate-600 hover:bg-slate-100 transition-colors"
          >
            <span className="flex items-center gap-2">
              <Search className="h-3.5 w-3.5 text-teal-700" aria-hidden="true" />
              <span>{isVi ? "Tra từ điển nhanh..." : "Quick dictionary..."}</span>
            </span>
            <kbd className="rounded bg-white border border-slate-200 px-1.5 py-0.5 text-[10px] font-mono text-slate-500">
              Ctrl+K
            </kbd>
          </button>
        </div>

        <nav aria-label="Primary navigation" className="flex-1 overflow-y-auto p-3">
          {renderLinks()}
        </nav>

        {installPrompt && (
          <div className="px-3 pb-2">
            <Button
              variant="secondary"
              size="sm"
              className="w-full"
              onClick={() => void triggerPwaInstall()}
            >
              <Download className="h-3.5 w-3.5" aria-hidden="true" />
              <span>{isVi ? "Cài ứng dụng Web (PWA)" : "Install Web App (PWA)"}</span>
            </Button>
          </div>
        )}

        <div className="p-3 border-t border-slate-200 flex items-center justify-between gap-2">
          <div className="min-w-0">
            <p className="text-sm font-medium text-slate-900 truncate">
              {profile?.display_name || user?.username}
            </p>
            <p className="text-xs text-slate-500 truncate">
              @{user?.username} · {isOfflineMode() ? "Offline" : "Online"}
            </p>
          </div>
          <Button variant="ghost" size="sm" onClick={handleLogout} aria-label={t.nav.logout}>
            <LogOut className="h-4 w-4" />
          </Button>
        </div>
      </aside>

      {/* Main workspace (extra bottom padding on mobile for bottom nav) */}
      <main id="main-content" className="flex-1 md:pl-64 min-w-0 pb-20 md:pb-6">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-5 sm:py-6">
          {installPrompt && (
            <div className="md:hidden mb-4 rounded-xl border border-teal-200 bg-teal-50/70 p-3 flex items-center justify-between gap-2">
              <span className="text-xs text-teal-900 font-medium">
                {isVi
                  ? "Cài English Mastery lên màn hình chính để học nhanh hơn!"
                  : "Install English Mastery to your home screen for quick access!"}
              </span>
              <Button size="sm" onClick={() => void triggerPwaInstall()}>
                {isVi ? "Cài ngay" : "Install"}
              </Button>
            </div>
          )}
          <Outlet />
        </div>
      </main>

      {/* Mobile Bottom Navigation Bar */}
      <nav
        aria-label="Mobile bottom navigation"
        className="md:hidden fixed bottom-0 inset-x-0 z-30 border-t border-slate-200 bg-white/95 backdrop-blur-xs safe-area-bottom"
      >
        <div className="grid grid-cols-5 h-16">
          {mobileBottomNav.map((item) => {
            const Icon = item.icon;
            return (
              <NavLink
                key={item.to}
                to={item.to}
                onClick={() => setMobileOpen(false)}
                className={({ isActive }) =>
                  cn(
                    "flex flex-col items-center justify-center gap-0.5 text-[11px] font-medium transition-colors",
                    isActive ? "text-teal-700" : "text-slate-500"
                  )
                }
              >
                <Icon className="h-5 w-5" aria-hidden="true" />
                <span className="truncate max-w-full px-1">{item.label}</span>
              </NavLink>
            );
          })}
          <button
            type="button"
            onClick={() => setMobileOpen((v) => !v)}
            className={cn(
              "flex flex-col items-center justify-center gap-0.5 text-[11px] font-medium transition-colors",
              mobileOpen ? "text-teal-700" : "text-slate-500"
            )}
          >
            {mobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
            <span>{isVi ? "Kỹ năng" : "More"}</span>
          </button>
        </div>
      </nav>

      <QuickDictionaryModal open={dictOpen} onClose={() => setDictOpen(false)} />
    </div>
  );
}
