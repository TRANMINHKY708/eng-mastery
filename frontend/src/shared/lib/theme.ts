import { Capacitor } from "@capacitor/core";
import { StatusBar, Style } from "@capacitor/status-bar";

export type ThemeMode = "light" | "dark" | "system";

const THEME_KEY = "em_theme_v1";

export function getSavedTheme(): ThemeMode {
  try {
    const raw = localStorage.getItem(THEME_KEY);
    if (raw === "light" || raw === "dark" || raw === "system") return raw;
  } catch {
    // Ignore storage errors
  }
  return "light";
}

export function resolveIsDark(mode: ThemeMode): boolean {
  if (mode === "dark") return true;
  if (mode === "light") return false;
  if (typeof window !== "undefined" && typeof window.matchMedia === "function") {
    return window.matchMedia("(prefers-color-scheme: dark)").matches;
  }
  return false;
}

export function applyTheme(mode: ThemeMode): boolean {
  try {
    localStorage.setItem(THEME_KEY, mode);
  } catch {
    // Ignore storage errors
  }
  const isDark = resolveIsDark(mode);
  if (typeof document !== "undefined") {
    document.documentElement.classList.toggle("dark", isDark);
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) {
      meta.setAttribute("content", isDark ? "#0f172a" : "#0f766e");
    }
  }
  if (Capacitor.isNativePlatform()) {
    void StatusBar.setStyle({ style: isDark ? Style.Dark : Style.Light }).catch(() => {});
    void StatusBar.setBackgroundColor({ color: isDark ? "#0f172a" : "#ffffff" }).catch(() => {});
  }
  return isDark;
}

export function initTheme(): ThemeMode {
  const mode = getSavedTheme();
  applyTheme(mode);
  return mode;
}
